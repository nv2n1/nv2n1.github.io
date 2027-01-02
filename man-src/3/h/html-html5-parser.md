---
title: "HTML::HTML5::Parser(3)"
name: "html-html5-parser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-parser/"
description: "HTML::HTML5::Parser – parse HTML reliably"
---

<p>HTML::HTML5::Parser – parse HTML reliably</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::HTML5::Parser;
  
  my $parser = HTML::HTML5::Parser-&gt;new;
  my $doc    = $parser-&gt;parse_string(&lt;&lt;'EOT');
  &lt;!doctype html&gt;
  &lt;title&gt;Foo&lt;/title&gt;
  &lt;p&gt;&lt;b&gt;&lt;i&gt;Foo&lt;/b&gt; bar&lt;/i&gt;.
  &lt;p&gt;Baz&lt;/br&gt;Quux.
  EOT
  
  my $fdoc   = $parser-&gt;parse_file( $html_file_name );
  my $fhdoc  = $parser-&gt;parse_fh( $html_file_handle );</code></pre><h2>DESCRIPTION</h2>
<p>This library is substantially the same as the non-CPAN module Whatpm::HTML. Changes include:</p>
<ul> <li>Provides an XML::LibXML-like DOM interface. If you usually use XML::LibXML's DOM parser, this should be a drop-in solution for tag soup HTML.</li> <li>Constructs an XML::LibXML::Document as the result of parsing.</li> <li>Via bundling and modifications, removed external dependencies on non-CPAN packages.</li>
</ul> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd> <pre>  $parser = HTML::HTML5::Parser-&gt;new;
  # or
  $parser = HTML::HTML5::Parser-&gt;new(no_cache =&gt; 1);
    </pre> <p>The constructor does nothing interesting besides take one flag argument, &quot;no_cache =&gt; 1&quot;, to disable the global element metadata cache. Disabling the cache is handy for conserving memory if you parse a large number of documents, however, class methods such as &quot;/source_line&quot; will not work, and must be run from an instance of this parser.</p> </dd>
</dl> <h3>XML::LibXML-Compatible Methods</h3>
<dl> 
<dt>&quot;parse_file&quot;, &quot;parse_html_file&quot;</dt> 
<dd> <pre>  $doc = $parser-&gt;parse_file( $html_file_name [,\%opts] );
    </pre> <p>This function parses an HTML document from a file or network; $html_file_name can be either a filename or an URL.</p> <p>Options include 'encoding' to indicate file encoding (e.g. 'utf-8') and 'user_agent' which should be a blessed &quot;LWP::UserAgent&quot; (or HTTP::Tiny) object to be used when retrieving URLs.</p> <p>If requesting a URL and the response Content-Type header indicates an XML-based media type (such as XHTML), XML::LibXML::Parser will be used automatically (instead of the tag soup parser). The XML parser can be told to use a DTD catalogue by setting the option 'xml_catalogue' to the filename of the catalogue.</p> <p>HTML (tag soup) parsing can be forced using the option 'force_html', even when an XML media type is returned. If an options hashref was passed, parse_file will set $options-&gt;{'parser_used'} to the name of the class used to parse the URL, to allow the calling code to double-check which parser was used afterwards.</p> <p>If an options hashref was passed, parse_file will set $options-&gt;{'response'} to the HTTP::Response object obtained by retrieving the URI.</p> </dd> 
<dt>&quot;parse_fh&quot;, &quot;parse_html_fh&quot;</dt> 
<dd> <pre>  $doc = $parser-&gt;parse_fh( $io_fh [,\%opts] );
    </pre> <p>&quot;parse_fh()&quot; parses a IOREF or a subclass of &quot;IO::Handle&quot;.</p> <p>Options include 'encoding' to indicate file encoding (e.g. 'utf-8').</p> </dd> 
<dt>&quot;parse_string&quot;, &quot;parse_html_string&quot;</dt> 
<dd> <pre>  $doc = $parser-&gt;parse_string( $html_string [,\%opts] );
    </pre> <p>This function is similar to &quot;parse_fh()&quot;, but it parses an HTML document that is available as a single string in memory.</p> <p>Options include 'encoding' to indicate file encoding (e.g. 'utf-8').</p> </dd> 
<dt>&quot;load_xml&quot;, &quot;load_html&quot;</dt> 
<dd>Wrappers for the parse_* functions. These should be roughly compatible with the equivalently named functions in XML::LibXML. <p>Note that &quot;load_xml&quot; first attempts to parse as real XML, falling back to HTML5 parsing; &quot;load_html&quot; just goes straight for HTML5.</p> </dd> 
<dt>&quot;parse_balanced_chunk&quot;</dt> 
<dd> <pre>  $fragment = $parser-&gt;parse_balanced_chunk( $string [,\%opts] );
    </pre> <p>This method is roughly equivalent to XML::LibXML's method of the same name, but unlike XML::LibXML, and despite its name it does not require the chunk to be &quot;balanced&quot;. This method is somewhat black magic, but should work, and do the proper thing in most cases. Of course, the proper thing might not be what you'd expect! I'll try to keep this explanation as brief as possible...</p> <p>Consider the following string:</p>  <pre>  &lt;b&gt;Hello&lt;/b&gt;&lt;/td&gt;&lt;/tr&gt; &lt;i&gt;World&lt;/i&gt;
    </pre> <p>What is the proper way to parse that? If it were found in a document like this:</p>  <pre>  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;X&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      &lt;div&gt;
        &lt;b&gt;Hello&lt;/b&gt;&lt;/td&gt;&lt;/tr&gt; &lt;i&gt;World&lt;/i&gt;
      &lt;/div&gt;
    &lt;/body&gt;
  &lt;/html&gt;
    </pre> <p>Then the document would end up equivalent to the following XHTML:</p>  <pre>  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;X&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      &lt;div&gt;
        &lt;b&gt;Hello&lt;/b&gt; &lt;i&gt;World&lt;/i&gt;
      &lt;/div&gt;
    &lt;/body&gt;
  &lt;/html&gt;
    </pre> <p>The superfluous &quot;&lt;/td&gt;&lt;/tr&gt;&quot; is simply ignored. However, if it were found in a document like this:</p>  <pre>  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;X&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      &lt;table&gt;&lt;tbody&gt;&lt;tr&gt;&lt;td&gt;
        &lt;b&gt;Hello&lt;/b&gt;&lt;/td&gt;&lt;/tr&gt; &lt;i&gt;World&lt;/i&gt;
      &lt;/td&gt;&lt;/tr&gt;&lt;/tbody&gt;&lt;/table&gt;
    &lt;/body&gt;
  &lt;/html&gt;
    </pre> <p>Then the result would be:</p>  <pre>  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;X&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      &lt;i&gt;World&lt;/i&gt;
      &lt;table&gt;&lt;tbody&gt;&lt;tr&gt;&lt;td&gt;
        &lt;b&gt;Hello&lt;/b&gt;&lt;/td&gt;&lt;/tr&gt;
      &lt;/tbody&gt;&lt;/table&gt;
    &lt;/body&gt;
  &lt;/html&gt;
    </pre> <p>Yes, &quot;&lt;i&gt;World&lt;/i&gt;&quot; gets hoisted up before the &quot;&lt;table&gt;&quot;. This is weird, I know, but it's how browsers do it in real life.</p> <p>So what should:</p>  <pre>  $string   = q{&lt;b&gt;Hello&lt;/b&gt;&lt;/td&gt;&lt;/tr&gt; &lt;i&gt;World&lt;/i&gt;};
  $fragment = $parser-&gt;parse_balanced_chunk($string);
    </pre> <p>actually return? Well, you can choose...</p>  <pre>  $string = q{&lt;b&gt;Hello&lt;/b&gt;&lt;/td&gt;&lt;/tr&gt; &lt;i&gt;World&lt;/i&gt;};
  
  $frag1  = $parser-&gt;parse_balanced_chunk($string, {within=&gt;'div'});
  say $frag1-&gt;toString; # &lt;b&gt;Hello&lt;/b&gt; &lt;i&gt;World&lt;/i&gt;
  
  $frag2  = $parser-&gt;parse_balanced_chunk($string, {within=&gt;'td'});
  say $frag2-&gt;toString; # &lt;i&gt;World&lt;/i&gt;&lt;b&gt;Hello&lt;/b&gt;
    </pre> <p>If you don't pass a &quot;within&quot; option, then the chunk is parsed as if it were within a &quot;&lt;div&gt;&quot; element. This is often the most sensible option. If you pass something like &quot;{ within =&gt; &quot;foobar&quot; }&quot; where &quot;foobar&quot; is not a real HTML element name (as found in the HTML5 spec), then this method will croak; if you pass the name of a void element (e.g. &quot;br&quot; or &quot;meta&quot;) then this method will croak; there are a handful of other unsupported elements which will croak (namely: &quot;noscript&quot;, &quot;noembed&quot;, &quot;noframes&quot;).</p> <p>Note that the second time around, although we parsed the string &quot;as if it were within a &quot;&lt;td&gt;&quot; element&quot;, the &quot;&lt;i&gt;Hello&lt;/i&gt;&quot; bit did not strictly end up within the &quot;&lt;td&gt;&quot; element (not even within the &quot;&lt;table&gt;&quot; element!) yet it still gets returned. We'll call things such as this &quot;outliers&quot;. There is a &quot;force_within&quot; option which tells parse_balanced_chunk to ignore outliers:</p>  <pre>  $frag3  = $parser-&gt;parse_balanced_chunk($string,
                                          {force_within=&gt;'td'});
  say $frag3-&gt;toString; # &lt;b&gt;Hello&lt;/b&gt;
    </pre> <p>There is a boolean option &quot;mark_outliers&quot; which marks each outlier with an attribute (&quot;data-perl-html-html5-parser-outlier&quot;) to indicate its outlier status. Clearly, this is ignored when you use &quot;force_within&quot; because no outliers are returned. Some outliers may be XML::LibXML::Text elements; text nodes don't have attributes, so these will not be marked with an attribute.</p> <p>A last note is to mention what gets returned by this method. Normally it's an XML::LibXML::DocumentFragment object, but if you call the method in list context, a list of the individual node elements is returned. Alternatively you can request the data to be returned as an XML::LibXML::NodeList object:</p>  <pre> # Get an XML::LibXML::NodeList
 my $list = $parser-&gt;parse_balanced_chunk($str, {as=&gt;'list'});
    </pre> <p>The exact implementation of this method may change from version to version, but the long-term goal will be to approach how common desktop browsers parse HTML fragments when implementing the setter for DOM's &quot;innerHTML&quot; attribute.</p> </dd>
</dl>
<p>The push parser and SAX-based parser are not supported. Trying to change an option (such as recover_silently) will make HTML::HTML5::Parser carp a warning. (But you can inspect the options.)</p> <h3>Error Handling</h3>
<p>Error handling is obviously different to XML::LibXML, as errors are (bugs notwithstanding) non-fatal.</p>
<dl> 
<dt>&quot;error_handler&quot;</dt> 
<dd>Get/set an error handling function. Must be set to a coderef or undef. <p>The error handling function will be called with a single parameter, a HTML::HTML5::Parser::Error object.</p> </dd> 
<dt>&quot;errors&quot;</dt> 
<dd>Returns a list of errors that occurred during the last parse. <p>See HTML::HTML5::Parser::Error.</p> </dd>
</dl> <h3>Additional Methods</h3>
<p>The module provides a few methods to obtain additional, non-DOM data from DOM nodes.</p>
<dl> 
<dt>&quot;dtd_public_id&quot;</dt> 
<dd> <pre>  $pubid = $parser-&gt;dtd_public_id( $doc );
    </pre> <p>For an XML::LibXML::Document which has been returned by HTML::HTML5::Parser, using this method will tell you the Public Identifier of the DTD used (if any).</p> </dd> 
<dt>&quot;dtd_system_id&quot;</dt> 
<dd> <pre>  $sysid = $parser-&gt;dtd_system_id( $doc );
    </pre> <p>For an XML::LibXML::Document which has been returned by HTML::HTML5::Parser, using this method will tell you the System Identifier of the DTD used (if any).</p> </dd> 
<dt>&quot;dtd_element&quot;</dt> 
<dd> <pre>  $element = $parser-&gt;dtd_element( $doc );
    </pre> <p>For an XML::LibXML::Document which has been returned by HTML::HTML5::Parser, using this method will tell you the root element declared in the DTD used (if any). That is, if the document has this doctype:</p>  <pre>  &lt;!doctype html&gt;
    </pre> <p>... it will return &quot;html&quot;.</p> <p>This may return the empty string if a DTD was present but did not contain a root element; or undef if no DTD was present.</p> </dd> 
<dt>&quot;compat_mode&quot;</dt> 
<dd> <pre>  $mode = $parser-&gt;compat_mode( $doc );
    </pre> <p>Returns 'quirks', 'limited quirks' or undef (standards mode).</p> </dd> 
<dt>&quot;charset&quot;</dt> 
<dd> <pre>  $charset = $parser-&gt;charset( $doc );
    </pre> <p>The character set apparently used by the document.</p> </dd> 
<dt>&quot;source_line&quot;</dt> 
<dd> <pre>  ($line, $col) = $parser-&gt;source_line( $node );
  $line = $parser-&gt;source_line( $node );
    </pre> <p>In scalar context, &quot;source_line&quot; returns the line number of the source code that started a particular node (element, attribute or comment).</p> <p>In list context, returns a tuple: $line, $column, $implicitness. Tab characters count as one column, not eight.</p> <p>$implicitness indicates that the node was not explicitly marked up in the source code, but its existence was inferred by the parser. For example, in the following markup, the HTML, TITLE and P elements are explicit, but the HEAD and BODY elements are implicit.</p>  <pre> &lt;html&gt;
  &lt;title&gt;I have an implicit head&lt;/title&gt;
  &lt;p&gt;And an implicit body too!&lt;/p&gt;
 &lt;/html&gt;
    </pre> <p>(Note that implicit elements do still have a line number and column number.) The implictness indicator is a new feature, and I'd appreciate any bug reports where it gets things wrong.</p> <p>XML::LibXML::Node has a &quot;line_number&quot; method. In general this will always return 0 and HTML::HTML5::Parser has no way of influencing it. However, if you install XML::LibXML::Devel::SetLineNumber on your system, the &quot;line_number&quot; method will start working (at least for elements).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://suika.fam.cx/www/markup/html/whatpm/Whatpm/HTML.html&gt;.</p>
<p>HTML::HTML5::Writer, HTML::HTML5::Builder, XML::LibXML, XML::LibXML::PrettyPrint, XML::LibXML::Devel::SetLineNumber.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2007-2011 by Wakaba</p>
<p>Copyright (C) 2009-2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
