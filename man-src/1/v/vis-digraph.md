---
title: "vis-digraph(1)"
name: "vis-digraph"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vis-digraph/"
description: "vis-digraph – print Unicode character using mnemonics"
---

<p><code>vis-digraph</code> – print Unicode character using mnemonics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vis-digraph</code></td> <td><var>digraph ...</var></td> </tr>
</table><table> <tr> <td><code>vis-digraph</code></td> <td><code>-</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vis-digraph</code> read a digraph from command line argument or standard input and print a corresponding Unicode character to standard output, encoded in current locale.</p>
<dl> 
<dt><var>digraph</var></dt> 
<dd>A set of two (or more) characters that get replaced by a single Unicode character.</dd> 
<dt><code>-</code></dt> 
<dd>Read digraph from standard input.</dd>
</dl>
<p>Without argument, <code>vis-digraph</code> displays all available digraphs along with a description.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LC_CTYPE</code></dt> 
<dd>Locale definition, setting the encoding format of the Unicode character printed out. See <a href="/docs/linux/man/1-locale/">locale</a>(1) for more information.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Digraph correctly read recognised and printed out.</dd> 
<dt>1</dt> 
<dd>Digraph not recognised.</dd> 
<dt>2</dt> 
<dd>Digraph is the beginning of an existing digraph, but does not correspond to a full digraph.</dd> 
<dt>3</dt> 
<dd>An error occurred and digraph could not be read or printed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-locale/">locale</a>(1), vis(1)</p> <h2>STANDARDS</h2>
<p><code>vis-digraph</code> follows the digraph format from <a href="http://tools.ietf.org/rfc/rfc1345.txt">RFC 1345</a></p>
