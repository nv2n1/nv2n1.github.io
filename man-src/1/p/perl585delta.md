---

title: "perl585delta(1)"
name: "perl585delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl585delta/"
description: "perl585delta – what is new for perl v5.8.5"
---

<p>perl585delta – what is new for perl v5.8.5</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.8.4 release and the 5.8.5 release.</p> <h2>Incompatible Changes</h2>
<p>There are no changes incompatible with 5.8.4.</p> <h2>Core Enhancements</h2>
<p>Perl's regular expression engine now contains support for matching on the intersection of two Unicode character classes. You can also now refer to user-defined character classes from within other user defined character classes.</p> <h2>Modules and Pragmata</h2>
<ul> <li>Carp improved to work nicely with Safe. Carp's message reporting should now be anomaly free - it will always print out line number information.</li> <li>CGI upgraded to version 3.05</li> <li>charnames now avoids clobbering $_</li> <li>Digest upgraded to version 1.08</li> <li>Encode upgraded to version 2.01</li> <li>FileCache upgraded to version 1.04</li> <li>libnet upgraded to version 1.19</li> <li>Pod::Parser upgraded to version 1.28</li> <li>Pod::Perldoc upgraded to version 3.13</li> <li>Pod::LaTeX upgraded to version 0.57</li> <li>Safe now works properly with Carp</li> <li>Scalar-List-Utils upgraded to version 1.14</li> <li>Shell's documentation has been re-written, and its historical partial auto-quoting of command arguments can now be disabled.</li> <li>Test upgraded to version 1.25</li> <li>Test::Harness upgraded to version 2.42</li> <li>Time::Local upgraded to version 1.10</li> <li>Unicode::Collate upgraded to version 0.40</li> <li>Unicode::Normalize upgraded to version 0.30</li>
</ul> <h2>Utility Changes</h2> <h3>Perl's debugger</h3>
<p>The debugger can now emulate stepping backwards, by restarting and rerunning all bar the last command from a saved command history.</p> <h3>h2ph</h3>
<p><i>h2ph</i> is now able to understand a very limited set of C inline functions -- basically, the inline functions that look like CPP macros. This has been introduced to deal with some of the headers of the newest versions of the glibc. The standard warning still applies; to quote <i>h2ph</i>'s documentation, <i>you may need to dicker with the files produced</i>.</p> <h2>Installation and Configuration Improvements</h2>
<p>Perl 5.8.5 should build cleanly from source on LynxOS.</p> <h2>Selected Bug Fixes</h2>
<ul> <li>The in-place sort optimisation introduced in 5.8.4 had a bug. For example, in code such as  <pre>    @a = sort ($b, @a)
    </pre> <p>the result would omit the value $b. This is now fixed.</p> </li> <li>The optimisation for unnecessary assignments introduced in 5.8.4 could give spurious warnings. This has been fixed.</li> <li>Perl should now correctly detect and read BOM-marked and (BOMless) UTF-16 scripts of either endianness.</li> <li>Creating a new thread when weak references exist was buggy, and would often cause warnings at interpreter destruction time. The known bug is now fixed.</li> <li>Several obscure bugs involving manipulating Unicode strings with &quot;substr&quot; have been fixed.</li> <li>Previously if Perl's file globbing function encountered a directory that it did not have permission to open it would return immediately, leading to unexpected truncation of the list of results. This has been fixed, to be consistent with Unix shells' globbing behaviour.</li> <li>Thread creation time could vary wildly between identical runs. This was caused by a poor hashing algorithm in the thread cloning routines, which has now been fixed.</li> <li>The internals of the ithreads implementation were not checking if OS-level thread creation had failed. threads-&gt;<b>create()</b> now returns &quot;undef&quot; in if thread creation fails instead of crashing perl.</li>
</ul> <h2>New or Changed Diagnostics</h2>
<dl> 
<dt>•</dt> 
<dd>Perl -V has several improvements</dd>
</dl> <ul> <li>correctly outputs local patch names that contain embedded code snippets or other characters that used to confuse it.</li> <li>arguments to -V that look like regexps will give multiple lines of output.</li> <li>a trailing colon suppresses the linefeed and ';' terminator, allowing embedding of queries into shell commands.</li> <li>a leading colon removes the 'name=' part of the response, allowing mapping to any name.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>When perl fails to find the specified script, it now outputs a second line suggesting that the user use the &quot;-S&quot; flag:  <pre>    $ perl5.8.5 missing.pl
    Can't open perl script &quot;missing.pl&quot;: No such file or directory.
    Use -S to search $PATH for it.
    </pre> </dd>
</dl> <h2>Changed Internals</h2>
<p>The Unicode character class files used by the regular expression engine are now built at build time from the supplied Unicode consortium data files, instead of being shipped prebuilt. This makes the compressed Perl source tarball about 200K smaller. A side effect is that the layout of files inside lib/unicore has changed.</p> <h2>Known Problems</h2>
<p>The regression test <i>t/uni/class.t</i> is now performing considerably more tests, and can take several minutes to run even on a fast machine.</p> <h2>Platform Specific Problems</h2>
<p>This release is known not to build on Windows 95.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://bugs.perl.org. There may also be information at http://www.perl.org, the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team. You can browse and search the Perl 5 bugs at http://bugs.perl.org/</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
