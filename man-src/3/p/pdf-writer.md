---
title: "PDF::Writer(3)"
name: "pdf-writer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-writer/"
description: "PDF::Writer – PDF writer abstraction layer"
---

<p>PDF::Writer – PDF writer abstraction layer</p> <h2>VERSION</h2>
<p>This document describes version 0.05 of PDF::Writer, released Oct 25, 2005.</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDF::Writer;
  # Or, to explicitly specify a back-end ...
  use PDF::Writer 'pdflib';
  use PDF::Writer 'pdfapi2';
  use PDF::Writer 'mock';
  my $writer = PDF::Writer-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This is a generalized API that allows a module that generates PDFs to transparently target multiple backends without changing its code. The currently supported backends are:</p>
<ul> <li>PDF::API2 <p>Available from CPAN</p> </li> <li>PDFlib (versions 3+) <p>Available from &quot;/www.pdflib.com&quot; in http;. There is both a pay and free version. PDF::Writer will work with both, within their limitations. Please see the appropriate documentation for details.</p> </li> <li>Mock <p>This allows modules that target PDF::Writer to write their tests against a mock interface. Please see PDF::Writer::mock for more information.</p> </li>
</ul>
<p>If both PDF::API2 and pdflib_pl are available, PDF::API2 is preferred. If neither is available, a run-time exception will be thrown. You must explicitly load the PDF::Writer::mock driver, if you wish to use it.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd><b></b><b>new()</b><b></b> <p>This acts as a factory, loading the appropriate PDF::Writer driver.</p> </dd>
</dl> <h2>CODE COVERAGE</h2>
<p>We use Devel::Cover to test the code coverage of our tests. Below is the Devel::Cover report on this module's test suite.</p> <h2>AUTHORS</h2>
<p>Originally written by:</p>
<p>Autrijus Tang &lt;autrijus@autrijus.org&gt;</p>
<p>Currently maintained by:</p>
<p>Rob Kinyon &lt;rob.kinyon@iinteractive.com&gt;</p>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p>
<p>Thanks to Infinity Interactive for generously donating our time.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, 2005 by Autrijus Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
