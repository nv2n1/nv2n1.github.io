---
title: "XML::TMX::FromPO(3)"
name: "xml-tmx-frompo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-tmx-frompo/"
description: "XML::TMX::FromPO – Generates a TMX file from a group of PO files"
---

<p>XML::TMX::FromPO – Generates a TMX file from a group of PO files</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code>   use XML::TMX::FromPO;
   my $conv = new XML::TMX::FromPO(OUTPUT =&gt; '%f.tmx');</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to generate TMX files from a group of PO files.</p> <h2>METHODS</h2>
<p>The following methods are available:</p> <h3>new</h3>
<pre>  $tmx = new XML::TMX::FromPO();
</pre>
<p>Creates a new XML::TMX::FromPO object. Please check the COMMON CONFIGURATION section for details on the options.</p> <h3>rec_get_po</h3>
<p>TODO: Document method</p> <h3>parse_dir</h3>
<p>TODO: Document method</p> <h3>create_tmx</h3>
<p>TODO: Document function</p> <h3>clean_tmx</h3>
<p>TODO: Document method</p> <h2>COMMON CONFIGURATION</h2>
<p>These configuration options can be passed to all methods in the module:</p>
<dl> 
<dt>LANG =&gt; 'list'</dt> 
<dd>A case insensitive list of regular expression separated by whitespaces that matches the code of the languages that are to be processed. Defaults to all.</dd> 
<dt>CONVERT =&gt; 'iconv -f %t -t utf8 &lt; %f'</dt> 
<dd>A string that contains the command to convert a file (%f) from some charset (%t) to Unicode. If none is specified, the module tries to use <b><a href="/docs/linux/man/1-recode/">recode</a></b>(1), if it fails then the module defaults to <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt>OUTPUT =&gt; 'x.tmx'</dt> 
<dd>The name of the output file. If none is specified it defaults to the standard output.</dd> 
<dt>DEBUG =&gt; 1</dt> 
<dd>Activate debugging information. Defaults to 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>XML::TMX::Writer</b>(3), <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/1-recode/">recode</a></b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1)</p> <h2>CONTRIBUTORS</h2>
<p>Paulo Jorge Jesus Silva, &lt;paulojjs@bragatel.pt&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
