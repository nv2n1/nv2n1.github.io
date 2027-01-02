---
title: "Dist::Zilla::Plugin::CheckExtraTests(3)"
name: "dist-zilla-plugin-checkextratests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-checkextratests/"
description: "Dist::Zilla::Plugin::CheckExtraTests – check xt tests before release"
---

<p>Dist::Zilla::Plugin::CheckExtraTests – check xt tests before release</p> <h2>VERSION</h2>
<p>version 0.029</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [CheckExtraTests]</code></pre><h2>DESCRIPTION</h2>
<p>Runs all xt tests before release. Dies if any fail. Sets RELEASE_TESTING and AUTHOR_TESTING.</p>
<p>If you use Dist::Zilla::Plugin::TestRelease, you should consider using Dist::Zilla::Plugin::RunExtraTests instead, which enables xt tests to run as part of &quot;[TestRelease]&quot; and is thus a bit more efficient as the distribution is only built once for testing.</p> <h2>ATTRIBUTES</h2> <h3>default_jobs</h3>
<p>This attribute is the default value that should be used as the &quot;jobs&quot; argument for prerelease tests.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Dist::Zilla</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Dist-Zilla-Plugin-CheckExtraTests/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Dist-Zilla-Plugin-CheckExtraTests&gt;</p>

<pre>  git clone https://github.com/dagolden/Dist-Zilla-Plugin-CheckExtraTests.git
</pre> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Christopher J. Madsen &lt;cjm@cpan.org&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>David H. Adler &lt;dha@pobox.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
