from effects import *
from parametrs import *


class Button:
    def __init__(self, width, height, color_pressed=(119, 136, 153), color_unpressed=(105, 105, 105), can_press=True):
        self.width = width
        self.height = height
        self.color_pressed = color_pressed
        self.color_unpressed = color_unpressed
        self.can_press = can_press

    def draw(self, x, y, message, action=None, size_text=50, img=None):
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()

        if self.can_press:
            if x < mouse[0] < x + self.width and (y < mouse[1] < y + self.height):
                pygame.draw.rect(screen, self.color_pressed, (x, y, self.width, self.height))
                print_text(message=message, x=x + 15, y=y, font_size=size_text, font_color=self.color_unpressed)
                if img is not None:
                    screen.blit(img, (x + 20, y + 20 + size_text))
                if click[0] == 1:
                    if action is not None:
                        if action == quit:
                            pygame.quit()
                            quit()
                        else:
                            action()
                    else:
                        return True

            else:
                pygame.draw.rect(screen, self.color_unpressed, (x, y, self.width, self.height))
                if img is not None:
                    screen.blit(img, (x + 20, y + 20 + size_text))
                print_text(message=message, x=x + 10, y=y, font_size=size_text, font_color=self.color_pressed)
        else:
            pygame.draw.rect(screen, self.color_pressed, (x, y, self.width, self.height))
            if img is not None:
                screen.blit(img, (x + 20, y + 20 + size_text))
            print_text(message=message, x=x + 10, y=y, font_size=size_text, font_color=self.color_unpressed)