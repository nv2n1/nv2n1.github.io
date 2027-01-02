---
title: "enber(1)"
name: "enber"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enber/"
description: "enber – Convert the unber XML output back into BER"
---

<p>enber – Convert the unber XML output back into BER</p> <h2>SYNOPSIS</h2>
<pre><code>enber [-n] [-] [input-filenames...]</code></pre><h2>DESCRIPTION</h2>
<p>enber converts the XML-formatted files produced by unber(1) back into the BER format. A single dash denotes the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n</dt> 
<dd>Disable input validation. By default, enber performs some basic validity checks against XML input.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Decode a BER sequence and immediately encode it back</p> <p>unber <b>-p</b> <i>filename.ber</i> | enber <b>-</b> &gt; <i>reconstructed.ber</i></p> <h2>FOOTNOTES</h2>
<p>This program does not attempt to perform full-fledged XML parsing. It is merely compatible with unber(1)’s output. In particular, the XML style comments are not supported. A hash “<b>#</b>” or two dashes “<b>–</b>” following a whitespace is treated as a beginning of a comment line, which is ignored completely. Empty lines are ignored as well.</p>
<p>The following example enber(1) input demonstrates the use of comments:</p>
<p>&lt;C O=“0” T=“[1]” TL=“2” V=“2”&gt;</p>
<p>    &lt;I O=“2” T=“[1]” TL=“2” V=“Indefinite”&gt;</p>
<p>    <b>–</b> &lt;/I O=“4” T=“[UNIVERSAL 0]” L=“4”&gt;</p>
<p>    <b>#</b> Do not terminate:</p>
<p>    <b>#</b> the absence of end-of-content octets is intentional!</p>
<p>&lt;/C O=“6” T=“[1]” L=“6”&gt;</p> <h2>SEE ALSO</h2>
<p>unber(1), asn1c(1).</p> <h2>AUTHORS</h2>
<p>Lev Walkin <a href="mailto:vlm@lionet.info">vlm@lionet.info</a>.</p>
