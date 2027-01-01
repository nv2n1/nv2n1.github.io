---

title: "xmms2-mdns-avahi(1)"
name: "xmms2-mdns-avahi"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmms2-mdns-avahi/"
description: "xmms2-mdns-avahi – announces XMMS2 via mDNS"
---

<p>xmms2-mdns-avahi – announces XMMS2 via mDNS</p> <h2>SYNOPSIS</h2>
<pre><code>xmms2-mdns-avahi</code></pre><h2>DESCRIPTION</h2>
<p><b>XMMS2</b> is a redesign of the XMMS (http://xmms2.org) music player. It features a client-server model, allowing multiple (even simultaneous!) user interfaces, both textual and graphical. All common audio formats are supported using plugins. On top of this, there is a flexible media library to organize your music.</p>
<p><i>xmms2-mdns-avahi</i> is the Avahi mDNS announcing client for <b>XMMS2.</b> <i>xmms2-mdns-avahi</i> is designed to announce the presence of an accessible <b>XMMS2</b> TCP socket if one is available.</p>
<p><i>xmms2-mdns-avahi</i> offers a _xmms2._tcp service if, and only if, the <i>XMMS_PATH_FULL</i> enviornmental variable contains a TCP socket. This allows clients that support mDNS discovery to easily locate and connect to this <i><a href="/docs/linux/man/1-xmms2d/">xmms2d</a>(1)</i> instance.</p> <h2>ENVIRONMENTAL VARIABLES</h2>
<dl> 
<dt><i>XMMS_PATH_FULL</i></dt> 
<dd>A complete list of URL paths separated by ';' pointed to the <i><a href="/docs/linux/man/1-xmms2d/">xmms2d</a>(1).</i> See <b>IPC SOCKET</b> in <i><a href="/docs/linux/man/1-xmms2d/">xmms2d</a>(1)</i> for details of possible values for this variable  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xmms2/">xmms2</a>(1), <a href="/docs/linux/man/1-xmms2d/">xmms2d</a>(1), http://xmms2.org</p> <h2>HISTORY</h2>
<p>The <b>XMMS2</b> Project was started by Tobias Rundström and Anders Gustafsson. It is developed with their lead by a small group of contributers from all over the world.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Alexander Botero-Lowry &lt;alex@foxybanana.com&gt;</p>
