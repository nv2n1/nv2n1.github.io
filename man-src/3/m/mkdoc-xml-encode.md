---
title: "MKDoc::XML::Encode(3)"
name: "mkdoc-xml-encode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-encode/"
description: "MKDoc::XML::Encode – Encodes XML entities"
---

<p>MKDoc::XML::Encode – Encodes XML entities</p> <h2>SYNOPSIS</h2>
<pre><code>  use MKDoc::XML::Encode;
  # $xml is now "Chris&amp;apos; Baloon"
  my $xml = MKDoc::XML::Encode-&gt;process ("Chris' Baloon");</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::Encode is a very simple module which encodes the following entities.</p>

<pre>  &amp;apos;
  &amp;quot;
  &amp;gt;
  &amp;lt;
  &amp;amp;
</pre>
<p>That's it.</p>
<p>This module and its counterpart MKDoc::XML::Decode are used by MKDoc::XML::Dumper to XML-encode and XML-decode litterals.</p> <h2>API</h2> <h3>my $xml_encoded = MKDoc::XML::Encode-&gt;process ($some_string);</h3>
<p>Does what is said in the summary.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::DecodeHO MKDoc::XML::Encode</p>
