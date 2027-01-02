---
title: "Test::XML::SAX(3)"
name: "test-xml-sax"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-xml-sax/"
description: "Test::XML::SAX – Test XML::SAX handlers"
---

<p>Test::XML::SAX – Test XML::SAX handlers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::XML::SAX tests =&gt; 1;
  use My::XML::Filter;
  my $handler = My::XML::Filter-&gt;new;
  test_sax( $handler, '&lt;foo /&gt;', '&lt;bar/&gt;', 'translates foo to bar' );
  # ... In Another File ...
  use Test::XML::SAX; use My::XML::Filter;
  
  sub do_tests {
      my $handler = My::XML::Filter-&gt;new;
      test_sax( $handler, '&lt;foo /&gt;', '&lt;bar/&gt;', 'translates foo to bar' );
  }
  test_all_sax_parsers( \&amp;do_tests, 1 );</code></pre><h2>DESCRIPTION</h2>
<p>This module is for testing XML::SAX handlers.</p> <h2>FUNCTIONS</h2>
<p>All functions are exported.</p>
<dl> 
<dt>test_sax ( HANDLER, INPUT, EXPECTED [, TESTNAME ] )</dt> 
<dd>This function will process INPUT using HANDLER, and compare the result with EXPECTED. TESTNAME can optionally be used to name the test in the output (a good idea).</dd> 
<dt>test_all_sax_parsers ( SUB [, NUMTESTS ] )</dt> 
<dd>This function will repeat a set of tests for all installed SAX parsers. SUB must be a coderef to run a series of tests. NUMTESTS is the number of tests inside SUB. <p><b>NB</b>: You must not issue a plan to Test::More if you call this function! The plan will be set for you, according to the number of parsers installed and NUMTESTS. This also means that you must not have any tests outside of SUB or you will get an error.</p> <p>When SUB is called, it will be passed two arguments. The name of the parser being used and the number of tests. It can use this information to decide whether or not to skip this set of tests.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Test::More, Test::XML, XML::SAX.</p> <h2>AUTHOR</h2>
<p>Dominic Mitchell, &lt;cpan2 (at) semantico.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002 by semantico</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
