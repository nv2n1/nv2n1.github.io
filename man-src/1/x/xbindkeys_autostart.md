---
title: "xbindkeys_autostart(1)"
name: "xbindkeys_autostart"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xbindkeys_autostart/"
description: "xbindkeys_autostart – start XBindKeys automatically"
---

<p>xbindkeys_autostart – start XBindKeys automatically</p> <h2>SYNOPSIS</h2>
<pre><code>xbindkeys_autostart</code></pre><h2>DESCRIPTION</h2>
<p><i>xbindkeys_autostart</i> is a program that starts xbindkeys when entering session if the user (or system) has a configuration for it and does not Have a &quot;.xbindkeys.noauto&quot; file in the home directory.</p>
<p>You should not need to invoke this utility manually. <br/>
</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.xbindkeys.noauto</dt> 
<dd>Prevent <i>xbindkeys_autostart</i> to launch xbindkeys automatically.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joerg Jaspert &lt;joerg@debian.org&gt; wrote the program and Ricardo Mones &lt;mones@debian.org&gt; wrote this manpage for the Debian system, but may be used by others.</p> <h2>SEE ALSO</h2>
<pre><b>xbindkeys</b>(1)
    A grabbing keys program for X.</pre>
