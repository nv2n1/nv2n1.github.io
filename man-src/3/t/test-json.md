---
title: "Test::JSON(3)"
name: "test-json"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-json/"
description: "Test::JSON – Test JSON data"
---

<p>Test::JSON – Test JSON data</p> <h2>VERSION</h2>
<p>Version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code> use Test::JSON;
 is_valid_json $json,                 '... json is well formed';
 is_json       $json, $expected_json, '... and it matches what we expected';</code></pre><h2>EXPORT</h2>
<ul> <li>is_valid_json</li> <li>is_json</li>
</ul> <h2>DESCRIPTION</h2>
<p>JavaScript Object Notation (JSON) is a lightweight data interchange format. Test::JSON makes it easy to verify that you have built valid JSON and that it matches your expected output.</p>
<p>See &lt;http://www.json.org/&gt; for more information.</p> <h2>TESTS</h2> <h3>is_valid_json</h3>
<pre> is_valid_json $json, '... json is well formed';
</pre>
<p>Test passes if the string passed is valid JSON.</p> <h3>is_json</h3>
<pre> is_json $json, $expected_json, '... and it matches what we expected';
</pre>
<p>Test passes if the two JSON strings are valid JSON and evaluate to the same data structure.</p>
<p>Test::Differences is used to provide easy diagnostics of why the JSON structures did not match. For example:</p>

<pre>   Failed test '... and identical JSON should match'
   in t/10testjson.t at line 14.
 +----+---------------------------+---------------------------+
 | Elt|Got                        |Expected                   |
 +----+---------------------------+---------------------------+
 |   0|{                          |{                          |
 |   1|  bool =&gt; '1',             |  bool =&gt; '1',             |
 |   2|  description =&gt; bless( {  |  description =&gt; bless( {  |
 |   3|    value =&gt; undef         |    value =&gt; undef         |
 |   4|  }, 'JSON::NotString' ),  |  }, 'JSON::NotString' ),  |
 |   5|  id =&gt; '1',               |  id =&gt; '1',               |
 *   6|  name =&gt; 'foo'            |  name =&gt; 'fo'             *
 |   7|}                          |}                          |
 +----+---------------------------+---------------------------+
</pre> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe, &quot;&lt;ovid@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-json@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-JSON&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SEE ALSO</h2>
<p>This test module uses JSON::Any and Test::Differences.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The development of this module was sponsored by Kineticode, &lt;http://www.kineticode.com/&gt;, the leading provider of services for the Bricolage content management system, &lt;http://www.bricolage.cc/&gt;.</p>
<p>Thanks to Makamaka Hannyaharamitu &quot;makamaka@cpan.org&quot; for a patch to make this work with JSON 2.0.</p>
<p>Thanks to Stevan Little for suggesting a switch to JSON::Any. This makes it easier for this module to work with whatever JSON module you have installed.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2007 Curtis &quot;Ovid&quot; Poe, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
