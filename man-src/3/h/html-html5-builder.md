---
title: "HTML::HTML5::Builder(3)"
name: "html-html5-builder"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-builder/"
description: "HTML::HTML5::Builder – erect some scaffolding for your documents"
---

<p>HTML::HTML5::Builder – erect some scaffolding for your documents</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::HTML5::Builder qw[:standard JQUERY];
  open my $fh, '&lt;', 'inline-script.js';
  
  print html(
    -lang =&gt; 'en',
    head(
      title('Test'),
      Meta(-charset =&gt; 'utf-8'),
    ),
    body(
      h1('Test'),
      p('This is a test.'),
      JQUERY(-version =&gt; '1.6.4'),
      script(-type =&gt; 'text/javascript', $fh),
    ),
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module can export function names corresponding to any HTML5 element.</p>
<p>Each function returns an XML::LibXML::Element with the same name as the function. The arguments to each function are processed as a list, and used to set the attributes and contents of that element.</p>
<p>For each item on the list:</p>
<ul> <li>if it's an XML::LibXML::Element, XML::LibXML::TextNode, XML::LibXML::Comment, or XML::LibXML::PI, it's appended as a child of the returned element.</li> <li>if it's an XML::LibXML::NodeList, each item on the list is appended as a child of the returned element.</li> <li>if it's an XML::LibXML::Attr, it's set as an attribute on the returned element</li> <li>if it's an IO::Handle, then it will be slurped and appended to the returned element as a text node.</li> <li>if it's a scalar reference, then the returned element is also assigned to it. (This feature is <b>at risk</b>.)</li> <li>if it's a scalar (string) some guesswork is conducted to figure out whether you're setting an attribute and value, or whether the string should be used as a text node. The presence of a hyphen at the start of the string is the main deciding factor.  <pre>  p('-class', 'warning', '$LordLucan not found.');
    </pre> <p>In this example, a paragraph element is returned, with the class attribute set to 'warning' and the textual contents '$LordLucan not found.'.</p> <p>Sometimes it's necessary to protect values against this guesswork. By passing a hashref, all the keys and values are interpreted as setting attributes; by passing an arrayref, all values are interpreted as setting the contents of the element.</p>  <pre>  p(['-class'], { warning =&gt; '$LordLucan not found.' });
    </pre> <p>In this example, a paragraph element is returned, with the warning attribute set to '$LordLucan not found.' and the textual contents '-class'.</p> </li> <li>Anything else is stringified and added as a text node. This is useful for things with sensible stringification defined, such as &quot;DateTime&quot; and &quot;URI&quot; objects, but less so for some other objects, so you will sometimes get a warning if warnings are enabled. Warnings can be disabled using:  <pre>  no warnings 'HTML::HTML::Builder';
    </pre> </li>
</ul> <h3>Exceptional Cases</h3>
<p>The &quot;html&quot; function does not return an &quot;XML::LibXML::Element&quot;, but rather a &quot;HTML::HTML5::Builder::Document&quot; object.</p>
<p>There is special handling for &quot;time&quot; (or &quot;Time&quot;). If the first parameter passed to it is a DateTime object, then that object is used to set its datetime attribute. If there are no subsequent parameters, then the stringified form of the object is also used to form the content of the &lt;time&gt; element.</p>
<p>Note that the functions that generate &lt;meta&gt;, &lt;link&gt;, &lt;q&gt;, &lt;time&gt;, &lt;sub&gt;, &lt;s&gt; and &lt;map&gt; HTML elements are named Meta(), Link(), Q(), Time(), Sub(), S() and Map() respectively, with an upper-case first letter. This is because each of these names corresponds to a built-in perl keyword (except meta, which is used by Moose). The lower-case versions of these do exist, and can be exported if you ask for them explicitly. The lower-case versions are also available as methods using the object-oriented syntax. (In fact, lower case and ucfirst versions exist for all HTML elements - they're just not always exportable.)</p> <h3>General Purpose Functions</h3>
<dl> 
<dt>&quot;ELEMENT($tagname, @arguments)&quot;</dt> 
<dd>If you need to insert an element which doesn't have its own function.</dd> 
<dt>TEXT($string)</dt> 
<dd>Produces a text node.</dd> 
<dt>COMMENT($string)</dt> 
<dd>Produces an HTML comment.</dd> 
<dt>CHUNK($string)</dt> 
<dd>Parses the string as HTML, and produces a list of elements, text nodes and comments. <p>This should be a so-called &quot;balanced chunk&quot;. Due to limitations in HTML::HTML5::Parser, this only works for body content. Croaks if HTML::HTML5::Parser is not installed.</p> </dd> 
<dt>XML_CHUNK($string)</dt> 
<dd>More useful version of &quot;CHUNK&quot;, without the restriction on content, but input needs to be a balanced and well-formed XML chunk.</dd> 
<dt>RAW_CHUNK($string)</dt> 
<dd>This allows you to include stuff that isn't anything close to valid HTML into the output document, such as a PHP block. e.g.  <pre>  html(
    head(
      title('Funny test'),
      ),
    body(
      h1('Funny test'),
      RAW_CHUNK(&quot;&lt;p&gt;Here's a fish: &lt;=&gt;&lt;&quot;),
      ),
    );
    </pre> <p>A processing instruction is used to represent this data in the DOM. HTML::HTML5::Writer can detect that processing instruction and use it to output the raw data. If you're not using HTML::HTML5::Writer to serialise the document, then you may need to post-process the serialised document.</p> <p>With great power comes great responsibility.</p> </dd>
</dl> <h3>Boiler-Plate Functions</h3>
<p>There are also a number of functions that create lists of multiple HTML elements, for boiler-plate code.</p>
<dl> 
<dt>&quot;JQUERY(-version =&gt; $ver, %options)&quot;</dt> 
<dd>Link to jQuery at a CDN. <p>Other options include <b>-source</b>, to indicate where to link to jQuery (currently allowed values are &quot;Google&quot;, &quot;Microsoft&quot; and &quot;official&quot;); and <b>-min</b>, a boolean which indicates whether the minified version should be linked to (true by default).</p> <p>Setting option <b>-ui</b> to true, also includes jQuery UI. A version number can be indicated using <b>-ui_version</b>. A theme can be included setting <b>-theme</b>. Setting either <b>-ui_version</b> or <b>-theme</b> will imply <b>-ui</b>.</p>  <pre>  JQUERY(
    -source     =&gt; 'official',
    -version    =&gt; '1.6.4',
    -ui_version =&gt; '1.8.16',
    -theme      =&gt; 'eggplant',
    );
    </pre> <p>If versions aren't provided, defaults to the latest versions of the libraries that the author of HTML::HTML5::Builder was aware of at the time of publication. If you choose a version which is known to be unavailable at the selected CDN, the function should automatically choose a slightly later version.</p> </dd> 
<dt>CREATIVE_COMMONS($licence)</dt> 
 
<dt>&quot;CREATIVE_COMMONS(-licence =&gt; $licence, %options)&quot;</dt> 
<dd>$licence can be one of 'by', 'by-nd', 'by-nc', 'by-sa', 'by-sa-nc', or 'by-sa-nd'. <p>Other options supported are:</p> </dd>
</dl> <ul> <li><b>-url</b> - URL of the thing being licensed (if not the page itself)</li> <li><b>-size</b> - 'large' or 'small' for the image</li> <li><b>-title</b> - title of the work</li> <li><b>-attributionName</b> - name people should use for attribution</li> <li><b>-attributionURL</b> - link people should use for attribution</li>
</ul> 
<dl> 
<dt>OPENGRAPH(%data)</dt> 
<dd>Returns a list of &lt;meta&gt; elements providing Open Graph Protocol data for your page.  <pre>  OPENGRAPH(
    -title       =&gt; &quot;Hello World&quot;,
    -type        =&gt; &quot;example&quot;,
    -description =&gt; &quot;A global greeting.&quot;,
    );
    </pre> </dd>
</dl> <h3>Exporting Functions</h3>
<p>None by default. Pretty much anything can be exported on request.</p>
<p>Export tags:</p>
<ul> <li>&quot;:all&quot; - everything</li> <li>&quot;:standard&quot; - elements that are not obsolete in HTML5, plus ELEMENT, TEXT, COMMENT, CHUNK, XML_CHUNK and RAW_CHUNK</li> <li>&quot;:metadata&quot; - head title base Link Meta style</li> <li>&quot;:sections&quot; - body div section nav article aside h1 h2 h3 h4 h5 h6 header footer address</li> <li>&quot;:grouping&quot; - p hr br pre dialog blockquote ol ul li dl dt dd</li> <li>&quot;:text&quot; - a Q cite em strong small mark dfn abbr progress meter code var samp kbd Sub sup span i b bdo ruby rt rp Time</li> <li>&quot;:embedded&quot; - figure img iframe embed object param video audio source canvas area</li> <li>&quot;:tabular&quot; - table thead tbody tfoot th td colgroup col caption</li> <li>&quot;:form&quot; - form fieldset label input button select datalist optgroup option textarea output</li>
</ul> <h3>Object Oriented Interface</h3>
<p>You can also use these functions as methods of an object blessed into the HTML::HTML5::Builder package.</p>

<pre>  my $b = HTML::HTML5::Builder-&gt;new;
  my $document = $b-&gt;html(
    -lang =&gt; 'en',
    $b-&gt;head(
      $b-&gt;title('Test', \(my $foo)),
      $b-&gt;meta(-charset =&gt; 'utf-8'),
    ),
    $b-&gt;body(
      $b-&gt;h1('Test'),
      $b-&gt;p('This is a test.')
    ),
  );
</pre> <h3>Using with RDF::RDFa::Generator</h3>
<p>RDF::RDFa::Generator has a &quot;nodes&quot; method which returns a handy list of &quot;XML::LibXML::Node&quot; objects.</p>

<pre>  use DateTime;
  use HTML::HTML5::Builder qw[:standard];
  use RDF::RDFa::Generator;
  use RDF::Trine;
  
  my $url   = 'http://dbpedia.org/data/Charles_Darwin';
  my $model = RDF::Trine::Model-&gt;new;
  RDF::Trine::Parser-&gt;parse_url_into_model($url, $model);
  
  my $gen = RDF::RDFa::Generator-&gt;new(style=&gt;'HTML::Pretty');
  
  print html(
    head(
      title(&quot;Some Data About Charles Darwin&quot;),
      ),
    body(
      h1(&quot;Some Data About Charles Darwin&quot;),
      $gen-&gt;nodes($model),
      hr(),
      address(
        &quot;Source: $url&quot;, br(),
        &quot;Generated: &quot;, Time(DateTime-&gt;now),
        ),
      ),
    );
</pre>
<p>Nice?</p> <h3>Using with XML::LibXML::PrettyPrint</h3>
<p>HTML::HTML5::Builder doesn't nicely indent your markup, but XML::LibXML::PrettyPrint can.</p>

<pre>  use HTML::HTML5::Builder qw(:standard);
  use XML::LibXML::PrettyPrint qw(print_xml);
  print_xml html(
    head(title(&quot;Test&quot;)),
    body(h1(&quot;Test&quot;), p(&quot;This is a test.&quot;)),
    );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=HTML-HTML5-Builder&gt;.</p> <h2>SEE ALSO</h2>
<p>XML::LibXML, HTML::HTML5::Writer, HTML::HTML5::Builder::Document.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2011 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
