"""Import"""

import arcade
import win32api
import time
import random

"""Functions"""
	
def update_sprite_list(self):
	if self.flag_direction == None:
		self.head_sprite.position = self.snake_position_list[0]
		self.body_1_sprite.position = self.snake_position_list[1]
		self.body_2_sprite.position = self.snake_position_list[2]
		self.body_3_sprite.position = self.snake_position_list[3]
		self.body_4_sprite.position = self.snake_position_list[4]

	elif self.flag_direction == 'up':
		self.head_sprite.position = [self.snake_position_list[0][0], self.snake_position_list[0][1] - (win_px / 2)]
		self.body_1_sprite.position = self.snake_position_list[1]
		self.body_2_sprite.position = self.snake_position_list[2]
		self.body_3_sprite.position = self.snake_position_list[3]
		self.body_4_sprite.position = self.snake_position_list[4]

		self.head_sprite.angle = self.snake_angle
		self.body_1_sprite.angle = self.head_sprite.angle

	elif self.flag_direction == 'down':
		self.head_sprite.angle = self.snake_angle
		self.body_1_sprite.angle = self.head_sprite.angle

		if self.body_1_sprite.angle == 180:
			self.snake_position_list[1] = [self.snake_position_list[1][0], self.snake_position_list[1][1] - win_px]

		self.head_sprite.position = [self.snake_position_list[0][0], self.snake_position_list[0][1] - (win_px / 2)]
		self.body_1_sprite.position = self.snake_position_list[1]
		self.body_2_sprite.position = self.snake_position_list[2]
		self.body_3_sprite.position = self.snake_position_list[3]
		self.body_4_sprite.position = self.snake_position_list[4]

	elif self.flag_direction == 'left':
		self.head_sprite.angle = self.snake_angle
		self.body_1_sprite.angle = self.head_sprite.angle

		if self.body_1_sprite.angle == 90:
			self.snake_position_list[1] = [self.snake_position_list[1][0] - (win_px / 2), self.snake_position_list[1][1] - (win_px / 2)]

		self.head_sprite.position = [self.snake_position_list[0][0], self.snake_position_list[0][1] - (win_px / 2)]
		self.body_1_sprite.position = self.snake_position_list[1]
		self.body_2_sprite.position = self.snake_position_list[2]
		self.body_3_sprite.position = self.snake_position_list[3]
		self.body_4_sprite.position = self.snake_position_list[4]


	elif self.flag_direction == 'right':
		self.head_sprite.angle = self.snake_angle
		self.body_1_sprite.angle = self.head_sprite.angle

		if self.body_1_sprite.angle == 270:
			self.snake_position_list[1] = [self.snake_position_list[1][0] + (win_px / 2), self.snake_position_list[1][1] - (win_px / 2)]

		self.head_sprite.position = [self.snake_position_list[0][0], self.snake_position_list[0][1] - (win_px / 2)]
		self.body_1_sprite.position = self.snake_position_list[1]
		self.body_2_sprite.position = self.snake_position_list[2]
		self.body_3_sprite.position = self.snake_position_list[3]
		self.body_4_sprite.position = self.snake_position_list[4]

	self.snake_angle_list.insert(0, self.body_1_sprite.angle)
	self.snake_angle_list.pop()

	self.body_2_sprite.angle = self.snake_angle_list[1]
	self.body_3_sprite.angle = self.snake_angle_list[2]
	self.body_4_sprite.angle = self.snake_angle_list[3]
		
	self.snake_sprite_list = None
	self.snake_sprite_list = arcade.SpriteList()

	self.snake_sprite_list.append(self.head_sprite)
	self.snake_sprite_list.append(self.body_1_sprite)
	self.snake_sprite_list.append(self.body_2_sprite)
	self.snake_sprite_list.append(self.body_3_sprite)
	self.snake_sprite_list.append(self.body_4_sprite)

def update_random_task(self):
	self.symbol = random.randint(1, 4)

	self.symbol_sprite = arcade.Sprite('Sprite/Math Game/Snake/symbol/symbol_' 
						+ str(win_width) + 'x' + str(win_height) + '/symbol_' 
						+ str(win_width) + 'x' + str(win_height) + '_' 
						+ str(self.symbol) + '.png')

	if self.game_complexity == 0:
		self.number_1 = random.randint(0, 33)
		self.number_2 = random.randint(0, 33)

		if self.symbol == 2:
			if self.number_1 < self.number_2:
				self.number_1, self.number_2 = self.number_2, self.number_1

		elif self.symbol == 3:
			self.number_1 = random.randint(0, 10)
			self.number_2 = random.randint(0, 10)

	elif self.game_complexity == 1:
		self.number_1 = random.randint(-6, 66)
		self.number_2 = random.randint(-6, 66)

		if self.symbol == 3:
			if 999 < (self.number_1 * self.number_2):
				self.number_1 = random.randint(-6, 15)
				self.number_2 = random.randint(-6, 15)

			if (self.number_1 * self.number_2) < -99:
				self.number_1 = random.randint(-6, 16)
				self.number_2 = random.randint(-6, 16)

	elif self.game_complexity == 2:
		self.number_1 = random.randint(-9, 99)
		self.number_2 = random.randint(-9, 99)

		if self.symbol == 3:
			if 999 < (self.number_1 * self.number_2):
				self.number_1 = random.randint(-9, 31)
				self.number_2 = random.randint(-9, 31)

			if (self.number_1 * self.number_2) < -99:
				self.number_1 = random.randint(-9, 11)
				self.number_2 = random.randint(-9, 11)

	if self.symbol == 4 and self.game_complexity == 0:
		for i in range(1, 99):
			if self.number_1 % i == 0:
				self.variations.append(i)

		self.number_2 = random.choice(self.variations)
		self.variations = []

	elif self.symbol == 4:
		for i in range(-9, 99):
			if i == 0:
				pass

			elif self.number_1 % i == 0:
				self.variations.append(i)

		self.number_2 = random.choice(self.variations)
		self.variations = []

	if 9 < self.number_1 < 100:
		self.number_1_1 = str(self.number_1)[0]
		self.number_1_2 = str(self.number_1)[1]

	elif -1 < self.number_1 < 10:
		self.number_1_1 = str(self.number_1)[0]

	elif -10 < self.number_1 < 0:
		self.number_1_1 = str(self.number_1)[1]

	self.number_1_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.number_1_1) + '.png')

	self.number_1_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.number_1_2) + '.png')

	if 9 < self.number_2 < 100:
		self.number_2_1 = str(self.number_2)[0]
		self.number_2_2 = str(self.number_2)[1]

	elif -1 < self.number_2 < 10:
		self.number_2_1 = str(self.number_2)[0]

	elif -10 < self.number_2 < 0:
		self.number_2_1 = str(self.number_2)[1]

	self.number_2_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.number_2_1) + '.png')

	self.number_2_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.number_2_2) + '.png')

	if random.randint(1, 3) == 1:
		self.flag_answer = 1
		if self.symbol == 1:
			self.answer_1 = self.number_1 + self.number_2

		elif self.symbol == 2:
			self.answer_1 = self.number_1 - self.number_2

		elif self.symbol == 3:
			self.answer_1 = self.number_1 * self.number_2

		elif self.symbol == 4:
			self.answer_1 = self.number_1 / self.number_2

		self.answer_2 = self.answer_1 + random.randint(1, 10)
		self.answer_3 = self.answer_1 - random.randint(1, 10)

		if 999 < self.answer_2:
			self.answer_2 = self.answer_1 - (self.answer_3 + 1)

		if self.answer_3 < -99:
			self.answer_3 = self.answer_1 + (self.answer_2 + 1)

	elif random.randint(2, 3) == 2:
		self.flag_answer = 2
		if self.symbol == 1:
			self.answer_2 = self.number_1 + self.number_2

		elif self.symbol == 2:
			self.answer_2 = self.number_1 - self.number_2

		elif self.symbol == 3:
			self.answer_2 = self.number_1 * self.number_2

		elif self.symbol == 4:
			self.answer_2 = self.number_1 / self.number_2

		self.answer_1 = self.answer_2 + random.randint(1, 10)
		self.answer_3 = self.answer_2 - random.randint(1, 10)

		if 999 < self.answer_1:
			self.answer_1 = self.answer_2 - (self.answer_3 + 1)

		if self.answer_3 < -99:
			self.answer_3 = self.answer_2 + (self.answer_1 + 1)

	else:
		self.flag_answer = 3
		if self.symbol == 1:
			self.answer_3 = self.number_1 + self.number_2

		elif self.symbol == 2:
			self.answer_3 = self.number_1 - self.number_2

		elif self.symbol == 3:
			self.answer_3 = self.number_1 * self.number_2

		elif self.symbol == 4:
			self.answer_3 = self.number_1 / self.number_2

		self.answer_1 = self.answer_3 + random.randint(1, 10)
		self.answer_2 = self.answer_3 - random.randint(1, 10)

		if 999 < self.answer_1:
			self.answer_1 = self.answer_3 - (self.answer_2 + 1)

		if self.answer_2 < -99:
			self.answer_2 = self.answer_3 + (self.answer_1 + 1)

	if 99 < self.answer_1 < 1000:
		self.answer_1_1 = str(self.answer_1)[0]
		self.answer_1_2 = str(self.answer_1)[1]
		self.answer_1_3 = str(self.answer_1)[2]

	elif 9 < self.answer_1 < 100:
		self.answer_1_1 = str(self.answer_1)[0]
		self.answer_1_2 = str(self.answer_1)[1]

	elif -1 < self.answer_1 < 10:
		self.answer_1_1 = str(self.answer_1)[0]

	elif -10 < self.answer_1 < 0:
		self.answer_1_1 = str(self.answer_1)[1]

	elif -100 < self.answer_1 < -9:
		self.answer_1_1 = str(self.answer_1)[1]
		self.answer_1_2 = str(self.answer_1)[2]

	self.answer_1_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_1_1) + '.png')

	self.answer_1_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_1_2) + '.png')

	self.answer_1_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_1_3) + '.png')

	if 99 < self.answer_2 < 1000:
		self.answer_2_1 = str(self.answer_2)[0]
		self.answer_2_2 = str(self.answer_2)[1]
		self.answer_2_3 = str(self.answer_2)[2]

	elif 9 < self.answer_2 < 100:
		self.answer_2_1 = str(self.answer_2)[0]
		self.answer_2_2 = str(self.answer_2)[1]

	elif -1 < self.answer_2 < 10:
		self.answer_2_1 = str(self.answer_2)[0]

	elif -10 < self.answer_2 < 0:
		self.answer_2_1 = str(self.answer_2)[1]

	elif -100 < self.answer_2 < -9:
		self.answer_2_1 = str(self.answer_2)[1]
		self.answer_2_2 = str(self.answer_2)[2]

	self.answer_2_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_2_1) + '.png')

	self.answer_2_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_2_2) + '.png')

	self.answer_2_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_2_3) + '.png')

	if 99 < self.answer_3 < 1000:
		self.answer_3_1 = str(self.answer_3)[0]
		self.answer_3_2 = str(self.answer_3)[1]
		self.answer_3_3 = str(self.answer_3)[2]

	elif 9 < self.answer_3 < 100:
		self.answer_3_1 = str(self.answer_3)[0]
		self.answer_3_2 = str(self.answer_3)[1]

	elif -1 < self.answer_3 < 10:
		self.answer_3_1 = str(self.answer_3)[0]

	elif -10 < self.answer_3 < 0:
		self.answer_3_1 = str(self.answer_3)[1]

	elif -100 < self.answer_3 < -9:
		self.answer_3_1 = str(self.answer_3)[1]
		self.answer_3_2 = str(self.answer_3)[2]
			
	self.answer_3_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_3_1) + '.png')

	self.answer_3_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_3_2) + '.png')

	self.answer_3_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(self.answer_3_3) + '.png')

	self.task_sprite_list = None
	self.task_sprite_list = arcade.SpriteList()

	self.symbol_sprite.position = [7.5 * win_px, 31.5 * win_px]
	self.task_sprite_list.append(self.symbol_sprite)

	if 9 < self.number_1 < 100:
		self.number_1_1_sprite.position = [5.5 * win_px, 43.5 * win_px]
		self.number_1_2_sprite.position = [9.5 * win_px, 43.5 * win_px]

		self.task_sprite_list.append(self.number_1_1_sprite)
		self.task_sprite_list.append(self.number_1_2_sprite)

	elif -1 < self.number_1 < 10:
		self.number_1_1_sprite.position = [7.5 * win_px, 43.5 * win_px]

		self.task_sprite_list.append(self.number_1_1_sprite)

	elif -10 < self.number_1 < 0:
		self.number_1_1_sprite.position = [9.5 * win_px, 43.5 * win_px]
		self.symbol_number_1_sprite.position = [5.5 * win_px, 43.5 * win_px]

		self.task_sprite_list.append(self.number_1_1_sprite)
		self.task_sprite_list.append(self.symbol_number_1_sprite)

	if 9 < self.number_2 < 100:
		self.number_2_1_sprite.position = [5.5 * win_px, 19.5 * win_px]
		self.number_2_2_sprite.position = [9.5 * win_px, 19.5 * win_px]

		self.task_sprite_list.append(self.number_2_1_sprite)
		self.task_sprite_list.append(self.number_2_2_sprite)

	elif -1 < self.number_2 < 10:
		self.number_2_1_sprite.position = [7.5 * win_px, 19.5 * win_px]

		self.task_sprite_list.append(self.number_2_1_sprite)

	elif -10 < self.number_2 < 0:
		self.number_2_1_sprite.position = [9.5 * win_px, 19.5 * win_px]
		self.symbol_number_2_sprite.position = [5.5 * win_px, 19.5 * win_px]

		self.task_sprite_list.append(self.number_2_1_sprite)
		self.task_sprite_list.append(self.symbol_number_2_sprite)

	if 99 < self.answer_1 < 1000:
		self.answer_1_1_sprite.position = [65.5 * win_px, 40.5 * win_px]
		self.answer_1_2_sprite.position = [69.5 * win_px, 40.5 * win_px]
		self.answer_1_3_sprite.position = [73.5 * win_px, 40.5 * win_px]

		self.task_sprite_list.append(self.answer_1_1_sprite)
		self.task_sprite_list.append(self.answer_1_2_sprite)
		self.task_sprite_list.append(self.answer_1_3_sprite)

	elif 9 < self.answer_1 < 100:
		self.answer_1_1_sprite.position = [67.5 * win_px, 40.5 * win_px]
		self.answer_1_2_sprite.position = [71.5 * win_px, 40.5 * win_px]

		self.task_sprite_list.append(self.answer_1_1_sprite)
		self.task_sprite_list.append(self.answer_1_2_sprite)

	elif -1 < self.answer_1 < 10:
		self.answer_1_1_sprite.position = [69.5 * win_px, 40.5 * win_px]

		self.task_sprite_list.append(self.answer_1_1_sprite)

	elif -10 < self.answer_1 < 0:
		self.answer_1_1_sprite.position = [71.5 * win_px, 40.5 * win_px]
		self.symbol_answer_1_sprite.position = [67.5 * win_px, 40.5 * win_px]

		self.task_sprite_list.append(self.answer_1_1_sprite)
		self.task_sprite_list.append(self.symbol_answer_1_sprite)

	elif -100 < self.answer_1 < -9:
		self.answer_1_1_sprite.position = [69.5 * win_px, 40.5 * win_px]
		self.answer_1_2_sprite.position = [73.5 * win_px, 40.5 * win_px]
		self.symbol_answer_1_sprite.position = [65.5 * win_px, 40.5 * win_px]

		self.task_sprite_list.append(self.answer_1_1_sprite)
		self.task_sprite_list.append(self.answer_1_2_sprite)
		self.task_sprite_list.append(self.symbol_answer_1_sprite)

	if 99 < self.answer_2 < 1000:
		self.answer_2_1_sprite.position = [65.5 * win_px, 24.5 * win_px]
		self.answer_2_2_sprite.position = [69.5 * win_px, 24.5 * win_px]
		self.answer_2_3_sprite.position = [73.5 * win_px, 24.5 * win_px]

		self.task_sprite_list.append(self.answer_2_1_sprite)
		self.task_sprite_list.append(self.answer_2_2_sprite)
		self.task_sprite_list.append(self.answer_2_3_sprite)

	elif 9 < self.answer_2 < 100:
		self.answer_2_1_sprite.position = [67.5 * win_px, 24.5 * win_px]
		self.answer_2_2_sprite.position = [71.5 * win_px, 24.5 * win_px]

		self.task_sprite_list.append(self.answer_2_1_sprite)
		self.task_sprite_list.append(self.answer_2_2_sprite)

	elif -1 < self.answer_2 < 10:
		self.answer_2_1_sprite.position = [69.5 * win_px, 24.5 * win_px]

		self.task_sprite_list.append(self.answer_2_1_sprite)
		
	elif -10 < self.answer_2 < 0:
		self.answer_2_1_sprite.position = [71.5 * win_px, 24.5 * win_px]
		self.symbol_answer_2_sprite.position = [67.5 * win_px, 24.5 * win_px]

		self.task_sprite_list.append(self.answer_2_1_sprite)
		self.task_sprite_list.append(self.symbol_answer_2_sprite)

	elif -100 < self.answer_2 < -9:
		self.answer_2_1_sprite.position = [69.5 * win_px, 24.5 * win_px]
		self.answer_2_2_sprite.position = [73.5 * win_px, 24.5 * win_px]
		self.symbol_answer_2_sprite.position = [65.5 * win_px, 24.5 * win_px]

		self.task_sprite_list.append(self.answer_2_1_sprite)
		self.task_sprite_list.append(self.answer_2_2_sprite)
		self.task_sprite_list.append(self.symbol_answer_2_sprite)

	if 99 < self.answer_3 < 1000:
		self.answer_3_1_sprite.position = [65.5 * win_px, 8.5 * win_px]
		self.answer_3_2_sprite.position = [69.5 * win_px, 8.5 * win_px]
		self.answer_3_3_sprite.position = [73.5 * win_px, 8.5 * win_px]

		self.task_sprite_list.append(self.answer_3_1_sprite)
		self.task_sprite_list.append(self.answer_3_2_sprite)
		self.task_sprite_list.append(self.answer_3_3_sprite)

	elif 9 < self.answer_3 < 100:
		self.answer_3_1_sprite.position = [67.5 * win_px, 8.5 * win_px]
		self.answer_3_2_sprite.position = [71.5 * win_px, 8.5 * win_px]

		self.task_sprite_list.append(self.answer_3_1_sprite)
		self.task_sprite_list.append(self.answer_3_2_sprite)

	elif -1 < self.answer_3 < 10:
		self.answer_3_1_sprite.position = [69.5 * win_px, 8.5 * win_px]

		self.task_sprite_list.append(self.answer_3_1_sprite)
		
	elif -10 < self.answer_3 < 0:
		self.answer_3_1_sprite.position = [71.5 * win_px, 8.5 * win_px]
		self.symbol_answer_3_sprite.position = [67.5 * win_px, 8.5 * win_px]

		self.task_sprite_list.append(self.answer_3_1_sprite)
		self.task_sprite_list.append(self.symbol_answer_3_sprite)

	elif -100 < self.answer_3 < -9:
		self.answer_3_1_sprite.position = [69.5 * win_px, 8.5 * win_px]
		self.answer_3_2_sprite.position = [73.5 * win_px, 8.5 * win_px]
		self.symbol_answer_3_sprite.position = [65.5 * win_px, 8.5 * win_px]

		self.task_sprite_list.append(self.answer_3_1_sprite)
		self.task_sprite_list.append(self.answer_3_2_sprite)
		self.task_sprite_list.append(self.symbol_answer_3_sprite)

	self.flag_task = False

	if self.start == 3:
		self.jewelry_position_x.remove(self.snake_position[0])
		self.jewelry_position_y.remove(self.snake_position[1] - (win_px / 2))

		for i in range(1, 5):
			if self.snake_position_list[i][0] - (win_px / 2) in self.jewelry_position_x:
				self.jewelry_position_x.remove(self.snake_position_list[i][0] - (win_px / 2))

			if self.snake_position_list[i][1] - (win_px / 2) in self.jewelry_position_y:
				self.jewelry_position_y.remove(self.snake_position_list[i][1] - (win_px / 2))

	self.jewelry_red_sprite.position = [random.choice(self.jewelry_position_x), random.choice(self.jewelry_position_y)]
	
	self.jewelry_position_x.remove(self.jewelry_red_sprite.position[0])
	self.jewelry_position_y.remove(self.jewelry_red_sprite.position[1])

	self.jewelry_orange_sprite.position = [random.choice(self.jewelry_position_x), random.choice(self.jewelry_position_y)]
	
	self.jewelry_position_x.remove(self.jewelry_orange_sprite.position[0])
	self.jewelry_position_y.remove(self.jewelry_orange_sprite.position[1])

	self.jewelry_blue_sprite.position = [random.choice(self.jewelry_position_x), random.choice(self.jewelry_position_y)]
	
	self.jewelry_position_x.remove(self.jewelry_blue_sprite.position[0])
	self.jewelry_position_y.remove(self.jewelry_blue_sprite.position[1])

	self.jewelry_position_x = list(range(int(16.5 * win_px), int(56.5 * win_px), 4 * win_px))
	self.jewelry_position_y = list(range(int(2.5 * win_px), int(46.5 * win_px), 4 * win_px))

	if self.flag_answer == 1:
		self.answer_position = [self.jewelry_red_sprite.position[0], self.jewelry_red_sprite.position[1] + (win_px / 2)]

	elif self.flag_answer == 2:
		self.answer_position = [self.jewelry_orange_sprite.position[0], self.jewelry_orange_sprite.position[1] + (win_px / 2)]

	elif self.flag_answer == 3:
		self.answer_position = [self.jewelry_blue_sprite.position[0], self.jewelry_blue_sprite.position[1] + (win_px / 2)]

"""Variables"""

'''Screen'''
scr_size = [win32api.GetSystemMetrics(0), win32api.GetSystemMetrics(1)]

#Settings window
win_to_scr = 0.75

scr_width = 0
scr_height = str(int(scr_size[1] * win_to_scr))

if int(scr_height[-2:]) == 0:
	win_height = int(scr_height)

elif 0 < int(scr_height[-2:]) < 50:
	win_height = int(scr_height[:-2] + '00')

elif int(scr_height[-2:]) == 50:
	win_height = int(scr_height[:-2] + '50')

elif 50 < int(scr_height[-2:]) < 100:
	win_height = int(scr_height[:-2] + '00') + 100

if 1000 < win_height:
	win_height = 1000 

win_px = int(win_height / 50)

win_width = win_height + (win_px * 30)

win_title = 'Цифроед'
win_fullscreen = False
win_resizable = False

'''Game'''

#Menu
game_mode_list = ['Snake', 'Spaceship']
game_mode = 0

game_complexity_list = ['easy', 'normal', 'hard']
game_complexity = 0

background_mode = 1

game_level_dict = {
					'Snake' : 'snake',
					'Spaceship' : 'spaceship'
					}
game_level = 'menu'

#Snake
snake_sprite_list = arcade.SpriteList()
task_sprite_list = arcade.SpriteList()
jewelry_sprite_list = arcade.SpriteList()

head_sprite = arcade.Sprite('Sprite/Math Game/Snake/snake/snake_' 
							+ str(win_width) + 'x' + str(win_height) + '/head_' 
							+ str(win_width) + 'x' + str(win_height) + '.png')

body_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/snake/snake_' 
							+ str(win_width) + 'x' + str(win_height) + '/body_1_' 
							+ str(win_width) + 'x' + str(win_height) + '.png')

body_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/snake/snake_' 
							+ str(win_width) + 'x' + str(win_height) + '/body_2_' 
							+ str(win_width) + 'x' + str(win_height) + '.png')

body_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/snake/snake_' 
							+ str(win_width) + 'x' + str(win_height) + '/body_3_' 
							+ str(win_width) + 'x' + str(win_height) + '.png')

body_4_sprite = arcade.Sprite('Sprite/Math Game/Snake/snake/snake_' 
							+ str(win_width) + 'x' + str(win_height) + '/body_4_' 
							+ str(win_width) + 'x' + str(win_height) + '.png')

snake_position_list = [[-500, -500]]
snake_position_list.append([-500, -500])
snake_position_list.append([-500, -500])
snake_position_list.append([-500, -500])
snake_position_list.append([-500, -500])
snake_position = [-500, -500]

head_sprite.position = snake_position_list[0]
body_1_sprite.position = snake_position_list[1]
body_2_sprite.position = snake_position_list[2]
body_3_sprite.position = snake_position_list[3]
body_4_sprite.position = snake_position_list[4]

snake_angle_list = [0, 0, 0, 0]
snake_angle = 0

snake_sprite_list.append(head_sprite)
snake_sprite_list.append(body_1_sprite)
snake_sprite_list.append(body_2_sprite)
snake_sprite_list.append(body_3_sprite)
snake_sprite_list.append(body_4_sprite)

symbol = 1

symbol_number_1 = 2
symbol_number_2 = 2

symbol_answer_1 = 2
symbol_answer_2 = 2
symbol_answer_3 = 2

number_1 = 0
number_1_1 = 0
number_1_2 = 0

number_2 = 0
number_2_1 = 0
number_2_2 = 0

variations = []

answer_1 = 0
answer_1_1 = 0
answer_1_2 = 0
answer_1_3 = 0

answer_2 = 0
answer_2_1 = 0
answer_2_2 = 0
answer_2_3 = 0

answer_3 = 0
answer_3_1 = 0
answer_3_2 = 0
answer_3_3 = 0

symbol_sprite = arcade.Sprite('Sprite/Math Game/Snake/symbol/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(symbol) + '.png')

symbol_number_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/symbol/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '_2.png')

symbol_number_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/symbol/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '_2.png')

symbol_answer_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/symbol/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '_2.png')

symbol_answer_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/symbol/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '_2.png')

symbol_answer_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/symbol/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '/symbol_' 
							+ str(win_width) + 'x' + str(win_height) + '_2.png')

number_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(number_1) + '.png')

number_1_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(number_1_1) + '.png')

number_1_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(number_1_2) + '.png')

number_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(number_2) + '.png')

number_2_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(number_2_1) + '.png')

number_2_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(number_2_2) + '.png')

answer_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_1) + '.png')

answer_1_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_1_1) + '.png')

answer_1_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_1_2) + '.png')

answer_1_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_1_2) + '.png')

answer_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_2) + '.png')

answer_2_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_2_1) + '.png')

answer_2_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_2_2) + '.png')

answer_2_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_2_2) + '.png')

answer_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_3) + '.png')

answer_3_1_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_3_1) + '.png')

answer_3_2_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_3_2) + '.png')

answer_3_3_sprite = arcade.Sprite('Sprite/Math Game/Snake/number/number_' 
							+ str(win_width) + 'x' + str(win_height) + '/number_' 
							+ str(win_width) + 'x' + str(win_height) + '_' 
							+ str(answer_3_2) + '.png')

symbol_sprite.position = [0, 0]

symbol_number_1_sprite.position = [0, 0]
symbol_number_2_sprite.position = [0, 0]

symbol_answer_1_sprite.position = [0, 0]
symbol_answer_2_sprite.position = [0, 0]
symbol_answer_3_sprite.position = [0, 0]

number_1_sprite.position = [0, 0]
number_1_1_sprite.position = [0, 0]
number_1_2_sprite.position = [0, 0]

number_2_sprite.position = [0, 0]
number_2_1_sprite.position = [0, 0]
number_2_2_sprite.position = [0, 0]

answer_1_sprite.position = [0, 0]
answer_1_1_sprite.position = [0, 0]
answer_1_2_sprite.position = [0, 0]
answer_1_3_sprite.position = [0, 0]

answer_2_sprite.position = [0, 0]
answer_2_1_sprite.position = [0, 0]
answer_2_2_sprite.position = [0, 0]
answer_2_3_sprite.position = [0, 0]

answer_3_sprite.position = [0, 0]
answer_3_1_sprite.position = [0, 0]
answer_3_2_sprite.position = [0, 0]
answer_3_3_sprite.position = [0, 0]

task_sprite_list.append(symbol_sprite)
task_sprite_list.append(symbol_number_1_sprite)
task_sprite_list.append(symbol_number_2_sprite)
task_sprite_list.append(symbol_answer_1_sprite)
task_sprite_list.append(symbol_answer_2_sprite)
task_sprite_list.append(symbol_answer_3_sprite)
task_sprite_list.append(number_1_sprite)
task_sprite_list.append(number_1_1_sprite)
task_sprite_list.append(number_1_2_sprite)
task_sprite_list.append(number_2_sprite)
task_sprite_list.append(number_2_1_sprite)
task_sprite_list.append(number_2_2_sprite)
task_sprite_list.append(answer_1_sprite)
task_sprite_list.append(answer_1_1_sprite)
task_sprite_list.append(answer_1_2_sprite)
task_sprite_list.append(answer_1_3_sprite)
task_sprite_list.append(answer_2_sprite)
task_sprite_list.append(answer_2_1_sprite)
task_sprite_list.append(answer_2_2_sprite)
task_sprite_list.append(answer_2_3_sprite)
task_sprite_list.append(answer_3_sprite)
task_sprite_list.append(answer_3_1_sprite)
task_sprite_list.append(answer_3_2_sprite)
task_sprite_list.append(answer_3_3_sprite)

jewelry_red_sprite = arcade.Sprite('Sprite/Math Game/Snake/jewelry/jewelry_' 
							+ str(win_width) + 'x' + str(win_height) + '/jewelry_' 
							+ str(win_width) + 'x' + str(win_height) + '_1.png')

jewelry_orange_sprite = arcade.Sprite('Sprite/Math Game/Snake/jewelry/jewelry_' 
							+ str(win_width) + 'x' + str(win_height) + '/jewelry_' 
							+ str(win_width) + 'x' + str(win_height) + '_2.png')

jewelry_blue_sprite = arcade.Sprite('Sprite/Math Game/Snake/jewelry/jewelry_' 
							+ str(win_width) + 'x' + str(win_height) + '/jewelry_' 
							+ str(win_width) + 'x' + str(win_height) + '_3.png')

jewelry_position_x = list(range(int(16.5 * win_px), int(56.5 * win_px), 4 * win_px))
jewelry_position_y = list(range(int(2.5 * win_px), int(46.5 * win_px), 4 * win_px))

jewelry_red_sprite.position = [0, 0]
jewelry_orange_sprite.position = [0, 0]
jewelry_blue_sprite.position = [0, 0]

jewelry_sprite_list.append(jewelry_red_sprite)
jewelry_sprite_list.append(jewelry_orange_sprite)
jewelry_sprite_list.append(jewelry_blue_sprite)

answer_position = [0, 0]

game_over_position_x = [16.5 * win_px, 56.5 * win_px]
game_over_position_y = [3 * win_px, 47 * win_px]

snake_speed = 1

flag_direction = None

flag_answer = None

flag_pause = False

flag_key = False

flag_task = True

interval = 0.225
itera = True

img = 1

score = []

music_jewelry = arcade.Sound('Sound/jewelry.wav', streaming=True)
music_foo = arcade.Sound('Sound/foo.wav', streaming=True)
music_argh = arcade.Sound('Sound/argh.wav', streaming=True)
music_volume = 0.5

class Joy(arcade.Window):
	'''The main class of game'''

	def __init__(self):
		'''Initialization'''
		
		#Screen setting		
		super().__init__(win_width, win_height, win_title, win_fullscreen, win_resizable)

		arcade.set_background_color(arcade.color.WHITE)
		self.center_window()

		self.flag_restart = False

	def setup(self):
		'''Game setting'''

		#Menu
		self.game_mode_list = list(game_mode_list)
		self.game_mode = game_mode

		self.game_complexity_list = list(game_complexity_list)
		self.game_complexity = game_complexity

		self.background_mode = background_mode

		self.game_level_dict = dict(game_level_dict)
		self.game_level = game_level

		#Snake
		self.snake_sprite_list = arcade.SpriteList()
		self.task_sprite_list = arcade.SpriteList()
		self.jewelry_sprite_list = arcade.SpriteList()

		self.head_sprite = head_sprite
		self.body_1_sprite = body_1_sprite
		self.body_2_sprite = body_2_sprite
		self.body_3_sprite = body_3_sprite
		self.body_4_sprite = body_4_sprite

		self.snake_position_list = list(snake_position_list)
		self.snake_position = list(snake_position)

		self.head_sprite.position = self.snake_position_list[0]
		self.body_1_sprite.position = self.snake_position_list[1]
		self.body_2_sprite.position = self.snake_position_list[2]
		self.body_3_sprite.position = self.snake_position_list[3]
		self.body_4_sprite.position = self.snake_position_list[4]

		self.snake_angle_list = list(snake_angle_list)
		self.snake_angle = snake_angle

		self.snake_sprite_list.append(self.head_sprite)
		self.snake_sprite_list.append(self.body_1_sprite)
		self.snake_sprite_list.append(self.body_2_sprite)
		self.snake_sprite_list.append(self.body_3_sprite)
		self.snake_sprite_list.append(self.body_4_sprite)

		self.symbol_sprite = symbol_sprite
		self.symbol_number_1_sprite = symbol_number_1_sprite
		self.symbol_number_2_sprite = symbol_number_2_sprite
		self.symbol_answer_1_sprite = symbol_answer_1_sprite
		self.symbol_answer_2_sprite = symbol_answer_2_sprite
		self.symbol_answer_3_sprite = symbol_answer_3_sprite
		self.number_1_sprite = number_1_sprite
		self.number_1_1_sprite = number_1_1_sprite
		self.number_1_2_sprite = number_1_2_sprite
		self.number_2_sprite = number_2_sprite
		self.number_2_1_sprite = number_2_1_sprite
		self.number_2_2_sprite = number_2_2_sprite
		self.answer_1_sprite = answer_1_sprite
		self.answer_1_1_sprite = answer_1_1_sprite
		self.answer_1_2_sprite = answer_1_2_sprite
		self.answer_1_3_sprite = answer_1_3_sprite
		self.answer_2_sprite = answer_2_sprite
		self.answer_2_1_sprite = answer_2_1_sprite
		self.answer_2_2_sprite = answer_2_2_sprite
		self.answer_2_3_sprite = answer_2_3_sprite
		self.answer_3_sprite = answer_3_sprite
		self.answer_3_1_sprite = answer_3_1_sprite
		self.answer_3_2_sprite = answer_3_2_sprite
		self.answer_3_3_sprite = answer_3_3_sprite

		self.symbol_sprite.position = list(symbol_sprite.position)
		self.symbol_number_1_sprite.position = list(symbol_number_1_sprite.position)
		self.symbol_number_2_sprite.position = list(symbol_number_2_sprite.position)
		self.symbol_answer_1_sprite.position = list(symbol_answer_1_sprite.position)
		self.symbol_answer_2_sprite.position = list(symbol_answer_2_sprite.position)
		self.symbol_answer_3_sprite.position = list(symbol_answer_3_sprite.position)
		self.number_1_sprite.position = list(number_1_sprite.position)
		self.number_1_1_sprite.position = list(number_1_1_sprite.position)
		self.number_1_2_sprite.position = list(number_1_2_sprite.position)
		self.number_2_sprite.position = list(number_2_sprite.position)
		self.number_2_1_sprite.position = list(number_2_1_sprite.position)
		self.number_2_2_sprite.position = list(number_2_2_sprite.position)
		self.answer_1_sprite.position = list(answer_1_sprite.position)
		self.answer_1_1_sprite.position = list(answer_1_1_sprite.position)
		self.answer_1_2_sprite.position = list(answer_1_2_sprite.position)
		self.answer_1_3_sprite.position = list(answer_1_3_sprite.position)
		self.answer_2_sprite.position = list(answer_2_sprite.position)
		self.answer_2_1_sprite.position = list(answer_2_1_sprite.position)
		self.answer_2_2_sprite.position = list(answer_2_2_sprite.position)
		self.answer_2_3_sprite.position = list(answer_2_3_sprite.position)
		self.answer_3_sprite.position = list(answer_3_sprite.position)
		self.answer_3_1_sprite.position = list(answer_3_1_sprite.position)
		self.answer_3_2_sprite.position = list(answer_3_2_sprite.position)
		self.answer_3_3_sprite.position = list(answer_3_3_sprite.position)

		self.task_sprite_list.append(self.symbol_sprite)
		self.task_sprite_list.append(self.symbol_number_1_sprite)
		self.task_sprite_list.append(self.symbol_number_2_sprite)
		self.task_sprite_list.append(self.symbol_answer_1_sprite)
		self.task_sprite_list.append(self.symbol_answer_2_sprite)
		self.task_sprite_list.append(self.symbol_answer_3_sprite)
		self.task_sprite_list.append(self.number_1_sprite)
		self.task_sprite_list.append(self.number_1_1_sprite)
		self.task_sprite_list.append(self.number_1_2_sprite)
		self.task_sprite_list.append(self.number_2_sprite)
		self.task_sprite_list.append(self.number_2_1_sprite)
		self.task_sprite_list.append(self.number_2_2_sprite)
		self.task_sprite_list.append(self.answer_1_sprite)
		self.task_sprite_list.append(self.answer_1_1_sprite)
		self.task_sprite_list.append(self.answer_1_2_sprite)
		self.task_sprite_list.append(self.answer_1_3_sprite)
		self.task_sprite_list.append(self.answer_2_sprite)
		self.task_sprite_list.append(self.answer_2_1_sprite)
		self.task_sprite_list.append(self.answer_2_2_sprite)
		self.task_sprite_list.append(self.answer_2_3_sprite)
		self.task_sprite_list.append(self.answer_3_sprite)
		self.task_sprite_list.append(self.answer_3_1_sprite)
		self.task_sprite_list.append(self.answer_3_2_sprite)
		self.task_sprite_list.append(self.answer_3_3_sprite)

		self.jewelry_red_sprite = jewelry_red_sprite
		self.jewelry_orange_sprite = jewelry_orange_sprite
		self.jewelry_blue_sprite = jewelry_blue_sprite

		self.jewelry_position_x = list(jewelry_position_x)
		self.jewelry_position_y = list(jewelry_position_y)

		self.jewelry_red_sprite.position = list(jewelry_red_sprite.position)
		self.jewelry_orange_sprite.position = list(jewelry_orange_sprite.position)
		self.jewelry_blue_sprite.position = list(jewelry_blue_sprite.position)

		self.jewelry_sprite_list.append(self.jewelry_red_sprite)
		self.jewelry_sprite_list.append(self.jewelry_orange_sprite)
		self.jewelry_sprite_list.append(self.jewelry_blue_sprite)

		self.answer_position = list(answer_position)

		self.game_over_position_x = list(game_over_position_x)
		self.game_over_position_y = list(game_over_position_y)

		self.snake_speed = snake_speed

		self.flag_direction = flag_direction

		self.flag_answer = flag_answer

		self.flag_pause = flag_pause

		self.flag_key = flag_key

		self.flag_task = flag_task

		self.interval = interval
		self.itera = itera
		self.start = 0

		self.img = img

		self.score = list(score)

		self.symbol = symbol
		self.symbol_number_1 = symbol_number_1
		self.symbol_number_2 = symbol_number_2
		self.symbol_answer_1 = symbol_answer_1
		self.symbol_answer_2 = symbol_answer_2
		self.symbol_answer_3 = symbol_answer_3

		self.number_1 = number_1
		self.number_1_1 = number_1_1
		self.number_1_2 = number_1_2

		self.number_2 = number_2
		self.number_2_1 = number_2_1
		self.number_2_2 = number_2_2

		self.variations = list(variations)

		self.answer_1 = answer_1
		self.answer_1_1 = answer_1_1
		self.answer_1_2 = answer_1_2
		self.answer_1_3 = answer_1_3

		self.answer_2 = answer_2
		self.answer_2_1 = answer_2_1
		self.answer_2_2 = answer_2_2
		self.answer_2_3 = answer_2_3

		self.answer_3 = answer_3
		self.answer_3_1 = answer_3_1
		self.answer_3_2 = answer_3_2
		self.answer_3_3 = answer_3_3

		self.music_jewelry = music_jewelry
		self.music_foo = music_foo
		self.music_argh = music_argh
		self.music_volume = music_volume

		if not self.flag_restart:
			arcade.schedule(self.draw, self.interval)
			self.flag_restart = True

	def draw(self, delta_time):
		time.sleep(0.25)
		'''Painting'''
		arcade.start_render()

		if self.game_level == 'menu':
			if self.itera:
				self.background_menu = arcade.load_texture('Sprite/Math Game/' 
															+ self.game_mode_list[self.game_mode] + '/background_menu/background_menu_' 
															+ str(win_width) + 'x' 
															+ str(win_height) + '/background_menu_' 
															+ str(win_width) + 'x' + str(win_height) + '_' 
															+ self.game_complexity_list[self.game_complexity] + '_' 
															+ str(self.background_mode) + '.png')
				self.itera = not self.itera

			arcade.draw_lrwh_rectangle_textured(0, 0, win_width, win_height, 
												self.background_menu)

			self.flag_key = True

		elif self.game_level == 'gmae_over':
			pass

		elif self.game_level == 'win':
			if self.itera:
				self.background_menu = arcade.load_texture('Sprite/Math Game/' 
															+ self.game_mode_list[self.game_mode] + '/img/img_' 
															+ str(win_width) + 'x' 
															+ str(win_height) + '/img_' 
															+ str(win_width) + 'x' + str(win_height) + '_' 
															+ str(random.randint(1, 12)) + '.png')
				self.itera = not self.itera
				
			arcade.draw_lrwh_rectangle_textured(0, 0, win_width, win_height, 
												self.background_menu)

			self.flag_key = True

		elif self.game_level == 'snake':
			if self.itera:
				self.background_menu = arcade.load_texture('Sprite/Math Game/' 
															+ self.game_mode_list[self.game_mode] + '/level/level_' 
															+ str(win_width) + 'x' 
															+ str(win_height) + '/level_' 
															+ str(win_width) + 'x' + str(win_height) + '.png')
				self.itera = not self.itera
				
			arcade.draw_lrwh_rectangle_textured(0, 0, win_width, win_height, 
												self.background_menu)

			if self.flag_task:
				update_random_task(self)

			self.task_sprite_list.draw()
			self.jewelry_sprite_list.draw()

			if not self.flag_pause:
				if self.flag_direction == 'up':
					self.snake_position[1] += win_px * 4

					if self.game_over_position_y[1] < self.snake_position[1]:
						self.snake_position[1] -= win_px * 4

						if self.snake_position[0] < (win_px * 40):
							self.snake_position[0] += win_px * 4
							self.snake_angle = 270

							self.flag_direction = 'right'

						elif (win_px * 40) < self.snake_position[0]:
							self.snake_position[0] -= win_px * 4
							self.snake_angle = 90

							self.flag_direction = 'left'

						if len(self.score) != 0:
							self.score.pop()

						self.music_argh.play(self.music_volume)

					else:
						self.snake_angle = 0		
					
					self.snake_position_list.insert(0, list(self.snake_position))
					self.snake_position_list.pop()

				elif self.flag_direction == 'down':
					self.snake_position[1] -= win_px * 4
					
					if self.snake_position[1] < self.game_over_position_y[0]:
						self.snake_position[1] += win_px * 4

						if self.snake_position[0] < (win_px * 40):
							self.snake_position[0] += win_px * 4
							self.snake_angle = 270

							self.flag_direction = 'right'

						elif (win_px * 40) < self.snake_position[0]:
							self.snake_position[0] -= win_px * 4
							self.snake_angle = 90

							self.flag_direction = 'left'

						if len(self.score) != 0:
							self.score.pop()

						self.music_argh.play(self.music_volume)

					else:
						self.snake_angle = 180

					self.snake_position_list.insert(0, list(self.snake_position))
					self.snake_position_list.pop()

				elif self.flag_direction == 'left':
					self.snake_position[0] -= win_px * 4
					
					if self.snake_position[0] < self.game_over_position_x[0]:
						self.snake_position[0] += win_px * 4

						if self.snake_position[1] < (win_px * 20):
							self.snake_position[1] += win_px * 4
							self.snake_angle = 0

							self.flag_direction = 'up'

						elif (win_px * 20) < self.snake_position[1]:
							self.snake_position[1] -= win_px * 4
							self.snake_angle = 180

							self.flag_direction = 'down'

						if len(self.score) != 0:
							self.score.pop()

						self.music_argh.play(self.music_volume)

					else:
						self.snake_angle = 90

					self.snake_position_list.insert(0, list(self.snake_position))
					self.snake_position_list.pop()

				elif self.flag_direction == 'right':
					self.snake_position[0] += win_px * 4
					
					if self.game_over_position_x[1] < self.snake_position[0]:
						self.snake_position[0] -= win_px * 4

						if self.snake_position[1] < (win_px * 20):
							self.snake_position[1] += win_px * 4
							self.snake_angle = 0

							self.flag_direction = 'up'

						elif (win_px * 20) < self.snake_position[1]:
							self.snake_position[1] -= win_px * 4
							self.snake_angle = 180

							self.flag_direction = 'down'

						if len(self.score) != 0:
							self.score.pop()

						self.music_argh.play(self.music_volume)

					else:
						self.snake_angle = 270

					self.snake_position_list.insert(0, list(self.snake_position))
					self.snake_position_list.pop()

				if self.snake_position == self.answer_position:
					self.score.append('|')
					self.flag_task = True
					self.music_jewelry.play(self.music_volume)

					if self.game_complexity == 0:
						if len(self.score) >= 10:
							if random.randint(0, 3) >= 2:
								self.game_level = 'win'
								self.itera = not self.itera
								self.flag_key = False

					elif self.game_complexity == 1:
						if len(self.score) >= 15:
							if random.randint(0, 5) >= 3:
								self.game_level = 'win'
								self.itera = not self.itera
								self.flag_key = False

					elif self.game_complexity == 2:
						if len(self.score) >= 20:
							if random.randint(0, 7) >= 4:
								self.game_level = 'win'
								self.itera = not self.itera
								self.flag_key = False

				elif self.snake_position == [self.jewelry_red_sprite.position[0], self.jewelry_red_sprite.position[1] + (win_px / 2)]:
					if len(self.score) != 0:
						self.score.pop()

					self.flag_task = True
					self.music_foo.play(self.music_volume)

				elif self.snake_position == [self.jewelry_orange_sprite.position[0], self.jewelry_orange_sprite.position[1] + (win_px / 2)]:
					if len(self.score) != 0:
						self.score.pop()

					self.flag_task = True
					self.music_foo.play(self.music_volume)

				elif self.snake_position == [self.jewelry_blue_sprite.position[0], self.jewelry_blue_sprite.position[1] + (win_px / 2)]:
					if len(self.score) != 0:
						self.score.pop()

					self.flag_task = True
					self.music_foo.play(self.music_volume)

				update_sprite_list(self)

			if self.start == 2:
				self.snake_position_list = [[-500, -500]]
				self.snake_position_list.append([-500, -500])
				self.snake_position_list.append([-500, -500])
				self.snake_position_list.append([-500, -500])
				self.snake_position_list.append([-500, -500])
				self.snake_position = [8.5 * win_px, 7 * win_px]

			elif self.start == 4:
				self.flag_key = True

			if self.start != 4:
				self.start += 1

			self.snake_sprite_list.draw()

		elif self.game_level == 'spaceship':
			print(self.game_level)

	def on_key_press(self, key, modifiers):
		'''Control'''
		if self.game_level == 'menu' and self.flag_key:
			if key == arcade.key.UP:
				if self.background_mode == 1:
					self.background_mode = 4
			
				else:
					self.background_mode -= 1

				self.itera = not self.itera

			elif key == arcade.key.DOWN:
				if self.background_mode == 4:
					self.background_mode = 1

				else:
					self.background_mode += 1

				self.itera = not self.itera

			#elif key == arcade.key.LEFT and self.background_mode == 3 and self.game_mode != 0:
				'''self.game_mode = 0
				self.itera = not self.itera

			elif key == arcade.key.RIGHT and self.background_mode == 3 and self.game_mode != 1:
				self.game_mode = 1
				self.itera = not self.itera'''

			elif key == arcade.key.ENTER and self.background_mode == 1:
				arcade.close_window()

			elif key == arcade.key.ENTER and self.background_mode == 2:
				if self.game_complexity == 2:
					self.game_complexity = 0

				else:
					self.game_complexity += 1

				self.itera = not self.itera

			elif key == arcade.key.ENTER and self.background_mode == 4:
				self.game_level = self.game_level_dict[self.game_mode_list[self.game_mode]]
				self.flag_direction = 'right'
				self.itera = not self.itera

			self.flag_key = False

		elif self.game_level == 'snake' and self.flag_key:
			if key == arcade.key.UP and self.flag_direction != 'down' and not self.flag_pause:
				if self.snake_position[1] < (self.game_over_position_y[1] - win_px * 3):
					if self.snake_angle_list[0] + 180 != self.snake_angle_list[2] and self.snake_angle_list[0] - 180 != self.snake_angle_list[2]:
						self.flag_direction = 'up'

					else:
						self.music_argh.play(self.music_volume)

			elif key == arcade.key.DOWN and self.flag_direction != 'up' and not self.flag_pause:
				if (self.game_over_position_y[0] + win_px * 3) < self.snake_position[1]:
					if self.snake_angle_list[0] + 180 != self.snake_angle_list[2] and self.snake_angle_list[0] - 180 != self.snake_angle_list[2]:
						self.flag_direction = 'down'

					else:
						self.music_argh.play(self.music_volume)

			elif key == arcade.key.LEFT and self.flag_direction != 'right' and not self.flag_pause:
				if (self.game_over_position_x[0] + win_px * 3) < self.snake_position[0]:
					if self.snake_angle_list[0] + 180 != self.snake_angle_list[2] and self.snake_angle_list[0] - 180 != self.snake_angle_list[2]:
						self.flag_direction = 'left'

					else:
						self.music_argh.play(self.music_volume)

			elif key == arcade.key.RIGHT and self.flag_direction != 'left' and not self.flag_pause:
				if self.snake_position[0] < (self.game_over_position_x[1] - win_px * 3):
					if self.snake_angle_list[0] + 180 != self.snake_angle_list[2] and self.snake_angle_list[0] - 180 != self.snake_angle_list[2]:
						self.flag_direction = 'right'

					else:
						self.music_argh.play(self.music_volume)

			elif key == arcade.key.ESCAPE and not self.flag_pause:
				self.game_level = 'menu'
				self.setup()

			self.flag_key = False

		elif self.game_level == 'win' and self.flag_key:
			if key == arcade.key.ENTER:
				self.setup()

	def on_key_release(self, key, modifiers):
		'''Control'''
		'''if self.game_level == 'snake':
			if key == arcade.key.UP:
				self.head_sprite.change_y = 0'''
		pass

	def on_update(self, delta_time = 1):
		'''Update'''
		'''if self.game_level == 'snake':
			self.physics_engine = arcade.PhysicsEngineSimple(self.snake_list[0], self.wall_list)
			self.physics_engine.update()

			self.physics_engine = arcade.PhysicsEngineSimple(self.snake_list[1], self.wall_list)
			self.physics_engine.update()

			self.physics_engine = arcade.PhysicsEngineSimple(self.snake_list[2], self.wall_list)
			self.physics_engine.update()

			self.physics_engine = arcade.PhysicsEngineSimple(self.snake_list[3], self.wall_list)
			self.physics_engine.update()

			self.physics_engine = arcade.PhysicsEngineSimple(self.snake_list[4], self.wall_list)
			self.physics_engine.update()'''
		pass

def main():
	'''The main function'''
	
	joy = Joy()
	joy.setup()
	arcade.run()

#Call of the main function
if __name__ == '__main__':
	main()