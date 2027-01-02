---
title: "Code::TidyAll::SVN::Precommit(3)"
name: "code-tidyall-svn-precommit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-svn-precommit/"
description: "Code::TidyAll::SVN::Precommit – Subversion pre-commit hook that requires files to be tidyall'd"
---

<p>Code::TidyAll::SVN::Precommit – Subversion pre-commit hook that requires files to be tidyall'd</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>  In hooks/pre-commit in your svn repo:
    #!/usr/bin/perl
    use Code::TidyAll::SVN::Precommit;
    use Log::Any::Adapter (File =&gt; '/path/to/hooks/logs/tidyall.log');
    use strict;
    use warnings;
    Code::TidyAll::SVN::Precommit-&gt;check();</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a Subversion pre-commit hook &lt;http://svnbook.red-bean.com/en/1.7/svn.ref.reposhooks.pre-commit.html&gt; that checks if all files are tidied and valid according to tidyall, and rejects the commit if not.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h2>Code::TidyAll::SVN::Precommit-&gt;check(%params)</h2>
<p>Check that all files being added or modified in this commit are tidied and valid according to tidyall. If not, then the entire commit is rejected and the reason(s) are output to the client. e.g.</p>

<pre>    % svn commit -m &quot;fixups&quot; CHI.pm CHI/Driver.pm
    Sending        CHI/Driver.pm
    Sending        CHI.pm
    Transmitting file data ..svn: Commit failed (details follow):
    svn: Commit blocked by pre-commit hook (exit code 255) with output:
    2 files did not pass tidyall check
    lib/CHI.pm: *** 'PerlTidy': needs tidying
    lib/CHI/Driver.pm: *** 'PerlCritic': Code before strictures are enabled
      at /tmp/Code-TidyAll-0e6K/Driver.pm line 2
      [TestingAndDebugging::RequireUseStrict]
</pre>
<p>In an emergency the hook can be bypassed by prefixing the comment with &quot;NO TIDYALL&quot;, e.g.</p>

<pre>    % svn commit -m &quot;NO TIDYALL - this is an emergency!&quot; CHI.pm CHI/Driver.pm
    Sending        CHI/Driver.pm
    Sending        CHI.pm
    Transmitting file data .
    Committed revision 7562.
</pre>
<p>The configuration file (&quot;tidyall.ini&quot; or &quot;.tidyallrc&quot;) must be checked into svn. For each file, the hook will look upwards from the file's repo location and use the first configuration file it finds.</p>
<p>By default, if the configuration file cannot be found, or if a runtime error occurs, a warning is logged (see &quot;LOGGING&quot; below) but the commit is allowed to proceed. This is so that unexpected problems do not prevent valid commits.</p>
<p>Passes mode = &quot;commit&quot; by default; see modes.</p>
<p>Key/value parameters:</p>
<ul> <li>conf_name <p>Conf file name to search for instead of the defaults.</p> </li> <li>emergency_comment_prefix <p>Commit prefix that will cause this hook to be bypassed. Defaults to &quot;NO TIDYALL&quot;. e.g.</p>  <pre>    svn commit -m &quot;NO TIDYALL - must get fix to production!&quot;
    </pre> <p>Set to a false value (e.g. blank or undefined) to disable bypassing.</p> </li> <li>extra_conf_files <p>A listref of other configuration files referred to from the main configuration file, e.g.</p>  <pre>    extra_conf_files =&gt; ['perlcriticrc', 'perltidyrc']
    </pre> <p>If you don't list them here then you'll get errors like 'cannot find perlcriticrc' when the hook runs.</p> </li> <li>reject_on_error <p>If the configuration file cannot be found for some/all the files, or if a runtime error occurs, reject the commit.</p> </li> <li>repos <p>Repository path being committed; defaults to $ARGV[0]</p> </li> <li>tidyall_class <p>Subclass to use instead of Code::TidyAll</p> </li> <li>tidyall_options <p>Hashref of options to pass to the Code::TidyAll constructor</p> </li> <li>txn <p>Commit transaction; defaults to $ARGV[1]</p> </li>
</ul> <h2>LOGGING</h2>
<p>This module uses Log::Any to log its activity, including all files that were checked, an inability to find the configuration file, and any runtime errors that occur. You can create a simple date-stamped log file with</p>

<pre>    use Log::Any::Adapter (File =&gt; &quot;/path/to/hooks/logs/tidyall.log&quot;);
</pre>
<p>or do something fancier with one of the other Log::Any adapters.</p>
<p>Having a log file is especially useful with pre-commit hooks since there is no way for the hook to send back output on a successful commit.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Alexander Simakov, author of perlcritic-checker &lt;http://search.cpan.org/~xdr/perlcritic-checker-1.2.6/&gt;, for some of the ideas here such as emergency_comment_prefix.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
