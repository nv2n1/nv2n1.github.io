---
title: "Text::Xslate::Bridge(3)"
name: "text-xslate-bridge"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-bridge/"
description: "Text::Xslate::Bridge – The interface base class to import methods"
---

<p>Text::Xslate::Bridge – The interface base class to import methods</p> <h2>SYNOPSIS</h2>
<pre><code>    package SomeTemplate::Bridge::Xslate;
    use parent qw(Text::Xslate::Bridge);
    __PACKAGE__-&gt;bridge(
        nil    =&gt; \%nil_methods,
        scalar =&gt; \%scalar_methods,
        array  =&gt; \%array_methods,
        hash   =&gt; \%hash_methods,
        function =&gt; \%functions,
    );
    # in your script
    use Text::Xslate;
    my $tx = Text::Xslate-&gt;new(
        module =&gt; [
            'SomeTemplate::Bridge::Xslate'
                =&gt; [-exclude =&gt; [qw(hash::keys hash::values)]],
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module is the base class for adaptor classes.</p> <h2>INTERFACE</h2> <h3>&quot;__PACKAGE__-&gt;bridge(@mapping) :Void&quot;</h3>
<p>Install a bridge module that has method <i>@mapping</i><i></i>. See &quot;example/bridge.pl&quot; for more an example.</p> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Text::Xslate::Bridge::TT2</p>
<p>Text::Xslate::Bridge::TT2Like</p>
<p>Text::Xslate::Bridge::Alloy</p>
