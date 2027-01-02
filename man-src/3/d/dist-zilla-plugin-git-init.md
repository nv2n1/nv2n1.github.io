---
title: "Dist::Zilla::Plugin::Git::Init(3)"
name: "dist-zilla-plugin-git-init"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-init/"
description: "Dist::Zilla::Plugin::Git::Init – Initialize git repository on dzil new"
---

<p>Dist::Zilla::Plugin::Git::Init – Initialize git repository on dzil new</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your profile.ini:</p><pre><code>    [Git::Init]
    commit_message = initial commit  ; this is the default
    stage = 1                        ; this is the default
    commit = 1                       ; this is the default
    branch =                         ; this is the default (uses init.defaultBranch config)
    remote = origin https://github.com/USERNAME/%N.git ; no default
    push_url = origin git@github.com:USERNAME/%{lc}N.git ; no default
    config = user.email USERID@cpan.org  ; there is no default</code></pre><h2>DESCRIPTION</h2>
<p>This plugin initializes a git repository when a new distribution is created with &quot;dzil new&quot;.</p> <h3>Plugin options</h3>
<p>The plugin accepts the following options:</p>
<ul> <li>commit_message - the commit message to use when checking in the newly-minted dist. Defaults to &quot;initial commit&quot;.</li> <li>stage - if true (the default), stage (add to Git index) all files in the newly-minted dist directory. If commit option is true and stage is false, Git will create an empty commit. An empty commit is a valid commit and can be used as the first commit (root commit) in a repository.</li> <li>commit - if true (the default), commit the newly-minted dist. If set to a false value, add the files to the Git index but don't actually make a commit.</li> <li>branch - the branch name under which the newly-minted dist is checked in (if &quot;commit&quot; is true). Defaults to an empty string, which means that the Git default branch is used (whatever you have configured in `git config init.defaultBranch`).</li> <li>config - a config setting to make in the repository. No config entries are made by default. A setting is specified as &quot;OPTION VALUE&quot;. This may be specified multiple times to add multiple entries.</li> <li>remote - a remote to add to the repository. No remotes are added by default. A remote is specified as &quot;NAME URL&quot;. This may be specified multiple times to add multiple remotes.</li> <li>push_url - the URL to use to push to a particular remote to add to the repository. No URLs are added by default. A remote is specified as &quot;NAME URL&quot;. This may be specified multiple times to specify push URLs for multiple remotes, and is not required if the URL is the same as the one already set for that remote. <p>Per the documentation for <b><a href="/docs/linux/man/1-git-remote/">git-remote</a></b>(1): Note that the push_url and the corresponding URL specified with &quot;remote&quot;, even though they can be set differently, must still refer to the same place. What you pushed to the push URL should be what you would see if you immediately fetched from the fetch URL (the URL specified with &quot;remote&quot;.) If you are trying to fetch from one place (e.g. your upstream) and push to another (e.g. your publishing repository), use two separate remotes.</p> <p>This, therefore, is best used in cases where pushing requires authentication, but pulling does not, or if pulling is via git or ssh, but pushing is via https, on the same repository.</p> </li>
</ul> <h3>Formatting options</h3>
<p>You can use the following codes in &quot;commit_message&quot;, &quot;config&quot;, &quot;remote&quot;, or &quot;push_url&quot;:</p>
<dl> 
<dt>%n</dt> 
<dd>A newline.</dd> 
<dt>%N</dt> 
<dd>The distribution name. You can also use &quot;%{lc}N&quot; or &quot;%{uc}N&quot; to get the name in lower case or upper case, respectively.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
