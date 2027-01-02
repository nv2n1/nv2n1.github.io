---
title: "beta2uni(1)"
name: "beta2uni"
section: "1"
letter: "b"
url: "/docs/linux/man/1-beta2uni/"
description: "beta2uni – Convert a polytonic Greek document from Beta Code to UTF-8"
---

<p>beta2uni – Convert a polytonic Greek document from Beta Code to UTF-8</p> <h2>SYNOPSIS</h2>
<pre><code>beta2uni [-b] [-i input_file.utf8] [-o output_file.beta]</code></pre><h2>DESCRIPTION</h2>
<p><b>beta2uni</b>(1) reads a document encoded using Beta Code and converts it to UTF-8 Unicode. Beta Code is an ASCII-only encoding scheme most commonly used for digital representation of polytonic Greek.</p>
<p>Beta Code has become a widely-adopted standard for encoding classical Greek. It was developed by David Packard in the 1970s and adopted by the Thesaurus Linguae Graecae (TLG) Project at the University of California, Irvine shortly thereafter. This encoding was later adopted by the Perseus Project in the 1980s (originally at Harvard University, now at Tufts University) and by many other collections of classical and Koine Greek. Today, the TLG corpus alone contains over 100 million words from classical to Byzantine Greek.</p>
<p>The TLG uses uppercase Latin letters; the Perseus Project uses lowercase. <b>beta2uni</b>(1) will accept either.</p>
<p>Many classicists who use Beta Code have been actively involved in The Unicode Standard, with evolving recommendations for mapping between Beta Code and Unicode. <b>beta2uni</b>(1) provides a capability for GNU/Linux users who wish to convert Beta Code texts to Unicode.</p>
<p>Note: Thesaurus Linguae Graecae and TLG are registered trademarks of the University of California.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-b</dt> 
<dd>Begin the UTF-8 output file with the UTF-8 encoding of the Unicode Byte Order Mark, U+FFFE. This is <i>not</i> the default.</dd> 
<dt>-i</dt> 
<dd>Specify the input file. The default is STDIN.</dd> 
<dt>-o</dt> 
<dd>Specify the output file. The default is STDOUT.</dd> 
<dt>-v</dt> 
<dd>Print the program version and exit.</dd> 
<dt>--version</dt> 
<dd>Print the program version and exit.</dd>
</dl>
<p>Sample usage:</p>

<p>beta2uni -i <i>my_input_file.beta</i> -o <i>my_output_file.utf8</i></p> <h2>FILES</h2>
<p>ASCII text files using Beta Code to encode polytonic Greek.</p> <h2>SEE ALSO</h2>
<p><b>unibetaprep</b>(1), <b>uni2beta</b>(1), <b>libunibetacode</b>(3), <b>unibetacode</b>(5)</p> <h2>AUTHOR</h2>
<p><b>beta2uni</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>beta2uni</b> is Copyright © 2018, 2019, 2020 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
