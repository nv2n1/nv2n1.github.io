---
title: "Dist::Zilla::Util(3)"
name: "dist-zilla-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-util/"
description: "Dist::Zilla::Util – random snippets of code that Dist::Zilla wants"
---

<p>Dist::Zilla::Util – random snippets of code that Dist::Zilla wants</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>abstract_from_file</h3>
<p>This method, <i>which is likely to change or go away</i>, tries to guess the abstract of a given file, assuming that it's Perl code. It looks for a POD &quot;=head1&quot; section called &quot;NAME&quot; or a comment beginning with &quot;ABSTRACT:&quot;.</p> <h3>expand_config_package_name</h3>
<pre>  my $pkg_name = Dist::Zilla::Util-&gt;expand_config_package_name($string);
</pre>
<p>This method, <i>which is likely to change or go away</i>, rewrites the given string into a package name.</p>
<p>Prefixes are rewritten as follows:</p>
<ul> <li>&quot;=&quot; becomes nothing</li> <li>&quot;@&quot; becomes &quot;Dist::Zilla::PluginBundle::&quot;</li> <li>&quot;%&quot; becomes &quot;Dist::Zilla::Stash::&quot;</li> <li>otherwise, &quot;Dist::Zilla::Plugin::&quot; is prepended</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
