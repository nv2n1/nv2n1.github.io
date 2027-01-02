---
title: "MKDoc::XML::Tokenizer(3)"
name: "mkdoc-xml-tokenizer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-tokenizer/"
description: "MKDoc::XML::Tokenizer – Tokenize XML the REX way"
---

<p>MKDoc::XML::Tokenizer – Tokenize XML the REX way</p> <h2>SYNOPSIS</h2>
<pre><code>  my $tokens = MKDoc::XML::Tokenizer-&gt;process_data ($some_xml);
  foreach my $token (@{$tokens})
  {
      print "'" . $token-&gt;as_string() . "' is text\n" if (defined $token-&gt;text());
      print "'" . $token-&gt;as_string() . "' is a self closing tag\n" if (defined $token-&gt;tag_self_close());
      print "'" . $token-&gt;as_string() . "' is an opening tag\n" if (defined $token-&gt;tag_open());
      print "'" . $token-&gt;as_string() . "' is a closing tag\n" if (defined $token-&gt;tag_close());
      print "'" . $token-&gt;as_string() . "' is a processing instruction\n" if (defined $token-&gt;pi());
      print "'" . $token-&gt;as_string() . "' is a declaration\n" if (defined $token-&gt;declaration());
      print "'" . $token-&gt;as_string() . "' is a comment\n" if (defined $token-&gt;comment());
      print "'" . $token-&gt;as_string() . "' is a tag\n" if (defined $token-&gt;tag());
      print "'" . $token-&gt;as_string() . "' is a pseudo-tag (NOT text and NOT tag)\n" if (defined $token-&gt;pseudotag());
      print "'" . $token-&gt;as_string() . "' is a leaf token (NOT opening tag)\n" if (defined $token-&gt;leaf());
  }</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::Tokenizer is a module which uses Robert D. Cameron REX technique to parse XML (ignore the carriage returns):</p>

<pre>  [^&lt;]+|&lt;(?:!(?:--(?:[^-]*-(?:[^-][^-]*-)*-&gt;?)?|\[CDATA\[(?:[^\]]*](?:[^\]]+])
  *]+(?:[^\]&gt;][^\]]*](?:[^\]]+])*]+)*&gt;)?|DOCTYPE(?:[ \n\t\r]+(?:[A-Za-z_:]|[^\
  x00-\x7F])(?:[A-Za-z0-9_:.-]|[^\x00-\x7F])*(?:[ \n\t\r]+(?:(?:[A-Za-z_:]|[^\
  x00-\x7F])(?:[A-Za-z0-9_:.-]|[^\x00-\x7F])*|&quot;[^&quot;]*&quot;|'[^']*'))*(?:[ \n\t\r]+)
  ?(?:\[(?:&lt;(?:!(?:--[^-]*-(?:[^-][^-]*-)*-&gt;|[^-](?:[^\]&quot;'&gt;&lt;]+|&quot;[^&quot;]*&quot;|'[^']*'
  )*&gt;)|\?(?:[A-Za-z_:]|[^\x00-\x7F])(?:[A-Za-z0-9_:.-]|[^\x00-\x7F])*(?:\?&gt;|[\
  n\r\t ][^?]*\?+(?:[^&gt;?][^?]*\?+)*&gt;))|%(?:[A-Za-z_:]|[^\x00-\x7F])(?:[A-Za-z0
  -9_:.-]|[^\x00-\x7F])*;|[ \n\t\r]+)*](?:[ \n\t\r]+)?)?&gt;?)?)?|\?(?:(?:[A-Za-z
  _:]|[^\x00-\x7F])(?:[A-Za-z0-9_:.-]|[^\x00-\x7F])*(?:\?&gt;|[\n\r\t ][^?]*\?+(?
  :[^&gt;?][^?]*\?+)*&gt;)?)?|/(?:(?:[A-Za-z_:]|[^\x00-\x7F])(?:[A-Za-z0-9_:.-]|[^\x
  00-\x7F])*(?:[ \n\t\r]+)?&gt;?)?|(?:(?:[A-Za-z_:]|[^\x00-\x7F])(?:[A-Za-z0-9_:.
  -]|[^\x00-\x7F])*(?:[ \n\t\r]+(?:[A-Za-z_:]|[^\x00-\x7F])(?:[A-Za-z0-9_:.-]|
  [^\x00-\x7F])*(?:[ \n\t\r]+)?=(?:[ \n\t\r]+)?(?:&quot;[^&lt;&quot;]*&quot;|'[^&lt;']*'))*(?:[ \n\
  t\r]+)?/?&gt;?)?)
</pre>
<p>That's right. One big regex, and it works rather well.</p> <h2>DISCLAIMER</h2>
<p><b>This module does low level XML manipulation. It will somehow parse even broken XML</b> <b>and try to do something with it. Do not use it unless you know what you're doing.</b></p> <h2>API</h2> <h3>my $tokens = MKDoc::XML::Tokenizer-&gt;process_data ($some_xml);</h3>
<p>Splits $some_xml into a list of MKDoc::XML::Token objects and returns an array reference to the list of tokens.</p> <h3>my $tokens = MKDoc::XML::Tokenizer-&gt;process_file ('/some/file.xml');</h3>
<p>Same as MKDoc::XML::Tokenizer-&gt;process_data ($some_xml), except that it reads $some_xml from '/some/file.xml'.</p> <h2>NOTES</h2>
<p>MKDoc::XML::Tokenizer works with MKDoc::XML::Token, which can be used when building a full tree is not necessary. If you need to build a tree, look at MKDoc::XML::TreeBuilder.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::Token MKDoc::XML::TreeBuilder</p>
