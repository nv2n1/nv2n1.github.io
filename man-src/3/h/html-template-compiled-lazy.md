---
title: "HTML::Template::Compiled::Lazy(3)"
name: "html-template-compiled-lazy"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled-lazy/"
description: "HTML::Template::Compiled::Lazy – Lazy Loading for HTML::Template::Compiled"
---

<p>HTML::Template::Compiled::Lazy – Lazy Loading for HTML::Template::Compiled</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Template::Compiled::Lazy;
    my $htcl = HTML::Template::Compiled::Lazy-&gt;new(
        # usual parameters for HTML::Template::Compiled
    );
    $htcl-&gt;param(...);
    # file wasn't compiled yet
    print $htcl-&gt;output; # now compile and output!</code></pre><h2>DESCRIPTION</h2>
<p>This class does not compile templates before calling &quot;output()&quot;. This includes &quot;TMPL_INCLUDE&quot;s. This can be useful in CGI environments. If your template has got a lot of includes HTML::Template::Compiled will compile all of them, even if they aren't needed because they are never reached (in a &quot;TMPL_IF&quot;, for example).</p>
<p>HTML::Template::Compiled::Lazy also won't complain if the file does not exist - it will complain when you call &quot;output()&quot;, though.</p>
