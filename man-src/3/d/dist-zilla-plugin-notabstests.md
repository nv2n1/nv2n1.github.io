---
title: "Dist::Zilla::Plugin::NoTabsTests(3)"
name: "dist-zilla-plugin-notabstests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-notabstests/"
description: "Dist::Zilla::Plugin::NoTabsTests – (DEPRECATED) Release tests making sure hard tabs aren't used"
---

<p>Dist::Zilla::Plugin::NoTabsTests – (DEPRECATED) Release tests making sure hard tabs aren't used</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [NoTabsTests]
    module_finder = my_finder
    script_finder = other_finder</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin that runs at the gather files stage, providing the file <i>xt/release/no-tabs.t</i>, a standard Test::NoTabs test.</p>
<p>THIS MODULE IS DEPRECATED. Please use Dist::Zilla::Plugin::Test::NoTabs instead. it may be removed at a later time (but not before October 2014).</p>
<p>In the meantime, it will continue working -- although with a warning. Refer to the replacement for the actual documentation.</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
