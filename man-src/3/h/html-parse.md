---
title: "HTML::Parse(3)"
name: "html-parse"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-parse/"
description: "HTML::Parse – Deprecated, a wrapper around HTML::TreeBuilder"
---

<p>HTML::Parse – Deprecated, a wrapper around HTML::TreeBuilder</p> <h2>VERSION</h2>
<p>This document describes version 5.07 of HTML::Parse, released August 31, 2017 as part of HTML-Tree.</p> <h2>SYNOPSIS</h2>
<pre><code>  See the documentation for HTML::TreeBuilder</code></pre><h2>DESCRIPTION</h2>
<p>Disclaimer: This module is provided only for backwards compatibility with earlier versions of this library. New code should <i>not</i> use this module, and should really use the HTML::Parser and HTML::TreeBuilder modules directly, instead.</p>
<p>The &quot;HTML::Parse&quot; module provides functions to parse HTML documents. There are two functions exported by this module:</p>
<dl> 
<dt>parse_html($html) or parse_html($html, $obj)</dt> 
<dd>This function is really just a synonym for $obj-&gt;parse($html) and $obj is assumed to be a subclass of &quot;HTML::Parser&quot;. Refer to HTML::Parser for more documentation. <p>If $obj is not specified, the $obj will default to an internally created new &quot;HTML::TreeBuilder&quot; object configured with <b>strict_comment()</b> turned on. That class implements a parser that builds (and is) a HTML syntax tree with HTML::Element objects as nodes.</p> <p>The return value from <b>parse_html()</b> is $obj.</p> </dd> 
<dt>parse_htmlfile($file, [$obj])</dt> 
<dd>Same as <b>parse_html()</b>, but pulls the HTML to parse, from the named file. <p>Returns &quot;undef&quot; if the file could not be opened, or $obj otherwise.</p> </dd>
</dl>
<p>When a &quot;HTML::TreeBuilder&quot; object is created, the following variables control how parsing takes place:</p>
<dl> 
<dt>$HTML::Parse::IMPLICIT_TAGS</dt> 
<dd>Setting this variable to true will instruct the parser to try to deduce implicit elements and implicit end tags. If this variable is false you get a parse tree that just reflects the text as it stands. Might be useful for quick &amp; dirty parsing. Default is true. <p>Implicit elements have the <b>implicit()</b> attribute set.</p> </dd> 
<dt>$HTML::Parse::IGNORE_UNKNOWN</dt> 
<dd>This variable contols whether unknown tags should be represented as elements in the parse tree. Default is true.</dd> 
<dt>$HTML::Parse::IGNORE_TEXT</dt> 
<dd>Do not represent the text content of elements. This saves space if all you want is to examine the structure of the document. Default is false.</dd> 
<dt>$HTML::Parse::WARN</dt> 
<dd>Call <b>warn()</b> with an appropriate message for syntax errors. Default is false.</dd>
</dl> <h2>REMEMBER!</h2>
<p>HTML::TreeBuilder objects should be explicitly destroyed when you're finished with them. See HTML::TreeBuilder.</p> <h2>SEE ALSO</h2>
<p>HTML::Parser, HTML::TreeBuilder, HTML::Element</p> <h2>AUTHOR</h2>
<p>Current maintainers:</p>
<ul> <li>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</li> <li>Jeff Fearn &quot;&lt;jfearn AT cpan.org&gt;&quot;</li>
</ul>
<p>Original HTML-Tree author:</p>
<dl> 
<dt>•</dt> 
<dd>Gisle Aas</dd>
</dl>
<p>Former maintainers:</p>
<ul> <li>Sean M. Burke</li> <li>Andy Lester</li> <li>Pete Krawczyk &quot;&lt;petek AT cpan.org&gt;&quot;</li>
</ul>
<p>You can follow or contribute to HTML-Tree's development at &lt;https://github.com/kentfredric/HTML-Tree&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1995-1998 Gisle Aas, 1999-2004 Sean M. Burke, 2005 Andy Lester, 2006 Pete Krawczyk, 2010 Jeff Fearn, 2012 Christopher J. Madsen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The programs in this library are distributed in the hope that they will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
