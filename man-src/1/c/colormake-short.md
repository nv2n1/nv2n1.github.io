---
title: "colormake-short(1)"
name: "colormake-short"
section: "1"
letter: "c"
url: "/docs/linux/man/1-colormake-short/"
description: "colormake – color wrapper for make(1)"
---

<p>colormake – color wrapper for <a href="/docs/linux/man/1-make/">make</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>colormake [ --short ] ...</code></pre><h2>DESCRIPTION</h2>
<p>colormake acts as a wrapper around <a href="/docs/linux/man/1-make/">make</a>(1) to ease reading the output by colorizing it.</p> <h2>OPTIONS</h2>
<p>The --short option instructs colormake to truncate lines so they do not wrap. All other options will be passed unmodified to <b><a href="/docs/linux/man/1-make/">make</a></b>(1).</p> <h2>USAGE</h2>
<p>To change a makefile to use colormake, you may change the path at the top which normally reads <b>#!/usr/bin/make</b> to <b>#!/usr/bin/colormake</b>.</p>
<p>Alternately, you may type <b>colormake</b> whenever you would normally type <b>make</b> when compiling programs.</p>
<p>Colormake is also available using the alternate names which enable piping through less (<b>clmake</b>), truncated output so lines do not wrap (<b>colormake-short</b>), or both (<b>clmake-short</b>).</p> <h2>FILES</h2>
<p>The configuration files are Perl scripts included by <b>colormake.pl</b>. The defaults values are (from <b>colormake.pl</b> itself):</p>
<pre># Some useful color codes, see end of file for more.
#
$col_black =        &quot;\033[30m&quot;;
$col_red =          &quot;\033[31m&quot;;
$col_green =        &quot;\033[32m&quot;;
$col_yellow =       &quot;\033[33m&quot;;
$col_blue =         &quot;\033[34m&quot;;
$col_magenta =      &quot;\033[35m&quot;;
$col_cyan =         &quot;\033[36m&quot;;
$col_ltgray =       &quot;\033[37m&quot;;
$col_norm =         &quot;\033[00m&quot;;
$col_background =   &quot;\033[07m&quot;;
$col_brighten =     &quot;\033[01m&quot;;
$col_underline =    &quot;\033[04m&quot;;
$col_blink =        &quot;\033[05m&quot;;
# Customize colors here...
#
$col_default =      $col_ltgray;
$col_gcc =          $col_magenta . $col_brighten;
$col_make =         $col_cyan;
$col_filename =     $col_yellow;
$col_linenum =      $col_cyan;
$col_trace =        $col_yellow;
$col_warning =      $col_green;
$tag_error =        &quot;&quot;;
$col_error =        $tag_error . $col_yellow . $col_brighten;
$error_highlight =  $col_brighten;</pre>
<p>For use with gnome-terminal I have the following configuration in my <i>$HOME/.colormakerc</i> file:</p>
<pre>$col_default =      $col_black;
$col_gcc =          $col_magenta;
$col_filename =     $col_blue;
$col_linenum =      $col_cyan;
$col_error =        $tag_error . $col_red . $col_brighten;</pre>
<dl> 
<dt><i>/usr/share/colormake/colormake.rc</i></dt> 
<dd>System-wide configuration file for colormake.</dd> 
<dt><i>$HOME/.colormakerc</i></dt> 
<dd>Personal configuration file for colormake.</dd>
</dl> <h2>HISTORY</h2>
<p>/usr/bin/colormake was formerly named /usr/bin/cmake but had to be renamed because of a name clash.</p> <h2>AUTHORS</h2>
<p>Bjarni R. Einarsson is the author of colormake.</p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>This manual page was written by Joe Wreschnig &lt;piman@sacredchao.net&gt; and updated by Ludovic Rousseau &lt;rousseau@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-make/">make</a></b>(1), <b>clmake</b>(1)</p>
