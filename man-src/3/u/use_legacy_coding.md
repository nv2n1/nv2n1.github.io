---
title: "use_legacy_coding(3)"
name: "use_legacy_coding"
section: "3"
letter: "u"
url: "/docs/linux/man/3-use_legacy_coding/"
description: "use_legacy_coding – override curses locale encoding checks"
---

<p><b>use_legacy_coding</b> - override <i>curses</i> locale encoding checks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int use_legacy_coding(int level);</code></pre><h2>DESCRIPTION</h2>
<p><b>use_legacy_coding</b>, an <i>ncurses</i> extension to the <i>curses</i> library, permits customiztion of <b>unctrl</b>(3NCURSES) behavior, suppressing <i><a href="/docs/linux/man/3-isprint/">isprint</a></i>(3)-based checks within the library that would normally cause nonprinting characters to be rendered in visible form. The alteration affects only byte-wide characters with the most significant bit set.</p>
<p>The <i>level</i> parameter controls the result.</p> <dl> 
<dt><b>0</b></dt> 
<dd>The library functions normally, rendering nonprinting characters as described in <b>unctrl</b>(3NCURSES),</dd> 
<dt><b>1</b></dt> 
<dd>the library ignores <i>isprint</i> for codes in the range 160-255.</dd> 
<dt><b>2</b></dt> 
<dd>the library ignores <i>isprint</i> for codes in the range 128-255. It also modifies the output of <b>unctrl</b>(3NCURSES), showing codes in the range 128-159 as is.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the <i>curses</i> screen has not been initialized, or the <i>level</i> parameter is out of range, <b>use_legacy_coding</b> returns <b>ERR</b>. Otherwise, it returns the previous level.</p> <h2>EXTENSIONS</h2>
<p><b>use_legacy_coding</b> is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p> <h2>HISTORY</h2>
<p><i>ncurses</i> 5.6 (2006) introduced <i>use_legacy_coding</i> to support <i><a href="/docs/linux/man/1-lynx/">lynx</a></i>(1)'s font-switching feature.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><b>unctrl</b>(3NCURSES)</p>
