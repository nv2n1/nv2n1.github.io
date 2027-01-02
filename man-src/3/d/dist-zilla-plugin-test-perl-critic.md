---
title: "Dist::Zilla::Plugin::Test::Perl::Critic(3)"
name: "dist-zilla-plugin-test-perl-critic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-test-perl-critic/"
description: "Dist::Zilla::Plugin::Test::Perl::Critic – Tests to check your code against best practices"
---

<p>Dist::Zilla::Plugin::Test::Perl::Critic – Tests to check your code against best practices</p> <h2>VERSION</h2>
<p>version 3.005</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Test::Perl::Critic]
    critic_config = perlcritic.rc ; default / relative to project root</code></pre><h2>DESCRIPTION</h2>
<p>This will provide a <i>xt/author/critic.t</i> file for use during the &quot;test&quot; and &quot;release&quot; calls of &quot;dzil&quot;. To use this, make the changes to <i>dist.ini</i> above and run one of the following:</p>

<pre>    dzil test
    dzil release
</pre>
<p>During these runs, <i>xt/author/critic.t</i> will use Test::Perl::Critic to run Perl::Critic against your code and by report findings.</p> <h2>OPTIONS</h2> <h3>filename</h3>
<p>The file name of the test to generate. Defaults to <i>xt/author/critic.t</i>.</p> <h3>critic_config</h3>
<p>This plugin accepts the &quot;critic_config&quot; option, which s Specifies your own config file for Perl::Critic. It defaults to &quot;perlcritic.rc&quot;, relative to the project root. If the file does not exist, Perl::Critic will use its defaults.</p>
<p>The option can also be configured using the &quot;profile&quot; alias.</p> <h3>verbose</h3>
<p>If configured, overrides the &quot;-verbose&quot; option to Perl::Critic.</p> <h3>files</h3>
<p>If specified, will be used as the list of files to check. If neither &quot;files&quot; &quot;finder&quot; is specified, Test::Perl::Critic's default behavior of checking all files will be used.</p> <h3>finder</h3>
<p>Can be specified to use a file finder to select the files to check, rather than checking all files.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Test-Perl-Critic&gt; (or bug-Dist-Zilla-Plugin-Test-Perl-Critic@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Test-Perl-Critic@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Jérôme Quelin &lt;jquelin@gmail.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Gryphon Shafer &lt;gryphon@goldenguru.com&gt;</li> <li>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</li> <li>Stephen R. Scaffidi &lt;stephen@scaffidi.net&gt;</li> <li>Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</li> <li>Mike Doherty &lt;doherty@cs.dal.ca&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
