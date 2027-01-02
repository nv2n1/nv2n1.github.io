---
title: "fingerw(1)"
name: "fingerw"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fingerw/"
description: "fingerw – WWW::Finger command-line tool"
---

<p>fingerw – WWW::Finger command-line tool</p> <h2>SYNOPSIS</h2>
<p>fingerw [options] identifier</p><pre><code>  Options:
    --help, -h         this help message
    --format=F, -f F   output format
    --verbose, -v      increase verbosity</code></pre><p>The identifier should be an e-mail-like URI.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message and exits.</dd> 
<dt><b>--format</b></dt> 
<dd>Sets the output format. Currently supported are 'text' (a human readable plain text output - the default), 'vcard' (vCard 3.0), 'xml' (RDF/XML) and 'nt' (N-Triples); <p>The amount and type of data returned may vary depending on which format is chosen.</p> </dd> 
<dt><b>--verbose</b></dt> 
<dd>Shows debugging messages.</dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2009-2011 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
