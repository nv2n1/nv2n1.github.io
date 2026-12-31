---

title: "broadwayd(1)"
name: "broadwayd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-broadwayd/"
description: "broadwayd – Broadway display server"
---

<p>broadwayd – Broadway display server</p> <h2>SYNOPSIS</h2>
<pre><code>broadwayd [--port PORT] [--address ADDRESS] [--unixsocket ADDRESS] [:DISPLAY]</code></pre><h2>DESCRIPTION</h2>
<p><b>broadwayd</b> is a display server for the Broadway GDK backend. It allows multiple GTK+ applications to display their windows in the same web browser, by connecting to broadwayd.</p>
<p>When using broadwayd, specify the display number to use, prefixed with a colon, similar to X. The default display number is 0.</p>
 <pre>broadwayd :5</pre> <p>Then point your web browser at http://127.0.0.1:8085. Start your applications like this:</p>
 <pre>GDK_BACKEND=broadway BROADWAY_DISPLAY=:5 gtk3-demo</pre> <p>You can add password protection for your session by creating a file in $XDG_CONFIG_HOME/broadway.passwd or $HOME/.config/broadway.passwd with a <a href="/docs/linux/man/3-crypt/">crypt</a>(3) style password hash. A simple way to generate it is with openssl:</p>
 <pre>openssl passwd -1  &gt; ~/.config/broadway.passwd</pre>  <h2>OPTIONS</h2>
<p>--port</p>
<p>Use <i>PORT</i> as the HTTP port, instead of the default 8080 + (<i>DISPLAY</i> - 1).</p>
<p>--address</p>
<p>Use <i>ADDRESS</i> as the HTTP address, instead of the default http://127.0.0.1:<i>PORT</i>.</p>
<p>--unixsocket</p>
<p>Use <i>ADDRESS</i> as the unix domain socket address. This option overrides --address and --port. It is available only on Unix-like systems.</p>
