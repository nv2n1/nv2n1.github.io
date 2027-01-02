---
title: "uni2beta(1)"
name: "uni2beta"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uni2beta/"
description: "uni2beta – Convert a polytonic Greek document from UTF-8 Unicode to Beta Code"
---

<p>uni2beta – Convert a polytonic Greek document from UTF-8 Unicode to Beta Code</p> <h2>SYNOPSIS</h2>
<pre><code>uni2beta [{-l|-u}] [-i input_file.beta] [-o output_file.utf8]</code></pre><h2>DESCRIPTION</h2>
<p><b>uni2beta</b>(1) reads a document encoded using Unicode and converts it to Beta Code. Beta Code is an ASCII-only encoding scheme most commonly used for digital representation of polytonic Greek.</p>
<p>Beta Code has become a widely-adopted standard for encoding classical Greek. It was developed by David Packard in the 1970s and adopted by the Thesaurus Linguae Graecae (TLG) Project at the University of California, Irvine shortly thereafter. This encoding was later adopted by the Perseus Project in the 1980s (originally at Harvard University, now at Tufts University) and by many other collections of classical and Koine Greek. Today, the TLG corpus alone contains over 100 million words from classical to Byzantine Greek.</p>
<p>The TLG uses uppercase Latin letters for encoding; the Perseus Project uses lowercase. <b>uni2beta</b>(1) defaults to lowercase output. This can be overridden with the `-u' (generate uppercase) option.</p>
<p>Many classicists who use Beta Code have been actively involved in The Unicode Standard, with evolving recommendations for mapping between Beta Code and Unicode. <b>uni2beta</b>(1) provides a capability for GNU/Linux users who wish to convert Unicode texts to Beta Code.</p>
<p>Any encountered UTF-8 Unicode Byte Order Mark (BOM), U+FFFE, is ignored.</p>
<p>Note: Thesaurus Linguae Graecae and TLG are registered trademarks of the University of California.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l</dt> 
<dd>Create Beta Code output file using lowercase Latin letters. This is the convention that the Perseus Project uses. This is the default.</dd> 
<dt>-u</dt> 
<dd>Create Beta Code output file using uppercase Latin letters. This is the convention that the TLG Project uses.</dd> 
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

<p>uni2beta -i <i>my_input_file.utf8</i> -o <i>my_output_file.beta</i></p> <h2>FILES</h2>
<p>Polytonic Greek files in UTF-8 Unicode.</p> <h2>SEE ALSO</h2>
<p><b>unibetaprep</b>(1), <b>beta2uni</b>(1), <b>libunibetacode</b>(3), <b>unibetacode</b>(5)</p> <h2>AUTHOR</h2>
<p><b>uni2beta</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>uni2beta</b> is Copyright © 2018, 2019, 2020 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
