---
title: "pod2docbook(1)"
name: "pod2docbook"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2docbook/"
description: "pod2docbook – Convert POD data to DocBook SGML"
---

<p>pod2docbook – Convert POD data to DocBook SGML</p> <h2>SYNOPSIS</h2>
<pre><code>pod2docbook [--help] [--doctype=article|chapter|section|refentry] [--title=title] [--spaces=# spaces per indent level] [--fix-double-quotes] [--no-header] [--base-id=idstring] [infile [outfile]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pod2docbook</b> converts files from pod format (see perlpod) to DocBook 4.2 SGML (see &lt;http://www.docbook.org/&gt;). The program itself is merely a driver for the Pod::2::DocBook class; if you're interested in details of pod-to-SGML translation see Pod::2::DocBook.</p> <h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt>[<b>--help</b>]</dt> 
<dd>Print usage and exit.</dd> 
<dt>[<b>--doctype</b>=<b>article</b>|<b>chapter</b>|<b>section</b>|<b>refentry</b>]</dt> 
<dd>Specifies the document type for the output file; the default is <b>section</b>.</dd> 
<dt>[<b>--title</b>=<i>title</i>]</dt> 
<dd>Specifies the document title. The default is <i>infile</i>, if it is supplied, or empty string otherwise.</dd> 
<dt>[<b>--spaces</b>=<i># spaces per indent level</i>]</dt> 
<dd>Specifies the number of spaces per indent level in the SGML output; the default is 2.</dd> 
<dt>[<b>--fix-double-quotes</b>]</dt> 
<dd>Replace pairs of double quotes in regular paragraphs with &lt;quote&gt; and &lt;/quote&gt; (see Pod::2::DocBook for details).</dd> 
<dt>[<b>--no-header</b>]</dt> 
<dd>Omit the DOCTYPE line from the output.</dd> 
<dt><i>infile</i></dt> 
<dd>The name of the file from which to read pod source; if not supplied, STDIN is used for input.</dd> 
<dt><i>outfile</i></dt> 
<dd>The name of the file to which to write SGML; if not supplied, STDOUT is used for output.</dd> 
<dt>[<b>--base-id</b>=<i>idstring</i>]</dt> 
<dd>The root element of the <b>--doctype</b> will have the <i>idstring</i> set for attribute <i>id</i>. The default is an input file name &quot;cleaned up&quot; to conform with XML restriction for characteds used in id strings. (SEE &lt;http://www.w3.org/TR/2000/REC-xml-20001006#NT-Name&gt;)</dd>
</dl> <h2>SEE ALSO</h2>
<p>pod2docbook, perlpod, Pod::DocBook, SVN repo - &lt;https://cle.sk/repos/pub/cpan/Pod-2-DocBook/&gt;, &lt;http://www.ohloh.net/projects/pod-2-docbook&gt;, <i>doc/</i> + <i>examples/pod2docbook-docbook/</i> for Pod::2::DocBook DocBook documentation</p>
<p>DocBook related links: &lt;http://www.docbook.org/&gt;, &lt;http://www.sagehill.net/docbookxsl/&gt;, &lt;http://developers.cogentrts.com/cogent/prepdoc/pd-axfrequentlyuseddocbooktags.html&gt;</p> <h2>AUTHOR</h2>
<p>Alligator Descartes &lt;descarte@symbolstone.org&gt; wrote a module called Pod::2::DocBook, which was later maintained by Jan Iven &lt;jan.iven@cern.ch&gt;. That module was based on the original pod2html by Tom Christiansen &lt;tchrist@mox.perl.com&gt;.</p>
<p>Nandu Shah &lt;nandu@zvolve.com&gt; wrote Pod::DocBook, which is unrelated to the previous module (even though they both perform the same function). (&lt;http://search.cpan.org/~nandu/Pod-DocBook-1.2/&gt;)</p>
<p>Jozef Kutej &lt;jkutej@cpan.org&gt; renamed the module to Pod::2::DocBook because Nandus version was buried in the CPAN archive as an &quot;UNAUTHORIZED RELEASE&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, Nandu Shah &lt;nandu@zvolve.com&gt;</p>
<p>Copyright 2008, Jozef Kutej &lt;jkutej@cpan.org&gt;</p>
<p>This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself</p>
