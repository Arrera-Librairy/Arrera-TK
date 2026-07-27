from .aOptionMenu import aOptionMenu
from .aFrame import aFrame
import calendar
import locale
from datetime import datetime

class aDateSelector(aFrame):
    def __init__(self, master, start_year: int = 1900, end_year: int = 2100, month_format: str = "number", bg: str = "", fg: str = "", command=None, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self.__month_format = month_format
        self._command = command
        
        try:
            locale.setlocale(locale.LC_ALL, '')
        except locale.Error:
            pass
            
        self.__months_letters = [m.capitalize() for m in calendar.month_name if m]
        
        # Months from 1 to 12 or letters
        if self.__month_format == "letter":
            months = self.__months_letters
        else:
            months = [str(i).zfill(2) for i in range(1, 13)]
        
        years = [str(i) for i in range(end_year, start_year - 1, -1)]

        current_date = datetime.now()
        current_year = str(current_date.year)
        
        if self.__month_format == "letter":
            current_month = self.__months_letters[current_date.month - 1]
        else:
            current_month = str(current_date.month).zfill(2)
            
        current_day = str(current_date.day).zfill(2)

        if current_year not in years:
            years.insert(0, current_year)

        self.__day_menu = aOptionMenu(self, value=["01"], command=self._day_changed, width=70, bg=bg, fg=fg)
        self.__month_menu = aOptionMenu(self, value=months, command=self.update_days, width=110 if month_format == "letter" else 70, bg=bg, fg=fg)
        self.__year_menu = aOptionMenu(self, value=years, command=self.update_days, width=90, bg=bg, fg=fg)
        
        self.__day_menu.pack(side="left", padx=2, pady=2)
        self.__month_menu.pack(side="left", padx=2, pady=2)
        self.__year_menu.pack(side="left", padx=2, pady=2)
        
        self.__month_menu.set(current_month)
        self.__year_menu.set(current_year)
        self.__month_menu.set_text(current_month)
        self.__year_menu.set_text(current_year)
        
        self.update_days(trigger_event=False)
        
        self.__day_menu.set(current_day)
        self.__day_menu.set_text(current_day)
        
    def _get_month_number(self, month_str: str) -> int:
        if self.__month_format == "letter":
            try:
                return self.__months_letters.index(month_str) + 1
            except ValueError:
                return 1
        else:
            return int(month_str)

    def _day_changed(self, *args):
        self._trigger_events()

    def update_days(self, *args, trigger_event=True):
        month_str = self.__month_menu.getValue()
        year_str = self.__year_menu.getValue()
        
        try:
            month = self._get_month_number(month_str)
            year = int(year_str)
            
            # calendar.monthrange returns (weekday of first day, number of days in month)
            num_days = calendar.monthrange(year, month)[1]
            days = [str(i).zfill(2) for i in range(1, num_days + 1)]
            
            # Update day menu values
            self.__day_menu.configure(values=days)
            
            # If current day is greater than max days in new month, set to max
            current_day_str = self.__day_menu.getValue()
            if current_day_str:
                current_day = int(current_day_str)
                if current_day > num_days:
                    self.__day_menu.set(str(num_days).zfill(2))
                    self.__day_menu.set_text(str(num_days).zfill(2))
        except ValueError:
            pass
            
        if trigger_event:
            self._trigger_events()
            
    def _trigger_events(self):
        self.event_generate("<<CalendarSelected>>")
        self.event_generate("<<DateSelected>>")
        if self._command is not None:
            self._command(self.get_date())

    def get_date(self) -> str:
        month = str(self._get_month_number(self.__month_menu.getValue())).zfill(2)
        return f"{self.__year_menu.getValue()}-{month}-{self.__day_menu.getValue()}"
        
    def get_date_dict(self) -> dict:
        return {
            "day": int(self.__day_menu.getValue()),
            "month": self._get_month_number(self.__month_menu.getValue()),
            "year": int(self.__year_menu.getValue())
        }