---
title: "euktopst(1)"
name: "euktopst"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euktopst/"
description: "euktopst – Eukleides interpreter to PSTricks"
---

<p>euktopst – Eukleides interpreter to PSTricks</p> <h2>SYNOPSIS</h2>
<pre><code>euktopst [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Eukleides is a computer language devoted to elementary plane geometry. It aims to be a fairly comprehensive system to create geometric figures, either static or dynamic. It allows one to handle geometric types of data like points, vectors, lines, circles, or conics.</p>
<p>The <b>euktopst</b> program interprets Eukleides scripts into PSTricks figures. This program is mainly used by the scripts <b>euktoeps</b>(1), <b>euktotex</b>(1), and <b>euktopdf</b>(1) which then run <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) and other utilities to produce various types of output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--locale</b>[=<i>LANG</i>]</dt> 
<dd>Use localized keywords. With no argument given, the current locale is set to the value of the LANG environment variable. Otherwise <i>LANG</i> has to be a valid locale identifier, e.g. 'fr_FR' or 'fr_FR.utf8', depending on the default charmap. This feature may be disabled.</dd> 
<dt><b>-o</b>, <b>--output</b>[=<i>OUTPUTFILE</i>]</dt> 
<dd>Set an output file name. With no argument given, the output stream is set to standard output.</dd> 
<dt><b>-#</b>, <b>--interactive</b>=<i>STRING</i></dt> 
<dd>Modify interactive variables.</dd> 
<dt><b>-a</b>, <b>--animate</b>=<i>STRING</i></dt> 
<dd>Animate interactive script.</dd> 
<dt><b>-b</b>, <b>--batchmode</b>[=<i>DATAFILE</i>]</dt> 
<dd>Don't stop for input. If given, use <i>DATAFILE</i> instead of standard input.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print immediate help and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Christian Obrecht &lt;obrecht <i>at</i> eukleides <i>dot</i> org&gt;.</p> <h2>SEE ALSO</h2>
<p>Eukleides info pages for full documentation. <br/> <b>eukleides</b>(1), <b>euktoeps</b>(1), <b>euktotex</b>(1), <b>euktopdf</b>(1).</p>
