---
title: "Dist::Zilla::Plugin::RequiresExternal(3)"
name: "dist-zilla-plugin-requiresexternal"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-requiresexternal/"
description: "Dist::Zilla::Plugin::RequiresExternal – make dists require external commands"
---

<p>Dist::Zilla::Plugin::RequiresExternal – make dists require external commands</p> <h2>VERSION</h2>
<p>version 1.009</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [RequiresExternal]
    requires = /path/to/some/executable
    requires = executable_in_path</code></pre><h2>DESCRIPTION</h2>
<p>This Dist::Zilla plugin creates a test in your distribution to check for the existence of executable commands you require.</p> <h2>ATTRIBUTES</h2> <h3>requires</h3>
<p>Each &quot;requires&quot; attribute should be either an absolute path to an executable or the name of a command in the user's &quot;PATH&quot; environment. Multiple &quot;requires&quot; lines are allowed.</p>
<p>Example from a <i>dist.ini</i> file:</p>

<pre>    [RequiresExternal]
    requires = sqlplus
    requires = /usr/bin/java
</pre>
<p>This will require the program &quot;sqlplus&quot; to be available somewhere in the user's &quot;PATH&quot; and the program &quot;java&quot; specifically in <i>/usr/bin</i>.</p> <h3>fatal</h3>
<p>Boolean value to determine if a failed test will immediately stop testing. It also causes the test name to change to <i>t/000-requires_external.t</i> so that it runs earlier. Defaults to false.</p> <h2>METHODS</h2> <h3>gather_files</h3>
<p>Adds a <i>t/requires_external.t</i> test script to your distribution that checks if each &quot;requires&quot; item is executable.</p> <h3>metadata</h3>
<p>Using this plugin will add Test::Most and Env::Path to your distribution's testing prerequisites since the generated script uses those modules.</p> <h2>SEE ALSO</h2>
<p>This module was indirectly inspired by Module::Install::External's requires_external_bin command.</p> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Dist::Zilla::Plugin::RequiresExternal
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Dist-Zilla-Plugin-RequiresExternal&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/D/Dist-Zilla-Plugin-RequiresExternal&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Dist-Zilla-Plugin-RequiresExternal&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Dist::Zilla::Plugin::RequiresExternal&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the web interface at &lt;https://github.com/mjgardner/Dist-Zilla-Plugin-RequiresExternal/issues&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/mjgardner/Dist-Zilla-Plugin-RequiresExternal&gt;</p>

<pre>  git clone git://github.com/mjgardner/Dist-Zilla-Plugin-RequiresExternal.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Mark Gardner &lt;mjgardner@cpan.org&gt;</li> <li>Joenio Costa &lt;joenio@joenio.me&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by GSI Commerce and Joenio Costa.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
