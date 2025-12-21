import pyxel

# 画面サイズ
W = 160
H = 120

# プレイヤー（パドル）の位置と大きさ
pad_x = 70
pad_y = 110
pad_w = 20
pad_h = 4

# ボールの位置と速さ
ball_x = 80
ball_y = 60
vx = 1
vy = 1

# スコアの表示
score = 0

# ゲームオーバーのフラグ
game_over = False

# 初期化関数
def reset_game():
    global score, ball_x, ball_y, vx, vy, pad_x, game_over
    score = 0
    ball_x = 80
    ball_y = 60
    vx = 1
    vy = 1
    pad_x = 70
    game_over = False

# 初期化
reset_game()

def update():
    global pad_x, ball_x, ball_y, vx, vy, score, game_over

    # --- パドルの操作 ---
    if pyxel.btn(pyxel.KEY_LEFT):
        pad_x -= 2
    if pyxel.btn(pyxel.KEY_RIGHT):
        pad_x += 2

    # --- ボールの移動 ---
    ball_x += vx
    ball_y += vy

    # --- 壁との反射 ---
    if ball_x < 0 or ball_x > W - 3:
        vx = -vx
    if ball_y < 0:
        vy = -vy

    # --- パドルとの当たり判定 ---    
    if ((pad_x <= ball_x and ball_x <= pad_x + pad_w) and
        (pad_y - 3 <= ball_y and ball_y <= pad_y)):
        score += 1
        vy = -vy

    # 下に落ちたらゲームオーバー
    if ball_y > H:
        game_over = True
    
    # リセット
    if pyxel.btnp(pyxel.KEY_R):
        reset_game()

def draw():
    pyxel.cls(0)

    if game_over:
        # ゲームオーバー処理
        pyxel.text(60, 50, "GAME OVER", 8)
        pyxel.text(50, 70, f"Final Score: {score}", 7)
        pyxel.text(47, 90, "Press R to Retry", 7)
        
    else:
        # パドル
        pyxel.rect(pad_x, pad_y, pad_w, pad_h, 5)

        # ボール
        pyxel.rect(ball_x, ball_y, 3, 3, 10)

        # スコア
        pyxel.text(120, 10, "score:" + str(score), 7)

pyxel.init(W, H, title="PONG_Game")
pyxel.run(update, draw)