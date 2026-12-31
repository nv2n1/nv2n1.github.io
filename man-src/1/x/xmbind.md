---

title: "xmbind(1)"
name: "xmbind"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmbind/"
description: "xmbind – Configures virtual key bindings \"xmbind\""
---

<p><b>xmbind</b> – Configures virtual key bindings &quot;xmbind&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>xmbind [options ] [file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>xmbind</b> is an X Window System client that configures the virtual key bindings for Motif applications. This action is performed by <b>mwm</b> at its startup, so the <b>xmbind</b> client is only needed when <b>mwm</b> is not in use, or when you want to change bindings without restarting <b>mwm</b>. If a file is specified, its contents are used as the virtual key bindings. If a file is not specified, the file <b>.motifbind</b> in the user's home directory is used. If this file is not found, <b>xmbind</b> loads the default virtual key bindings, as described in <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h3>Options</h3>
<dl> 
<dt><b>-display</b></dt> 
<dd>This option specifies the display to use; see X(1).</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3) and <b>X</b>(1).</p>
