import pygame
import sys
import random

# Initialisation de Pygame
pygame.init()

# Constantes
WIDTH, HEIGHT = 900, 600
BEIGE = (245, 222, 179)
DARK_BROWN = (101, 67, 33)
LIGHT_BROWN = (193, 154, 107)
RED = (220, 20, 60)
BLUE = (30, 144, 255)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 180, 0)
LIGHT_BLUE = (100, 180, 255)
LIGHT_RED = (255, 100, 100)

# Création de la fenêtre
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Soroban")
clock = pygame.time.Clock()

# Polices
title_font = pygame.font.SysFont("Arial", 40, bold=True)
button_font = pygame.font.SysFont("Arial", 22, bold=True)
feedback_font = pygame.font.SysFont("Arial", 24, bold=True)

class Bead:
    def __init__(self, x, y, value, color, rod_index, is_upper):
        self.x = x
        self.y = y
        self.value = value
        self.color = color
        self.rod_index = rod_index
        self.is_upper = is_upper
        self.is_active = False
    
    def draw(self, screen):
        color = self.color if self.is_active else LIGHT_BROWN
        pygame.draw.rect(screen, color, (self.x, self.y, 40, 30), 0, 5)
        pygame.draw.rect(screen, BLACK, (self.x, self.y, 40, 30), 1, 5)
    
    def toggle(self):
        self.is_active = not self.is_active

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
        
    def draw(self, screen):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect, 0, 10)
        pygame.draw.rect(screen, BLACK, self.rect, 2, 10)
        
        text_surface = button_font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered
        
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class Soroban:
    def __init__(self):
        self.rods = 13  # Nombre de tiges
        self.upper_beads = 1  # Billes supérieures (valeur 5)
        self.lower_beads = 4  # Billes inférieures (valeur 1)
        self.rod_width = 50
        self.bead_height = 30
        self.bead_width = 40
        self.spacing = 10
        self.start_x = (WIDTH - (self.rods * self.rod_width + (self.rods - 1) * self.spacing)) // 2
        self.start_y = 150
        self.upper_beads_list = []  # Liste des billes supérieures
        self.lower_beads_list = []  # Liste des billes inférieures
        self.current_value = 0
        self.display_value = "0"
        
        # Mode exercice
        self.exercise_mode = False
        self.current_exercise = ""
        self.exercise_result = 0
        self.show_feedback = False
        self.feedback_message = ""
        self.feedback_color = BLACK
        
        # Créer les boutons
        self.exercise_button = Button(WIDTH//2 - 220, HEIGHT - 60, 200, 50, "M'exercer", GREEN, (0, 220, 0))
        self.validate_button = Button(WIDTH//2 + 20, HEIGHT - 60, 200, 50, "Valider", LIGHT_BLUE, (50, 170, 255))
        
        # Créer les billes
        self.create_beads()
    
    def create_beads(self):
        # Créer les billes supérieures (valeur 5)
        for i in range(self.rods):
            x = self.start_x + i * (self.rod_width + self.spacing) + 5
            y = self.start_y + 20
            # La valeur dépend de la position de la tige (unités, dizaines, centaines, etc.)
            bead_value = 5 * (10 ** (self.rods - i - 1))
            bead = Bead(x, y, bead_value, RED, i, True)
            self.upper_beads_list.append(bead)
        
        # Créer les billes inférieures (valeur 1)
        for i in range(self.rods):
            x = self.start_x + i * (self.rod_width + self.spacing) + 5
            for j in range(self.lower_beads):
                y = self.start_y + 160 + j * (self.bead_height + 5)
                # La valeur dépend de la position de la tige (unités, dizaines, centaines, etc.)
                bead_value = 1 * (10 ** (self.rods - i - 1))
                bead = Bead(x, y, bead_value, BLUE, i, False)
                self.lower_beads_list.append(bead)
    
    def draw(self, screen):
        # Dessiner le cadre du soroban
        pygame.draw.rect(screen, DARK_BROWN, (50, 100, WIDTH-100, 300), 0, 10)
        
        # Dessiner la barre centrale (barre de lecture)
        pygame.draw.line(screen, BLACK, (60, self.start_y + 150), (WIDTH-60, self.start_y + 150), 3)
        
        # Dessiner les tiges
        for i in range(self.rods):
            x = self.start_x + i * (self.rod_width + self.spacing) + self.rod_width//2
            pygame.draw.line(screen, LIGHT_BROWN, (x, self.start_y), (x, self.start_y + 300), 2)
            
            # Marquer la colonne des unités avec un point
            if i == self.rods - 1:
                pygame.draw.circle(screen, RED, (x, self.start_y + 170), 4)
        
        # Dessiner les billes
        for bead in self.lower_beads_list:
            bead.draw(screen)
        
        for bead in self.upper_beads_list:
            bead.draw(screen)
        
        # Afficher la valeur actuelle
        value_bg = pygame.Rect(WIDTH//2 - 150, 50, 300, 60)
        pygame.draw.rect(screen, DARK_BROWN, value_bg, 0, 10)
        pygame.draw.rect(screen, BLACK, value_bg, 2, 10)
        value_text = title_font.render(f"Valeur: {self.display_value}", True, WHITE)
        screen.blit(value_text, (WIDTH//2 - value_text.get_width()//2, 65))
        
        # Afficher l'exercice en cours
        if self.exercise_mode:
            exercise_bg = pygame.Rect(WIDTH//2 - 200, 10, 400, 40)
            pygame.draw.rect(screen, DARK_BROWN, exercise_bg, 0, 10)
            pygame.draw.rect(screen, BLACK, exercise_bg, 2, 10)
            exercise_text = button_font.render(self.current_exercise, True, WHITE)
            screen.blit(exercise_text, (WIDTH//2 - exercise_text.get_width()//2, 20))
        
        # Afficher le feedback
        if self.show_feedback:
            feedback_bg = pygame.Rect(WIDTH//2 - 200, HEIGHT - 110, 400, 40)
            pygame.draw.rect(screen, WHITE, feedback_bg, 0, 10)
            pygame.draw.rect(screen, BLACK, feedback_bg, 2, 10)
            feedback_text = feedback_font.render(self.feedback_message, True, self.feedback_color)
            screen.blit(feedback_text, (WIDTH//2 - feedback_text.get_width()//2, HEIGHT - 100))
        
        # Dessiner les boutons
        self.exercise_button.draw(screen)
        self.validate_button.draw(screen)
    
    def handle_click(self, pos):
        # Vérifier les boutons d'abord
        if self.exercise_button.is_clicked(pos):
            self.generate_exercise()
            return True
            
        if self.validate_button.is_clicked(pos):
            self.validate_answer()
            return True
        
        # Vérifier si le clic est dans la zone du soroban
        if (self.start_x <= pos[0] <= self.start_x + self.rods * (self.rod_width + self.spacing) and
            self.start_y <= pos[1] <= self.start_y + 300):
            
            # Vérifier les billes supérieures
            for bead in self.upper_beads_list:
                bead_rect = pygame.Rect(bead.x, bead.y, 40, 30)
                if bead_rect.collidepoint(pos):
                    bead.toggle()
                    self.calculate_value()
                    return True
            
            # Vérifier les billes inférieures
            for bead in self.lower_beads_list:
                bead_rect = pygame.Rect(bead.x, bead.y, 40, 30)
                if bead_rect.collidepoint(pos):
                    # Pour les billes inférieures, on peut en activer plusieurs sur la même tige
                    bead.toggle()
                    self.calculate_value()
                    return True
        
        return False
    
    def calculate_value(self):
        total = 0
        
        # Calculer la valeur en fonction des billes activées
        # On parcourt chaque tige (colonne)
        for i in range(self.rods):
            rod_value = 0
            
            # Vérifier la bille supérieure (valeur 5 pour cette tige)
            if self.upper_beads_list[i].is_active:
                rod_value += 5
            
            # Vérifier les billes inférieures (valeur 1 chacune pour cette tige)
            for j in range(self.lower_beads):
                bead_index = i * self.lower_beads + j
                if self.lower_beads_list[bead_index].is_active:
                    rod_value += 1
            
            # Multiplier par la valeur de position (unités, dizaines, centaines, etc.)
            position_value = 10 ** (self.rods - i - 1)
            total += rod_value * position_value
        
        self.current_value = total
        self.display_value = f"{total:,}".replace(",", " ")  # Format avec espaces pour les milliers
    
    def reset(self):
        for bead in self.upper_beads_list + self.lower_beads_list:
            bead.is_active = False
        self.calculate_value()
        self.show_feedback = False
    
    def generate_exercise(self):
        # Générer une opération aléatoire
        operations = ['+', '-', '×']
        operation = random.choice(operations)
        
        if operation == '+':
            a = random.randint(1, 50)
            b = random.randint(1, 50)
            self.exercise_result = a + b
            self.current_exercise = f"{a} + {b} = ?"
        elif operation == '-':
            a = random.randint(10, 100)
            b = random.randint(1, a)
            self.exercise_result = a - b
            self.current_exercise = f"{a} - {b} = ?"
        else:  # Multiplication
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            self.exercise_result = a * b
            self.current_exercise = f"{a} × {b} = ?"
        
        self.exercise_mode = True
        self.reset()
    
    def validate_answer(self):
        if not self.exercise_mode:
            self.feedback_message = "Clique d'abord sur 'M'exercer'"
            self.feedback_color = LIGHT_RED
            self.show_feedback = True
            return
        
        if self.current_value == self.exercise_result:
            self.feedback_message = "Bravo! Réponse correcte!"
            self.feedback_color = GREEN
            self.show_feedback = True
        else:
            self.feedback_message = f"Faux! La réponse était: {self.exercise_result}"
            self.feedback_color = LIGHT_RED
            self.show_feedback = True

def main():
    soroban = Soroban()
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Clic gauche
                    soroban.handle_click(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:  # Appuyer sur C pour réinitialiser
                    soroban.reset()
                elif event.key == pygame.K_e:  # Appuyer sur E pour générer un exercice
                    soroban.generate_exercise()
                elif event.key == pygame.K_v:  # Appuyer sur V pour valider
                    soroban.validate_answer()
        
        # Vérifier si la souris survole les boutons
        soroban.exercise_button.check_hover(mouse_pos)
        soroban.validate_button.check_hover(mouse_pos)
        
        # Dessiner l'arrière-plan
        screen.fill(BEIGE)
        
        # Dessiner le soroban
        soroban.draw(screen)
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()