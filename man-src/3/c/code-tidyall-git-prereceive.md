---
title: "Code::TidyAll::Git::Prereceive(3)"
name: "code-tidyall-git-prereceive"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-git-prereceive/"
description: "Code::TidyAll::Git::Prereceive – Git pre-receive hook that requires files to be tidyall'd"
---

<p>Code::TidyAll::Git::Prereceive – Git pre-receive hook that requires files to be tidyall'd</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>  In .git/hooks/pre-receive:
    #!/usr/bin/perl
    use Code::TidyAll::Git::Prereceive;
    use strict;
    use warnings;
    Code::TidyAll::Git::Prereceive-&gt;check();
    # or
    my $input = do { local $/; &lt;STDIN&gt; };
    # Do other things with $input here
    my $hook = Code::TidyAll::Git::Prereceive-&gt;new();
    if (my $error = $hook-&gt;check_input($input)) {
        die $error;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a Git pre-receive hook &lt;http://git-scm.com/book/en/Customizing-Git-Git-Hooks&gt; that checks if all pushed files are tidied and valid according to tidyall, and rejects the push if not.</p>
<p>This is typically used to validate pushes from multiple developers to a shared repo, possibly on a remote server.</p>
<p>See also Code::TidyAll::Git::Precommit, which operates locally.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Code::TidyAll::Git::Prereceive-&gt;check(%params)</h3>
<p>This method reads commit info from standard input, then checks that all files being added or modified in this push are tidied and valid according to tidyall. If not, then the entire push is rejected and the reason(s) are output to the client. e.g.</p>

<pre>    % git push
    Counting objects: 9, done.
    ...
    remote: [checked] lib/CHI/Util.pm
    remote: Code before strictures are enabled on line 13 [TestingAndDebugging::RequireUseStrict]
    remote:
    remote: 1 file did not pass tidyall check
    To ...
     ! [remote rejected] master -&gt; master (pre-receive hook declined)
</pre>
<p>The configuration file (&quot;tidyall.ini&quot; or &quot;.tidyallrc&quot;) must be checked into git in the repo root directory, i.e. next to the .git directory.</p>
<p>In an emergency the hook can be bypassed by pushing the exact same set of commits 3 consecutive times (configurable via &quot;allow_repeated_push&quot;):</p>

<pre>    % git push
    ...
    remote: 1 file did not pass tidyall check
    % git push
    ...
    *** Identical push seen 2 times
    remote: 1 file did not pass tidyall check
    % git push
    ...
    *** Identical push seen 3 times
    *** Allowing push to proceed despite errors
</pre>
<p>Or you can disable the hook in the repo being pushed to, e.g. by renaming .git/hooks/pre-receive.</p>
<p>If an unexpected runtime error occurs, it is reported but by default the commit will be allowed through (see &quot;reject_on_error&quot;).</p>
<p>Passes mode = &quot;commit&quot; by default; see modes.</p>
<p>Key/value parameters:</p>
<ul> <li>allow_repeated_push <p>Number of times a push must be repeated exactly after which it will be let through regardless of errors. Defaults to 3. Set to 0 or &quot;undef&quot; to disable this feature.</p> </li> <li>conf_name <p>Conf file name to search for instead of the defaults.</p> </li> <li>extra_conf_files <p>An arrayref of extra configuration files referred to from the main configuration file, e.g.</p>  <pre>    extra_conf_files =&gt; ['perlcriticrc', 'perltidyrc']
    </pre> <p>These files will be pulled out of the repo alongside the main configuration file. If you don't list them here then you'll get errors like 'cannot find perlcriticrc' when the hook runs.</p> </li> <li>git_path <p>Path to git to use in commands, e.g. '/usr/bin/git' or '/usr/local/bin/git'. By default, just uses 'git', which will search the user's PATH.</p> </li> <li>reject_on_error <p>Whether &quot;check&quot; should reject the commit when an unexpected runtime error occurs. By default, the error will be reported but the commit will be allowed.</p> </li> <li>tidyall_class <p>Subclass to use instead of Code::TidyAll</p> </li> <li>tidyall_options <p>Hashref of options to pass to the Code::TidyAll constructor. You can use this to override the default options</p>  <pre>    mode  =&gt; 'commit',
    quiet =&gt; 1,
    </pre> <p>or pass additional options.</p> </li>
</ul> <h3>Code::TidyAll::Git::Prereceive-&gt;new(%params)</h3>
<p>This takes the same parameters documented as documented in &quot;check&quot; above and returns a new object which you can then call &quot;check_input&quot; on.</p> <h3>$prereceive-&gt;check_input($input)</h3>
<p>Runs a check on <i>$input</i><i></i>, the text block of lines that came from standard input. You can call this manually before or after you do other processing on the input. Returns an error string if there was a problem or undef if there were no problems.</p> <h2>KNOWN BUGS</h2>
<p>This hook will ignore any files with only a single line of content (no newlines), as an imperfect way of filtering out symlinks.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
