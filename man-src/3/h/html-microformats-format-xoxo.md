---
title: "HTML::Microformats::Format::XOXO(3)"
name: "html-microformats-format-xoxo"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-xoxo/"
description: "HTML::Microformats::Format::XOXO – the XOXO microformat"
---

<p>HTML::Microformats::Format::XOXO – the XOXO microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::XOXO;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @objects = HTML::Microformats::Format::XOXO-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 my $list = $objects[0];
 
 # Let's assume this structure:
 #
 # &lt;ol class="xoxo people"&gt;
 #   &lt;li&gt;
 #     &lt;a href="http://tobyinkster.co.uk/"&gt;Toby Inkster&lt;/a&gt;
 #     &lt;dl&gt;
 #       &lt;dt&gt;Eye colour&lt;/dt&gt;
 #       &lt;dd&gt;Blue&lt;/dt&gt;
 #       &lt;dt&gt;Hair colour&lt;/dt&gt;
 #       &lt;dd&gt;Blonde&lt;/dt&gt;
 #       &lt;dd&gt;Brown&lt;/dt&gt;
 #     &lt;/dl&gt;
 #   &lt;/li&gt;
 # &lt;/ol&gt;
 
 print $list-&gt;data-&gt;as_array-&gt;[0]-&gt;get_link_title;
 # Toby Inkster
 print $list-&gt;data-&gt;as_array-&gt;[0]-&gt;get_properties
      -&gt;get_value('Eye colour')-&gt;[0];
 # Blue
 print join '-', $list-&gt;data-&gt;as_array-&gt;[0]
      -&gt;get_value('Hair colour');
 # Blonde-Brown</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::XOXO inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p>
<p>Unlike most of the modules in the HTML::Microformats suite, the &quot;data&quot; method returns an HTML::Microformats::Format::XOXO::UL, HTML::Microformats::Format::XOXO::OL or HTML::Microformats::Format::XOXO::DL object, rather than a plain hashref.</p> <h3>HTML::Microformats::Format::XOXO::DL</h3>
<p>Represents an HTML DL element.</p>
<dl> 
<dt>&quot;$dl-&gt;get_values($key)&quot;</dt> 
<dd>Treating a DL as a key-value structure, returns a list of values for a given key. Each value is an HTML::Microformats::Format::XOXO::DD object.</dd> 
<dt>&quot;$dl-&gt;as_hash&quot;</dt> 
<dd>Returns a hash of keys pointing to arrayrefs of values, where each value is an HTML::Microformats::Format::XOXO::DD object.</dd> 
<dt>&quot;$dl-&gt;as_array&quot;</dt> 
<dd>Logically what you think get_values(&quot;*&quot;) might do.</dd>
</dl> <h3>HTML::Microformats::Format::XOXO::UL</h3>
<p>Represents an HTML UL element.</p>
<dl> 
<dt>&quot;$ul-&gt;as_array&quot;</dt> 
<dd>Returns an array of values, where each is a HTML::Microformats::Format::XOXO::LI object.</dd>
</dl> <h3>HTML::Microformats::Format::XOXO::OL</h3>
<p>Represents an HTML OL element.</p>
<dl> 
<dt>&quot;$ol-&gt;as_array&quot;</dt> 
<dd>Returns an array of values, where each is a HTML::Microformats::Format::XOXO::LI object.</dd>
</dl> <h3>HTML::Microformats::Format::XOXO::LI</h3>
<p>Represents an HTML LI element.</p>
<dl> 
<dt>&quot;$li-&gt;get_link_href&quot;</dt> 
<dd>Returns the URL linked to by the <b>first</b> link found within the item.</dd> 
<dt>&quot;$li-&gt;get_link_rel&quot;</dt> 
<dd>Returns the value of the rel attribute of the first link found within the item. This is an unparsed string.</dd> 
<dt>&quot;$li-&gt;get_link_type&quot;</dt> 
<dd>Returns the value of the type attribute of the first link found within the item. This is an unparsed string.</dd> 
<dt>&quot;$li-&gt;get_link_title&quot;</dt> 
<dd>Returns the value of the rel attribute of the first link found within the item if present; the link text otherwise.</dd> 
<dt>&quot;$li-&gt;get_text&quot;</dt> 
<dd>Returns the value of the text in the LI element <b>except</b> for the first DL element within the LI, and the first UL or OL element.</dd> 
<dt>&quot;$li-&gt;get_html&quot;</dt> 
<dd>Returns the HTML code in the LI element <b>except</b> for the first DL element within the LI, and the first UL or OL element.</dd> 
<dt>&quot;$li-&gt;get_properties&quot;</dt> 
<dd>Returns an HTML::Microformats::Format::XOXO::DL object representing the first DL element within the LI.</dd> 
<dt>&quot;$li-&gt;get_children&quot;</dt> 
<dd>Returns an HTML::Microformats::Format::XOXO::OL or HTML::Microformats::Format::XOXO::UL object representing the first OL or UL element within the LI.</dd> 
<dt>&quot;$li-&gt;get_value($key)&quot;</dt> 
<dd>A shortcut for &quot;$li-&gt;get_properties-&gt;get_values($key)&quot;.</dd>
</dl> <h3>HTML::Microformats::Format::XOXO::DD</h3>
<p>This has an identical interface to HTML::Microformats::Format::XOXO::LI.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::XOXO supports XOXO as described at &lt;http://microformats.org/wiki/xoxo&gt;.</p> <h2>RDF OUTPUT</h2>
<p>XOXO does not map especially naturally to RDF, so this module returns the data as a JSON literal using the property &lt;http://open.vocab.org/terms/json&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
