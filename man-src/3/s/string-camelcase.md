---
title: "String::CamelCase(3)"
name: "string-camelcase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-camelcase/"
description: "String::CamelCase – camelcase, de-camelcase"
---

<p>String::CamelCase – camelcase, de-camelcase</p> <h2>VERSION</h2>
<p>Version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> use String::CamelCase qw(camelize decamelize wordsplit);
 print camelize("some_keyword");  # ==&gt; SomeKeyword
 print decamelize("SomeKeyword"); # ==&gt; some_keyword
 print wordsplit("some_keyword"); # ==&gt; (some, keyword)
 print wordsplit("SomeKeyword");  # ==&gt; (Some, Keyword)</code></pre><h2>EXPORT</h2>
<p>This module can export two functions, &quot;camelize&quot; and &quot;decamelize&quot;.</p> <h2>FUNCTIONS</h2> <h3>camelize($under_score)</h3>
<p>convert from under_score text to CamelCase one.</p> <h3>decamelize($CamelCase)</h3>
<p>convert from CamelCase text to under_score one.</p> <h3>wordsplit($str)</h3> <h2>AUTHOR</h2>
<p>YAMASHINA Hio, &quot;&lt;hio at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-string-camelcase at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=String-CamelCase&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc String::CamelCase
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/String-CamelCase&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/String-CamelCase&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=String-CamelCase&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/String-CamelCase&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>CamelCase(en.wikipedia.org) &lt;http://en.wikipedia.org/wiki/CamelCase&gt;</p>
<p>CamelCase(ja.wikipedia.org) &lt;http://ja.wikipedia.org/wiki/%E3%82%AD%E3%83%A3%E3%83%A1%E3%83%AB%E3%82%B1%E3%83%BC%E3%82%B9&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 YAMASHINA Hio, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
