---
title: "GooCanvas2::CairoTypes(3)"
name: "goocanvas2-cairotypes"
section: "3"
letter: "g"
url: "/docs/linux/man/3-goocanvas2-cairotypes/"
description: "GooCanvas2::CairoTypes – Bridge between GooCanvas2 and Cairo types"
---

<p>GooCanvas2::CairoTypes – Bridge between GooCanvas2 and Cairo types</p> <h2>SYNOPSIS</h2>
<pre><code>        use GooCanvas2;
        use GooCanvas2::CairoTypes;
        my $pattern = Cairo::SolidPattern-&gt;create_rgba(0, 0, 0, 0);
        my $rect = GooCanvas2::CanvasRect-&gt;new(
                ...,
                'fill-pattern' =&gt; $pattern,  # fails without CairoTypes, just works with
        );
        # Sometimes (but not always, no idea why) this fails:
        $rect-&gt;get('fill-pattern')-&gt;set_filter('linear);
        # Here's the solution:
        GooCanvas2::CairoTypes::cairoize_pattern($rect-&gt;get('fill-pattern'))
                -&gt;set_filter('linear);</code></pre><h2>DESCRIPTION</h2>
<p>There is an issue in the interaction between GooCanvas, GObject Introspection, Cairo, and their Perl bindings, which causes some functionality to be unusable from Perl side. This is better described here &lt;https://stackoverflow.com/questions/64625955/cairosolidpattern-is-not-of-type-goocanvas2cairopattern&gt;, and there was an attempt &lt;https://gitlab.gnome.org/GNOME/goocanvas/-/merge_requests/9&gt; to fix it upstream. Until it's fixed, this can serve as a workaround for it.</p>
<p>Currently this module only &quot;fixes&quot; &quot;Cairo::Pattern/GooCanvas2::CairoPattern&quot; interop. For certain calls it just works if this module was included; for some other calls you need to explicitly convert the type.</p>
<p>If you have any idea how to fix those cases to not require such call, or need to bridge more types, pull requests &lt;https://github.com/DarthGandalf/GooCanvas2-CairoTypes&gt; are welcome!</p> <h2>AUTHOR</h2>
<p>Alexey Sokolov, &lt;sokolov@google.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2021 by Google</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.22.3 or, at your option, any later version of Perl 5 you may have available.</p>
