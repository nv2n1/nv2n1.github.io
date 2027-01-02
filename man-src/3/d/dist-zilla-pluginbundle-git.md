---
title: "Dist::Zilla::PluginBundle::Git(3)"
name: "dist-zilla-pluginbundle-git"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-pluginbundle-git/"
description: "Dist::Zilla::PluginBundle::Git – All git plugins in one bundle"
---

<p>Dist::Zilla::PluginBundle::Git – All git plugins in one bundle</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [@Git]
    changelog   = Changes             ; this is the default
    allow_dirty = dist.ini            ; see Git::Check...
    allow_dirty = Changes             ; ... and Git::Commit
    commit_msg  = v%V%n%n%c           ; see Git::Commit
    tag_format  = v%V                 ; see Git::Tag
    tag_message = v%V                 ; see Git::Tag
    push_to     = origin              ; see Git::Push</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin bundle to load the most common Git plugins. It is equivalent to:</p>

<pre>    [Git::Check]
    [Git::Commit]
    [Git::Tag]
    [Git::Push]
</pre>
<p>Any options given are passed through to each plugin. See each plugin's documentation for the options it supports. (Plugins just ignore options they don't understand.)</p> <h2>SEE ALSO</h2>
<ul> <li>Git::Check <p>Before a release, check that the repo is in a clean state (you have committed your changes).</p> </li> <li>Git::Commit <p>After a release, commit updated files.</p> </li> <li>Git::Tag <p>After a release, tag the just-released version.</p> </li> <li>Git::Push <p>After a release, push the released code &amp; tag to your public repo.</p> </li>
</ul>
<p>For a list of Git plugins in this distribution that are not part of this bundle, see Dist::Zilla::Plugin::Git.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
