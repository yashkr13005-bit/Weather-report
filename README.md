# Weather CLI App

A simple Python command-line application that fetches real-time weather information using the OpenWeather API.

## Features

* Get current weather conditions for any city
* Display weather description
* Show temperature in Celsius
* Display humidity levels
* Show wind speed
* Handles common errors gracefully

  * Invalid city names
  * Missing API key
  * Network issues
  * API timeouts

## Technologies Used

* Python 3
* Requests
* Python Dotenv
* OpenWeather API

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yashkr13005-bit/weather-cli-app.git
cd weather-cli-app
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

Create a file named `.env` in the project directory and add:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

### 4. Get an OpenWeather API Key

1. Sign up at https://openweathermap.org/
2. Generate an API key from your account dashboard.
3. Paste the key into your `.env` file.

## Usage

Run the application:

```bash
python weather.py
```

Example:

```text
Enter city name to search: Delhi

Weather in Delhi
Sky looks like haze
Current temperature: 34°C
Humidity: 48%
Wind speed: 2.5 m/s
```

## Requirements

### requirements.txt

```text
requests
python-dotenv
```

## Project Structure

```text
weather-cli-app/
│
├── weather.py
├── .env
├── requirements.txt
└── README.md
```

## Future Improvements

* Weather forecast support
* Sunrise and sunset times
* Multiple city lookups
* Country code support
* Colored terminal output
* Graphical user interface (GUI)
* Unit selection (Celsius/Fahrenheit)

## License

This project is open source and available under the MIT License.
