"""Punkt wejścia aplikacji."""

from app import TesseractApp


def main():
    app = TesseractApp()
    app.run()


if __name__ == "__main__":
    main()