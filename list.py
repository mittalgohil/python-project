# # s = ("hello how are you")
# # # print (s.split())
# # for i in s.split():
# #     print (i.capitalize() , end = " ")

# import pygame
# import sys

# # Initialize Pygame
# pygame.init()

# # Set up the screen
# screen = pygame.display.set_mode((500, 500))
# pygame.display.set_caption("Simple Game")

# # Set up colors
# WHITE = (255, 255, 255)
# BLUE = (0, 0, 255)

# # Set up player rectangle
# player_rect = pygame.Rect(400, 300, 50, 50)

# # Main game loop
# while True:
#     # Event handling
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             sys.exit()

#     # Move player rectangle
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_LEFT]:
#         player_rect.x -= 1
#     if keys[pygame.K_RIGHT]:
#         player_rect.x += 1
#     if keys[pygame.K_UP]:
#         player_rect.y -= 1
#     if keys[pygame.K_DOWN]:
#         player_rect.y +=1

#     # Fill the screen with white
#     screen.fill(WHITE)
    
#     # Draw player rectangle
#     pygame.draw.rect(screen, BLUE, player_rect)
    
#     # Update the display
#     pygame.display.flip()
# import sys

# a = 2145416
# b = 2
# print (id(a))
# print (id(b))
# print (id(4))
# print (sys.getrefcount(a))
# ***************************************************
# def x(i):
#     return i * i

# y = x
# print (y(5))

# l = [1,2,3,y(10)]
# print(l)
# **********************************************
print(8*9)