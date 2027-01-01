---
title: "soundex(3)"
name: "soundex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundex/"
description: "soundex – Soundex"
---

<p>soundex – Soundex</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require soundex ?1.1?</p><p>::soundex::knuth string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides soundex algorithms which allow the comparison of words based on their phonetic likeness.</p>
<p>Currently only an algorithm by Knuth is provided, which is tuned to english names and words.</p>
<dl> 
<dt><b>::soundex::knuth</b> <i>string</i></dt> 
<dd>Computes the soundex code of the input <i>string</i> using Knuth's algorithm and returns it as the result of the command.</dd>
</dl> <h2>EXAMPLES</h2> <pre>    % ::soundex::knuth Knuth
    K530
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>soundex</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>knuth, soundex, text comparison, text likeness</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) ????, Algorithm: Donald E. Knuth
Copyright (c) 2003, Documentation: Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 1998, Tcl port: Evan Rempel &lt;erempel@uvic.ca&gt;
</pre>
