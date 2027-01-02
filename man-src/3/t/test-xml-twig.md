---
title: "Test::XML::Twig(3)"
name: "test-xml-twig"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-xml-twig/"
description: "Test::XML::Twig – Test XML::Twig handlers"
---

<p>Test::XML::Twig – Test XML::Twig handlers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::XML::Twig tests =&gt; 2;
  use My::Twig qw( handler );
  test_twig_handler(
      \&amp;handler,
      '&lt;foo/&gt;', '&lt;bar/&gt;',
      'turns foo to bar',
  );
  test_twig_handlers(
      { twig_handlers =&gt; { 'foo' =&gt; \&amp;handler } },
      '&lt;foo/&gt;', '&lt;bar/&gt;',
      'turns foo into bar',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module is for testing XML::Twig handlers.</p> <h2>FUNCTIONS</h2>
<p>All functions are exported.</p>
<dl> 
<dt>get_twig ( INPUT [, ARGS ] )</dt> 
<dd>Return a parsed twig of INPUT, or undef on parse failure. Optionally, ARGS may be supplied as a set of hash-like parameters to be passed into the twig constructor.</dd> 
<dt>test_twig_handler ( HANDLER, INPUT, EXPECTED, TESTNAME [, COND ] )</dt> 
<dd>Parse INPUT, using HANDLER as a <i>twig_handler</i> (i.e: it gets called after the parse tree has been built). Tests that the result is the same as EXPECTED (which can be either a string of XML or a quoted regex). HANDLER must be a code ref. <p>Optionally, COND can be supplied. Instead of the handler being called with the root element of INPUT, COND will be used with <b>first_child()</b> to select an alternative element.</p> <p>Returns true / false depending upon test success.</p> </dd> 
<dt>test_twig_handlers ( ARGS, INPUT, EXPECTED, TESTNAME )</dt> 
<dd>This is similar to <b>test_twig_handler()</b>, but with more flexibility. The first argument, ARGS, is a hash reference which can be used to specify any of the ordinary parameters to twig's constructor. This lets you test things like <i>start_tag_handlers</i>, as well as multiple <i>twig_handler</i>s together.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Test::More, Test::XML, XML::Twig.</p> <h2>AUTHOR</h2>
<p>Dominic Mitchell, &lt;cpan2 (at) semantico.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002 by semantico</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
