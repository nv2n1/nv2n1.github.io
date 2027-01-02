---
title: "Dist::Zilla::Plugin::FakeRelease(3)"
name: "dist-zilla-plugin-fakerelease"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-fakerelease/"
description: "Dist::Zilla::Plugin::FakeRelease – fake plugin to test release"
---

<p>Dist::Zilla::Plugin::FakeRelease – fake plugin to test release</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>    [FakeRelease]
    user = CPANAUTHORID ; # optional.</code></pre><h2>DESCRIPTION</h2>
<p>This plugin is a Releaser that does nothing. It is directed to plugin authors, who may need a dumb release plugin to test their shiny plugin implementing BeforeRelease and AfterRelease.</p>
<p>When this plugin does the release, it will just log a message and finish.</p>
<p>If you set the environment variable &quot;DZIL_FAKERELEASE_FAIL&quot; to a true value, the plugin will die instead of doing nothing. This can be useful for authors wanting to test reliably that release failed.</p>
<p>You can optionally provide the 'user' parameter, which defaults to 'AUTHORID', which will allow things that depend on this metadata ( Sometimes provided by UploadToCPAN ) to still work. ( For example: Dist::Zilla::Plugin::Twitter )</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: ConfirmRelease, UploadToCPAN.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
