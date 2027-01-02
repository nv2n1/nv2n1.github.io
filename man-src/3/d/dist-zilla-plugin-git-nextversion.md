---
title: "Dist::Zilla::Plugin::Git::NextVersion(3)"
name: "dist-zilla-plugin-git-nextversion"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-nextversion/"
description: "Dist::Zilla::Plugin::Git::NextVersion – Provide a version number by bumping the last git release tag"
---

<p>Dist::Zilla::Plugin::Git::NextVersion – Provide a version number by bumping the last git release tag</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Git::NextVersion]
    first_version = 0.001       ; this is the default
    version_by_branch = 0       ; this is the default
    version_regexp  = ^v(.+)$   ; this is the default</code></pre><h2>DESCRIPTION</h2>
<p>This does the VersionProvider role. It finds the last version number from your Git tags, increments it using Version::Next, and uses the result as the &quot;version&quot; parameter for your distribution.</p>
<p>In addition, when making a release, it ensures that the version being released has not already been tagged. (The Git::Tag plugin has a similar check, but Git::Tag only checks for an exact match on the tag. Since Git::NextVersion knows how to extract version numbers from tags, it can find duplicates that Git::Tag would miss.)</p>
<p>The plugin accepts the following options:</p>
<ul> <li>&quot;first_version&quot; - if the repository has no tags at all, this version is used as the first version for the distribution. It defaults to &quot;0.001&quot;.</li> <li>&quot;version_by_branch&quot; - if true, consider only tags on the current branch when looking for the previous version. If you have a maintenance branch for stable releases and a development branch for trial releases, you should set this to 1. (You'll also need git version 1.6.1 or later.) The default is to look at all tags, because finding the tags reachable from a branch is a more expensive operation than simply listing all tags.</li> <li>&quot;version_regexp&quot; - regular expression that matches a tag containing a version. It must capture the version into $1. Defaults to ^v(.+)$ which matches the default &quot;tag_format&quot; from the Git::Tag plugin. If you change &quot;tag_format&quot;, you <b>must</b> set a corresponding &quot;version_regexp&quot;.</li>
</ul>
<p>You can also set the &quot;V&quot; environment variable to override the new version. This is useful if you need to bump to a specific version. For example, if the last tag is 0.005 and you want to jump to 1.000 you can set V = 1.000.</p>

<pre>  $ V=1.000 dzil release
</pre>
<p>Because tracing history takes time, if you use the &quot;version_by_branch&quot; option, Git::NextVersion will create a <i>.gitnxtver_cache</i> file in your repository root to track the highest version number that is an ancestor of the HEAD revision. You should add <i>.gitnxtver_cache</i> to your <i>.gitignore</i> file. It will automatically be pruned from the distribution.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
