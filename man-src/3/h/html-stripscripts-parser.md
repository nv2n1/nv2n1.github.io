---
title: "HTML::StripScripts::Parser(3)"
name: "html-stripscripts-parser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-stripscripts-parser/"
description: "HTML::StripScripts::Parser – XSS filter using HTML::Parser"
---

<p>HTML::StripScripts::Parser – XSS filter using HTML::Parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::StripScripts::Parser();
  my $hss = HTML::StripScripts::Parser-&gt;new(
       {
           Context =&gt; 'Document',       ## HTML::StripScripts configuration
           Rules   =&gt; { ... },
       },
       strict_comment =&gt; 1,             ## HTML::Parser options
       strict_names   =&gt; 1,
  );
  $hss-&gt;parse_file("foo.html");
  print $hss-&gt;filtered_document;
  OR
  print $hss-&gt;filter_html($html);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an easy interface to &quot;HTML::StripScripts&quot;, using &quot;HTML::Parser&quot; to parse the HTML.</p>
<p>See HTML::Parser for details of how to customise how the raw HTML is parsed into tags, and HTML::StripScripts for details of how to customise the way those tags are filtered.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new ( {CONFIG}, [PARSER_OPTIONS] )</dt> 
<dd>Creates a new &quot;HTML::StripScripts::Parser&quot; object. <p>The CONFIG parameter has the same semantics as the CONFIG parameter to the &quot;HTML::StripScripts&quot; constructor.</p> <p>Any PARSER_OPTIONS supplied will be passed on to the HTML::Parser init method, allowing you to influence the way the input is parsed.</p> <p>You cannot use PARSER_OPTIONS to set the &quot;HTML::Parser&quot; event handlers (see &quot;Events&quot; in HTML::Parser) since &quot;HTML::StripScripts::Parser&quot; uses all of the event hooks itself. However, you can use &quot;Rules&quot; (see &quot;Rules&quot; in HTML::StripScripts) to customise the handling of all tags and attributes.</p> </dd>
</dl> <h2>METHODS</h2>
<p>See HTML::Parser for input methods, HTML::StripScripts for output methods.</p> <h3>&quot;filter_html()&quot;</h3>
<p>&quot;filter_html()&quot; is a convenience method for filtering HTML already loaded into a scalar variable. It combines calls to &quot;HTML::Parser::parse()&quot;, &quot;HTML::Parser::eof()&quot; and &quot;HTML::StripScripts::filtered_document()&quot;.</p>

<pre>    $filtered_html = $hss-&gt;filter_html($html);
</pre> <h2>SUBCLASSING</h2>
<p>The &quot;HTML::StripScripts::Parser&quot; class is subclassable. Filter objects are plain hashes. The <b>hss_init()</b> method takes the same arguments as <b>new()</b>, and calls the initialization methods of both &quot;HTML::StripScripts&quot; and &quot;HTML::Parser&quot;.</p>
<p>See &quot;SUBCLASSING&quot; in HTML::StripScripts and &quot;SUBCLASSING&quot; in HTML::Parser.</p> <h2>SEE ALSO</h2>
<p>HTML::StripScripts, HTML::Parser, HTML::StripScripts::LibXML</p> <h2>BUGS</h2>
<p>None reported.</p>
<p>Please report any bugs or feature requests to bug-html-stripscripts-parser@rt.cpan.org, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Original author Nick Cleaton &lt;nick@cleaton.net&gt;</p>
<p>New code added and module maintained by Clinton Gormley &lt;clint@traveljury.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Nick Cleaton. All Rights Reserved.</p>
<p>Copyright (C) 2007 Clinton Gormley. All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
