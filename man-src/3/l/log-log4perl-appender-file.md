---
title: "Log::Log4perl::Appender::File(3)"
name: "log-log4perl-appender-file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-file/"
description: "Log::Log4perl::Appender::File – Log to file"
---

<p>Log::Log4perl::Appender::File – Log to file</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl::Appender::File;
    my $app = Log::Log4perl::Appender::File-&gt;new(
      filename  =&gt; 'file.log',
      mode      =&gt; 'append',
      autoflush =&gt; 1,
      umask     =&gt; 0222,
    );
    $file-&gt;log(message =&gt; "Log me\n");</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple appender for writing to a file.</p>
<p>The &quot;log()&quot; method takes a single scalar. If a newline character should terminate the message, it has to be added explicitly.</p>
<p>Upon destruction of the object, the filehandle to access the file is flushed and closed.</p>
<p>If you want to switch over to a different logfile, use the &quot;file_switch($newfile)&quot; method which will first close the old file handle and then open a one to the new file specified.</p> <h3>OPTIONS</h3>
<dl> 
<dt>filename</dt> 
<dd>Name of the log file.</dd> 
<dt>mode</dt> 
<dd>Messages will be append to the file if $mode is set to the string &quot;append&quot;. Will clobber the file if set to &quot;clobber&quot;. If it is &quot;pipe&quot;, the file will be understood as executable to pipe output to. Default mode is &quot;append&quot;.</dd> 
<dt>autoflush</dt> 
<dd>&quot;autoflush&quot;, if set to a true value, triggers flushing the data out to the file on every call to &quot;log()&quot;. &quot;autoflush&quot; is on by default.</dd> 
<dt>syswrite</dt> 
<dd>&quot;syswrite&quot;, if set to a true value, makes sure that the appender uses <b>syswrite()</b> instead of <b>print()</b> to log the message. &quot;syswrite()&quot; usually maps to the operating system's &quot;write()&quot; function and makes sure that no other process writes to the same log file while &quot;write()&quot; is busy. Might safe you from having to use other synchronisation measures like semaphores (see: Synchronized appender).</dd> 
<dt>umask</dt> 
<dd>Specifies the &quot;umask&quot; to use when creating the file, determining the file's permission settings. If set to 0022 (default), new files will be created with &quot;rw-r--r--&quot; permissions. If set to 0000, new files will be created with &quot;rw-rw-rw-&quot; permissions.</dd> 
<dt>owner</dt> 
<dd>If set, specifies that the owner of the newly created log file should be different from the effective user id of the running process. Only makes sense if the process is running as root. Both numerical user ids and user names are acceptable. Log4perl does not attempt to change the ownership of <i>existing</i> files.</dd> 
<dt>group</dt> 
<dd>If set, specifies that the group of the newly created log file should be different from the effective group id of the running process. Only makes sense if the process is running as root. Both numerical group ids and group names are acceptable. Log4perl does not attempt to change the group membership of <i>existing</i> files.</dd> 
<dt>utf8</dt> 
<dd>If you're printing out Unicode strings, the output filehandle needs to be set into &quot;:utf8&quot; mode:  <pre>    my $app = Log::Log4perl::Appender::File-&gt;new(
      filename  =&gt; 'file.log',
      mode      =&gt; 'append',
      utf8      =&gt; 1,
    );
    </pre> </dd> 
<dt>binmode</dt> 
<dd>To manipulate the output filehandle via &quot;binmode()&quot;, use the binmode parameter:  <pre>    my $app = Log::Log4perl::Appender::File-&gt;new(
      filename  =&gt; 'file.log',
      mode      =&gt; 'append',
      binmode   =&gt; &quot;:utf8&quot;,
    );
    </pre> <p>A setting of &quot;:utf8&quot; for &quot;binmode&quot; is equivalent to specifying the &quot;utf8&quot; option (see above).</p> </dd> 
<dt>recreate</dt> 
<dd>Normally, if a file appender logs to a file and the file gets moved to a different location (e.g. via &quot;mv&quot;), the appender's open file handle will automatically follow the file to the new location. <p>This may be undesirable. When using an external logfile rotator, for example, the appender should create a new file under the old name and start logging into it. If the &quot;recreate&quot; option is set to a true value, &quot;Log::Log4perl::Appender::File&quot; will do exactly that. It defaults to false. Check the &quot;recreate_check_interval&quot; option for performance optimizations with this feature.</p> </dd> 
<dt>recreate_check_interval</dt> 
<dd>In &quot;recreate&quot; mode, the appender has to continuously check if the file it is logging to is still in the same location. This check is fairly expensive, since it has to call &quot;stat&quot; on the file name and figure out if its inode has changed. Doing this with every call to &quot;log&quot; can be prohibitively expensive. Setting it to a positive integer value N will only check the file every N seconds. It defaults to 30. <p>This obviously means that the appender will continue writing to a moved file until the next check occurs, in the worst case this will happen &quot;recreate_check_interval&quot; seconds after the file has been moved or deleted. If this is undesirable, setting &quot;recreate_check_interval&quot; to 0 will have the appender check the file with <i>every</i> call to &quot;log()&quot;.</p> </dd> 
<dt>recreate_check_signal</dt> 
<dd>In &quot;recreate&quot; mode, if this option is set to a signal name (e.g. &quot;USR1&quot;), the appender will recreate a missing logfile when it receives the signal. It uses less resources than constant polling. The usual limitation with perl's signal handling apply. Check the FAQ for using this option with the log rotating utility &quot;newsyslog&quot;.</dd> 
<dt>recreate_pid_write</dt> 
<dd>The popular log rotating utility &quot;newsyslog&quot; expects a pid file in order to send the application a signal when its logs have been rotated. This option expects a path to a file where the pid of the currently running application gets written to. Check the FAQ for using this option with the log rotating utility &quot;newsyslog&quot;.</dd> 
<dt>create_at_logtime</dt> 
<dd>The file appender typically creates its logfile in its constructor, i.e. at Log4perl &quot;init()&quot; time. This is desirable for most use cases, because it makes sure that file permission problems get detected right away, and not after days/weeks/months of operation when the appender suddenly needs to log something and fails because of a problem that was obvious at startup. <p>However, there are rare use cases where the file shouldn't be created at Log4perl &quot;init()&quot; time, e.g. if the appender can't be used by the current user although it is defined in the configuration file. If you set &quot;create_at_logtime&quot; to a true value, the file appender will try to create the file at log time. Note that this setting lets permission problems sit undetected until log time, which might be undesirable.</p> </dd> 
<dt>header_text</dt> 
<dd>If you want Log4perl to print a header into every newly opened (or re-opened) logfile, set &quot;header_text&quot; to either a string or a subroutine returning a string. If the message doesn't have a newline, a newline at the end of the header will be provided.</dd> 
<dt>mkpath</dt> 
<dd>If this this option is set to true, the directory path will be created if it does not exist yet.</dd> 
<dt>mkpath_umask</dt> 
<dd>Specifies the &quot;umask&quot; to use when creating the directory, determining the directory's permission settings. If set to 0022 (default), new directory will be created with &quot;rwxr-xr-x&quot; permissions. If set to 0000, new directory will be created with &quot;rwxrwxrwx&quot; permissions.</dd>
</dl>
<p>Design and implementation of this module has been greatly inspired by Dave Rolsky's &quot;Log::Dispatch&quot; appender framework.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
