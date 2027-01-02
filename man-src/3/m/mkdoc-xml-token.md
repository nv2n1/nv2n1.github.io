---
title: "MKDoc::XML::Token(3)"
name: "mkdoc-xml-token"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-token/"
description: "MKDoc::XML::Token – XML Token Object"
---

<p>MKDoc::XML::Token – XML Token Object</p> <h2>SYNOPSIS</h2>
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
<p>MKDoc::XML::Token is an object representing an XML token produced by MKDoc::XML::Tokenizer.</p>
<p>It has a set of methods to identify the type of token it is, as well as to help building a parsed tree as in MKDoc::XML::TreeBuilder.</p> <h2>API</h2> <h3>my $token = new MKDoc::XML::Token ($string_token);</h3>
<p>Constructs a new MKDoc::XML::Token object.</p> <h3>my $string_token = $token-&gt;<b>as_string()</b>;</h3>
<p>Returns the string representation of this token so that:</p>

<pre>  MKDoc::XML::Token-&gt;new ($token)-&gt;as_string eq $token
</pre>
<p>is a tautology.</p> <h3>my $node = $token-&gt;<b>leaf()</b>;</h3>
<p>If this token is not an opening tag, this method will return its corresponding node structure as returned by $token-&gt;<b>text()</b>, $token-&gt;<b>tag_self_close()</b>, etc.</p>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>pseudotag()</b>;</h3>
<p>If this token is a comment, declaration or processing instruction, this method will return $token-&gt;<b>tag_comment()</b>, $<b>token_declaration()</b> or $token-&gt;<b>pi()</b> resp.</p>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>tag()</b>;</h3>
<p>If this token is an opening, closing, or self closing tag, this method will return $token-&gt;<b>tag_open()</b>, $token-&gt;<b>tag_close()</b> or $token-&gt;<b>tag_self_close()</b> resp.</p>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>comment()</b>;</h3>
<p>If this token object represents a declaration, the following structure is returned:</p>

<pre>  # this is &lt;!-- I like Pie. Pie is good --&gt;
  {
      _tag   =&gt; '~comment',
      text   =&gt; ' I like Pie. Pie is good ',
  }
</pre>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>declaration()</b>;</h3>
<p>If this token object represents a declaration, the following structure is returned:</p>

<pre>  # this is &lt;!DOCTYPE foo&gt;
  {
      _tag   =&gt; '~declaration',
      text   =&gt; 'DOCTYPE foo',
  }
</pre>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>pi()</b>;</h3>
<p>If this token object represents a processing instruction, the following structure is returned:</p>

<pre>  # this is &lt;?xml version=&quot;1.0&quot; charset=&quot;UTF-8&quot;?&gt;
  {
      _tag   =&gt; '~pi',
      text   =&gt; 'xml version=&quot;1.0&quot; charset=&quot;UTF-8&quot;',
  }
</pre>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>tag_open()</b>;</h3>
<p>If this token object represents an opening tag, the following structure is returned:</p>

<pre>  # this is &lt;aTag foo=&quot;bar&quot; baz=&quot;buz&quot;&gt;
  {
      _tag   =&gt; 'aTag',
      _open  =&gt; 1,
      _close =&gt; 0,
      foo    =&gt; 'bar',
      baz    =&gt; 'buz',
  }
</pre>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>tag_close()</b>;</h3>
<p>If this token object represents a closing tag, the following structure is returned:</p>

<pre>  # this is &lt;/aTag&gt;
  {
      _tag   =&gt; 'aTag',
      _open  =&gt; 0,
      _close =&gt; 1,
  }
</pre>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>tag_self_close()</b>;</h3>
<p>If this token object represents a self-closing tag, the following structure is returned:</p>

<pre>  # this is &lt;aTag foo=&quot;bar&quot; baz=&quot;buz&quot; /&gt;
  {
      _tag   =&gt; 'aTag',
      _open  =&gt; 1,
      _close =&gt; 1,
      foo    =&gt; 'bar',
      baz    =&gt; 'buz',
  }
</pre>
<p>Returns undef otherwise.</p> <h3>my $node = $token-&gt;<b>text()</b>;</h3>
<p>If this token object represents a piece of text, then this text is returned. Returns undef otherwise. TRAP! $token-&gt;<b>text()</b> returns a false value if this text happens to be '0' or ''. So really you should use:</p>

<pre>  if (defined $token-&gt;text()) {
    ... do stuff...
  }
</pre> <h2>NOTES</h2>
<p>MKDoc::XML::Token works with MKDoc::XML::Tokenizer, which can be used when building a full tree is not necessary. If you need to build a tree, look at MKDoc::XML::TreeBuilder.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::Tokenizer MKDoc::XML::TreeBuilder</p>
