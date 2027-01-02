---
title: "unibetaprep(1)"
name: "unibetaprep"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unibetaprep/"
description: "unibetaprep – Pre-process Beta Code files for beta2uni(1)"
---

<p>unibetaprep – Pre-process Beta Code files for <b>beta2uni</b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>unibetaprep [-i input_file.pre] [-o output_file.beta]</code></pre><h2>DESCRIPTION</h2>
<p><b>unibetaprep</b>(1) reads a document encoded using Beta Code that may contain special character codes from the full Beta Code of the Thesaurus Linguae Graecae (TLG) specification, and converts it to a Beta Code file that has those special characters converted to Unicode escape sequences. This departs from the traditional encoding of those special characters in favor of Unicode code point assignments.</p>
<p>Beta Code is an ASCII-only encoding scheme most commonly used for digital representation of polytonic Greek.</p>
<p>Beta Code has become a widely-adopted standard for encoding classical Greek. It was developed by David Packard in the 1970s and adopted by the Thesaurus Linguae Graecae (TLG) Project at the University of California, Irvine shortly thereafter. This encoding was later adopted by the Perseus Project in the 1980s (originally at Harvard University, now at Tufts University) and by many other collections of classical and Koine Greek. Today, the TLG corpus alone contains over 100 million words from classical to Byzantine Greek.</p>
<p>The TLG uses uppercase Latin letters; the Perseus Project uses lowercase. <b>unibetaprep</b>(1) will accept either.</p>
<p>Many classicists who use Beta Code have been actively involved in The Unicode Standard, with evolving recommendations for mapping between Beta Code and Unicode. <b>unibetaprep</b>(1) provides a capability for GNU/Linux users who wish to convert Beta Code texts to Unicode.</p>
<p>The most notable range of special characters in the TLG specification is the complete range of Byzantine Musical Symbols, in the Unicode range U+1D000 through U+1D0FF, inclusive. This range corresponds to the TLG special character encodings &quot;#2000&quot; through &quot;#2245&quot;, respectively. If a character sequence in the TLG Beta Code specification corresponds to a Unicode glyph or glyph combination, <b>unibetaprep</b> should handle the translation correctly.</p>
<p>Most of these Beta Code sequences consist of a &quot;#&quot;, &quot;%&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;[&quot;, or &quot;]&quot; character followed by one or more decimal digits. Sequences corresponding to idiosyncratic Beta Code glyphs are not translated to Unicode. The Beta Code quotation mark sequences &quot;1, &quot;2, &quot;4, and &quot;5 are converted to represent Unicode code points U+201E, U+201C, U+201A, and U+201B, respectively. For other special code sequences, consult the <i>TLG Beta Code Quick Reference Guide,</i> or examine the flex program source in file unibetaprep.l.</p>
<p>The output of <b>unibetaprep</b> is designed to provide the input to <b>beta2uni</b>(1), which then produces UTF-8 Unicode output.</p>
<p>Note: Thesaurus Linguae Graecae and TLG are registered trademarks of the University of California.</p> <h2>OPTIONS</h2>
<dl> 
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

<p>unibetaprep -i <i>my_input_file.pre</i> -o <i>my_output_file.beta</i></p>
<p>The output file, <i>my_output_file.beta,</i> can then be used as input for <b>beta2uni</b>(1) for conversion into a UTF-8 Unicode document.</p> <h2>FILES</h2>
<p>ASCII text files using Beta Code to encode polytonic Greek.</p> <h2>SEE ALSO</h2>
<p><b>beta2uni</b>(1), <b>uni2beta</b>(1), <b>libunibetacode</b>(3), <b>unibetacode</b>(5)</p> <h2>AUTHOR</h2>
<p><b>unibetaprep</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unibetaprep</b> is Copyright © 2018, 2019, 2020 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
