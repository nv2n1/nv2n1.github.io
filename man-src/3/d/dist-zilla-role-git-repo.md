---
title: "Dist::Zilla::Role::Git::Repo(3)"
name: "dist-zilla-role-git-repo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-git-repo/"
description: "Dist::Zilla::Role::Git::Repo – Provide repository information for Git plugins"
---

<p>Dist::Zilla::Role::Git::Repo – Provide repository information for Git plugins</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>DESCRIPTION</h2>
<p>This role is used within the Git plugins to get information about the repository structure, and to create a Git::Wrapper object.</p> <h2>ATTRIBUTES</h2> <h3>repo_root</h3>
<p>The repository root, either as a full path or relative to the distribution root. The default is the distribution root (&quot;$zilla-&quot;root&gt;).</p> <h2>METHODS</h2> <h3>current_git_branch</h3>
<pre>  $branch = $plugin-&gt;current_git_branch;
</pre>
<p>The current branch in the repository, or &quot;undef&quot; if the repository has a detached HEAD. Note: This value is cached; it will not be updated if the branch is changed during the run.</p> <h3>git</h3>
<pre>  $git = $plugin-&gt;git;
</pre>
<p>This method returns a Git::Wrapper object for the &quot;repo_root&quot; directory, constructing one if necessary. The object is shared between all plugins that consume this role (if they have the same &quot;repo_root&quot;).</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
