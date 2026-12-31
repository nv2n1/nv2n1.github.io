---

title: "qbittorrent-nox(1)"
name: "qbittorrent-nox"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qbittorrent-nox/"
description: "qBittorrent-nox – a command line Bittorrent client written in C++ / Qt"
---

<p>qBittorrent-nox – a command line Bittorrent client written in C++ / Qt</p> <h2>SYNOPSIS</h2>
<p>qbittorrent-nox [--d|--daemon] [--webui-port=x] [TORRENT_FILE | URL]...</p><p>qbittorrent-nox --help</p><p>qbittorrent-nox --version</p><h2>DESCRIPTION</h2>
<p><b>qBittorrent-nox</b> is an advanced command-line Bittorrent client written in C++ / Qt using the <b>libtorrent-rasterbar</b> library by Arvid Norberg. qBittorrent-nox aims to be a good alternative to other command line bittorrent clients and provides features similar to popular graphical clients.</p>
<p>qBittorrent-nox is fast, stable, light and it supports unicode. It also comes with UPnP port forwarding / NAT-PMP, encryption (Vuze compatible), FAST extension (mainline) and PeX support (utorrent compatible).</p>
<p>qBittorrent-nox is meant to be controlled via its feature-rich Web UI which is accessible as a default on http://localhost:8080. The Web UI access is secured and the default account user name is “admin” with “adminadmin” as a password.</p> <h2>OPTIONS</h2>
<p><b></b><b>--help</b><b></b> Prints the command line options.</p>
<p><b></b><b>--version</b><b></b> Prints qbittorrent program version number.</p>
<p><b></b><b>--webui-port=x</b><b></b> Changes Web UI port to x (default: 8080).</p> <h2>BUGS</h2>
<p>If you find a bug, please report it at https://bugs.qbittorrent.org</p> <h2>AUTHORS</h2>
<p>Christophe Dumez <a href="mailto:chris@qbittorrent.org">chris@qbittorrent.org</a>.</p>
