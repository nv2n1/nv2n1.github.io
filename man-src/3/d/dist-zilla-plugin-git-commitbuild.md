---
title: "Dist::Zilla::Plugin::Git::CommitBuild(3)"
name: "dist-zilla-plugin-git-commitbuild"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-commitbuild/"
description: "Dist::Zilla::Plugin::Git::CommitBuild – Check in build results on separate branch"
---

<p>Dist::Zilla::Plugin::Git::CommitBuild – Check in build results on separate branch</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Git::CommitBuild]
        ; these are the defaults
    branch = build/%b
    message = Build results of %h (on %b)
    multiple_inheritance = 0</code></pre><h2>DESCRIPTION</h2>
<p>Once the build is done, this plugin will commit the results of the build to a branch that is completely separate from your regular code branches (i.e. with a different root commit). This potentially makes your repository more useful to those who may not have Dist::Zilla and all of its dependencies installed.</p>
<p>The plugin accepts the following options:</p>
<ul> <li>branch - String::Formatter string for where to commit the build contents. <p>A single formatting code (%b) is defined for this attribute and will be substituted with the name of the current branch in your git repository.</p> <p>Defaults to &quot;build/%b&quot;, but if set explicitly to an empty string causes no build contents checkin to be made.</p> </li> <li>release_branch - String::Formatter string for where to commit the build contents <p>Same as &quot;branch&quot;, but commit the build content only after a release. No default, meaning no release branch.</p> </li> <li>message - String::Formatter string for what commit message to use when committing the results of the build. <p>This option supports five formatting codes:</p> </li>
</ul> <ul> <li>%b - Name of the current branch</li> <li>%H - Commit hash</li> <li>%h - Abbreviated commit hash</li> <li>%v - The release version number</li> <li>%V - The release version number, but with a leading &quot;v&quot; removed if it exists</li> <li>%t - The string &quot;-TRIAL&quot; if this is a trial release</li>
</ul> 
<ul> <li>release_message - String::Formatter string for what commit message to use when committing the results of the release. <p>Defaults to the same as &quot;message&quot;.</p> </li> <li>multiple_inheritance - Indicates whether the commit containing the build results should have the source commit as a parent. <p>If false (the default), the build branch will be completely separate from the regular code branches. If set to a true value, commits on a build branch will have two parents: the previous build commit and the source commit from which the build was generated.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
