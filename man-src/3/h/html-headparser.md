---
title: "HTML::HeadParser(3)"
name: "html-headparser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-headparser/"
description: "HTML::HeadParser – Parse <HEAD> section of a HTML document"
---

<p>HTML::HeadParser – Parse &lt;HEAD&gt; section of a HTML document</p> <h2>SYNOPSIS</h2>
<pre><code> require HTML::HeadParser;
 $p = HTML::HeadParser-&gt;new;
 $p-&gt;parse($text) and  print "not finished";
 $p-&gt;header('Title')          # to access &lt;title&gt;....&lt;/title&gt;
 $p-&gt;header('Content-Base')   # to access &lt;base href="http://..."&gt;
 $p-&gt;header('Foo')            # to access &lt;meta http-equiv="Foo" content="..."&gt;
 $p-&gt;header('X-Meta-Author')  # to access &lt;meta name="author" content="..."&gt;
 $p-&gt;header('X-Meta-Charset') # to access &lt;meta charset="..."&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;HTML::HeadParser&quot; is a specialized (and lightweight) &quot;HTML::Parser&quot; that will only parse the &lt;HEAD&gt;...&lt;/HEAD&gt; section of an HTML document. The <b>parse()</b> method will return a FALSE value as soon as some &lt;BODY&gt; element or body text are found, and should not be called again after this.</p>
<p>Note that the &quot;HTML::HeadParser&quot; might get confused if raw undecoded UTF-8 is passed to the <b>parse()</b> method. Make sure the strings are properly decoded before passing them on.</p>
<p>The &quot;HTML::HeadParser&quot; keeps a reference to a header object, and the parser will update this header object as the various elements of the &lt;HEAD&gt; section of the HTML document are recognized. The following header fields are affected:</p>
<dl> 
<dt>Content-Base:</dt> 
<dd>The <i>Content-Base</i> header is initialized from the &lt;base href=&quot;...&quot;&gt; element.</dd> 
<dt>Title:</dt> 
<dd>The <i>Title</i> header is initialized from the &lt;title&gt;...&lt;/title&gt; element.</dd> 
<dt>Isindex:</dt> 
<dd>The <i>Isindex</i> header will be added if there is a &lt;isindex&gt; element in the &lt;head&gt;. The header value is initialized from the <i>prompt</i> attribute if it is present. If no <i>prompt</i> attribute is given it will have '?' as the value.</dd> 
<dt>X-Meta-Foo:</dt> 
<dd>All &lt;meta&gt; elements containing a &quot;name&quot; attribute will result in headers using the prefix &quot;X-Meta-&quot; appended with the value of the &quot;name&quot; attribute as the name of the header, and the value of the &quot;content&quot; attribute as the pushed header value. <p>&lt;meta&gt; elements containing a &quot;http-equiv&quot; attribute will result in headers as in above, but without the &quot;X-Meta-&quot; prefix in the header name.</p> <p>&lt;meta&gt; elements containing a &quot;charset&quot; attribute will result in an &quot;X-Meta-Charset&quot; header, using the value of the &quot;charset&quot; attribute as the pushed header value.</p> <p>The ':' character can't be represented in header field names, so if the meta element contains this char it's substituted with '-' before forming the field name.</p> </dd>
</dl> <h2>METHODS</h2>
<p>The following methods (in addition to those provided by the superclass) are available:</p>
<dl> 
<dt>$hp = HTML::HeadParser-&gt;new</dt> 
 
<dt>$hp = HTML::HeadParser-&gt;new( $header )</dt> 
<dd>The object constructor. The optional $header argument should be a reference to an object that implement the <b>header()</b> and <b>push_header()</b> methods as defined by the &quot;HTTP::Headers&quot; class. Normally it will be of some class that is a or delegates to the &quot;HTTP::Headers&quot; class. <p>If no $header is given &quot;HTML::HeadParser&quot; will create an &quot;HTTP::Headers&quot; object by itself (initially empty).</p> </dd> 
<dt>$hp-&gt;header;</dt> 
<dd>Returns a reference to the header object.</dd> 
<dt>$hp-&gt;header( $key )</dt> 
<dd>Returns a header value. It is just a shorter way to write &quot;$hp-&gt;header-&gt;header($key)&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> $h = HTTP::Headers-&gt;new;
 $p = HTML::HeadParser-&gt;new($h);
 $p-&gt;parse(&lt;&lt;EOT);
 &lt;title&gt;Stupid example&lt;/title&gt;
 &lt;base href=&quot;http://www.linpro.no/lwp/&quot;&gt;
 Normal text starts here.
 EOT
 undef $p;
 print $h-&gt;title;   # should print &quot;Stupid example&quot;
</pre> <h2>SEE ALSO</h2>
<p>HTML::Parser, HTTP::Headers</p>
<p>The &quot;HTTP::Headers&quot; class is distributed as part of the <i>libwww-perl</i> package. If you don't have that distribution installed you need to provide the $header argument to the &quot;HTML::HeadParser&quot; constructor with your own object that implements the documented protocol.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1996-2001 Gisle Aas. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
