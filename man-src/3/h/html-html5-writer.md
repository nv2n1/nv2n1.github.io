---
title: "HTML::HTML5::Writer(3)"
name: "html-html5-writer"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-writer/"
description: "HTML::HTML5::Writer – output a DOM as HTML5"
---

<p>HTML::HTML5::Writer – output a DOM as HTML5</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::HTML5::Writer;
 
 my $writer = HTML::HTML5::Writer-&gt;new;
 print $writer-&gt;document($dom);</code></pre><h2>DESCRIPTION</h2>
<p>This module outputs XML::LibXML::Node objects as HTML5 strings. It works well on DOM trees that represent valid HTML/XHTML documents; less well on other DOM trees.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;$writer = HTML::HTML5::Writer-&gt;new(%opts)&quot;</dt> 
<dd>Create a new writer object. Options include:</dd>
</dl> <ul> <li><b>markup</b> <p>Choose which serialisation of HTML5 to use: 'html' or 'xhtml'.</p> </li> <li><b>polyglot</b> <p>Set to true in order to attempt to produce output which works as both XML and HTML. Set to false to produce content that might not.</p> <p>If you don't explicitly set it, then it defaults to false for HTML, and true for XHTML.</p> </li> <li><b>doctype</b> <p>Set this to a string to choose which &lt;!DOCTYPE&gt; tag to output. Note, this purely sets the &lt;!DOCTYPE&gt; tag and does not change how the rest of the document is output. This really is just a plain string literal...</p>  <pre> # Yes, this works...
 my $w = HTML::HTML5::Writer-&gt;new(doctype =&gt; '&lt;!doctype html&gt;');
    </pre> <p>The following constants are provided for convenience: <b>DOCTYPE_HTML2</b>, <b>DOCTYPE_HTML32</b>, <b>DOCTYPE_HTML4</b> (latest stable strict HTML 4.x), <b>DOCTYPE_HTML4_RDFA</b> (latest stable HTML 4.x+RDFa), <b>DOCTYPE_HTML40</b> (strict), <b>DOCTYPE_HTML40_FRAMESET</b>, <b>DOCTYPE_HTML40_LOOSE</b>, <b>DOCTYPE_HTML40_STRICT</b>, <b>DOCTYPE_HTML401</b> (strict), <b>DOCTYPE_HTML401_FRAMESET</b>, <b>DOCTYPE_HTML401_LOOSE</b>, <b>DOCTYPE_HTML401_RDFA10</b>, <b>DOCTYPE_HTML401_RDFA11</b>, <b>DOCTYPE_HTML401_STRICT</b>, <b>DOCTYPE_HTML5</b>, <b>DOCTYPE_LEGACY</b> (about:legacy-compat), <b>DOCTYPE_NIL</b> (empty string), <b>DOCTYPE_XHTML1</b> (strict), <b>DOCTYPE_XHTML1_FRAMESET</b>, <b>DOCTYPE_XHTML1_LOOSE</b>, <b>DOCTYPE_XHTML1_STRICT</b>, <b>DOCTYPE_XHTML11</b>, <b>DOCTYPE_XHTML_BASIC</b>, <b>DOCTYPE_XHTML_BASIC_10</b>, <b>DOCTYPE_XHTML_BASIC_11</b>, <b>DOCTYPE_XHTML_MATHML_SVG</b>, <b>DOCTYPE_XHTML_RDFA</b> (latest stable strict XHTML+RDFa), <b>DOCTYPE_XHTML_RDFA10</b>, <b>DOCTYPE_XHTML_RDFA11</b>.</p> <p>Defaults to DOCTYPE_HTML5 for HTML and DOCTYPE_LEGACY for XHTML.</p> </li> <li><b>charset</b> <p>This module always returns strings in Perl's internal utf8 encoding, but you can set the 'charset' option to 'ascii' to create output that would be suitable for re-encoding to ASCII (e.g. it will entity-encode characters which do not exist in ASCII).</p> </li> <li><b>quote_attributes</b> <p>Set this to a true to force attributes to be quoted. If not explicitly set, the writer will automatically detect when attributes need quoting.</p> </li> <li><b>voids</b> <p>Set this to true to force void elements to always be terminated with '/&gt;'. If not explicitly set, they'll only be terminated that way in polyglot or XHTML documents.</p> </li> <li><b>start_tags</b> and <b>end_tags</b> <p>Except in polyglot and XHTML documents, some elements allow their start and/or end tags to be omitted in certain circumstances. By setting these to true, you can prevent them from being omitted.</p> </li> <li><b>refs</b> <p>Special characters that can't be encoded as named entities need to be encoded as numeric character references instead. These can be expressed in decimal or hexadecimal. Setting this option to 'dec' or 'hex' allows you to choose. The default is 'hex'.</p> </li>
</ul>  <h3>Public Methods</h3>
<dl> 
<dt>&quot;$writer-&gt;document($node)&quot;</dt> 
<dd>Outputs (i.e. returns a string that is) an XML::LibXML::Document as HTML.</dd> 
<dt>&quot;$writer-&gt;element($node)&quot;</dt> 
<dd>Outputs an XML::LibXML::Element as HTML.</dd> 
<dt>&quot;$writer-&gt;attribute($node)&quot;</dt> 
<dd>Outputs an XML::LibXML::Attr as HTML.</dd> 
<dt>&quot;$writer-&gt;text($node)&quot;</dt> 
<dd>Outputs an XML::LibXML::Text as HTML.</dd> 
<dt>&quot;$writer-&gt;cdata($node)&quot;</dt> 
<dd>Outputs an XML::LibXML::CDATASection as HTML.</dd> 
<dt>&quot;$writer-&gt;comment($node)&quot;</dt> 
<dd>Outputs an XML::LibXML::Comment as HTML.</dd> 
<dt>&quot;$writer-&gt;pi($node)&quot;</dt> 
<dd>Outputs an XML::LibXML::PI as HTML.</dd> 
<dt>&quot;$writer-&gt;doctype&quot;</dt> 
<dd>Outputs the writer's DOCTYPE.</dd> 
<dt>&quot;$writer-&gt;encode_entities($string, characters=&gt;$more)&quot;</dt> 
<dd>Takes a string and returns the same string with some special characters replaced. These special characters do not include any of '&amp;', '&lt;', '&gt;' or '&quot;', but you can provide a string of additional characters to treat as special:  <pre> $encoded = $writer-&gt;encode_entities($raw, characters=&gt;'&amp;&lt;&gt;&quot;');
    </pre> </dd> 
<dt>&quot;$writer-&gt;encode_entity($char)&quot;</dt> 
<dd>Returns $char entity-encoded. Encoding is done regardless of whether $char is &quot;special&quot; or not.</dd> 
<dt>&quot;$writer-&gt;is_xhtml&quot;</dt> 
<dd>Boolean indicating if $writer is configured to output XHTML.</dd> 
<dt>&quot;$writer-&gt;is_polyglot&quot;</dt> 
<dd>Boolean indicating if $writer is configured to output polyglot HTML.</dd> 
<dt>&quot;$writer-&gt;should_force_start_tags&quot;</dt> 
 
<dt>&quot;$writer-&gt;should_force_end_tags&quot;</dt> 
<dd>Booleans indicating whether optional start and end tags should be forced.</dd> 
<dt>&quot;$writer-&gt;should_quote_attributes&quot;</dt> 
<dd>Boolean indicating whether attributes need to be quoted.</dd> 
<dt>&quot;$writer-&gt;should_slash_voids&quot;</dt> 
<dd>Boolean indicating whether void elements should be closed in the XHTML style.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Certain DOM constructs cannot be output in non-XML HTML. e.g.</p>

<pre> my $xhtml = &lt;&lt;XHTML;
 &lt;html xmlns=&quot;http://www.w3.org/1999/xhtml&quot;&gt;
  &lt;head&gt;&lt;title&gt;Test&lt;/title&gt;&lt;/head&gt;
  &lt;body&gt;&lt;hr&gt;This text is within the HR element&lt;/hr&gt;&lt;/body&gt;
 &lt;/html&gt;
 XHTML
 my $dom    = XML::LibXML-&gt;new-&gt;parse_string($xhtml);
 my $writer = HTML::HTML5::Writer-&gt;new(markup=&gt;'html');
 print $writer-&gt;document($dom);
</pre>
<p>In HTML, there's no way to serialise that properly in HTML. Right now this module just outputs that HR element with text contained within it, a la XHTML. In future versions, it may emit a warning or throw an error.</p>
<p>In these cases, the HTML::HTML5::{Parser,Writer} combination is not round-trippable.</p>
<p>Outputting elements and attributes in foreign (non-XHTML) namespaces is implemented pretty naively and not thoroughly tested. I'd be interested in any feedback people have, especially on round-trippability of SVG, MathML and RDFa content in HTML.</p>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::HTML5::Parser, HTML::HTML5::Builder, HTML::HTML5::ToText, XML::LibXML.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2012 by Toby Inkster.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
