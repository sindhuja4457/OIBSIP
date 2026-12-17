
import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta

import requests
import customtkinter as ctk


# ==================================================
# CONFIGURATION
# ==================================================

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BG = "#FFF1F6"
PINK = "#E98BAF"
DARK_PINK = "#D96B98"
LIGHT_PINK = "#FFE0EB"
WHITE = "#FFFFFF"
TEXT = "#513444"
MUTED = "#A17D8E"
SOFT = "#FFF8FB"
BLUE = "#A9D9F5"


class WeatherApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Weather App")
        self.geometry("1150x900")
        self.minsize(900, 750)
        self.configure(fg_color=BG)

        self.is_celsius = True
        self.weather_data = None
        self.forecast_data = None
        self.default_city = "Bengaluru"
        self.settings_visible = False

        self.build_ui()

        self.city_entry.insert(0, self.default_city)
        self.after(500, self.search_weather)

    # ==================================================
    # UI HELPERS
    # ==================================================

    def make_label(
        self, parent, text, size=14,
        color=TEXT, weight="normal"
    ):
        return ctk.CTkLabel(
            parent,
            text=text,
            font=("Segoe UI", size, weight),
            text_color=color
        )

    def make_card(self, parent):
        return ctk.CTkFrame(
            parent,
            fg_color=WHITE,
            corner_radius=20,
            border_width=1,
            border_color="#F7DCE7"
        )

    def section_title(self, parent, title):
        self.make_label(
            parent, title, 21, DARK_PINK, "bold"
        ).pack(anchor="w", pady=(16, 12))

    # ==================================================
    # MAIN INTERFACE
    # ==================================================

    def build_ui(self):

        self.scroll = ctk.CTkScrollableFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )
        self.scroll.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # Header
        header = ctk.CTkFrame(
            self.scroll,
            fg_color="transparent"
        )
        header.pack(fill="x", pady=(0, 18))

        self.make_label(
            header, "Weather App", 30,
            DARK_PINK, "bold"
        ).pack(side="left")

        self.make_label(
            header,
            "Your daily weather companion",
            13, MUTED
        ).pack(side="right", pady=12)

        # Search section
        search_card = self.make_card(self.scroll)
        search_card.pack(fill="x", pady=(0, 14))

        search_row = ctk.CTkFrame(
            search_card,
            fg_color="transparent"
        )
        search_row.pack(
            fill="x", padx=18, pady=18
        )

        self.city_entry = ctk.CTkEntry(
            search_row,
            placeholder_text="Enter city name...",
            height=44,
            corner_radius=12,
            border_color="#F2B9CF",
            fg_color=SOFT,
            text_color=TEXT,
            font=("Segoe UI", 14)
        )
        self.city_entry.pack(
            side="left", fill="x",
            expand=True, padx=(0, 10)
        )
        self.city_entry.bind(
            "<Return>",
            lambda event: self.search_weather()
        )

        self.search_button = ctk.CTkButton(
            search_row,
            text="Search",
            width=105,
            height=44,
            corner_radius=12,
            fg_color=PINK,
            hover_color=DARK_PINK,
            command=self.search_weather
        )
        self.search_button.pack(side="left", padx=4)

        self.refresh_button = ctk.CTkButton(
            search_row,
            text="↻",
            width=45,
            height=44,
            corner_radius=12,
            fg_color=LIGHT_PINK,
            hover_color="#F8C8DA",
            text_color=DARK_PINK,
            font=("Segoe UI", 20, "bold"),
            command=self.search_weather
        )
        self.refresh_button.pack(side="left", padx=4)

        self.settings_button = ctk.CTkButton(
            search_row,
            text="⚙",
            width=45,
            height=44,
            corner_radius=12,
            fg_color=LIGHT_PINK,
            hover_color="#F8C8DA",
            text_color=DARK_PINK,
            font=("Segoe UI", 19),
            command=self.toggle_settings
        )
        self.settings_button.pack(side="left", padx=4)

        # Settings panel
        self.settings_card = self.make_card(self.scroll)

        self.make_label(
            self.settings_card,
            "Settings",
            19, DARK_PINK, "bold"
        ).pack(anchor="w", padx=20, pady=(16, 8))

        settings_row = ctk.CTkFrame(
            self.settings_card,
            fg_color="transparent"
        )
        settings_row.pack(
            fill="x", padx=20, pady=(0, 16)
        )

        self.make_label(
            settings_row,
            "Default city",
            13, MUTED
        ).pack(side="left")

        self.default_city_entry = ctk.CTkEntry(
            settings_row,
            placeholder_text="Enter default city",
            width=180,
            height=36,
            corner_radius=10,
            border_color="#F2B9CF",
            fg_color=SOFT,
            text_color=TEXT
        )
        self.default_city_entry.insert(0, self.default_city)
        self.default_city_entry.pack(
            side="left", padx=12
        )

        ctk.CTkButton(
            settings_row,
            text="Save",
            width=75,
            height=36,
            corner_radius=10,
            fg_color=PINK,
            hover_color=DARK_PINK,
            command=self.save_settings
        ).pack(side="left")

        self.settings_card.pack_forget()

        # Current weather card
        self.current_card = self.make_card(self.scroll)
        self.current_card.pack(fill="x", pady=(0, 14))

        current_row = ctk.CTkFrame(
            self.current_card,
            fg_color="transparent"
        )
        current_row.pack(
            fill="x", padx=28, pady=24
        )

        left = ctk.CTkFrame(
            current_row,
            fg_color="transparent"
        )
        left.pack(side="left", fill="both", expand=True)

        self.city_label = self.make_label(
            left, "Welcome!", 25, DARK_PINK, "bold"
        )
        self.city_label.pack(anchor="w")

        self.date_label = self.make_label(
            left, "Loading weather...", 13, MUTED
        )
        self.date_label.pack(anchor="w", pady=(5, 15))

        self.temp_label = self.make_label(
            left, "--°", 65, TEXT, "bold"
        )
        self.temp_label.pack(anchor="w")

        self.condition_label = self.make_label(
            left, "Weather information", 16, MUTED
        )
        self.condition_label.pack(anchor="w", pady=5)

        self.feels_label = self.make_label(
            left, "Feels like --°", 13, MUTED
        )
        self.feels_label.pack(anchor="w", pady=5)

        right = ctk.CTkFrame(
            current_row,
            fg_color=LIGHT_PINK,
            corner_radius=22,
            width=180,
            height=160
        )
        right.pack(side="right", padx=(15, 0))
        right.pack_propagate(False)

        self.weather_icon = self.make_label(
            right, "☁", 76, WHITE
        )
        self.weather_icon.pack(expand=True)

        # Unit selector
        unit_row = ctk.CTkFrame(
            self.current_card,
            fg_color="transparent"
        )
        unit_row.pack(
            fill="x", padx=28, pady=(0, 18)
        )

        self.unit_selector = ctk.CTkSegmentedButton(
            unit_row,
            values=["°C", "°F"],
            selected_color=PINK,
            selected_hover_color=DARK_PINK,
            unselected_color="#FCE7EF",
            unselected_hover_color=LIGHT_PINK,
            text_color=TEXT,
            command=self.change_unit
        )
        self.unit_selector.set("°C")
        self.unit_selector.pack(side="right")

        # Weather details
        self.section_title(
            self.scroll, "Today's Highlights"
        )

        details = ctk.CTkFrame(
            self.scroll, fg_color="transparent"
        )
        details.pack(fill="x", pady=(0, 10))

        for i in range(3):
            details.grid_columnconfigure(i, weight=1)

        self.humidity_value = self.detail_card(
            details, "Humidity", "--", 0
        )
        self.wind_value = self.detail_card(
            details, "Wind Speed", "--", 1
        )
        self.pressure_value = self.detail_card(
            details, "Pressure", "--", 2
        )

        # Rain indication
        self.section_title(
            self.scroll, "Rain Information"
        )

        self.rain_card = self.make_card(self.scroll)
        self.rain_card.pack(fill="x", pady=(0, 10))

        self.rain_label = self.make_label(
            self.rain_card,
            "☂  Rain information will appear here",
            16, DARK_PINK, "bold"
        )
        self.rain_label.pack(
            anchor="w", padx=22, pady=(17, 5)
        )

        self.rain_detail = self.make_label(
            self.rain_card,
            "Search for a city to check rain probability.",
            13, MUTED
        )
        self.rain_detail.pack(
            anchor="w", padx=22, pady=(0, 17)
        )

        # Sunrise and sunset
        self.section_title(
            self.scroll, "Sunrise & Sunset"
        )

        sun_row = ctk.CTkFrame(
            self.scroll, fg_color="transparent"
        )
        sun_row.pack(fill="x", pady=(0, 10))

        sun_row.grid_columnconfigure(0, weight=1)
        sun_row.grid_columnconfigure(1, weight=1)

        self.sunrise_value = self.detail_card(
            sun_row, "Sunrise", "--", 0
        )
        self.sunset_value = self.detail_card(
            sun_row, "Sunset", "--", 1
        )

        # Hourly forecast
        self.section_title(
            self.scroll, "Next 6 Hours"
        )

        self.hourly_frame = ctk.CTkFrame(
            self.scroll, fg_color="transparent"
        )
        self.hourly_frame.pack(
            fill="x", pady=(0, 10)
        )

        # Five-day forecast
        self.section_title(
            self.scroll, "5-Day Forecast"
        )

        self.daily_card = self.make_card(self.scroll)
        self.daily_card.pack(fill="x", pady=(0, 16))

        self.daily_frame = ctk.CTkFrame(
            self.daily_card,
            fg_color="transparent"
        )
        self.daily_frame.pack(
            fill="x", padx=16, pady=12
        )

        # Status
        self.status_label = self.make_label(
            self.scroll,
            "Ready to check the weather",
            12, MUTED
        )
        self.status_label.pack(pady=8)

        self.make_label(
            self.scroll,
            "Made with care ♡",
            12, MUTED
        ).pack(pady=(5, 18))

    # ==================================================
    # DETAIL CARDS
    # ==================================================

    def detail_card(self, parent, title, value, column):

        frame = self.make_card(parent)

        frame.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=5,
            pady=4
        )

        self.make_label(
            frame, title, 13, MUTED
        ).pack(pady=(16, 5))

        value_label = self.make_label(
            frame, value, 21, DARK_PINK, "bold"
        )
        value_label.pack(pady=(0, 16))

        return value_label

    # ==================================================
    # SETTINGS
    # ==================================================

    def toggle_settings(self):

        self.settings_visible = not self.settings_visible

        if self.settings_visible:
            self.settings_card.pack(
                fill="x", pady=(0, 14), after=self.city_entry.master.master
            )
        else:
            self.settings_card.pack_forget()

    def save_settings(self):

        city = self.default_city_entry.get().strip()

        if not city:
            messagebox.showwarning(
                "Settings",
                "Please enter a default city."
            )
            return

        self.default_city = city
        self.city_entry.delete(0, "end")
        self.city_entry.insert(0, city)

        self.search_weather()

        self.status_label.configure(
            text="Default city updated successfully"
        )

    # ==================================================
    # API
    # ==================================================

    def get_api_data(self, endpoint, params):

        if not API_KEY:
            raise ValueError(
                "API key is missing. Please set "
                "OPENWEATHER_API_KEY in PowerShell."
            )

        params["appid"] = API_KEY

        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            params=params,
            timeout=15
        )

        if response.status_code == 404:
            raise ValueError(
                "City not found. Please check the spelling."
            )

        if response.status_code == 401:
            raise ValueError(
                "API key is invalid or not active yet."
            )

        response.raise_for_status()

        return response.json()

    def search_weather(self):

        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning(
                "Missing City",
                "Please enter a city name."
            )
            return

        self.search_button.configure(
            state="disabled",
            text="Loading..."
        )

        self.status_label.configure(
            text="Updating weather information..."
        )

        self.update_idletasks()

        try:

            current = self.get_api_data(
                "weather",
                {"q": city, "units": "metric"}
            )

            forecast = self.get_api_data(
                "forecast",
                {"q": city, "units": "metric"}
            )

            self.weather_data = current
            self.forecast_data = forecast

            self.update_weather()

            self.status_label.configure(
                text=f"Weather successfully updated for {current['name']}"
            )

        except requests.exceptions.Timeout:
            messagebox.showerror(
                "Timeout",
                "The request took too long. Please try again."
            )

        except requests.exceptions.ConnectionError:
            messagebox.showerror(
                "Connection Error",
                "Please check your internet connection."
            )

        except requests.exceptions.HTTPError:
            messagebox.showerror(
                "API Error",
                "Unable to retrieve weather information."
            )

        except ValueError as error:
            messagebox.showerror(
                "Weather App",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Something went wrong: {error}"
            )

        finally:
            self.search_button.configure(
                state="normal",
                text="Search"
            )

    # ==================================================
    # TEMPERATURE & WEATHER SYMBOLS
    # ==================================================

    def convert_temp(self, celsius):

        if self.is_celsius:
            return round(celsius)

        return round((celsius * 9 / 5) + 32)

    def temperature_text(self, celsius):

        unit = "°C" if self.is_celsius else "°F"

        return f"{self.convert_temp(celsius)}{unit}"

    def change_unit(self, selected):

        self.is_celsius = selected == "°C"

        if self.weather_data:
            self.update_weather()

    def weather_symbol(self, condition):

        symbols = {
            "Clear": "☀",
            "Clouds": "☁",
            "Rain": "☂",
            "Drizzle": "☂",
            "Thunderstorm": "⛈",
            "Snow": "❄",
            "Mist": "☁",
            "Fog": "☁",
            "Haze": "☁",
            "Smoke": "☁"
        }

        return symbols.get(condition, "☁")

    def local_datetime(self, timestamp):

        offset = self.weather_data.get(
            "timezone", 0
        )

        return datetime.utcfromtimestamp(
            timestamp + offset
        )

    def clock_text(self, timestamp):

        return self.local_datetime(
            timestamp
        ).strftime("%I:%M %p")

    # ==================================================
    # UPDATE CURRENT WEATHER
    # ==================================================

    def update_weather(self):

        data = self.weather_data

        city = data["name"]
        country = data["sys"]["country"]

        condition = data["weather"][0]["main"]
        description = data["weather"][0]["description"].title()

        self.city_label.configure(
            text=f"{city}, {country}"
        )

        self.date_label.configure(
            text=self.local_datetime(
                data["dt"]
            ).strftime("%A, %d %B %Y")
        )

        self.temp_label.configure(
            text=self.temperature_text(
                data["main"]["temp"]
            )
        )

        self.condition_label.configure(
            text=description
        )

        self.feels_label.configure(
            text="Feels like " + self.temperature_text(
                data["main"]["feels_like"]
            )
        )

        self.weather_icon.configure(
            text=self.weather_symbol(condition)
        )

        self.humidity_value.configure(
            text=f"{data['main']['humidity']}%"
        )

        self.wind_value.configure(
            text=f"{data['wind']['speed']} m/s"
        )

        self.pressure_value.configure(
            text=f"{data['main']['pressure']} hPa"
        )

        self.sunrise_value.configure(
            text=self.clock_text(
                data["sys"]["sunrise"]
            )
        )

        self.sunset_value.configure(
            text=self.clock_text(
                data["sys"]["sunset"]
            )
        )

        self.update_rain()
        self.update_hourly()
        self.update_daily()

    # ==================================================
    # RAIN INFORMATION
    # ==================================================

    def update_rain(self):

        entries = self.forecast_data["list"][:8]

        max_probability = 0
        total_rain = 0
        rainy_periods = 0

        for item in entries:

            probability = item.get("pop", 0) * 100
            max_probability = max(
                max_probability, probability
            )

            rain_amount = item.get(
                "rain", {}
            ).get("3h", 0)

            total_rain += rain_amount

            if probability >= 30 or rain_amount > 0:
                rainy_periods += 1

        if max_probability >= 60:
            message = "Rain likely in the coming hours"
            icon = "☂"
        elif max_probability >= 30:
            message = "Chance of rain ahead"
            icon = "🌦"
        else:
            message = "Low chance of rain"
            icon = "☀"

        self.rain_label.configure(
            text=f"{icon}  {message}"
        )

        self.rain_detail.configure(
            text=(
                f"Maximum rain probability: "
                f"{round(max_probability)}%    |    "
                f"Forecast rainfall: {total_rain:.1f} mm"
            )
        )

    # ==================================================
    # HOURLY FORECAST
    # ==================================================

    def update_hourly(self):

        for widget in self.hourly_frame.winfo_children():
            widget.destroy()

        entries = self.forecast_data["list"][:6]

        for item in entries:

            time = self.local_datetime(
                item["dt"]
            ).strftime("%I %p")

            temp = self.temperature_text(
                item["main"]["temp"]
            )

            condition = item["weather"][0]["main"]
            symbol = self.weather_symbol(condition)

            probability = round(
                item.get("pop", 0) * 100
            )

            card = self.make_card(self.hourly_frame)
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=4
            )

            self.make_label(
                card, time, 12, MUTED
            ).pack(pady=(12, 4))

            self.make_label(
                card, symbol, 27, PINK
            ).pack(pady=4)

            self.make_label(
                card, temp, 16, TEXT, "bold"
            ).pack(pady=4)

            self.make_label(
                card, f"Rain {probability}%",
                10, DARK_PINK
            ).pack(pady=(2, 12))

    # ==================================================
    # FIVE-DAY FORECAST
    # ==================================================

    def update_daily(self):

        for widget in self.daily_frame.winfo_children():
            widget.destroy()

        daily_data = {}

        for item in self.forecast_data["list"]:

            date = self.local_datetime(
                item["dt"]
            ).strftime("%Y-%m-%d")

            if date not in daily_data:
                daily_data[date] = []

            daily_data[date].append(item)

        days = list(daily_data.items())[:5]

        for date, entries in days:

            temperatures = [
                entry["main"]["temp"]
                for entry in entries
            ]

            min_temp = min(temperatures)
            max_temp = max(temperatures)

            representative = min(
                entries,
                key=lambda entry: abs(
                    self.local_datetime(
                        entry["dt"]
                    ).hour - 12
                )
            )

            condition = representative["weather"][0]["main"]
            symbol = self.weather_symbol(condition)

            rain_probability = max(
                entry.get("pop", 0)
                for entry in entries
            ) * 100

            day_name = datetime.strptime(
                date, "%Y-%m-%d"
            ).strftime("%a, %d %b")

            row = ctk.CTkFrame(
                self.daily_frame,
                fg_color=SOFT,
                corner_radius=13
            )
            row.pack(fill="x", pady=5)

            self.make_label(
                row, day_name, 13, TEXT, "bold"
            ).pack(
                side="left", padx=15, pady=13
            )

            self.make_label(
                row, symbol, 22, PINK
            ).pack(side="left", padx=10)

            self.make_label(
                row, condition, 12, MUTED
            ).pack(side="left", padx=8)

            self.make_label(
                row,
                f"Rain {round(rain_probability)}%",
                11, DARK_PINK
            ).pack(side="right", padx=12)

            self.make_label(
                row,
                f"{self.convert_temp(max_temp)}° / "
                f"{self.convert_temp(min_temp)}°",
                14, DARK_PINK, "bold"
            ).pack(side="right", padx=10)


# ==================================================
# RUN APPLICATION
# ==================================================

if __name__ == "__main__":

    app = WeatherApp()
    app.mainloop()
