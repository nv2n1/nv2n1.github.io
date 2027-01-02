---
title: "Pithub::Markdown(3)"
name: "pithub-markdown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-markdown/"
description: "Pithub::Markdown – Github v3 Markdown API"
---

<p>Pithub::Markdown – Github v3 Markdown API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>ATTRIBUTES</h2> <h3>mode</h3>
<p>The rendering mode. Can be either:</p>
<ul> <li>&quot;markdown&quot; to render a document in plain Markdown, just like README.md files are rendered.</li> <li>&quot;gfm&quot; to render a document in GitHub Flavored Markdown, which creates links for user mentions as well as references to SHA-1 hashes, issues, and pull requests.</li>
</ul> <h3>context</h3>
<p>The repository context to use when creating references in &quot;gfm&quot; mode. Omit this parameter when using &quot;markdown&quot; mode.</p> <h2>METHODS</h2> <h3>render</h3>
<p>Render an arbitrary Markdown document</p>

<pre>    POST /markdown
</pre>
<p>Example:</p>

<pre>    use Pithub::Markdown;
    my $response = Pithub::Markdown-&gt;new-&gt;render(
        data =&gt; {
            text =&gt; &quot;Hello world github/linguist#1 **cool**, and #1!&quot;,
            context =&gt; &quot;github/gollum&quot;,
            mode =&gt; &quot;gfm&quot;,
        },
    );
    # Note that response is NOT in JSON, so -&gt;content will die
    my $html = $response-&gt;raw_content;
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
