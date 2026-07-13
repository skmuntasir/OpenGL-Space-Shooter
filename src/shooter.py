from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLUT.fonts import GLUT_BITMAP_HELVETICA_18, GLUT_BITMAP_TIMES_ROMAN_24
from OpenGL.GLU import *
import math
import random

class GameState:
    def __init__(self):
        self.game_over=False
        self.game_just_started=True
        self.cheat_mode=False
        self.score=0
        self.player_lives=5
        self.missed_bullets=0  
        self.camera_theta=0
        self.move_with_cheat=True
        self.first_person=False
        self.camera_position=(0,1000,780)
        self.camera_radius=1000
        self.fovy=802
        
        self.player_rotation = 0
        self.player_position=(0, 0, 180)
        
        self.bullet_speed=7
        self.bullets=[]
        
        self.grid_length=150
        self.border_length=self.grid_length * 6
        
        self.enemies=[]
        self.enemy_radius=80
        self.enemy_size_flag=1  
        self.enemy_moving_speed=0.1
        
        self.cheat_look_at=[10,10]


game_state=GameState()

def generate_random_position():
    x=random.randint(-800,800)
    y=random.randint(-800,800)
    
    while abs(game_state.player_position[0]-x)<(game_state.enemy_radius+5) or abs(game_state.player_position[1]-y)<(game_state.enemy_radius+5):
        x=random.randint(-800,800)
        y=random.randint(-800,800)
    return x,y


def get_direction_factors():
    rad=math.radians(game_state.player_rotation)
    x_factor=math.sin(rad)
    y_factor=math.cos(rad)
    return x_factor,y_factor

def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 800)  
    
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    glRasterPos2f(x, y)

    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


def draw_players():
    px,py,pz=game_state.player_position
    glPushMatrix()
    
    if game_state.game_over:
        glRotatef(90,0,1,0)
        
    glTranslatef(px,py,0)
    glRotatef(game_state.player_rotation,0,0,1)
    glTranslatef(-px,-py,0)
    
    glPushMatrix()
    glTranslatef(px,py,pz-70)
    glScalef(0.4*game_state.grid_length, 0.2*game_state.grid_length, 0.7*game_state.grid_length)
    glColor3f(0.2,0.6,0.2)  
    glutSolidCube(1)
    glPopMatrix()
    

    leg_color=(0,0,1)
    for x_offset in [-0.15,0.15]:
        glPushMatrix()
        glColor3f(*leg_color)
        glTranslatef(px+x_offset*game_state.grid_length,py , pz-100)
        glRotatef(180,1,0,0)
        gluCylinder(gluNewQuadric(), 
                    0.08*game_state.grid_length, 
                    0.04*game_state.grid_length, 
                    0.5*game_state.grid_length,12,12)
        glPopMatrix()
    
    glPushMatrix()
    glColor3f(0.5,0.5,0.5)  
    glTranslatef(px,py,pz-60)
    glRotatef(-90,1,0,0)  
    gluCylinder(gluNewQuadric(), 
                0.08*game_state.grid_length, 
                0.04*game_state.grid_length, 
                0.9*game_state.grid_length,12,12)
    glPopMatrix()
    

    arm_color=(1.0, 0.88, 0.74)  
    for x_offset in [-0.2, 0.2]: 
        glPushMatrix()
        glColor3f(*arm_color)
        glTranslatef(px+x_offset*game_state.grid_length,py,pz-60)
        glRotatef(-90,1,0,0)  
        gluCylinder(gluNewQuadric(), 
                    0.08*game_state.grid_length, 
                    0.02*game_state.grid_length, 
                    0.7*game_state.grid_length,12,12)
        glPopMatrix()
    
    if not game_state.first_person:
        glPushMatrix()
        glColor3f(0,0,0)  
        glTranslatef(px,py,pz)
        gluSphere(gluNewQuadric(), 0.15*game_state.grid_length, 10, 10)
        glPopMatrix()
    
    glPopMatrix()

def draw_enemies():
    if len(game_state.enemies) < 5 and not game_state.game_over:
        for i in range(5-len(game_state.enemies)):
            x,y=generate_random_position()
            game_state.enemies.append([x,y,0])  
    
    for enemy in game_state.enemies:
        glPushMatrix()
        glColor3f(1, 0, 0)  
        glTranslatef(enemy[0], enemy[1], game_state.enemy_radius)
        gluSphere(gluNewQuadric(), game_state.enemy_radius, 10, 10)
        glPopMatrix()
        
        glPushMatrix()
        glColor3f(0, 0, 1)  
        glTranslatef(enemy[0], enemy[1], game_state.enemy_radius * 2 + game_state.enemy_radius * 0.5)
        gluSphere(gluNewQuadric(), game_state.enemy_radius*0.5,10,10)
        glPopMatrix()


def draw_bullets():
    for bullet in game_state.bullets:
        glPushMatrix()
        glColor3f(1,0,0)  
        glTranslatef(bullet[0],bullet[1],120)  
        glutSolidCube(15)  
        glPopMatrix()


def draw_grid():
    alternate_flag=0
    glBegin(GL_QUADS)
    for j in range(-6, 6):
        for i in range(-6, 6):
            if alternate_flag == 0:
                glColor3f(1, 1, 1)
                alternate_flag = 1
            else:
                glColor3f(0.7, 0.5, 0.95)
                alternate_flag = 0
                
            glVertex3f(game_state.grid_length*(i+1), game_state.grid_length * j, 0)
            glVertex3f(game_state.grid_length * i, game_state.grid_length * j, 0)
            glVertex3f(game_state.grid_length * i, game_state.grid_length * (j + 1), 0)
            glVertex3f(game_state.grid_length * (i + 1), game_state.grid_length * (j + 1), 0)
        if 12%2==0:
            alternate_flag = not alternate_flag
    glEnd()

def draw_borders():
    glBegin(GL_QUADS)
    
    glColor3f(0.0, 0.6, 0.2)
    glVertex3f(game_state.border_length, game_state.border_length, 0)
    glVertex3f(-game_state.border_length, game_state.border_length, 0)
    glVertex3f(-game_state.border_length, game_state.border_length, 250)
    glVertex3f(game_state.border_length, game_state.border_length, 250)
    
    glColor3f(0.0, 0.4, 0.8)
    glVertex3f(game_state.border_length, -game_state.border_length, 0)
    glVertex3f(game_state.border_length, game_state.border_length, 0)
    glVertex3f(game_state.border_length, game_state.border_length, 250)
    glVertex3f(game_state.border_length, -game_state.border_length, 250)
    
    glColor3f(0.6, 0.4, 0.2)
    glVertex3f(-game_state.border_length, -game_state.border_length, 0)
    glVertex3f(game_state.border_length, -game_state.border_length, 0)
    glVertex3f(game_state.border_length, -game_state.border_length, 250)
    glVertex3f(-game_state.border_length, -game_state.border_length, 250)
    
    glColor3f(1, 0, 1)
    glVertex3f(-game_state.border_length, game_state.border_length, 0)
    glVertex3f(-game_state.border_length, -game_state.border_length, 0)
    glVertex3f(-game_state.border_length, -game_state.border_length, 250)
    glVertex3f(-game_state.border_length, game_state.border_length, 250)
    
    glEnd()

def reset_game():
    current_view_mode=game_state.first_person
    game_state.game_over=False
    game_state.game_just_started=True
    game_state.cheat_mode=False
    game_state.score=0
    game_state.player_lives=5
    game_state.missed_bullets=0
    game_state.move_with_cheat=True
    game_state.camera_theta=0
    game_state.player_position=(0,0,180)
    game_state.player_rotation=0
    game_state.bullets=[]
    game_state.enemies=[]
    game_state.enemy_radius=80
    game_state.enemy_size_flag=1
    
    if current_view_mode:  
        game_state.camera_position = (game_state.player_position[0], 
                                game_state.player_position[1], 
                                game_state.player_position[2] + 10)
        game_state.camera_radius = 0

    else:  
        game_state.camera_position = (0, -1000, 700)
        game_state.camera_radius = 1000


def update_cheat_mode():
    if not game_state.cheat_mode:
        return    
    game_state.player_rotation=(game_state.player_rotation+0.5)%360
    
    if glutGet(GLUT_ELAPSED_TIME)%5!=0:
        return
    
    rad=math.radians(game_state.player_rotation )
    forward_x=-math.sin(rad)
    forward_y=math.cos(rad)
    
    for enemy in game_state.enemies:
        if enemy[2]==1:  
            continue
            
        dx=enemy[0]-game_state.player_position[0]
        dy=enemy[1]-game_state.player_position[1]
        dist=math.sqrt(dx*dx+dy*dy)
        
        if dist==0:
            continue
            
        dx/=(dist)
        dy/=(dist)
        
        dot_product=forward_x*dx+forward_y*dy
        
        if dot_product > 0.866:
            game_state.bullets.append([
                game_state.player_position[0],
                game_state.player_position[1],
                -dx,
                dy
            ])
            enemy[2]=1


def keyboard_listener(key, x, y):
    if key == b'r':
        print("\n=== GAME RESET ===")
        print("- Player lives reset to 5")
        print("- Score reset to 0")
        print("- Bullets missed reset to 0")
        print("- All enemies cleared")
        print("- All bullets cleared")
        reset_game()
        return
    
    if game_state.game_over:
        print("\n[GAME OVER] Cannot perform action - press R to restart")
        return
    px,py,pz=game_state.player_position
    x_rem, y_rem=get_direction_factors()
    action_done=False
    
    if key==b'w':  
        new_x=px-10*x_rem
        new_y=py+10*y_rem
        moved=False
        if abs(new_x) < game_state.border_length - 100:
            px=new_x
            moved=True 
        if abs(new_y) < game_state.border_length - 100:
            py=new_y
            moved=True
        if moved:
            print(f"-Successfully moved to ({px:.1f}, {py:.1f})")
            action_done = True
    
    elif key == b's':
        new_x = px + 10*x_rem
        new_y = py - 10*y_rem
        moved = False  
        if abs(new_x) < game_state.border_length-100:
            px = new_x
            moved = True
        if abs(new_y) < game_state.border_length-100:
            py = new_y
            moved = True
        if moved:
            print(f"-Successfully moved to ({px:.1f},{py:.1f})")
            action_done=True
    
    elif key == b'a':
        game_state.player_rotation = (game_state.player_rotation + 10) % 360
        print(f"-New rotation: {game_state.player_rotation}°")
        action_done = True
    
    elif key == b'd': 
        game_state.player_rotation = (game_state.player_rotation - 10) % 360
        print(f"-New rotation: {game_state.player_rotation}°")
        action_done=True
    
    elif key == b'c':  
        print("\n[ACTION] Toggling CHEAT MODE")
        game_state.cheat_mode=not game_state.cheat_mode
        if game_state.cheat_mode:
            status = "ACTIVATED" 
        else: 
            status = "DEACTIVATED"
        print(f"- Cheat mode is now {status}")
        if game_state.cheat_mode:
            print("- Automatic rotation enabled")
            print("- Auto-firing when enemies in sight")
            print("- Press V to toggle vision follow")
        action_done = True
    

    elif key == b'v' and game_state.cheat_mode: 
        print("\n[ACTION] Toggling CHEAT VISION")
        game_state.move_with_cheat=not game_state.move_with_cheat
        if game_state.move_with_cheat:
            mode = "FOLLOWING"
        else:
            mode = "FIXED"
        print(f"- Cheat vision is now {mode}")
        if game_state.move_with_cheat:
            print("- Camera will follow gun direction")
        else:
            print("- Camera will remain fixed")
        action_done = True
    
    elif key==b'i' and not game_state.first_person:
        print("\n[ACTION] Zooming camera IN")
        game_state.camera_position=(
            game_state.camera_position[0]*0.9,
            game_state.camera_position[1]*0.9,
            game_state.camera_position[2]*0.9)
        print(f"-New camera position: {game_state.camera_position}")
        action_done=True
    
    
    elif key == b'o' and not game_state.first_person:
        print("\n[ACTION] Zooming camera OUT")
        game_state.camera_position=(
            game_state.camera_position[0]*1.1,
            game_state.camera_position[1]*1.1,
            game_state.camera_position[2]*1.1)
        print(f"-New camera position: {game_state.camera_position}")
        action_done=True    
    elif key==b't':
        print("\n[ACTION] Toggling VIEW MODE")
        game_state.first_person = not game_state.first_person
        if game_state.first_person:
            mode = "FIRST-PERSON"
        else:
            mode = "THIRD-PERSON"
        print(f"- View mode changed to {mode}")
        if game_state.first_person:
            print("- Camera is now in first-person view")
        else:
            print("-Camera is now in third-person view")
        action_done = True
    

    if action_done and (px!=game_state.player_position[0] or py!=game_state.player_position[1]):
        game_state.player_position=(px, py, pz)
    

def special_key_listener(key, x, y):
    if game_state.game_over:
        print("\n[GAME OVER] Cannot perform action - press R to restart")
        return
    
    x,y,z=game_state.camera_position
    action_performed=False

    if key==GLUT_KEY_DOWN:
        print("\n[ACTION] Moving camera UP")
        z+=10
        action_performed=True

    elif key==GLUT_KEY_UP:
        print("\n[ACTION] Moving camera DOWN")
        z-=10
        action_performed=True

    elif key==GLUT_KEY_LEFT:
        print("\n[ACTION] Rotating camera LEFT")
        game_state.camera_theta-=10
        action_performed = True

    elif key==GLUT_KEY_RIGHT:
        print("\n[ACTION] Rotating camera RIGHT")
        game_state.camera_theta+=10
        action_performed=True
    

    if action_performed:
        rad=math.radians(game_state.camera_theta)
        x=game_state.camera_radius*math.sin(rad)
        y=game_state.camera_radius*math.cos(rad)
        game_state.camera_position=(x, y, z)
        game_state.camera_theta%=360
        print(f"- New camera position: {game_state.camera_position}")
        print(f"- New camera angle: {game_state.camera_theta}°")

def mouse_listener(button, state, x, y):
    if game_state.game_over:
        print("\n[GAME OVER] Mouse input ignored - press R to restart")
        return
    
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        print("\n[ACTION] Left mouse button clicked - FIRING BULLET")
        x_factor, y_factor = get_direction_factors()
        print(f"- Bullet direction: X={x_factor:.2f}, Y={y_factor:.2f}")        
        game_state.bullets.append([
            game_state.player_position[0], 
            game_state.player_position[1], 
            x_factor, 
            y_factor
        ])
        print(f"- Bullet fired from position: {game_state.player_position[0]:.1f}, {game_state.player_position[1]:.1f}")
        print(f"- Total active bullets: {len(game_state.bullets)}")
        if game_state.cheat_mode:
            print("- Cheat mode active: This bullet won't affect auto-targeting")
    
    elif button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        print("\n[ACTION] Right mouse button clicked - TOGGLING CAMERA MODE")
        if game_state.first_person:
            old_mode = "First-person"
        else:
            old_mode = "Third-person"
        game_state.first_person = not game_state.first_person

        if game_state.first_person:
            new_mode = "First-person"
        else:
            new_mode = "Third-person"   
        print(f"- Camera changed from {old_mode} to {new_mode} view")
        
        if not game_state.first_person:
            game_state.camera_position=(0, -1000, 700)
            game_state.camera_radius=1000
            print("- Third-person camera positioned behind player")
            print(f"- Camera coordinates set to: {game_state.camera_position}")

        else:
            print("- Switched to first-person view from player's perspective")
            if game_state.cheat_mode and game_state.move_with_cheat:
                print("- Cheat vision: Camera will follow aiming direction")



def show_screen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 1000, 800)
    
    setup_camera()
    
    draw_grid()
    draw_borders()
    draw_players()
    draw_enemies()
    draw_bullets()
    
    if not game_state.game_over:
        draw_text(10,700,f"Player Lives: {game_state.player_lives}")
        draw_text(10,660,f"Bullets Missed: {game_state.missed_bullets}")
        draw_text(10,620,f"Score: {game_state.score}")

    else:
        draw_text(400,400,"GAME OVER - Press R to restart", GLUT_BITMAP_TIMES_ROMAN_24)
    glutSwapBuffers()

def setup_camera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(game_state.fovy, 1.25, 0.1, 10000)  
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    if game_state.first_person:
        vx, vy, vz = game_state.player_position
        x_cam, y_cam, z_cam = vx, vy, vz + 10 

        if game_state.move_with_cheat:
            rad = math.radians(game_state.player_rotation)
            x_look = x_cam - math.sin(rad)
            y_look = y_cam + math.cos(rad)
            game_state.cheat_look_at = [x_look, y_look]

        else:
            x_look, y_look = game_state.cheat_look_at
        
        z_look = z_cam

    else:
        x_cam, y_cam, z_cam = game_state.camera_position
        x_look, y_look, z_look = 0, 0, 0
    
    gluLookAt(
        x_cam, y_cam, z_cam,   
        x_look, y_look, z_look,
        0, 0, 1)               
    

def idle():
    if game_state.player_lives<=0 or game_state.missed_bullets>=10:
        game_state.game_over=True
    
    if not game_state.game_over:
        if game_state.enemy_radius>=80:
            game_state.enemy_size_flag=-1
        elif game_state.enemy_radius<=50:
            game_state.enemy_size_flag=1
        game_state.enemy_radius+=0.1*game_state.enemy_size_flag
        
        bullets_to_remove=[]
        enemies_to_remove=[]
        

        for bullet in game_state.bullets:
            bullet[0]-=game_state.bullet_speed*bullet[2]
            bullet[1]+=game_state.bullet_speed*bullet[3]
            
            if (abs(bullet[0])>=game_state.border_length or 
                abs(bullet[1])>=game_state.border_length):
                game_state.missed_bullets += 1
                print(f"- Bullet missed! Total missed: {game_state.missed_bullets}")
                bullets_to_remove.append(bullet)
                continue
            

            for enemy in game_state.enemies:
                if (abs(bullet[0]-enemy[0])<=game_state.enemy_radius and 
                   abs(bullet[1]-enemy[1]) <= game_state.enemy_radius):
                    game_state.score += 1

                    print(f"- Bullet hit enemy! Score: {game_state.score}")
                    bullets_to_remove.append(bullet)
                    enemies_to_remove.append(enemy)
                    break
        
        for bullet in bullets_to_remove:
            if bullet in game_state.bullets:
                game_state.bullets.remove(bullet)
        
        for enemy in enemies_to_remove:
            if enemy in game_state.enemies:
                game_state.enemies.remove(enemy)
        
        for enemy in game_state.enemies:
            if enemy[0] < game_state.player_position[0]:
                enemy[0] += game_state.enemy_moving_speed
            else:
                enemy[0] -= game_state.enemy_moving_speed
                
            if enemy[1] < game_state.player_position[1]:
                enemy[1] += game_state.enemy_moving_speed
            else:
                enemy[1] -= game_state.enemy_moving_speed
            
            if (abs(enemy[0] - game_state.player_position[0]) < game_state.enemy_radius and 
                abs(enemy[1] - game_state.player_position[1]) < game_state.enemy_radius):
                game_state.player_lives -= 1
                print(f"-Enemy touched player! Lives left: {game_state.player_lives}")
                game_state.enemies.remove(enemy)
        
        if not game_state.bullets:
            for enemy in game_state.enemies:
                enemy[2] = 0
        
        if game_state.cheat_mode:
            update_cheat_mode()
    
    glutPostRedisplay()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(1000, 800)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"3D OpenGL Game")
    
    glutDisplayFunc(show_screen)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)
    glutIdleFunc(idle)
    
    glutMainLoop()

if __name__ == "__main__":
    main()