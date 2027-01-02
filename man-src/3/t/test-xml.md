---
title: "Test::XML(3)"
name: "test-xml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-xml/"
description: "Test::XML – Compare XML in perl tests"
---

<p>Test::XML – Compare XML in perl tests</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::XML tests =&gt; 3;
  is_xml( '&lt;foo /&gt;', '&lt;foo&gt;&lt;/foo&gt;' );   # PASS
  is_xml( '&lt;foo /&gt;', '&lt;bar /&gt;' );       # FAIL
  isnt_xml( '&lt;foo /&gt;', '&lt;bar /&gt;' );     # PASS
  is_well_formed_xml('&lt;foo/&gt;');               # PASS
  is_well_formed_xml('&lt;foo&gt;');                # FAIL</code></pre><h2>DESCRIPTION</h2>
<p>This module contains generic XML testing tools. See below for a list of other modules with functions relating to specific XML modules.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>is_xml ( GOT, EXPECTED [, TESTNAME ] )</dt> 
<dd>This function compares GOT and EXPECTED, both of which are strings of XML. The comparison works semantically and will ignore differences in syntax which are meaningless in xml, such as different quote characters for attributes, order of attributes or empty tag styles. <p>Returns true or false, depending upon test success.</p> </dd> 
<dt>isnt_xml( GOT, MUST_NOT_BE [, TESTNAME ] )</dt> 
<dd>This function is similar to <b>is_xml()</b>, except that it will fail if GOT and MUST_NOT_BE are identical.</dd> 
<dt>is_well_formed_xml( XML [, TESTNAME ] )</dt> 
<dd>This function determines whether or not a given XML string is parseable as XML.</dd> 
<dt>is_good_xml ( XML [, TESTNAME ] )</dt> 
<dd>This is an alias for <b>is_well_formed_xml()</b>.</dd>
</dl> <h2>NOTES</h2>
<p>There are several features of XML::SemanticDiff that may suprise you if you are not aware of them. In particular:</p>
<ul> <li>Leading and trailing whitespace is always stripped, even in elements with character content.</li> <li>Whitespace inside character content is always stripped down to a single space.</li> <li>In mixed content elements (ie: an element with both text and elements beneath it), all text is treated as a single value.</li> <li>The order of elements is ignored.</li>
</ul> <h2>SEE ALSO</h2>
<p>Test::XML::SAX, Test::XML::Twig.</p>
<p>Test::More, XML::SemanticDiff.</p> <h2>AUTHOR</h2>
<p>Dominic Mitchell, &lt;cpan2 (at) semantico.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002 by semantico</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
