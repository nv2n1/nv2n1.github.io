---
title: "sawfish(1)"
name: "sawfish"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sawfish/"
description: "sawfish – Sawfish window manager."
---

<p>sawfish – Sawfish window manager.</p> <h2>SYNOPSIS</h2>
<pre><code>sawfish [--display [=DPY] ] [--multihead ] [--visual [=VISUAL] ] [--depth [=DEPTH] ] [--disable-nls ] [FILE ] [--batch ] [--interp ] [-f, --call FUNCTION ] [-l, --load FILE ] [--version ] [--no-rc ] [-q, --quit ]</code></pre><h2>DESCRIPTION</h2>
<p>Sawfish is a lisp-extensible window manager for X11. Its aim is to allow all areas of window management (decoration, manipulation) to be customized as far as is possible, yet still remain as fast or faster than existing window managers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display=</b><i>DPY</i><i></i></dt> 
<dd>Connect to X display <i>DPY</i>.</dd> 
<dt><b>--multihead</b></dt> 
<dd>Fork a copy of sawfish for each screen.</dd> 
<dt><b>--visual=</b><i>VISUAL</i><i></i></dt> 
<dd>Preferred <i>VISUAL</i> type.</dd> 
<dt><b>--depth=</b><i>DEPTH</i><i></i></dt> 
<dd>Preferred color <i>DEPTH</i>.</dd> 
<dt><b>--disable-nls</b></dt> 
<dd>Disable internationalization of messages.</dd> 
<dt><b>FILE</b> 	</dt> 
<dd>Load the Lisp file <i>FILE</i> (from the cwd if possible, implies <i>--batch</i> mode).</dd> 
<dt><b>--batch</b> 	</dt> 
<dd>Batch mode: process options and exit.</dd> 
<dt><b>--interp</b> 	</dt> 
<dd>Interpreted mode: don't load compiled Lisp files.</dd> 
<dt><b>-f, --call</b> 	 <b>FUNCTION</b> 	</dt> 
<dd>Call Lisp function <i>FUNCTION</i>.</dd> 
<dt><b>-l, --load</b> 	 <b>FILE</b> </dt> 
<dd>Load the file of Lisp forms called <i>FUNCTION</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version details.</dd> 
<dt><b>--no-rc</b></dt> 
<dd>Don't load rc or site-init files.</dd> 
<dt><b>-q, --quit-</b></dt> 
<dd>Terminate the interpreter process.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Sawfish is documented fully by <i>John Harper</i> available via the <b>Info</b> system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat marillat@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others).</p>
