---
title: "PDF::FromHTML::Template(3)"
name: "pdf-fromhtml-template"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template/"
description: "PDF::FromHTML::Template – PDF::FromHTML::Template"
---

<p>PDF::FromHTML::Template – PDF::FromHTML::Template</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDF::FromHTML::Template;
  my $pdf = PDF::FromHTML::Template-&gt;new({
     file =&gt; 'some_template.xml',
  });
  $pdf-&gt;param(%my_params);
  print "Content/type: application/pdf\n\n", $pdf-&gt;get_buffer;
  $pdf-&gt;write_file('some_file.pdf');</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b>: This is a fork of PDF::Template 0.30, originally released by Rob Kinyon, but (as of September 11, 2006) currently not available on CPAN. Use of this module outside PDF::FromHTML is not advised.</p>
<p>PDF::FromHTML::Template is a PDF layout system that uses the same data structures as HTML::Template.</p> <h2>OVERVIEW</h2>
<p>PDF::FromHTML::Template is a PDF layout system that uses the same data structures as HTML::Template. Unlike HTML::Template, this is a full layout system. This means you will have to describe where each item will be on the page. (This is in contrast to HTML::Template, which adds on to HTML::Templateut is determined by the HTML, not HTML::Template.)</p>
<p>PDF::FromHTML::Template uses an XML document as the template. However, the XML is not completely compliant. The only difference (that I'm aware of) is that any node can have any parameter. (This prevents the creation of a DTD.) The reason for this is to allow scoping by parents for parameters used by children. (More on this later.)</p>
<p>Each node in the document corresponds to an object, with each parameter mapping (mostly) 1 to 1 to an object attribute. Parent-child relationships are strictly preserved. Each parent provides a scope (similar to variable scope) to its children. (This is why any node can have any parameter.) If a child needs the value of a parameter and it doesn't have that value as an attribute, it will ask its parent for the value. If the parent doesn't have it, it will ask its parent, and so on.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>new( [$opts] ) <p>This will create a new instance of PDF::FromHTML::Template. $opts is an optional hashref that can contain the following parameters:</p> </dd>
</dl> <ul> <li>file <p>This is either the name of the file or the filehandle of the open file. If it is present, parse() will be called upon that filename/filehandle. Otherwise, after <b>new()</b> is called, you will have to call parse() yourself.</p> <p>filename is a synonym for file.</p> </li> <li>openaction <p>This is the action that the PDF reader will take when it opens this file. The valid values are:</p> </li>
</ul> <ul> <li>fitbox</li> <li>fitheight</li> <li>fitpage (default)</li> <li>fitwidth</li> <li>retain</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>openmode <p>This is the mode that the PDF reader will use when it opens this file. The valid values are:</p> </dd>
</dl> <ul> <li>bookmarks</li> <li>fullscreen</li> <li>none (default)</li> <li>thumbnails</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>info <p>This is a hashref of information that you wish to have the PDF retain as metadata. If this is not present, both Author and Creator will be set to PDF::FromHTML::Template.</p> <p>The following keys are not supported:</p> </dd>
</dl> <ul> <li>CreationDate</li> <li>Producer</li> <li>ModDate</li> <li>Trapped</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>pdf_encoding <p>This is the encoding that the template is in. It defaults to the host encoding. This is different from the encoding parameter for the pdftemplate tag.</p> </dd>
</dl> 
<ul> <li>parse( $file ) <p>This will parse the XML template into the appropriate datastructure(s) needed for PDF::FromHTML::Template to function.</p> </li> <li>parse_xml( $file ) <p>This is a deprecated synonym for parse().</p> </li> <li>&quot;param( key =&quot; value, [ key =&gt; value, ... ] )&gt; <p>This will set the parameters that PDF::FromHTML::Template will use to merge the template with. This method is identical to the HTML::Template or Template Toolkit method of the same name.</p> </li> <li>write_file( $filename ) <p>This will write the rendered PDF to the file specified in $filename.</p> </li> <li>get_buffer() <p>This will return the rendered PDF stringified in a form appropriate for returning over an HTTP connection.</p> </li> <li>output() <p>This is a synonym for get_buffer() provided for HTML::Template compatibility.</p> </li> <li>register( ... ) <p>XXX</p> </li>
</ul> <h2>USAGE</h2>
<p>There are a few consistency rules that that every PDF::FromHTML::Template has to follow:</p>
<dl> 
<dt>1 The root node is called PDFTEMPLATE</dt> 
 
<dt>2 There must be at least one PAGEDEF (which does not have to be a direct child of the PDFTEMPLATE node)</dt> 
 
<dt>3 All rendering elements (include FONT tags) must be within a PAGEDEF node</dt> 
 
<dt>4 There must be a FONT tag as an ancestor of every TEXTBOX node</dt> 
 
<dt>5 Within a PAGEDEF, there can only be one HEADER node and one FOOTER node</dt> 

</dl>
<p>For more information about each node, please see the POD for that class.</p> <h2>WWW CAVEATS</h2>
<p>When taking an HTML page and adding a PDF option, there are a few differences to take into account. The primary one is the idea of pagebreaks. HTML is displayed as a single page, with scrolling. Paper doesn't scroll, so when there should be a new page is something PDF::FromHTML::Template works very hard at determining. It will take into account any header and footer information you've provided, as well as page sizes.</p>
<p>The second is that you have to determine how wide you want your text to be. One of the most common activities is to take a tabular report and covert it to a PDF. In HTML, the browser handles text width for you. Right now, there isn't a TABLE tag (though work is being done on it). So, you have to layout out your TEXTBOX nodes by hand. (See the EXAMPLES for some ideas on this.) That said, it really isn't that hard. TR/TH tags convert to ROW tags easily, and TD tags are basically TEXTBOX tags. Add a few width=&quot;20%&quot; (or whatever) and you're fine.</p> <h2>BUGS</h2>
<p>None, that I'm aware of.</p> <h2>LIMITATIONS</h2>
<p>Currently, the only PDF renderer PDF::FromHTML::Template supports is PDFlib (available at www.pdflib.com). The next release of PDF::FromHTML::Template will also support PDF::API2. Unless you need Unicode support, PDFlib Lite is sufficient (and free). Please see &lt;http://www.pdflib.com&gt; for more details.</p>
<p>I am aware that PDFlib will not compile under AIX or Cygwin. These are problems that PDFlib has acknowledged to me.</p> <h2>AUTHOR/MAINTAINER</h2>
<p>Originally written by Dave Ferrance (dave@ferrance.org)</p>
<p>Taken over after v0.05 by Rob Kinyon (rob.kinyon@iinteractive.com)</p> <h2>CONTRIBUTORS</h2>
<p>Patches and ideas provided by:</p>
<ul> <li>Audrey Tang <p>Provided the impetus to move to PDF::Writer (which she also wrote).</p> </li> <li>Michael Kiwala <p>Aided in the design and testing of the transition from Dave Ferrance's version.</p> </li> <li>Nathan Byrd <p>Provided nearly all the initial doublebyte expertise.</p> </li>
</ul>
<p>Additionally, there is a mailing list at &lt;http://groups.google.com/group/PDFTemplate&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
