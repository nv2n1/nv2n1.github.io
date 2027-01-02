---
title: "keywait(1)"
name: "keywait"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keywait/"
description: "keywait – pause and wait for input."
---

<p>keywait – pause and wait for input.</p> <h2>SYNOPSIS</h2>
<pre><code>keywait [options] [prompt]</code></pre><h2>DESCRIPTION</h2>
<p>Pause and wait for keyboard input. A prompt can be displayed to the user, and the timeout to wait for keyboard input can be specified. Before waiting any pending input is automatically flushed. If no timeout is specified then keywait will wait forever.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--timeout=</b><i>seconds</i></dt> 
<dd>Specify number of seconds to wait for input.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs help screen for the user.</dd>
</dl> <h2>EXIT CODES</h2>
<p>Returns 0 if keyboard entry was received. 1 if timeout. 2 for any error.</p> <h2>AUTHOR</h2>
<p><b>keywait</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
