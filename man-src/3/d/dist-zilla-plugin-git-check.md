---
title: "Dist::Zilla::Plugin::Git::Check(3)"
name: "dist-zilla-plugin-git-check"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-check/"
description: "Dist::Zilla::Plugin::Git::Check – Check your git repository before releasing"
---

<p>Dist::Zilla::Plugin::Git::Check – Check your git repository before releasing</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Git::Check]
    allow_dirty = dist.ini
    allow_dirty = README
    changelog = Changes      ; this is the default
    build_warnings = 0       ; this is the default
    untracked_files = die    ; default value (can also be "warn" or "ignore")</code></pre><h2>DESCRIPTION</h2>
<p>This plugin checks that your Git repo is in a clean state before releasing. The following checks are performed before releasing:</p>
<ul> <li>there should be no files in the index (staged copy)</li> <li>there should be no untracked files in the working copy</li> <li>the working copy should be clean. The files listed in &quot;allow_dirty&quot; can be modified locally, though.</li>
</ul>
<p>If those conditions are not met, the plugin will die, and the release will thus be aborted. This lets you fix the problems before continuing.</p>
<p>The plugin accepts the following options:</p>
<ul> <li>changelog - the name of your changelog file. defaults to <i>Changes</i>.</li> <li>allow_dirty - a file that is allowed to have local modifications. This option may appear multiple times. The default list is <i>dist.ini</i> and the changelog file given by &quot;changelog&quot;. You can use &quot;allow_dirty =&quot; to prohibit all local modifications.</li> <li>allow_dirty_match - works the same as allow_dirty, but matching as a regular expression instead of an exact filename.</li> <li>build_warnings - if 1, perform the same checks after every build, but as warnings, not errors. Defaults to 0.</li> <li>untracked_files - indicates what to do if there are untracked files. Must be either &quot;die&quot; (the default), &quot;warn&quot;, or &quot;ignore&quot;. &quot;warn&quot; lists the untracked files, while &quot;ignore&quot; only prints the total number of untracked files.</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
