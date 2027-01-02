---
title: "Dist::Zilla::Plugin::Test::NoTabs(3)"
name: "dist-zilla-plugin-test-notabs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-test-notabs/"
description: "Dist::Zilla::Plugin::Test::NoTabs – Author tests that ensure hard tabs are not used"
---

<p>Dist::Zilla::Plugin::Test::NoTabs – Author tests that ensure hard tabs are not used</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Test::NoTabs]
    finder = my_finder
    finder = other_finder</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin that runs at the gather files stage, providing the file <i>xt/author/no-tabs.t</i>, a standard Test::NoTabs test.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>This plugin accepts the following options:</p> <h3>&quot;finder&quot;</h3>
<p>This is the name of a FileFinder for finding files to check. The default value is &quot;:InstallModules&quot;, &quot;:ExecFiles&quot; (see also Dist::Zilla::Plugin::ExecDir) and &quot;:TestFiles&quot;; this option can be used more than once.</p>
<p>Other predefined finders are listed in &quot;default_finders&quot; in Dist::Zilla::Role::FileFinderUser. You can define your own with the [FileFinder::ByName] plugin.</p> <h3>&quot;file&quot;</h3>
<p>a filename to also test, in addition to any files found earlier. This option can be repeated to specify multiple additional files.</p> <h3>&quot;filename&quot;</h3>
<p>The filename of the test to add - defaults to <i>xt/author/no-tabs.t</i>.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::NoTabs</li> <li>Test::Tabs</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Noel Maddy &lt;zhtwnpanta@gmail.com&gt;</li>
</ul>
