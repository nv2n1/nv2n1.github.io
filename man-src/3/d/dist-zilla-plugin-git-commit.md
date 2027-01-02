---
title: "Dist::Zilla::Plugin::Git::Commit(3)"
name: "dist-zilla-plugin-git-commit"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-commit/"
description: "Dist::Zilla::Plugin::Git::Commit – Commit dirty files"
---

<p>Dist::Zilla::Plugin::Git::Commit – Commit dirty files</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Git::Commit]
    changelog = Changes      ; this is the default</code></pre><h2>DESCRIPTION</h2>
<p>Once the release is done, this plugin will record this fact in git by committing changelog and <i>dist.ini</i>. The commit message will be taken from the changelog for this release. It will include lines between the current version and timestamp and the next non-indented line, except that blank lines at the beginning or end are removed.</p>
<p><b>Warning:</b> If you are using Git::Commit in conjunction with the NextRelease plugin, &quot;[NextRelease]&quot; must come before &quot;[Git::Commit]&quot; (or &quot;[@Git]&quot;) in your <i>dist.ini</i> or plugin bundle. Otherwise, Git::Commit will commit the <i>Changes</i> file before NextRelease has updated it.</p>
<p>The plugin accepts the following options:</p>
<ul> <li>changelog - the name of your changelog file. Defaults to <i>Changes</i>.</li> <li>allow_dirty - a file that will be checked in if it is locally modified. This option may appear multiple times. The default list is <i>dist.ini</i> and the changelog file given by &quot;changelog&quot;.</li> <li>allow_dirty_match - works the same as allow_dirty, but matching as a regular expression(s) instead of an exact filename(s).</li> <li>add_files_in - a path that will have its new files checked in. This option may appear multiple times. This is used to add files generated during build-time to the repository, for example. The default list is empty. <p>Note: The files have to be generated between the phases BeforeRelease &lt;-&gt; AfterRelease, and after Git::Check + before Git::Commit.</p> </li> <li>commit_msg - the commit message to use. Defaults to &quot;v%V%n%n%c&quot;, meaning the version number and the list of changes. The formatting codes are documented under Dist::Zilla::Role::Git::StringFormatter.</li> <li>time_zone - the time zone to use with %d. Can be any time zone name accepted by DateTime. Defaults to &quot;local&quot;.</li>
</ul> <h2>METHODS</h2> <h3>get_commit_message</h3>
<p>This method returns the commit message. The default implementation reads the Changes file to get the list of changes in the just-released version.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
