---

title: "pmall(1)"
name: "pmall"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmall/"
description: "pmall – show all installed versions and descs"
---

<p>pmall – show all installed versions and descs</p> <h2>SYNOPSIS</h2>
<pre><code>    pmall [-d] [-w] [-a] [-s]</code></pre><p>pmall - show all installed versions and descs</p><h2>DESCRIPTION</h2>
<p>This program runs through all your installed modules and tells you what they're for and what version number they are at.</p>
<p>The following options are honored:</p>
<dl> 
<dt>-v</dt> 
<dd>give debug info</dd> 
<dt>-w</dt> 
<dd>warn about missing descriptions on modules</dd> 
<dt>-a</dt> 
<dd>include relative paths</dd> 
<dt>-s</dt> 
<dd>sort output within each directory</dd>
</dl> <h2>HISTORICAL NOTE</h2>
<p>This program used to be called <i>pmdesc</i> and is included in <i>The Perl</i> <i>Cookbook</i> under that name. However, that name has been usurped by a simpler program.</p>
<p>For example, to find the versions of what is in your site-specific directory, the simpler <i>pmdesc</i> might be preferred:</p>

<pre>    $ pmdesc `pminst -s | perl -lane 'print $F[1] if $F[0] =~ /site/'`
    XML::Parser::Expat (2.19) - Lowlevel access to James Clark's expat XML parser
    XML::Parser (2.19) - A perl module for parsing XML documents
</pre> <h2>KNOWN BUGS</h2>
<p>This program takes a long time to run.</p>
<p>Some modules don't work right (CPAN.pm, ExtUtils) because of noisy things they do at compile time or poor formatting of the pod.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdesc/">pmdesc</a></b>(1) <b><a href="/docs/linux/man/1-pmvers/">pmvers</a></b>(1)</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
