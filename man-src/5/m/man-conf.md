---
title: "man.conf(5)"
name: "man-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-man-conf/"
description: "man.conf – configuration file for man"
---

<p><code>man.conf</code> – configuration file for man</p> <h2>DESCRIPTION</h2>
<p>This is the configuration file for the <a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/1-apropos/">apropos</a>(1), and <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8) utilities. Its presence, and all directives, are optional.</p>
<p>This file is an ASCII text file. Leading whitespace on lines, lines starting with ‘#’, and blank lines are ignored. Words are separated by whitespace. The first word on each line is the name of a configuration directive.</p>
<p>The following directives are supported:</p>
<dl> 
<dt><code>manpath</code> <var>path</var></dt> 
<dd>Override the default search <var>path</var> for <a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/1-apropos/">apropos</a>(1), and <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8). It can be used multiple times to specify multiple paths, with the order determining the manual page search order. <p>Each path is a tree containing subdirectories whose names consist of the strings ‘man’ and/or ‘cat’ followed by the names of sections, usually single digits. The former are supposed to contain unformatted manual pages in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and/or <a href="/docs/linux/man/7-man/">man</a>(7) format; file names should end with the name of the section preceded by a dot. The latter should contain preformatted manual pages; file names should end with ‘<code>.0</code>’.</p> <p>Creating a mandoc.db(5) database with <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8) in each directory configured with <code>manpath</code> is recommended and necessary for <a href="/docs/linux/man/1-apropos/">apropos</a>(1) to work, and also for <a href="/docs/linux/man/1-man/">man</a>(1) on operating systems like OpenBSD that install each manual page with only one file name in the file system, even if it documents multiple utilities or functions.</p> </dd> 
<dt><code>output</code> <var>option</var> [<var>value</var>]</dt> 
<dd>Configure the default value of an output option. These directives are overridden by the <code>-O</code> command line options of the same names. For details, see the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) manual.  <table> <tr> <td><var>option</var></td> <td><var>value</var></td> <td>used by <code>-T</code></td> <td>purpose</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td><code>fragment</code></td> <td>none</td> <td><code>html</code></td> <td>print only body</td> </tr> <tr> <td><code>includes</code></td> <td>string</td> <td><code>html</code></td> <td>path to header files</td> </tr> <tr> <td><code>indent</code></td> <td>integer</td> <td><code>ascii</code>, <code>utf8</code></td> <td>left margin</td> </tr> <tr> <td><code>man</code></td> <td>string</td> <td><code>html</code></td> <td>path for Xr links</td> </tr> <tr> <td><code>paper</code></td> <td>string</td> <td><code>ps</code>, <code>pdf</code></td> <td>paper size</td> </tr> <tr> <td><code>style</code></td> <td>string</td> <td><code>html</code></td> <td>CSS file</td> </tr> <tr> <td><code>toc</code></td> <td>none</td> <td><code>html</code></td> <td>print table of contents</td> </tr> <tr> <td><code>width</code></td> <td>integer</td> <td><code>ascii</code>, <code>utf8</code></td> <td>right margin</td> </tr> </table> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/man.conf</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following configuration file reproduces the defaults: installing it is equivalent to not having a <code>man.conf</code> file at all.</p> <pre>manpath /usr/share/man
manpath /usr/X11R6/man
manpath /usr/local/man</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apropos/">apropos</a>(1), <a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8)</p> <h2>HISTORY</h2>
<p>A relatively complicated <code>man.conf</code> file format first appeared in 4.3BSD-Reno. For OpenBSD 5.8, it was redesigned from scratch, aiming for simplicity.</p> <h2>AUTHORS</h2>
<p>Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;</p>
