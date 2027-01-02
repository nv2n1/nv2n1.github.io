---
title: "tsv2tmx(1)"
name: "tsv2tmx"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsv2tmx/"
description: "tsv2tmx – Create a TMX from a TSV file"
---

<p>tsv2tmx – Create a TMX from a TSV file</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<p>tsv2tmx [options] file.tsv ...</p><pre><code> Options:
   --help            brief help message
   --man             full documentation
   --verbose | -v    activated verbose mode
   --sl=EN --tl=PT   describe source and target language names
   --header          treat first line as a heading
   --columns=1,2     specify which columns to extract
   --fs='::'         set field separator. (separated by '::')</code></pre><h2>DESCRIPTION</h2>
<p>Useful to create translation memories from TSV files, that can be easily exported from spreadsheets or other applications.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--verbose</b> | <b>-v</b></dt> 
<dd>Activates the verbose mode.</dd> 
<dt><b>--sl</b> | <b>--tl</b></dt> 
<dd>Use these options to specify the names for the source and target languages.</dd> 
<dt><b>--header</b></dt> 
<dd>By default this switch is on, and it means that the TSV file includes a first line with a heading. If no source or target language names are specified, the first line will be used to guess them.</dd> 
<dt><b>--columns=1,2</b></dt> 
<dd>Specify which columns should be extracted. Needs to be a pair of integers, separated by a comma. Columns indexes start at 0. Default to &quot;0,1&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::TMX</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
