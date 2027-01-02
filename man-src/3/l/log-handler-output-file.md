---
title: "Log::Handler::Output::File(3)"
name: "log-handler-output-file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-output-file/"
description: "Log::Handler::Output::File – Log messages to a file."
---

<p>Log::Handler::Output::File – Log messages to a file.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Output::File;
    my $log = Log::Handler::Output::File-&gt;new(
        filename    =&gt; "file.log",
        filelock    =&gt; 1,
        fileopen    =&gt; 1,
        reopen      =&gt; 1,
        mode        =&gt; "append",
        autoflush   =&gt; 1,
        permissions =&gt; "0664",
        utf8        =&gt; 0,
    );
    $log-&gt;log(message =&gt; $message);</code></pre><h2>DESCRIPTION</h2>
<p>Log messages to a file.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Log::Handler::Output::File object.</p>
<p>The following options are possible:</p>
<dl> 
<dt><b>filename</b></dt> 
<dd>With &quot;filename&quot; you can set a file name as a string or as a array reference. If you set a array reference then the parts will be concat with &quot;catfile&quot; from &quot;File::Spec&quot;. <p>Set a file name:</p>  <pre>    my $log = Log::Handler::Output::File-&gt;new( filename =&gt; &quot;file.log&quot;  );
    </pre> <p>Set a array reference:</p>  <pre>    my $log = Log::Handler::Output::File-&gt;new(
        # foo/bar/baz.log
        filename =&gt; [ &quot;foo&quot;, &quot;bar&quot;, &quot;baz.log&quot; ],
        # /foo/bar/baz.log
        filename =&gt; [ &quot;&quot;, &quot;foo&quot;, &quot;bar&quot;, &quot;baz.log&quot; ],
    );
    </pre> </dd> 
<dt><b>filelock</b></dt> 
<dd>Maybe it's desirable to lock the log file by each write operation because a lot of processes write at the same time to the log file. You can set the option &quot;filelock&quot; to 0 or 1.  <pre>    0 - no file lock
    1 - exclusive lock (LOCK_EX) and unlock (LOCK_UN) by each write operation (default)
    </pre> </dd> 
<dt><b>fileopen</b></dt> 
<dd>Open a log file transient or permanent.  <pre>    0 - open and close the logfile by each write operation
    1 - open the logfile if C&lt;new()&gt; called and try to reopen the
        file if C&lt;reopen&gt; is set to 1 and the inode of the file has changed (default)
    </pre> </dd> 
<dt><b>reopen</b></dt> 
<dd>This option works only if option &quot;fileopen&quot; is set to 1.  <pre>    0 - deactivated
    1 - try to reopen the log file if the inode changed (default)
    </pre> </dd> 
<dt>How to use <b>fileopen</b> and <b>reopen</b></dt> 
<dd>Please note that it's better to set &quot;reopen&quot; and &quot;fileopen&quot; to 0 on Windows because Windows unfortunately haven't the faintest idea of inodes. <p>To write your code independent you should control it:</p>  <pre>    my $os_is_win = $^O =~ /win/i ? 0 : 1;
    my $log = Log::Handler::Output::File-&gt;new(
       filename =&gt; &quot;file.log&quot;,
       mode     =&gt; &quot;append&quot;,
       fileopen =&gt; $os_is_win
    );
    </pre> <p>If you set &quot;fileopen&quot; to 0 then it implies that &quot;reopen&quot; has no importance.</p> </dd> 
<dt><b>mode</b></dt> 
<dd>There are three possible modes to open a log file.  <pre>    append - O_WRONLY | O_APPEND | O_CREAT (default)
    excl   - O_WRONLY | O_EXCL   | O_CREAT
    trunc  - O_WRONLY | O_TRUNC  | O_CREAT
    </pre> <p>&quot;append&quot; would open the log file in any case and appends the messages at the end of the log file.</p> <p>&quot;excl&quot; would fail by open the log file if the log file already exists.</p> <p>&quot;trunc&quot; would truncate the complete log file if it exists. Please take care to use this option.</p> <p>Take a look to the documentation of &quot;sysopen()&quot; to get more information.</p> </dd> 
<dt><b>autoflush</b></dt> 
<dd> <pre>    0 - autoflush off
    1 - autoflush on (default)
    </pre> </dd> 
<dt><b>permissions</b></dt> 
<dd>The option &quot;permissions&quot; sets the permission of the file if it creates and must be set as a octal value. The permission need to be in octal and are modified by your process's current &quot;umask&quot;. <p>That means that you have to use the unix style permissions such as &quot;chmod&quot;. 0640 is the default permission for this option. That means that the owner got read and write permissions and users in the same group got only read permissions. All other users got no access.</p> <p>Take a look to the documentation of &quot;sysopen()&quot; to get more information.</p> </dd> 
<dt><b>utf8</b>, <b>utf-8</b></dt> 
<dd> <pre>    utf8   =  binmode, $fh, &quot;:utf8&quot;;
    utf-8  =  binmode, $fh, &quot;encoding(utf-8)&quot;;
    </pre> <p>Yes, there is a difference.</p> <p>&lt;http://perldoc.perl.org/perldiag.html#Malformed-UTF-8-character-(%25s)&gt;</p> <p>&lt;http://perldoc.perl.org/Encode.html#UTF-8-vs.-utf8-vs.-UTF8&gt;</p> </dd> 
<dt><b>dateext</b></dt> 
<dd>It's possible to set a pattern in the filename that is replaced with a date. If the date - and the filename - changed the file is closed and reopened with the new filename. The filename is converted with &quot;POSIX::strftime&quot;. <p>Example:</p>  <pre>    my $log = Log::Handler::Output::File-&gt;new(
        filename  =&gt; &quot;file-%Y-%m-%d.log&quot;,
        dateext =&gt; 1
    );
    </pre> <p>In this example the file &quot;file-2015-06-12.log&quot; is created. At the next day the filename changed, the log file &quot;file-2015-06-12.log&quot; is closed and &quot;file-2015-06-13.log&quot; is opened.</p> <p>This feature is a small improvement for systems where no logrotate is available like Windows systems. On this way you have the chance to delete old log files without to stop/start a daemon.</p> </dd>
</dl> <h3><b>log()</b></h3>
<p>Call &quot;log()&quot; if you want to log messages to the log file.</p>
<p>Example:</p>

<pre>    $log-&gt;log(message =&gt; &quot;this message goes to the logfile&quot;);
</pre> <h3><b>flush()</b></h3>
<p>Call &quot;flush()&quot; if you want to re-open the log file.</p>
<p>This is useful if you don't want to use option &quot;reopen&quot;. As example if a rotate mechanism moves the logfile and you want to re-open a new one.</p> <h3><b>validate()</b></h3>
<p>Validate a configuration.</p> <h3><b>reload()</b></h3>
<p>Reload with a new configuration.</p> <h3><b>errstr()</b></h3>
<p>Call &quot;errstr()&quot; to get the last error message.</p> <h3><b>close()</b></h3>
<p>Call &quot;close()&quot; to close the log file yourself - normally you don't need to use it, because the log file will be opened and closed automatically.</p> <h2>PREREQUISITES</h2>
<pre>    Carp
    Fcntl
    File::Spec
    Params::Validate
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
