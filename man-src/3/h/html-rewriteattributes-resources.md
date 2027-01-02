---
title: "HTML::RewriteAttributes::Resources(3)"
name: "html-rewriteattributes-resources"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-rewriteattributes-resources/"
description: "HTML::RewriteAttributes::Resources – concise resource-link rewriting"
---

<p>HTML::RewriteAttributes::Resources – concise resource-link rewriting</p> <h2>SYNOPSIS</h2>
<pre><code>    # writing some HTML email I see..
    $html = HTML::RewriteAttributes::Resources-&gt;rewrite($html, sub {
        my $uri = shift;
        my $content = render_template($uri);
        my $cid = generate_cid_from($content);
        $mime-&gt;attach($cid =&gt; content);
        return "cid:$cid";
    });
    # need to inline CSS too?
    $html = HTML::RewriteAttributes::Resources-&gt;rewrite($html, sub {
        # see above
    },
    inline_css =&gt; sub {
        my $uri = shift;
        return render_template($uri);
    });
    # need to inline CSS and follow @imports?
    $html = HTML::RewriteAttributes::Resources-&gt;rewrite($html, sub {
        # see above
    },
    inline_css =&gt; sub {
        # see above
    }, inline_imports =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::RewriteAttributes::Resources&quot; is a special case of HTML::RewriteAttributes for rewriting links to resources. This is to facilitate generating, for example, HTML email in an extensible way.</p>
<p>We don't care about how to fetch resources and attach them to the MIME object; that's your job. But you don't have to care about how to rewrite the HTML.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>You don't need to call &quot;new&quot; explicitly - it's done in &quot;rewrite&quot;. It takes no arguments.</p> <h3>&quot;rewrite&quot; HTML, callback[, args] -&gt; HTML</h3>
<p>See the documentation of HTML::RewriteAttributes.</p>
<p>The callback receives as arguments the resource URI (the attribute value), then, in a hash, &quot;tag&quot; and &quot;attr&quot;.</p>
<p><i>Inlining CSS</i></p>
<p>&quot;rewrite&quot; can automatically inline CSS for you.</p>
<p>Passing &quot;inline_css&quot; will invoke that callback to inline &quot;style&quot; tags. The callback receives as its argument the URI to a CSS file, and expects as a return value the contents of that file, so that it may be inlined. Returning &quot;undef&quot; prevents any sort of inlining.</p>
<p>Passing &quot;inline_imports&quot; (a boolean) will look at any inline CSS and call the &quot;inline_css&quot; callback to inline that import.</p>
<p>This keeps track of what CSS has already been inlined, and won't inline a particular CSS file more than once (to prevent import loops).</p> <h2>SEE ALSO</h2>
<p>HTML::RewriteAttributes, HTML::Parser, Email::MIME::CreateHTML</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008-2024 Best Practical Solutions, LLC. HTML::RewriteAttributes::Resources is distributed under the same terms as Perl itself.</p>
