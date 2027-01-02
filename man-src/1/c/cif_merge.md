---
title: "cif_merge(1)"
name: "cif_merge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_merge/"
description: "cif_merge – merge data values in identical data blocks of multiple CIFs. Unique data items are combined into a single data block of the output CIF; data items with equivalent values are silently merged into one. When..."
---

<p>cif_merge – merge data values in identical data blocks of multiple CIFs. Unique data items are combined into a single data block of the output CIF; data items with equivalent values are silently merged into one. When a value differs for the same data item and the same data block in two files, a warning (error) is issued.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_merge --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Merge data values in identical data blocks of multiple CIFs. Unique data items are combined into a single data block of the output CIF; data items with equivalent values are silently merged into one. When a value differs for the same data item and the same data block in two files, a warning (error) is issued.</p>
 <h2>OPTIONS</h2>
<p>--override-all <br/> Override all data items in the recipient CIF.</p>
<p>--dont-override-all <br/> Do not override all data items in the recipient CIF <br/> (default).</p>

<p>--override-tags _tag1,_tag2 <br/> Replace the values of the provided data items <br/> (_tag1 and _tag2 in this example) with the new ones <br/> instead of keeping the old values.</p>

<p>--merge-tags _tag1,_tag2 <br/> Merge the values of the provided data items <br/> (_tag1 and _tag2 in this example).</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_merge bugs using e-mail: cod-bugs@ibt.lt</p>
