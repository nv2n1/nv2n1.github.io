---
title: "apertium-desmediawiki(1)"
name: "apertium-desmediawiki"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-desmediawiki/"
description: "apertium-desmediawiki – MediaWiki format processor for Apertium"
---

<p><code>apertium-desmediawiki</code> – MediaWiki format processor for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-desmediawiki</code></td> <td>[<var>input_file</var> [<var>output_file</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-desmediawiki</code> is a processor for mediawiki XML dumps (i.e., those produced using Special:Export). Data should be passed through this processor before being piped to lt-proc(1). The program takes input in the form of a text file and produces output suitable for processing with lt-proc(1). Format information (newlines, tabs, etc.) is enclosed in brackets so that lt-proc(1) treats it as whitespace between words.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this help.</dd>
</dl> <h2>EXAMPLES</h2>
<p>You could write the following to show how the word “gener” is analysed:</p>
<p><code>echo &quot;gener&quot; | apertium-destxt | lt-proc ca-es.automorf.bin</code></p> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-deshtml(1), apertium-desrtf(1), apertium-destxt(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Complicated links – [[page|alternative text]], [[link]]s, etc. are not supported.</p>
<p>The mediawiki parser has special support for mixing apostrophes and apostrophes as formatting. This is not supported either.</p>
