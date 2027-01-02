---
title: "Dist::Zilla::Role::Git::DirtyFiles(3)"
name: "dist-zilla-role-git-dirtyfiles"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-git-dirtyfiles/"
description: "Dist::Zilla::Role::Git::DirtyFiles – Provide the allow_dirty & changelog attributes"
---

<p>Dist::Zilla::Role::Git::DirtyFiles – Provide the allow_dirty &amp; changelog attributes</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>DESCRIPTION</h2>
<p>This role is used within the git plugin to work with files that are dirty in the local git checkout.</p> <h2>ATTRIBUTES</h2> <h3>allow_dirty</h3>
<p>A list of paths that are allowed to be dirty in the git checkout. Defaults to &quot;dist.ini&quot; and the changelog (as defined per the &quot;changelog&quot; attribute.</p>
<p>If your &quot;repo_root&quot; is not the default (&quot;.&quot;), then these pathnames are relative to Dist::Zilla's root directory, not the Git root directory.</p> <h3>allow_dirty_match</h3>
<p>A list of regular expressions that match paths allowed to be dirty in the git checkout. This is combined with &quot;allow_dirty&quot;. Defaults to the empty list.</p>
<p>The paths being matched are relative to the Git root directory, even if your &quot;repo_root&quot; is not the default (&quot;.&quot;).</p> <h3>changelog</h3>
<p>The name of the changelog. Defaults to &quot;Changes&quot;.</p> <h2>METHODS</h2> <h3>list_dirty_files</h3>
<pre>  my @dirty = $plugin-&gt;list_dirty_files($git, $listAllowed);
</pre>
<p>This returns a list of the modified or deleted files in $git, filtered against the &quot;allow_dirty&quot; attribute. If $listAllowed is true, only allowed files are listed. If it's false, only files that are not allowed to be dirty are listed.</p>
<p>In scalar context, returns the number of dirty files.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
