---
title: "prolix(1)"
name: "prolix"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prolix/"
description: "prolix – trim chatty command outputs"
---

<p>prolix – trim chatty command outputs</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>  # Run spammy_command and log its output, but weed out some output
  prolix -b '(spam)' -l auto -- spammy_command cmd_opt1 cmd_opt2
  # While it's running, hit enter and add another ignore term at the
  # interactive prompt
  prolix&gt; ignore_substring (more spam)
  # Weed uninteresting fields out of a log file.
  # Pipe mode is not interactive; but it accepts the same filtering
  # arguments as the full interactive mode.
  tail -f error.log | prolix -s 's/^\[(.*?\] ){3}//'</code></pre><h2>DESCRIPTION</h2>
<p><b>prolix</b> launches a command and captures its standard output and error. It suppresses uninteresting lines. Unlike &quot;grep -v&quot;, it is an interactive program; hit <b>enter</b> to add suppression patterns as new anoyances come up on your terminal. You can weed out by full or substring line matches, as well as regexp. You can also apply substitutions to lines, for example shorten overly chatty fields.</p>
<p>prolix can be configured to automatically store a filtered log of output from the commands that it captures.</p>
<p>When running in a pipeline, prolix can't interact with you, but it does accept the same command line parameters, so it acts like a replacement for &quot;sed&quot;, &quot;grep -v&quot;, and &quot;grep -E -v&quot;.</p>
<p>[Planned] You can have prolix remember different profiles for different command invocations, so that if you often debug a server, prolix (which knows your command line) will identify what ignore/snippet patterns to apply to it.</p> <h2>OPTIONS</h2>
<p>Normally you will run prolix with:</p>

<pre>    prolix [PROLIX OPTIONS] -- somecommand [COMMAND OPTIONS]
</pre>
<p>You can also put prolix in a pipeline.</p>

<pre>    somecommand | prolix [PROLIX OPTIONS]
</pre>
<dl> 
<dt>-v, --verbose</dt> 
<dd>When specified, &quot;prolix&quot; will add some output of its own, for example saying it's in pipe mode.</dd> 
<dt>-p, --pipe</dt> 
<dd>Force pipe mode.</dd> 
<dt>-l, --log=FILENAME</dt> 
<dd>Log filtered output to FILENAME. If the argument looks like a pathname (contains a &quot;/&quot;), we'll use that. Otherwise, the output will go to the temporary directory (as defined by File::Spec-&gt;tmpdir). <p>The special value &quot;auto&quot; lets prolix pick a filename based on the command being run.</p> <p>The substring &quot;%d&quot; is expanded to a timestamp in a path-friendly variation of iso8601. More substitutions may be added in the future.</p> </dd> 
<dt>-r, --ignore-re=REGEXP</dt> 
<dd>Ignore files matching REGEXP. This is case-sensitive; use &quot;(?i:...)&quot; to ignore case. (-i may be added in the future.)</dd> 
<dt>-n, --ignore-line=LINE</dt> 
<dd>Ignore complete matches on LINE.</dd> 
<dt>-b, --ignore-substring=SUBSTRING</dt> 
<dd>Ignore lines containing SUBSTRING.</dd> 
<dt>-s, --snippet=s/SEARCH_RE/REPLACE/</dt> 
<dd>Transform lines by applying a Perl substitution on them. Useful, for example, in getting rid of uninteresting fields in a logfile. <p>Here, modifiers &quot;/i&quot;, &quot;/g&quot;, and &quot;/x&quot; are honored. You can also use alternate delimiters instead of &quot;/&quot;, including balanced ones (&quot;s{a}{b}&quot;.)</p> <p>We'll add facilities for doing this in a more convenient way for structured lines in future versions. (For example, CSV or Apache CLF.)</p> </dd>
</dl> <h2>INTERACTIVE MODE</h2>
<p>When &quot;prolix&quot; launches a program itself (as opposed to pipe mode), pressing <b>enter</b> pauses the display of output from the program, and you're dropped into a prompt. Here you can add more patterns to ignore or apply new snippetting rules. These will take effect on subsequent output. Blank input returns you to the normal running of the command.</p>
<p>The interactive mode has a &quot;help&quot; command listing available commands. Those that add new filters follow the long command line options. So for example, saying &quot;ignore_substring temptation&quot; will ignore all lines containing &quot;temptation&quot;.</p>
<p>You can also say &quot;pats&quot; to list all patterns in effect, and &quot;clear_all&quot; to remove them. (Removing a particular rule is not supported but we can add it if it is requested.)</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc App::Prolix
</pre>
<p>You can also contact the maintainer at the address above or look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/App-Prolix/&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/App-Prolix/&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=App-Prolix&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/App-Prolix/&gt;</p> </li> <li>Source repository <p>&lt;https://github.com/gaal/app-prolix&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Gaal Yahas &lt;gaal@forum2.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 by Google, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
