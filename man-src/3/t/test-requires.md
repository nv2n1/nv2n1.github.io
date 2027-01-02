---
title: "Test::Requires(3)"
name: "test-requires"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-requires/"
description: "Test::Requires – Checks to see if the module can be loaded"
---

<p>Test::Requires – Checks to see if the module can be loaded</p> <h2>SYNOPSIS</h2>
<pre><code>    # in your Makefile.PL
    use inc::Module::Install;
    test_requires 'Test::Requires';
    # in your test
    use Test::More tests =&gt; 10;
    use Test::Requires {
        'HTTP::MobileAttribute' =&gt; 0.01, # skip all if HTTP::MobileAttribute doesn't installed
    };
    isa_ok HTTP::MobileAttribute-&gt;new, 'HTTP::MobileAttribute::NonMobile';
    # or
    use Test::More tests =&gt; 10;
    use Test::Requires qw( 
        HTTP::MobileAttribute
    );
    isa_ok HTTP::MobileAttribute-&gt;new, 'HTTP::MobileAttribute::NonMobile';
    # or
    use Test::More tests =&gt; 10;
    use Test::Requires;
    test_requires 'Some::Optional::Test::Required::Modules';
    isa_ok HTTP::MobileAttribute-&gt;new, 'HTTP::MobileAttribute::NonMobile';</code></pre><h2>DESCRIPTION</h2>
<p>Test::Requires checks to see if the module can be loaded.</p>
<p>If this fails rather than failing tests this <b>skips all tests</b>.</p>
<p>Test::Requires can also be used to require a minimum version of Perl:</p>

<pre>    use Test::Requires &quot;5.010&quot;;  # quoting is necessary!!
    
    # or
    use Test::Requires &quot;v5.10&quot;;
</pre> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom @*(#RJKLFHFSDLJF gmail.com&gt;</p> <h2>THANKS TO</h2>
<pre>    kazuho++ # some tricky stuff
    miyagawa++ # original code from t/TestPlagger.pm
    tomyhero++ # reported issue related older test::builder
    tobyink++ # documented that Test::Requires &quot;5.010&quot; works
</pre> <h2>ENVIRONMENT</h2>
<p>If the &quot;RELEASE_TESTING&quot; environment variable is true, then instead of skipping tests, Test::Requires bails out.</p> <h2>SEE ALSO</h2>
<p>&quot;TestPlagger.pm&quot; in t</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
