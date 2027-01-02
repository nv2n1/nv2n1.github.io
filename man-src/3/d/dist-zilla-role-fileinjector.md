---
title: "Dist::Zilla::Role::FileInjector(3)"
name: "dist-zilla-role-fileinjector"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-fileinjector/"
description: "Dist::Zilla::Role::FileInjector – something that can add files to the distribution"
---

<p>Dist::Zilla::Role::FileInjector – something that can add files to the distribution</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This role should be implemented by any plugin that plans to add files into the distribution. It provides one method (&quot;add_file&quot;, documented below), which adds a file to the distribution, noting the place of addition.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>add_file</h3>
<pre>  $plugin-&gt;add_file($dzil_file);
</pre>
<p>This adds a file to the distribution, setting the file's &quot;added_by&quot; attribute as it does so.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
