---
title: "gtk4-broadwayd(1)"
name: "gtk4-broadwayd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk4-broadwayd/"
description: "gtk4-broadwayd – The Broadway display server"
---

<p>gtk4-broadwayd - The Broadway display server</p> <h2>SYNOPSIS</h2>
<pre><code>gtk4-broadwayd [OPTIONS...] &lt;DISPLAY&gt;
gtk4-broadwayd --port=PORT --address=ADDRESS &lt;DISPLAY&gt;
gtk4-broadwayd --unixaddress=ADDRESS &lt;DISPLAY&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk4-broadwayd</b> is a display server for the Broadway GDK backend. It allows multiple GTK applications to display their windows in the same web browser, by connecting to gtk4-broadwayd.</p>
<p>When using gtk4-broadwayd, specify the display number to use, prefixed with a colon, similar to X. The default display number is 0.</p> 
<pre>gtk4-broadwayd :5
</pre>
<p>Then point your web browser at <b>http://127.0.0.1:8085</b>.</p>
<p>Start your applications like this:</p> 
<pre>GDK_BACKEND=broadway BROADWAY_DISPLAY=:5 gtk4-demo
</pre>
<h2>OPTIONS</h2>
<p><b>--port PORT</b></p> <p>Use the given <b>PORT</b> for the HTTP connection, instead of the default <b>8080 + (DISPLAY - 1)</b>.</p><p><b>--address ADDRESS</b></p> <p>Use the given <b>address</b> for the HTTP connection, instead of the default <b>http://127.0.0.1</b>.</p><p><b>--unixsocket ADDRESS</b></p> <p>Use the given <b>address</b> as the unix domain socket address. This option overrides <b>--address</b> and <b>--port</b>, and it is available only on Unix-like systems.</p>
