---
title: "CPAN::Reporter::Config(3)"
name: "cpan-reporter-config"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-reporter-config/"
description: "CPAN::Reporter::Config – Config file options for CPAN::Reporter"
---

<p>CPAN::Reporter::Config – Config file options for CPAN::Reporter</p> <h2>VERSION</h2>
<p>version 1.2020</p> <h2>SYNOPSIS</h2>
<p>From the CPAN shell:</p><pre><code>  cpan&gt; o conf init test_report</code></pre><h2>DESCRIPTION</h2>
<p>Default options for CPAN::Reporter are read from a configuration file &quot;.cpanreporter/config.ini&quot; in the user's home directory. (On Win32 platforms, the directory will be located in the user's &quot;Documents&quot; directory.) The location of the configuration directory or file may be specified using environment variables instead.</p>
<p>The configuration file is in &quot;ini&quot; format, with the option name and value separated by an &quot;=&quot; sign</p>

<pre>   email_from = &quot;John Doe&quot; &lt;johndoe@nowhere.org&gt;
   edit_report = no
</pre>
<p>Interactive configuration of email address and common action prompts may be repeated at any time from the CPAN shell.</p>

<pre>  cpan&gt; o conf init test_report
</pre>
<p>If a configuration file does not exist, it will be created the first time interactive configuration is performed.</p>
<p>Subsequent interactive configuration will also include any advanced options that have been added manually to the configuration file.</p> <h2>INTERACTIVE CONFIGURATION OPTIONS</h2> <h3>Email Address (required)</h3>
<pre>   email_from = &lt;email address&gt;
</pre>
<p>CPAN::Reporter requires users to provide an email address that will be used in the header of the report.</p>
<p>The email address provided should be a valid address format, e.g.:</p>

<pre>  email_from = user@domain
  email_from = John Doe &lt;user@domain&gt;
  email_from = &quot;John Q. Public&quot; &lt;user@domain&gt;
</pre> <h3>Transport (required)</h3>
<pre>   transport = &lt;transport class&gt; [transport args]
</pre>
<p>This sets the transport mechanism passed to the transport() method of Test::Reporter. Normally, CPAN::Reporter uses 'Metabase' for transport class (i.e. Test::Reporter::Transport::Metabase) and will provide a default set of transport arguments.</p>
<p>Metabase transport arguments are two space-separated key/value pairs:</p>
<ul> <li>&quot;uri&quot; -- URI for the Metabase API. Defaults to &quot;https://metabase.cpantesters.org/api/v1/&quot;</li> <li>&quot;id_file&quot; -- path to the user's Metabase profile file. Defaults to &quot;metabase_id.json&quot;. (Assumed to be in the &quot;.cpanreporter&quot; directory).</li>
</ul>
<p>Prior to sending reports, a user must have a valid profile file at the path specified. For Metabase transport, CPAN::Reporter will automatically rewrite a relative &quot;id_file&quot; path as an absolute path located in the &quot;.cpanreporter&quot; directory.</p>
<p>If the specified profile file does not exist, CPAN::Reporter will offer to run &quot;metabase-profile&quot; to create it.</p>
<p>For other transport types, see the documentation that comes with your choice of Test::Reporter::Transport subclass for the proper way to set the &quot;transport&quot; configuration option.</p> <h3>Action Prompts</h3>
<p>Several steps in the generation of a test report are optional. Configuration options control whether an action should be taken automatically or whether CPAN::Reporter should prompt the user for the action to take. The action to take may be different for each report grade. For example, users may wish to customize for which grades they wish to manually review a report before sending it.</p>
<p>Most users should just accept the default settings until they have some experience as CPAN Testers.</p>
<p>Valid actions, and their associated meaning, are as follows:</p>
<ul> <li>&quot;yes&quot; -- automatic yes</li> <li>&quot;no&quot; -- automatic no</li> <li>&quot;ask/no&quot; or just &quot;ask&quot; -- ask each time, but default to no</li> <li>&quot;ask/yes&quot; -- ask each time, but default to yes</li>
</ul>
<p>For &quot;ask&quot; prompts, the default will be used if return is pressed immediately at the prompt or if the &quot;PERL_MM_USE_DEFAULT&quot; environment variable is set to a true value.</p>
<p>Action prompt options take one or more space-separated &quot;grade:action&quot; pairs, which are processed left to right.</p>

<pre>  edit_report = fail:ask/yes pass:no
</pre>
<p>An action by itself is taken as a default to be used for any grade which does not have a grade-specific action. A default action may also be set by using the word &quot;default&quot; in place of a grade.</p>

<pre>  edit_report = ask/no
  edit_report = default:ask/no
</pre>
<p>A grade by itself is taken to have the action &quot;yes&quot; for that grade.</p>

<pre>  edit_report = default:no fail
</pre>
<p>Multiple grades may be specified together by separating them with a slash.</p>

<pre>  edit_report = pass:no fail/na/unknown:ask/yes
</pre>
<p>The action prompt options included in interactive configuration are:</p>
<ul> <li>&quot;edit_report = &lt;grade:action&gt; ...&quot; -- edit the test report before sending? (default:ask/no pass/na:no)</li> <li>&quot;send_report = &lt;grade:action&gt; ...&quot; -- should test reports be sent at all? (default:ask/yes pass/na:yes)</li>
</ul>
<p>Note that if &quot;send_report&quot; is set to &quot;no&quot;, CPAN::Reporter will still go through the motions of preparing a report, but will discard it rather than send it.</p>
<p>A better way to disable CPAN::Reporter temporarily is with the CPAN option &quot;test_report&quot;:</p>

<pre>  cpan&gt; o conf test_report 0
</pre> <h3>Mail Server (DEPRECATED)</h3>
<p>CPAN::Reporter used to send mail directly to perl.org mail servers. The &quot;smtp_server&quot; option is now deprecated and will be ignored if it exists.</p> <h2>ADVANCED CONFIGURATION OPTIONS</h2>
<p>These additional options are only necessary in special cases, for example if the default editor cannot be found or if reports shouldn't be sent in certain situations or for automated testing, and so on.</p>
<ul> <li>&quot;command_timeout&quot; -- if greater than zero and the CPAN config is &quot;inactivity_timeout&quot; is not set, then any commands executed by CPAN::Reporter will be halted after this many seconds; useful for unattended smoke testing to stop after some amount of time; generally, this should be large -- 900 seconds or more -- as some distributions' tests take quite a long time to run. On MSWin32, Win32::Job is a needed and trying to kill a process may actually deadlock in some situations -- so use at your own risk.</li> <li>&quot;editor = &lt;editor&gt;&quot; -- editor to use to edit the test report; if not set, Test::Reporter will use environment variables &quot;VISUAL&quot;, &quot;EDITOR&quot; or &quot;EDIT&quot; (in that order) to find an editor</li> <li>&quot;retry_submission&quot; -- if greater than zero, CPAN::Reporter will try to resend the report after a few seconds in case the first attempt fails.</li> <li>&quot;send_duplicates = &lt;grade:action&gt; ...&quot; -- should duplicates of previous reports be sent, regardless of &quot;send_report&quot;? (default:no)</li> <li>&quot;send_PL_report = &lt;grade:action&gt; ...&quot; -- if defined, used in place of &quot;send_report&quot; during the PL phase</li> <li>&quot;send_make_report = &lt;grade:action&gt; ...&quot; -- if defined, used in place of &quot;send_report&quot; during the make phase</li> <li>&quot;send_test_report = &lt;grade:action&gt; ...&quot; -- if defined, used in place of &quot;send_report&quot; during the test phase</li> <li>&quot;send_skipfile = &lt;skipfile&gt;&quot; -- filename containing regular expressions (one per line) to match against the distribution ID (e.g. 'AUTHOR/Dist-Name-0.01.tar.gz'); the report will not be sent if a match is found; non-absolute filename must be in the .cpanreporter config directory;</li>
</ul>
<p>If these options are manually added to the configuration file, they will be included (and preserved) in subsequent interactive configuration.</p> <h3>Skipfile regular expressions</h3>
<p>Skip files are expected to have one regular expression per line and will be matched against the distribution ID, composed of the author's CPAN ID and the distribution tarball name.</p>

<pre>     DAGOLDEN/CPAN-Reporter-1.00.tar.gz
</pre>
<p>Lines that begin with a sharp (#) are considered comments and will not be matched. All regular expressions will be matched case insensitive and will not be anchored unless you provide one.</p>
<p>As the format of a distribution ID is &quot;AUTHOR/tarball&quot;, anchoring at the start of the line with a caret (^) will match the author and with a slash (/) will match the distribution.</p>

<pre>     # any distributions by JOHNDOE
     ^JOHNDOE
     # any distributions starting with Win32
     /Win32
     # a particular very specific distribution
     ^JOHNDOE/Foo-Bar-3.14
</pre> <h2>CONFIGURATION OPTIONS FOR DEBUGGING</h2>
<p>These options are useful for debugging only:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;debug = &lt;boolean&gt;&quot; -- turns debugging on/off</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables may be set to alter the default locations for CPAN::Reporter files:</p>
<ul> <li>&quot;PERL_CPAN_REPORTER_DIR&quot; -- if set, this directory is used in place of the default &quot;.cpanreporter&quot; directory; this will affect not only the location of the default &quot;config.ini&quot;, but also the location of the CPAN::Reporter::History database and any other files that live in that directory</li> <li>&quot;PERL_CPAN_REPORTER_CONFIG&quot; -- if set, this file is used in place of the default &quot;config.ini&quot; file; it may be in any directory, regardless of the choice of configuration directory</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Reporter</li> <li>CPAN::Reporter::History</li> <li>CPAN::Reporter::FAQ</li>
</ul> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
