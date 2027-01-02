---
title: "Test::HTML::Tidy5(3)"
name: "test-html-tidy5"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-html-tidy5/"
description: "Test::HTML::Tidy5 – Test::More-style wrapper around HTML::Tidy5"
---

<p>Test::HTML::Tidy5 – Test::More-style wrapper around HTML::Tidy5</p> <h2>VERSION</h2>
<p>Version 1.06</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::HTML::Tidy5 tests =&gt; 4;
    my $table = build_display_table();
    html_tidy_ok( $table, 'Built display table properly' );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few convenience methods for testing exception based code. It is built with Test::Builder and plays happily with Test::More and friends.</p>
<p>If you are not already familiar with Test::More now would be the time to go take a look.</p> <h2>EXPORT</h2>
<p>&quot;html_tidy_ok&quot;</p> <h3>html_tidy_ok( [$tidy, ] $html, $name )</h3>
<p>Checks to see if $html is a valid HTML document.</p>
<p>If you pass an HTML::Tidy5 object, html_tidy_ok() will use that for its settings.</p>

<pre>    my $tidy = HTML::Tidy5-&gt;new( {config_file =&gt; 'path/to/config'} );
    $tidy-&gt;ignore( type =&gt; TIDY_WARNING, type =&gt; TIDY_INFO );
    html_tidy_ok( $tidy, $content, &quot;Web page is OK, ignoring warnings and info' );
</pre>
<p>Otherwise, it will use the default rules.</p>

<pre>    html_tidy_ok( $content, &quot;Web page passes ALL tests&quot; );
</pre> <h3>html_fragment_tidy_ok( [$tidy, ] $html, $name )</h3>
<p>Works the same as &quot;html_tidy_ok&quot;, but first wraps it up an HTML document. This is useful for when want to validate self-contained snippets of HTML, such as from templates or an HTML feed from a third party, and check that it is valid.</p> <h2>BUGS</h2>
<p>All bugs and requests are now being handled through GitHub.</p>

<pre>    https://github.com/petdance/html-lint/issues
</pre>
<p>DO NOT send bug reports to http://rt.cpan.org/.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2018 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
<p>http://www.opensource.org/licenses/Artistic-2.0</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;andy@petdance.com&quot;</p>
