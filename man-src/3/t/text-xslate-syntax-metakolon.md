---
title: "Text::Xslate::Syntax::Metakolon(3)"
name: "text-xslate-syntax-metakolon"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-syntax-metakolon/"
description: "Text::Xslate::Syntax::Metakolon – The same as Kolon but using [% ... %] tags"
---

<p>Text::Xslate::Syntax::Metakolon – The same as Kolon but using [% ... %] tags</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Xslate;
    my $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'Metakolon',
    );
    print $tx-&gt;render_string(
        'Hello, [% $dialect %] world!',
        { dialect =&gt; 'Metakolon' }
    );</code></pre><h2>DESCRIPTION</h2>
<p>Metakolon is the same as Kolon except for using &quot;[% ... %]&quot; tags and &quot;%% ...&quot; line code, instead of &quot;&lt;: ... :&gt;&quot; and &quot;: ...&quot;.</p>
<p>This may be useful when you want to produce Xslate templates by itself.</p>
<p>See Text::Xslate::Syntax::Kolon for details.</p> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
