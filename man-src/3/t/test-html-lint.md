---
title: "Test::HTML::Lint(3)"
name: "test-html-lint"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-html-lint/"
description: "Test::HTML::Lint – Test::More-style wrapper around HTML::Lint"
---

<p>Test::HTML::Lint – Test::More-style wrapper around HTML::Lint</p> <h2>VERSION</h2>
<p>Version 2.32</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::HTML::Lint tests =&gt; 4;
    my $table = build_display_table();
    html_ok( $table, 'Built display table properly' );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few convenience methods for testing exception based code. It is built with Test::Builder and plays happily with Test::More and friends.</p>
<p>If you are not already familiar with Test::More now would be the time to go take a look.</p> <h2>EXPORT</h2>
<p>&quot;html_ok&quot;</p> <h3>html_ok( [$lint, ] $html, $name )</h3>
<p>Checks to see if $html is a valid HTML document, including checks for having &quot;&lt;html&gt;&quot;, &quot;&lt;head&gt;&quot;, &quot;&lt;title&gt;&gt;&quot; and &quot;&lt;body&gt;&quot; tags.</p>
<p>If you're checking something that is only a fragment of an HTML document, use &quot;html_fragment_ok()&quot;.</p>
<p>If you pass an HTML::Lint object, &quot;html_ok()&quot; will use that for its settings.</p>

<pre>    my $lint = new HTML::Lint( only_types =&gt; STRUCTURE );
    html_ok( $lint, $content, &quot;Web page passes structural tests only&quot; );
</pre>
<p>Otherwise, it will use the default rules.</p>

<pre>    html_ok( $content, &quot;Web page passes ALL tests&quot; );
</pre>
<p>Note that if you pass in your own HTML::Lint object, &quot;html_ok()&quot; will clear its errors before using it.</p> <h3>html_fragment_ok( [$lint, ] $html, $name )</h3>
<p>Checks that $fragment is valid HTML, but not necessarily a valid HTML document.</p>
<p>For example, this is a valid fragment, but not a valid HTML document:</p>

<pre>    &lt;body&gt;
        &lt;p&gt;Lorem ipsum&lt;/p&gt;
    &lt;/body&gt;
</pre>
<p>because it doesn't contain &quot;&lt;html&gt;&quot; and &quot;&lt;head&gt;&quot; tags. If you want to check that it is a valid document, use &quot;html_ok()&quot;.</p>
<p>If you pass an HTML::Lint object, &quot;html_fragment_ok()&quot; will use that for its settings.</p>

<pre>    my $lint = new HTML::Lint( only_types =&gt; STRUCTURE );
    html_fragment_ok( $lint, $content, 'Web page passes structural tests only' );
</pre>
<p>Otherwise, it will use the default rules.</p>

<pre>    html_fragment_ok( $content, 'Fragment passes ALL tests' );
</pre>
<p>Note that if you pass in your own HTML::Lint object, &quot;html_fragment_ok()&quot; will clear its errors before using it.</p> <h2>BUGS</h2>
<p>All bugs and requests are now being handled through GitHub.</p>

<pre>    https://github.com/petdance/html-lint/issues
</pre>
<p>DO NOT send bug reports to http://rt.cpan.org/.</p> <h2>TO DO</h2>
<p>There needs to be a &quot;html_table_ok()&quot; to check that the HTML is a self-contained, well-formed table, and then a comparable one for &quot;html_page_ok()&quot;.</p>
<p>If you think this module should do something that it doesn't do at the moment please let me know.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to chromatic and Michael G Schwern for the excellent Test::Builder, without which this module wouldn't be possible.</p>
<p>Thanks to Adrian Howard for writing Test::Exception, from which most of this module is taken.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2018 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
<p>http://www.opensource.org/licenses/Artistic-2.0</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;andy@petdance.com&quot;</p>
