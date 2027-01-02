---
title: "miral-app(1)"
name: "miral-app"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miral-app/"
description: "miral-app – Launch hosted miral desktop session"
---

<p>miral-app – Launch hosted miral desktop session</p>
 <h2>SYNOPSIS</h2>
<pre><code>miral-app [options] [shell options]</code></pre><h2>DESCRIPTION</h2>
<p><b>miral-app</b> is handy launch script for a hosted miral &quot;desktop session&quot;. By default, <i>miral-shell</i> session is used for that, launching <i>qterminal</i> as an initial application inside.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-kiosk</b></dt> 
<dd>Use <i>miral-kiosk</i> instead of <i>miral-shell</i>.</dd> 
<dt><b>-launcher</b> <i>&lt;launcher&gt;</i></dt> 
<dd>Use <i>&lt;launcher&gt;</i> instead of the default application (<i>qterminal</i>).</dd> 
<dt><b>-socket</b> <i>&lt;socket&gt;</i></dt> 
<dd>Set the legacy Mir socket (default: /tmp/&lt;UID_NUMBER&gt;-runtime-dir/miral_socket).</dd> 
<dt><b>-wayland-display</b> <i>&lt;socket&gt;</i></dt> 
<dd>Set the wayland socket (default: wayland-0).</dd> 
<dt><b>-bindir</b> <i>&lt;bindir&gt;</i></dt> 
<dd>Path to the <i>miral-*</i> executables (default: /usr/bin).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>miral-shell(1), miral-kiosk(1), qterminal(1)</p>
 <h2>AUTHOR</h2>
<p>The Mir Display Server has been written by the Mir Server Team at Canonical Ltd.</p>
<p>This man page has been written for the Debian project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; and may be re-used by others.</p>
