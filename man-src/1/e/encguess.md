---

title: "encguess(1)"
name: "encguess"
section: "1"
letter: "e"
url: "/docs/linux/man/1-encguess/"
description: "encguess – guess character encodings of files"
---

<p>encguess – guess character encodings of files</p> <h2>VERSION</h2>
<p>$Id: encguess,v 0.4 2023/11/10 01:10:50 dankogai Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  encguess [switches] filename...</code></pre><h3>SWITCHES</h3><dl> 
<dt>-h</dt> 
<dd>show this message and exit.</dd> 
<dt>-s</dt> 
<dd>specify a list of &quot;suspect encoding types&quot; to test, separated by either &quot;:&quot; or &quot;,&quot;</dd> 
<dt>-S</dt> 
<dd>output a list of all acceptable encoding types that can be used with the -s param</dd> 
<dt>-u</dt> 
<dd>suppress display of unidentified types</dd>
</dl><h3>EXAMPLES:</h3><ul> <li>Guess encoding of a file named &quot;test.txt&quot;, using only the default suspect types.  <pre>   encguess test.txt
    </pre> </li> <li>Guess the encoding type of a file named &quot;test.txt&quot;, using the suspect types &quot;euc-jp,shiftjis,7bit-jis&quot;.  <pre>   encguess -s euc-jp,shiftjis,7bit-jis test.txt
   encguess -s euc-jp:shiftjis:7bit-jis test.txt
    </pre> </li> <li>Guess the encoding type of several files, do not display results for unidentified files.  <pre>   encguess -us euc-jp,shiftjis,7bit-jis test*.txt
    </pre> </li>
</ul><h2>DESCRIPTION</h2>
<p>The encoding identification is done by checking one encoding type at a time until all but the right type are eliminated. The set of encoding types to try is defined by the -s parameter and defaults to ascii, utf8 and UTF-16/32 with BOM. This can be overridden by passing one or more encoding types via the -s parameter. If you need to pass in multiple suspect encoding types, use a quoted string with the a space separating each value.</p> <h2>SEE ALSO</h2>
<p>Encode::Guess, Encode::Detect</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 Michael LaGrasta and Dan Kogai.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License (2.0). You may obtain a copy of the full license at:</p>
<p>&lt;http://www.perlfoundation.org/artistic_license_2_0&gt;</p>
