up=$(checkupdates)

if [ $up.stdout -eq 0 ]; then
	$(sudo pacman -Syu)
else
	:
fi
done
