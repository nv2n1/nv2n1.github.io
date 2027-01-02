---
title: "Template::Timer(3)"
name: "template-timer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-timer/"
description: "Template::Timer – Rudimentary profiling for Template Toolkit"
---

<p>Template::Timer – Rudimentary profiling for Template Toolkit</p> <h2>VERSION</h2>
<p>Version 1.00</p> <h2>SYNOPSIS</h2>
<p>Template::Timer provides inline timings of the template processing througout your code. It's an overridden version of Template::Context that wraps the process() and include() methods.</p><p>Using Template::Timer is simple.</p><pre><code>    use Template::Timer;
    my %config = ( # Whatever your config is
        INCLUDE_PATH    =&gt; '/my/template/path',
        COMPILE_EXT     =&gt; '.ttc',
        COMPILE_DIR     =&gt; '/tmp/tt',
    );
    if ( $development_mode ) {
        $config{ CONTEXT } = Template::Timer-&gt;new( %config );
    }
    my $template = Template-&gt;new( \%config );</code></pre><p>Now when you process templates, HTML comments will get embedded in your output, which you can easily grep for. The nesting level is also shown.</p><pre><code>    &lt;!-- TIMER START: L1 process mainmenu/mainmenu.ttml --&gt;
    &lt;!-- TIMER START: L2 include mainmenu/cssindex.tt --&gt;
    &lt;!-- TIMER START: L3 process mainmenu/cssindex.tt --&gt;
    &lt;!-- TIMER END:   L3 process mainmenu/cssindex.tt (17.279 ms) --&gt;
    &lt;!-- TIMER END:   L2 include mainmenu/cssindex.tt (17.401 ms) --&gt;
    ....
    &lt;!-- TIMER END:   L3 process mainmenu/footer.tt (3.016 ms) --&gt;
    &lt;!-- TIMER END:   L2 include mainmenu/footer.tt (3.104 ms) --&gt;
    &lt;!-- TIMER END:   L1 process mainmenu/mainmenu.ttml (400.409 ms) --&gt;</code></pre><p>Note that since INCLUDE is a wrapper around PROCESS, calls to INCLUDEs will be doubled up, and slightly longer than the PROCESS call.</p><h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy at petdance.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-template-timer at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Randal Schwartz, Bill Moseley, and to Gavin Estey for the original code.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of either the GNU Public License v3, or the Artistic License 2.0.</p>

<pre>    * http://www.gnu.org/copyleft/gpl.html
    * http://www.opensource.org/licenses/artistic-license-2.0.php
</pre>
