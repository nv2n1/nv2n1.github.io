---
title: "Dist::Zilla::Plugin::Git::Push(3)"
name: "dist-zilla-plugin-git-push"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-push/"
description: "Dist::Zilla::Plugin::Git::Push – Push current branch"
---

<p>Dist::Zilla::Plugin::Git::Push – Push current branch</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Git::Push]
    push_to = origin       ; this is the default
    push_to = origin HEAD:refs/heads/released ; also push to released branch
    remotes_must_exist = 1 ; this is the default</code></pre><h2>DESCRIPTION</h2>
<p>Once the release is done, this plugin will push the current git branch to the remote, with the associated tags.</p>
<p>The plugin accepts the following options:</p>
<ul> <li>push_to - the name of the a remote to push to. The default is <i>origin</i>. This may be specified multiple times to push to multiple repositories.</li> <li>remotes_must_exist - if true, then Git::Push checks before a release to ensure that all named remotes specified in &quot;push_to&quot; are configured in your repo. The default is true. Remotes specified as a URL or path are not checked, but will produce a &quot;Will push to %s (not checked)&quot; message.</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
