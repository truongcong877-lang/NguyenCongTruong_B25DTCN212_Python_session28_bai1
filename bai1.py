from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        self.__full_name = " ".join(value.strip().upper().split())

    def add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return emp_code.startswith("RKE") and len(emp_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.kpi = 0

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.kpi = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self.add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            f"[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei..."
        )
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.emp_code}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            f"[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei..."
        )
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.emp_code}."
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc "
            "chưa được liên kết liên thông kỹ thuật"
        )


def recruit_employee():
    print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("1. Lecturer (Giảng viên chuyên trách)")
    print("2. Admission Staff (Nhân viên Tuyển sinh)")
    print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")

    choice = input("Chọn loại nhân sự (1-3): ")

    emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()

    if not BaseEmployee.validate_employee_code(emp_code):
        print(
            "Mã nhân sự không hợp lệ! "
            "Phải gồm đúng 10 ký tự và bắt đầu bằng RKE."
        )
        return None

    full_name = input("Nhập họ và tên: ")

    if choice == "1":
        employee = Lecturer(emp_code, full_name)
        print("Tuyển dụng Giảng viên thành công!")
    elif choice == "2":
        employee = AdmissionStaff(emp_code, full_name)
        print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
    elif choice == "3":
        employee = HybridManager(emp_code, full_name)
        print("Tuyển dụng Hybrid Manager thành công!")
    else:
        print("Lựa chọn không hợp lệ!")
        return None

    print(f"Tên nhân sự: {employee.full_name}")
    return employee


def show_info(employee):
    if employee is None:
        print("Chưa có nhân sự nào được chọn!")
        return

    print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print(f"Loại nhân sự: {type(employee).__name__}")
    print(f"Tổ chức: {employee.company_name}")
    print(f"Mã nhân sự: {employee.emp_code}")
    print(f"Họ và tên: {employee.full_name}")
    print(f"Số giờ làm việc: {employee.working_hours} giờ")

    if isinstance(employee, Lecturer):
        print(f"Số ca đã dạy: {employee.teaching_slots} ca")

    if isinstance(employee, (AdmissionStaff, HybridManager)):
        print(
            f"Doanh số mang về: "
            f"{employee.revenue_generated:,.0f} VND"
        )

    print("\nMRO:")
    for cls in type(employee).mro():
        print(cls.__name__)


def update_employee(employee):
    if employee is None:
        print("Chưa có nhân sự nào được chọn!")
        return

    print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
    print("1. Ghi nhận tham gia đứng lớp")
    print("2. Cập nhật KPI / Doanh số")

    choice = input("Chọn tác vụ (1-2): ")

    try:
        if choice == "1":
            if isinstance(employee, (Lecturer, HybridManager)):
                employee.conduct_class()
                print(
                    f"Ghi nhận thành công! "
                    f"Số ca dạy hiện tại: {employee.teaching_slots}"
                )
            else:
                print("Nhân sự này không có chức năng đứng lớp.")

        elif choice == "2":
            value = float(input("Nhập giá trị KPI/Doanh số: "))
            employee.update_kpi(value)
            print("Cập nhật KPI thành công!")

    except ValueError as e:
        print(e)


def payroll(employee):
    if employee is None:
        print("Chưa có nhân sự nào được chọn!")
        return

    salary = employee.calculate_salary()

    print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
    print(f"Nhân sự: {employee.full_name}")
    print(f"Loại: {type(employee).__name__}")
    print(f"Lương thực nhận: {salary:,.0f} VND")


def compare_employee(current_employee, employees):
    if current_employee is None:
        print("Chưa có nhân sự nào được chọn!")
        return

    if len(employees) < 2:
        print("Cần ít nhất 2 nhân sự để so sánh!")
        return

    print("\nDanh sách nhân sự:")
    for i, emp in enumerate(employees):
        print(
            f"{i + 1}. {emp.emp_code} - "
            f"{emp.full_name} ({emp.working_hours} giờ)"
        )

    try:
        idx = int(input("Chọn nhân sự đối ứng: ")) - 1
        other = employees[idx]

        if other == current_employee:
            print("Không thể chọn chính mình.")
            return

        print(
            f"[Kết quả So sánh (__lt__)]: "
            f"{current_employee < other}"
        )

        print(
            f"[Kết quả Tổng hợp (__add__)]: "
            f"{current_employee + other} giờ"
        )

    except (ValueError, IndexError):
        print("Lựa chọn không hợp lệ!")


def payment(employee):
    if employee is None:
        print("Chưa có nhân sự nào được chọn!")
        return

    print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC ---")
    print("1. Vietcombank")
    print("2. Techcombank")

    choice = input("Chọn cổng ngân hàng (1-2): ")

    amount = float(input("Nhập số tiền giải ngân: "))

    if choice == "1":
        execute_payroll(
            VietcombankCorporateService(),
            employee,
            amount
        )
    elif choice == "2":
        execute_payroll(
            TechcombankCorporateService(),
            employee,
            amount
        )
    else:
        print("Lựa chọn không hợp lệ!")


def main():
    employees = []
    current_employee = None

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới")
        print("2. Xem thông tin & Kiểm tra MRO")
        print("3. Ghi nhận công nhật & Cập nhật KPI")
        print("4. Tổng hợp quỹ lương")
        print("5. So sánh & Gộp giờ làm việc")
        print("6. Giải ngân lương")
        print("7. Thoát chương trình")

        choice = input("Chọn chức năng (1-7): ")

        if choice == "1":
            employee = recruit_employee()
            if employee:
                employees.append(employee)
                current_employee = employee

        elif choice == "2":
            show_info(current_employee)

        elif choice == "3":
            update_employee(current_employee)

        elif choice == "4":
            payroll(current_employee)

        elif choice == "5":
            compare_employee(current_employee, employees)

        elif choice == "6":
            payment(current_employee)

        elif choice == "7":
            print(
                "Cảm ơn đã sử dụng hệ thống "
                "Quản lý Nhân sự Rikkei Education Pro!"
            )
            break

        else:
            print("Vui lòng nhập từ 1 đến 7!")


if __name__ == "__main__":
    main()