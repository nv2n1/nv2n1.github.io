---
title: "App::Yath::Plugin::Git(3)"
name: "app-yath-plugin-git"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-plugin-git/"
description: "App::Yath::Plugin::Git – Plugin to attach git data to a test run."
---

<p>App::Yath::Plugin::Git – Plugin to attach git data to a test run.</p> <h2>DESCRIPTION</h2>
<p>This plugin will attach git data to your test logs if any is available.</p> <h2>SYNOPSIS</h2>
<pre><code>    $ yath test -pGit ...</code></pre><h2>READING THE DATA</h2>
<p>The data is attached to the 'run' entry in the log file. This can be seen directly in the json data. The data is also easily accessible with Test2::Harness::UI.</p>
<p>The data will include the long sha, short sha, branch name, and a brief status.</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
<p><i>Git Options</i></p>
<dl> 
<dt>--git-change-base master</dt> 
 
<dt>--git-change-base HEAD^</dt> 
 
<dt>--git-change-base df22abe4</dt> 
 
<dt>--no-git-change-base</dt> 
<dd>Find files changed by all commits in the current branch from most recent stopping when a commit is found that is also present in the history of the branch/commit specified as the change base.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
