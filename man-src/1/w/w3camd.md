---
title: "w3camd(1)"
name: "w3camd"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w3camd/"
description: "w3camd – A simple web camera daemon"
---

<p>w3camd – A simple web camera daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>w3camd [-v] [-p port] [-h host] [-m connections] [-s size] [-i tv|comp1|com1|s-video ] [-d &lt;device&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><i>w3camd</i> A simple daemon to read from a web camera.</p> <h2>OPTIONS</h2><p> -v verbose mode <br/> -p # port number (default: 8999) <br/> -h host host name to bind to (default: localhost) <br/> -m # max connections to serve (default: 10) <br/> -s #x# size of image <br/> -i input 0=TV, 1=comp1, 2=comp2, 3=s-video <br/> -d dev camera device, default: /dev/video0</p> <h2>AUTHOR</h2>
<p>Rasca, Berlin &lt;thron@gmx.de&gt; <br/> http://home.pages.de/~rasca/ <br/> w3camd is published under the GNU General Public License</p>
<p>This manual page was written by Barry deFreese &lt;bddebian@comcast.net&gt; for the Debian/Ubuntu distributions but may be used by others.</p>
