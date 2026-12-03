FROM archlinux

RUN pacman -Syu --noconfirm git base-devel
RUN useradd -m builder
RUN sh -c "echo \"builder ALL=(ALL) NOPASSWD: ALL\" > \"/etc/sudoers.d/builder\" && chmod 0440 \"/etc/sudoers.d/builder\" && sudo visudo -c"
USER builder
WORKDIR /home/builder
RUN git clone https://aur.archlinux.org/auracle-git.git && cd auracle-git  && makepkg --noconfirm -sicr 
