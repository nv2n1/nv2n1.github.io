---
title: "Test::BDD::Cucumber::Util(3)"
name: "test-bdd-cucumber-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-util/"
description: "Test::BDD::Cucumber::Util – Some functions used throughout the code"
---

<p>Test::BDD::Cucumber::Util – Some functions used throughout the code</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Some functions used throughout the code</p> <h2>FUNCTIONS</h2> <h3>bs_quote</h3> <h3>bs_unquote</h3>
<p>bs_quote() &quot;makes safe&quot; strings with backslashed characters in it, so other operations can be done on them. &quot;bs_unquote&quot; goes the other way.</p>

<pre> $string = &quot;foo \&lt;bar\&gt; &lt;baz&gt;&quot;;
 $string = bs_quote( $string );
 $string =~ s/&lt;([^&gt;]+)&gt;/&quot;$1&quot;/g;
 $string = bs_unquote( $string );
 $string eq 'foo &lt;bar&gt; &quot;baz&quot;';
</pre> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
