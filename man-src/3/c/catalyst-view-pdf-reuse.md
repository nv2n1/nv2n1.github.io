---
title: "Catalyst::View::PDF::Reuse(3)"
name: "catalyst-view-pdf-reuse"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-pdf-reuse/"
description: "Catalyst::View::PDF::Reuse – Create PDF files from Catalyst using Template Toolkit templates"
---

<p>Catalyst::View::PDF::Reuse – Create PDF files from Catalyst using Template Toolkit templates</p> <h2>SYNOPSIS</h2>
<p>Create a PDF::Reuse view:</p><pre><code> script/myapp_create.pl view PDF::Reuse PDF::Reuse</code></pre><p>In MyApp.pm, add a configuration item for the template include path:</p><pre><code> __PACKAGE__-&gt;config('View::PDF::Reuse' =&gt; {
   INCLUDE_PATH =&gt; __PACKAGE__-&gt;path_to('root','templates')
 });</code></pre><p>In your controller:</p><pre><code> $c-&gt;stash-&gt;{pdf_template} = 'hello_pdf.tt';
 $c-&gt;forward('View::PDF::Reuse');</code></pre><p>In root/templates/hello_pdf.tt:</p><pre><code> [% pdf.prFont('Helvetica-Bold') %]
 [% pdf.prFontSize(20) %]
 [% pdf.prText(100,100,'Hello, World!') %]</code></pre><h2>DESCRIPTION</h2>
<p>Catalyst::View::PDF::Reuse provides the facility to generate PDF files from a Catalyst application by embedding PDF::Reuse commands within a Template Toolkit template.</p> <h3>Template Syntax</h3>
<p>Within your template you will have access to a &quot;pdf&quot; object which has methods corresponding to all of PDF::Reuse's functions.</p>
<p>For example, to print the text <i>Hello, World</i> at PDF coordinates 100,100, use the following directive in your template:</p>

<pre> [% pdf.prText(100,100,'Hello, World') %]
</pre>
<p>Data held in the stash can be printed as follows:</p>

<pre> $c-&gt;stash-&gt;{list} = ['one', 'two', 'three', 'four'];
 [% y = 500 %]
 [% FOREACH item IN list %]
   [% pdf.prText(100,y,item) %]
   [% y = y - 13 %]
 [% END %]
</pre>
<p>Formatting can be defined using the Template Toolkit format plugin:</p>

<pre> [% USE format %]
 [% currency = format('£%.2f') %]
 [% pdf.prText(100,100,currency(10)) %]
</pre> <h3>Using existing PDF documents</h3>
<p>The key benefit of PDF::Reuse is the ability to load an existing PDF file and use this as the basis for a new document.</p>
<p>For example, to produce receipts or shipping labels you could create a blank receipt in Microsoft Word, convert this to PDF, then use PDF::Reuse to add in details such as the order number and customer address.</p>

<pre> [% pdf.prForm('customer_receipt.pdf') %]
 [% pdf.prText(123,643,order.number) %]
 [% pdf.prText(299,643,order.date) %]
</pre>
<p>Note that the PDF document loaded by &quot;pdf.prForm&quot; must be in the same directory as your Template Toolkit template.</p> <h2>FUNCTIONS</h2> <h3>process</h3>
<p>Render the PDF file, places the contents in &quot;$c-&gt;response-&gt;body&quot; and sets appropriate HTTP headers.</p>
<p>You should normally not need to use this method directly, instead forward to the PDF::Reuse view from your controller:</p>

<pre> $c-&gt;forward('View::PDF::Reuse');
</pre>
<p>The filename and content disposition (inline or attachment) can be controlled by putting the following values in the stash:</p>

<pre> $c-&gt;stash-&gt;{pdf_disposition} = 'attachment';  # Default is 'inline'
 $c-&gt;stash-&gt;{pdf_filename}    = 'myfile.pdf';
</pre>
<p>If the PDF filename is not specified, it will be set to the last component of the URL path, appended with '.pdf'. For example, with a URL of &lt;http://localhost/view/order/pdf/1234&gt; the PDF filename would be set to <i>1234.pdf</i>.</p> <h3>render_pdf</h3>
<p>Renders the PDF file and returns the raw PDF data.</p>
<p>If you need to capture the PDF data, e.g. to store in a database or for emailing, call &quot;render_pdf&quot; as follows:</p>

<pre> my $pdf = $c-&gt;view(&quot;PDF::Reuse&quot;)-&gt;render_pdf($c);
</pre> <h2>AUTHOR</h2>
<p>Jon Allen, jj@jonallen.info</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-catalyst-view-pdf-reuse at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Catalyst-View-PDF-Reuse&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre> perldoc Catalyst::View::PDF::Reuse
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Catalyst-View-PDF-Reuse&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Catalyst-View-PDF-Reuse&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Catalyst-View-PDF-Reuse&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Catalyst-View-PDF-Reuse&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>PDF::Reuse</p>
<p>Penny's Arcade Open Source - &lt;http://www.pennysarcade.co.uk/opensource&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009 Penny's Arcade Limited</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 73:</dt> 
<dd>Non-ASCII character seen before =encoding in 'format('£%.2f')'. Assuming UTF-8</dd>
</dl>
