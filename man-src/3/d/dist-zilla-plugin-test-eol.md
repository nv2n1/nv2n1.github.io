---
title: "Dist::Zilla::Plugin::Test::EOL(3)"
name: "dist-zilla-plugin-test-eol"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-test-eol/"
description: "Dist::Zilla::Plugin::Test::EOL – Author tests making sure correct line endings are used"
---

<p>Dist::Zilla::Plugin::Test::EOL – Author tests making sure correct line endings are used</p> <h2>VERSION</h2>
<p>version 0.19</p> <h2>DESCRIPTION</h2>
<p>Generate an author Test::EOL.</p>
<p>This is an extension of Dist::Zilla::Plugin::InlineFiles, providing the file <i>xt/author/eol.t</i>, a standard Test::EOL test.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>This plugin accepts the following options:</p> <h3>&quot;trailing_whitespace&quot;</h3>
<p>If this option is set to a true value, &quot;{ trailing_whitespace =&gt; 1 }&quot; will be passed to &quot;all_perl_files_ok&quot; in Test::EOL. It defaults to 1.</p>
<p>What this option is going to do is test for the lack of trailing whitespace at the end of the lines (also known as &quot;trailing space&quot;).</p> <h3>&quot;finder&quot;</h3>
<p>This is the name of a FileFinder for finding files to check. The default value is &quot;:InstallModules&quot;, &quot;:ExecFiles&quot; (see also Dist::Zilla::Plugin::ExecDir) and &quot;:TestFiles&quot;; this option can be used more than once.</p>
<p>Other predefined finders are listed in &quot;default_finders&quot; in Dist::Zilla::Role::FileFinderUser. You can define your own with the [FileFinder::ByName] plugin.</p> <h3>&quot;file&quot;</h3>
<p>a filename to also test, in addition to any files found earlier. This option can be repeated to specify multiple additional files.</p> <h3>&quot;filename&quot;</h3>
<p>The filename of the test to add - defaults to <i>xt/author/test-eol.t</i>.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>This module is a fork of Dist::Zilla::Plugin::EOLTests and was originally written by Florian Ragwitz. It was forked because the Test:: namespace is preferred for test modules, and because I would prefer to have EOL tests be Author tests.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Test::EOL</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Test-EOL&gt; (or bug-Dist-Zilla-Plugin-Test-EOL@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Test-EOL@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Olivier Mengue &lt;dolmen@cpan.org&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2010 by Florian Ragwitz &lt;rafl@debian.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
