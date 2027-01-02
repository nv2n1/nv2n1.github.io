---
title: "ffproxy.quick(7)"
name: "ffproxy-quick"
section: "7"
letter: "f"
url: "/docs/linux/man/7-ffproxy-quick/"
description: "ffproxy.quick – filtering HTTP/HTTPS proxy server quick introduction"
---

<p><code>ffproxy.quick</code> – filtering HTTP/HTTPS proxy server quick introduction</p> <h2>DESCRIPTION</h2>
<p><code>ffproxy</code> is a filtering HTTP/HTTPS proxy server. It is able to filter by host, URL, and header. Custom header entries can be filtered and added. It can even drop its privileges and optionally <a href="/docs/linux/man/2-chroot/">chroot</a>(2) to some directory. Logging to <a href="/docs/linux/man/3-syslog/">syslog</a>(3) is supported, as is using another auxiliary proxy server. An HTTP accelerator feature (acting as a front-end to an HTTP server) is included. Contacting IPv6 servers as well as binding to IPv6 is supported and allows transparent IPv6 over IPv4 browsing (and vice versa).</p>
<p>This manual describes how to set up a basic HTTP proxy installation. It is assumed that you already have compiled the program or installed it via port or package.</p> <h2>COPYING FILES</h2>
<p>The program comes with default configuration files that contain both examples and suggested entries. You can simply copy them to a directory of your choice. This directory will become the program's working directory.</p> <pre>mkdir /var/ffproxy
tar cf - db/ html/ | ( cd /var/ffproxy ; tar xf - )
cp sample.config /var/ffproxy/ffproxy.conf</pre> <p>Above example would install all needed files to /var/ffproxy, which is ffproxy's default working directory.</p> <h2>SECURING</h2>
<p>The proxy now has its own working directory. By default, ffproxy does not change UID/GID after start. For security reasons we want to enable it. You have two choices know: Either use existing UID/GID or add custom UID/GID for ffproxy. See <a href="/docs/linux/man/8-adduser/">adduser</a>(8) or <a href="/docs/linux/man/8-useradd/">useradd</a>(8), depending on your system, on how to create new IDs.</p>
<p>Edit ffproxy.conf and change the lines containing uid and gid</p> <pre># change UID and GID
#
# to use, both uid and gid must be set
# (disabled by default)
#uid proxy
#gid proxy
uid _ffproxy
gid _ffproxy</pre> <p>In addition to changing UID and GID, ffproxy should be executed change-rooted to its working directory. So we change chroot_dir and db_files_path in the configuration file</p> <pre># change root to (only in connection with uid and gid change)
# (disabled by default)
chroot_dir /var/ffproxy

# path to db/ and html/ directories
# (default: /var/ffproxy)
db_files_path .</pre> <p>db_files_path must be changed, too, since that is relative to new root. Finally, we copy /etc/resolv.conf to ffproxy's home to enable DNS in chroot and chown /var/ffproxy so the proxy's master process can write its PID file</p> <pre>mkdir /var/ffproxy/etc
cp /etc/resolv.conf /var/ffproxy/etc/
chmod 750 /var/ffproxy
chown _ffproxy._ffproxy /var/ffproxy</pre> <h2>ACCESS TO THE PROXY</h2>
<p>By default, nobody is allowed to connect to ffproxy. Let's say, we want to provide LAN users a filtering proxy to shut down malicious content coming from the Internet. So the proxy has to be listening on the local network interface only. We change bind_ipv4 and bind_ipv6 appropiately in ffproxy.conf</p> <pre>bind_ipv4 martyr.burden.eu.org
bind_ipv6 martyr.burden.eu.org</pre> <p>Additionally, we have to change db/access.ip. By, for example,</p> <pre>^192\.168\.10\.</pre> <p>we allow 192.168.10.0/24 to use our proxy.</p> <h2>STARTING THE PROXY</h2>
<p>Last step is starting ffproxy. Keep in mind that we run the program change-rooted to /var/ffproxy, so files are relative to new root.</p> <pre>cd /var/ffproxy ; /usr/local/bin/ffproxy -f ffproxy.conf</pre> <p>starts ffproxy. Now test if it works correctly. If not, change ffproxy.conf and/or read ffproxy(8) ffproxy.conf(5)</p>
<p>ffproxy is not running as daemon right know. If everything seems to work, simply shut down the proxy by pressing CTRL-C, set `daemonize yes' in the configuration file and start ffproxy again.</p> <h2>TRANSPARENT OPERATION</h2>
<p>The proxy allows transparent operation, that is, HTTP traffic is redirect to the proxy which simulates a HTTP server so that the users don't have to specify a proxy server. Consider forced usage of a proxy server as well. To do that, you will have to configure your NAT accordingly. On OpenBSD you'll want a line like</p> <pre>rdr on rl0 proto tcp from any to any port 80 -&gt; 127.0.0.1 port 8080</pre> <p>in /etc/pf.conf. See your NAT's documentation for details on how to do this.</p> <h2>VERSION</h2>
<p>This manual documents ffproxy 1.6 (2005-01-05).</p> <h2>SEE ALSO</h2>
<p>ffproxy(8), ffproxy.conf(5), pf.conf(5)</p>
