---
title: "MKDoc::XML::Decode(3)"
name: "mkdoc-xml-decode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-decode/"
description: "MKDoc::XML::Decode – Expands XML entities"
---

<p>MKDoc::XML::Decode – Expands XML entities</p> <h2>SYNOPSIS</h2>
<pre><code>  use MKDoc::XML::Decode;
  my $decode = new MKDoc::XML::Decode qw/xml xhtml numeric/;
  # $xml is now "Chris' Baloon"
  my $xml = MKDoc::XML::Decode-&gt;process ("Chris&amp;apos; Baloon");</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::Decode is a very simple module with pluggable entity decoding mechanism. At the moment there are three modules:</p>
<p>xml - Decodes &amp;apos; &amp;quot; &amp;gt; &amp;lt; and &amp;amp; xhtml - Decodes XHTML entities such as &amp;eacute; numeric - Decodes numeric entities such as &amp;#65;</p>
<p>That's it.</p>
<p>This module and its counterpart MKDoc::XML::Encode are used by MKDoc::XML::Dumper to XML-encode and XML-decode litterals.</p> <h2>API</h2> <h3>my $decode_object = new MKDoc::XML::Decode (@modules);</h3>
<p>Constructs a new decode object using the modules specified in @modules.</p> <h3>my $decoded = $decode_object-&gt;decode ($stuff);</h3>
<p>Decodes $stuff and returns it into $decoded.</p>
<p>Any entity which is not recognized will be returned as is but will trigger a warning.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::Encode</p>
