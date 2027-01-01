---
title: "Log::Log4perl::Config::Watch(3)"
name: "log-log4perl-config-watch"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-config-watch/"
description: "Log::Log4perl::Config::Watch – Detect file changes"
---

<p>Log::Log4perl::Config::Watch – Detect file changes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl::Config::Watch;
    my $watcher = Log::Log4perl::Config::Watch-&gt;new(
                          file            =&gt; "/data/my.conf",
                          check_interval  =&gt; 30,
                  );
    while(1) {
        if($watcher-&gt;change_detected()) {
            print "Change detected!\n";
        }
        sleep(1);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module helps detecting changes in files. Although it comes with the &quot;Log::Log4perl&quot; distribution, it can be used independently.</p>
<p>The constructor defines the file to be watched and the check interval in seconds. Subsequent calls to &quot;change_detected()&quot; will</p>
<ul> <li>return a false value immediately without doing physical file checks if &quot;check_interval&quot; hasn't elapsed.</li> <li>perform a physical test on the specified file if the number of seconds specified in &quot;check_interval&quot; have elapsed since the last physical check. If the file's modification date has changed since the last physical check, it will return a true value, otherwise a false value is returned.</li>
</ul>
<p>Bottom line: &quot;check_interval&quot; allows you to call the function &quot;change_detected()&quot; as often as you like, without paying the performing a significant performance penalty because file system operations are being performed (however, you pay the price of not knowing about file changes until &quot;check_interval&quot; seconds have elapsed).</p>
<p>The module clearly distinguishes system time from file system time. If your (e.g. NFS mounted) file system is off by a constant amount of time compared to the executing computer's clock, it'll just work fine.</p>
<p>To disable the resource-saving delay feature, just set &quot;check_interval&quot; to 0 and &quot;change_detected()&quot; will run a physical file test on every call.</p>
<p>If you already have the current time available, you can pass it on to &quot;change_detected()&quot; as an optional parameter, like in</p>

<pre>    change_detected($time)
</pre>
<p>which then won't trigger a call to &quot;time()&quot;, but use the value provided.</p> <h3>SIGNAL MODE</h3>
<p>Instead of polling time and file changes, &quot;new()&quot; can be instructed to set up a signal handler. If you call the constructor like</p>

<pre>    my $watcher = Log::Log4perl::Config::Watch-&gt;new(
                          file    =&gt; &quot;/data/my.conf&quot;,
                          signal  =&gt; 'HUP'
                  );
</pre>
<p>then a signal handler will be installed, setting the object's variable &quot;$self-&gt;{signal_caught}&quot; to a true value when the signal arrives. Comes with all the problems that signal handlers go along with.</p> <h3>TRIGGER CHECKS</h3>
<p>To trigger a physical file check on the next call to &quot;change_detected()&quot; regardless if &quot;check_interval&quot; has expired or not, call</p>

<pre>    $watcher-&gt;force_next_check();
</pre>
<p>on the watcher object.</p> <h3>DETECT MOVED FILES</h3>
<p>The watcher can also be used to detect files that have moved. It will not only detect if a watched file has disappeared, but also if it has been replaced by a new file in the meantime.</p>

<pre>    my $watcher = Log::Log4perl::Config::Watch-&gt;new(
        file           =&gt; &quot;/data/my.conf&quot;,
        check_interval =&gt; 30,
    );
    while(1) {
        if($watcher-&gt;file_has_moved()) {
            print &quot;File has moved!\n&quot;;
        }
        sleep(1);
    }
</pre>
<p>The parameters &quot;check_interval&quot; and &quot;signal&quot; limit the number of physical file system checks, similarly as with &quot;change_detected()&quot;.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
