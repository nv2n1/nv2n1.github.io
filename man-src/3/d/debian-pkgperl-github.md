---
title: "Debian::PkgPerl::GitHub(3)"
name: "debian-pkgperl-github"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-pkgperl-github/"
description: "Debian::PkgPerl::GitHub – Help forwarding a bug or a patch to GitHub"
---

<p>Debian::PkgPerl::GitHub – Help forwarding a bug or a patch to GitHub</p> <h2>SYNOPSIS</h2>
<pre><code>    use Debian::PkgPerl::Bug;
    use Debian::PkgPerl::Patch;
    use Debian::PkgPerl::Message;
    use Debian::PkgPerl::GitHub;
    
    my %params = (
        url     =&gt; 'https://github.com/foo/bar/issues',
        tracker =&gt; 'github',
        dist    =&gt; 'Foo-Bar',
        name    =&gt; 'My Name',
        email   =&gt; 'my.name@example.com',
        mailto  =&gt; 'your.name@example.com',
    );
    
    my %bug_info = Debian::PkgPerl::Bug
        -&gt;new( bug =&gt; 123 )
        -&gt;retrieve_bug_info();
    my $bug_msg = Debian::PkgPerl::Message-&gt;new(
        %params,
        info =&gt; \%bug_info,
    );
    print Debian::PkgPerl::GitHub-&gt;new(
        message =&gt; $bug_msg,
        ticket  =&gt; 456,
    )-&gt;forward();
    
    my %patch_info = Debian::PkgPerl::Patch
        -&gt;new( patch =&gt; 'foo-bar.patch' )
        -&gt;retrieve_patch_info();
    my $patch_msg = Debian::PkgPerl::Message-&gt;new(
        %params,
        info =&gt; \%patch_info,
    );
    print Debian::PkgPerl::GitHub-&gt;new(
        message  =&gt; $patch_msg,
        fallback =&gt; 0,
    )-&gt;forward();</code></pre><h2>DESCRIPTION</h2>
<p>This module exports several helpers that that provide support for forwarding patches to GitHub as pull requests.</p> <h2>METHODS</h2> <h3>new(%params)</h3>
<p><i>Parameters:</i></p>
<ul> <li>message <p>Message to be forwarded to an upstream project.</p> </li> <li>ticket <p>Existing issue number to forward the bug to.</p> </li> <li>fallback <p>Enables fallback to forwarding a patch as an issue if pull-request fails for any reason. Default is false.</p> </li>
</ul>
<p><i>Environment:</i></p>
<ul> <li>DPT_GITHUB_OAUTH <p>GitHub personal API token. No default.</p> </li> <li>DPT_GITHUB_ORGNAME <p>Organization used to fork upstreams. Defaults to <i>pkg-perl-tools</i>.</p> </li> <li>DPT_GITHUB_BRANCH <p>Branch name for pull requests. Defaults to &quot;pkg-perl-$^T&quot;.</p> </li> <li>DPT_GITHUB_PROTOCOL <p>Protocol used to clone a repository. Defaults to <i>ssh</i>. Accepted protocols: <i>ssh</i>, <i>https</i>.</p> </li>
</ul> <h3><b>fork_exists()</b></h3>
<p>Checks if any member in the GitHub organization has already forked a repository.</p>
<p><i>Returns:</i></p>
<p>Boolean value.</p> <h3><b>create_fork()</b></h3>
<p>Creates a repository fork by an organization.</p>
<p><i>Returns:</i></p>
<p>The new forked repository.</p> <h3><b>clone_branch_patch_push()</b></h3>
<p>Clones a repository in a temporary directory, creates a new branch, applies the patch, commits the change, pushes it and removes the temporary working copy.</p>
<p><i>Returns:</i></p>
<p>Nothing.</p> <h3><b>create_pull_request()</b></h3>
<p><i>Returns:</i></p>
<p>Pull request URL on success, nothing otherwise.</p> <h3><b>forward_patch_as_pull_request()</b></h3> <h3><b>forward_patch_as_ticket()</b></h3>
<p>Fallback to forwarding a patch as a bug.</p>
<p><i>Returns:</i></p>
<p>Issue URL on success, nothing otherwise.</p> <h3><b>forward_bug_as_issue()</b></h3> <h3><b>forward()</b></h3>
<p>Forward an issue as a pull request or bug.</p> <h3><b>test()</b></h3>
<p>Support for off-line testing.</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright 2016 Alex Muntada.</dt> 
 
<dt>Copyright 2018 Damyan Ivanov.</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
