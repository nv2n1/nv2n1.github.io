---
title: "SVN::Web::List(3)"
name: "svn-web-list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-list/"
description: "SVN::Web::List – SVN::Web action to list available repositories"
---

<p>SVN::Web::List – SVN::Web action to list available repositories</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    list:
      class: SVN::Web::List
      opts:
        redirect_to_browse_when_one_repo: 0 # or 1
        public_repos_uri: hide_local
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Displays a list of available Subversion repositories for browsing. If only one repo is available then may redirect straight to it.</p> <h2>CONFIGURATION</h2>
<p>The following options may be specified in <i>config.yaml</i></p>
<dl> 
<dt>redirect_to_browse_when_one_repo</dt> 
<dd>Boolean indicating whether, if only one repository is available, SVN::Web::List should immediately issue a redirect to browse that repository, thereby saving the user a mouse click. <p>Defaults to 0.</p> </dd> 
<dt>public_repos_uri</dt> 
<dd>Can be 'hide_local', which will hide the URL for any file:// repositories, 'hide_all', which will hide all repositories, or a hash. The hash should be keyed by the repository name, and the values should be either a URL display, or a false value to hide the URL. <p>The default is to show all repository URLs.</p> </dd>
</dl> <h2>TEMPLATE VARIABLES</h2>
<dl> 
<dt>reposcount</dt> 
<dd>The number of repositories that were configured.</dd> 
<dt>repos</dt> 
<dd>A hash. Keys are repository names, paths are repository URLs.</dd>
</dl> <h2>EXCEPTIONS</h2>
<p>None.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>Copyright 2012 by Dean Hamstead &quot;&lt;dean@fragfest.com.au&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
