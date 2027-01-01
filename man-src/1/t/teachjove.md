---

title: "teachjove(1)"
name: "teachjove"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teachjove/"
description: "teachjove – learn how to use the JOVE editor"
---

<p>teachjove – learn how to use the JOVE editor</p> <h2>SYNOPSIS</h2>
<pre><code>teachjove [ -s sharedir ]</code></pre><h2>DESCRIPTION</h2>
<p>TEACHJOVE (or TEACHJOV on MSDOS) is a simple program that calls up the JOVE editor with the -T option to load an interactive tutorial for the JOVE editor. Once in JOVE all you do is follow the instructions and by doing so you will learn all about JOVE! NOTE: If you use the <i>save-file</i> command (or the the keystrokes Control-X Control-S ), TEACHJOVE saves a copy of the tutorial in your home directory; if you ever want to start over (if you save a trashed file by accident) all you need to do is remove the file <i>~/teach-jove</i> and run teachjove again.</p>
<p>TEACHJOVE passes switches to Jove, though some may not be meaningful for the tutorial. One that may be useful:</p>
<dl> 
<dt><b>-s</b><i> sharedir</i></dt> 
<dd>Allows the user to specify the directory in which the special teach-jove file can be found (default /usr/share/jove).</dd>
</dl> <h2>FILES</h2>
<p><i>/usr/share/jove/teach-jove</i> — THE special file.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-jove/">jove</a>(1)</i> — to learn about JOVE in general.</p> <h2>AUTHOR</h2>
<p>Jonathan Payne</p>
