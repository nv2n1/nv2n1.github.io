---
title: "euktoeps(1)"
name: "euktoeps"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euktoeps/"
description: "euktoeps – Eukleides to Encapsulated PostScript converter"
---

<p>euktoeps – Eukleides to Encapsulated PostScript converter</p> <h2>SYNOPSIS</h2>
<pre><code>euktoeps [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Eukleides is a computer language devoted to elementary plane geometry. It aims to be a fairly comprehensive system to create geometric figures, either static or dynamic. It allows one to handle geometric types of data like points, vectors, lines, circles, or conics.</p>
<p>The <b>euktoeps</b> script is useful to convert Eukleides scripts into Encapsulated PostScript figures. It runs the <b>euktopst</b>(1) interpreter, then adds appropriate preamble and ending to the resulting code, last runs <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) and <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). Hence, it is an alternative to the <b>eukleides</b>(1) program when mathematics typesetting is required.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--include</b>=<i>STRING</i></dt> 
<dd>Include LaTeX directives in preamble.</dd> 
<dt><b>-l</b>, <b>--locale</b>[=<i>LANG</i>]</dt> 
<dd>Use localized keywords. With no argument given, the current locale is set to the value of the LANG environment variable. Otherwise <i>LANG</i> has to be a valid locale identifier, e.g. 'fr_FR' or 'fr_FR.utf8', depending on the default charmap. This feature may be disabled.</dd> 
<dt><b>-#</b>, <b>--interactive</b>=<i>STRING</i></dt> 
<dd>Modify interactive variables.</dd> 
<dt><b>-d</b>, <b>--data</b>=<i>DATAFILE</i></dt> 
<dd>Use <i>DATAFILE</i> for input. This option is essential when using input functions, since <b>euktopst</b>(1) is run in batch mode.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print immediate help and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Christian Obrecht &lt;obrecht <i>at</i> eukleides <i>dot</i> org&gt;.</p> <h2>SEE ALSO</h2>
<p>Eukleides info pages for full documentation. <br/> <b>eukleides</b>(1), <b>euktopst</b>(1), <b>euktotex</b>(1), <b>euktopdf</b>(1).</p>
