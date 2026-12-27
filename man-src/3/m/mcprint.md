---
title: "mcprint(3)"
name: "mcprint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcprint/"
description: "mcprint – write binary data to printer using terminfo capabilities"
---

<p><b>mcprint</b> - write binary data to printer using <i>terminfo</i> capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int mcprint(char * data, int len);</code></pre><h2>DESCRIPTION</h2>
<p><b>mcprint</b>, an <i>ncurses</i> extension to the <i>curses</i> library, uses the terminal's <b>prtr_non</b> (<b>mc5p</b>) or <b>prtr_on</b> (<b>mc5</b>) and <b>prtr_off</b> (<b>mc4</b>) media copy capabilities, if defined, to send <i>len</i> bytes of the given string <i>data</i> to a printer attached to the terminal.</p>
<p><b>mcprint</b> has no means of flow control to the printer nor of knowing how much buffering it has. Your application is responsible for keeping the rate of writes to the printer below its continuous throughput rate, typically about half of its nominal characters-per-second (cps) rating. Dot-matrix printers and 6-page-per-minute laser printers can typically handle 80 cps, so a conservative rule of thumb is to sleep for one second after sending an 80-character line.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mcprint</b> returns the number of characters sent to the printer.</p>
<p><b>mcprint</b> returns <b>ERR</b> if the write operation fails for any reason. In that event, <b>errno</b> contains either a value set by <i><a href="/docs/linux/man/2-write/">write</a></i>(2), or one of the following.</p>
<dl> 
<dt><b>ENODEV</b></dt> 
<dd>The terminal lacks relevant media copy capabilities.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd><i>ncurses</i> could not allocate sufficient memory to buffer the write operation.</dd>
</dl> <h2>EXTENSIONS</h2>
<p><b>mcprint</b> is an <b>ncurses</b>(3NCURSES) extension, and is not found in SVr4 <i>curses</i>, 4.4BSD <i>curses</i>, or any other previous <i>curses</i> implementation.</p> <h2>PORTABILITY</h2>
<p>Applications employing this <i>ncurses</i> extension should condition its use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p> <h2>HISTORY</h2>
<p><i>ncurses</i> introduced <i>mcprint</i> prior to version 1.9.9g (1996).</p> <h2>BUGS</h2>
<p>Padding in the <b>prtr_non</b> (<b>mc5p</b>), <b>prtr_on</b> (<b>mc5</b>), and <b>prtr_off</b> (<b>mc4</b>) capabilities is not interpreted.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES)</p>
