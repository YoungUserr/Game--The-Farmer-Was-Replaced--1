change_hat(Hats.Brown_Hat)

while True:
	for i in range(6):
		harvest()
		plant(Entities.Bush)
		if can_harvest():
			harvest()
		move(North)

	move(East)