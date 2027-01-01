---
title: "Text::Xslate::HashWithDefault(3)"
name: "text-xslate-hashwithdefault"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-hashwithdefault/"
description: "Text::Xslate::HashWithDefault – Helper class to fill in default values"
---

<p>Text::Xslate::HashWithDefault – Helper class to fill in default values</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Xslate::Util qw(hash_with_default);
    my $hash_ref = hash_with_default({ }, sub { "FILLME('@_')" });
    print $hash_ref-&gt;{foo}; # FILLME('foo')</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper class to provide hash_with_default() functionality, which is useful for debugging.</p>
<p>See Text::Xslate::Manual::Debugging for details.</p>
