import webbrowser

class LuciaBlanco:
    def __init__(self):
        self.role = "Senior Colorist & Workflow Consultant"
        self.portfolio = "https://luciablanco.art/"

    def launch(self):
        print(f"--- LUCIA BLANCO | {self.role} ---")
        print("[✓] HDR/SDR Grading (Netflix, HBO Max, Amazon Prime)")
        print("[✓] Virtual Production & ICVFX Integration")
        print("[✓] Advanced Color Management (ACES/OCIO)")
        print("-" * 50)
        
        print(f">>> LAUNCHING PORTFOLIO: {self.portfolio}")
        webbrowser.open(self.portfolio)
        print(">>> EXECUTION SUCCESSFUL")

if __name__ == "__main__":
    lucia = LuciaBlanco()
    lucia.launch()