---
title: "Code::TidyAll::Git::Precommit(3)"
name: "code-tidyall-git-precommit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-git-precommit/"
description: "Code::TidyAll::Git::Precommit – Git pre-commit hook that requires files to be tidyall'd"
---

<p>Code::TidyAll::Git::Precommit – Git pre-commit hook that requires files to be tidyall'd</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>  In .git/hooks/pre-commit:
    #!/usr/bin/env perl
    use strict;
    use warnings;
    use Code::TidyAll::Git::Precommit;
    Code::TidyAll::Git::Precommit-&gt;check();</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a Git pre-commit hook &lt;http://git-scm.com/book/en/Customizing-Git-Git-Hooks&gt; that checks if all files are tidied and valid according to tidyall, and rejects the commit if not. Files/commits are never modified by this hook.</p>
<p>See also Code::TidyAll::Git::Prereceive, which validates pushes to a shared repo.</p>
<p>The tidyall configuration file (<i>tidyall.ini</i> or <i>.tidyallrc</i>) must be checked into git in the repo root directory i.e. next to the .git directory.</p>
<p>By default, the hook will stash any changes not in the index beforehand, and restore them afterwards, via</p>

<pre>    git stash save --keep-index --include-untracked
    ....
    git stash pop
</pre>
<p>This means that if the configuration file has uncommitted changes that are not in the index, they will not affect the tidyall run.</p> <h2>METHODS</h2>
<p>This class provides one method:</p> <h3>Code::TidyAll::Git::Precommit-&gt;check(%params)</h3>
<p>Checks that all files being added or modified in this commit are tidied and valid according to tidyall. If not, then the entire commit is rejected and the reason(s) are output to the client. e.g.</p>

<pre>    % git commit -m &quot;fixups&quot; CHI.pm CHI/Driver.pm
    2 files did not pass tidyall check
    lib/CHI.pm: *** 'PerlTidy': needs tidying
    lib/CHI/Driver.pm: *** 'PerlCritic': Code before strictures are enabled
      at /tmp/Code-TidyAll-0e6K/Driver.pm line 2
      [TestingAndDebugging::RequireUseStrict]
</pre>
<p>In an emergency the hook can be bypassed by passing --no-verify to commit:</p>

<pre>    % git commit --no-verify ...
</pre>
<p>or you can just move <i>.git/hooks/pre-commit</i> out of the way temporarily.</p>
<p>This class passes mode = &quot;commit&quot; by default to tidyall; see modes.</p>
<p>Key/value parameters:</p>
<ul> <li>conf_name <p>A conf file name to search for instead of the defaults.</p> </li> <li>git_path <p>Path to git to use in commands, e.g. '/usr/bin/git' or '/usr/local/bin/git'. By default, it just uses 'git', which will search the user's &quot;PATH&quot;.</p> </li> <li>no_stash <p>Don't attempt to stash changes not in the index. This means the hook will process files that are not going to be committed.</p> </li> <li>tidyall_class <p>Subclass to use instead of Code::TidyAll.</p> </li> <li>tidyall_options <p>A hashref of options to pass to the Code::TidyAll constructor.</p> </li>
</ul> <h2>USING AND (NOT) ENFORCING THIS HOOK</h2>
<p>This hook must be placed manually in each copy of the repo - there is no way to automatically distribute or enforce it. However, you can make things easier on yourself or your developers as follows:</p>
<ul> <li>Create a directory called <i>git/hooks</i> at the top of your repo (note no dot prefix).  <pre>    mkdir -p git/hooks
    </pre> </li> <li>Commit your pre-commit script in <i>git/hooks/pre-commit</i> containing:  <pre>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use Code::TidyAll::Git::Precommit;
    Code::TidyAll::Git::Precommit-&gt;check();
    </pre> </li> <li>Add a setup script in <i>git/setup.sh</i> containing  <pre>    #!/bin/bash
    chmod +x git/hooks/pre-commit
    cd .git/hooks
    ln -s ../../git/hooks/pre-commit
    </pre> </li> <li>Run &quot;git/setup.sh&quot; (or tell your developers to run it) once for each new clone of the repo</li>
</ul>
<p>See this Stack Overflow question for more information on pre-commit hooks and the impossibility of enforcing their use.</p>
<p>See also Code::TidyAll::Git::Prereceive, which enforces tidyall on pushes to a remote shared repository.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
