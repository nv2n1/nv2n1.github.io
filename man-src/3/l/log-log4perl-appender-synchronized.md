---
title: "Log::Log4perl::Appender::Synchronized(3)"
name: "log-log4perl-appender-synchronized"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-synchronized/"
description: "Log::Log4perl::Appender::Synchronized – Synchronizing other appenders"
---

<p>Log::Log4perl::Appender::Synchronized – Synchronizing other appenders</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl qw(:easy);
    my $conf = qq(
    log4perl.category                   = WARN, Syncer
    
        # File appender (unsynchronized)
    log4perl.appender.Logfile           = Log::Log4perl::Appender::File
    log4perl.appender.Logfile.autoflush = 1
    log4perl.appender.Logfile.filename  = test.log
    log4perl.appender.Logfile.mode      = truncate
    log4perl.appender.Logfile.layout    = SimpleLayout
    
        # Synchronizing appender, using the file appender above
    log4perl.appender.Syncer            = Log::Log4perl::Appender::Synchronized
    log4perl.appender.Syncer.appender   = Logfile
);
    Log::Log4perl-&gt;init(\$conf);
    WARN("This message is guaranteed to be complete.");</code></pre><h2>DESCRIPTION</h2>
<p>If multiple processes are using the same &quot;Log::Log4perl&quot; appender without synchronization, overwrites might happen. A typical scenario for this would be a process spawning children, each of which inherits the parent's Log::Log4perl configuration.</p>
<p>In most cases, you won't need an external synchronisation tool like Log::Log4perl::Appender::Synchronized at all. Log4perl's file appender, Log::Log4perl::Appender::File, for example, provides the &quot;syswrite&quot; mechanism for making sure that even long log lines won't interleave. Short log lines won't interleave anyway, because the operating system makes sure the line gets written before a task switch occurs.</p>
<p>In cases where you need additional synchronization, however, you can use &quot;Log::Log4perl::Appender::Synchronized&quot; as a gateway between your loggers and your appenders. An appender itself, &quot;Log::Log4perl::Appender::Synchronized&quot; just takes two additional arguments:</p>
<dl> 
<dt>&quot;appender&quot;</dt> 
<dd>Specifies the name of the appender it synchronizes access to. The appender specified must be defined somewhere in the configuration file, not necessarily before the definition of &quot;Log::Log4perl::Appender::Synchronized&quot;.</dd> 
<dt>&quot;key&quot;</dt> 
<dd>This optional argument specifies the key for the semaphore that &quot;Log::Log4perl::Appender::Synchronized&quot; uses internally to ensure atomic operations. It defaults to &quot;_l4p&quot;. If you define more than one &quot;Log::Log4perl::Appender::Synchronized&quot; appender, it is important to specify different keys for them, as otherwise every new &quot;Log::Log4perl::Appender::Synchronized&quot; appender will nuke previously defined semaphores. The maximum key length is four characters, longer keys will be truncated to 4 characters -- &quot;mylongkey1&quot; and &quot;mylongkey2&quot; are interpreted to be the same: &quot;mylo&quot; (thanks to David Viner &lt;dviner@yahoo-inc.com&gt; for pointing this out).</dd>
</dl>
<p>&quot;Log::Log4perl::Appender::Synchronized&quot; uses Log::Log4perl::Util::Semaphore internally to perform locking with semaphores provided by the operating system used.</p> <h3>Performance tips</h3>
<p>The &quot;Log::Log4perl::Appender::Synchronized&quot; serializes access to a protected resource globally, slowing down actions otherwise performed in parallel.</p>
<p>Unless specified otherwise, all instances of &quot;Log::Log4perl::Appender::Synchronized&quot; objects in the system will use the same global IPC key &quot;_l4p&quot;.</p>
<p>To control access to different appender instances, it often makes sense to define different keys for different synchronizing appenders. In this way, Log::Log4perl serializes access to each appender instance separately:</p>

<pre>    log4perl.category                   = WARN, Syncer1, Syncer2
    
        # File appender 1 (unsynchronized)
    log4perl.appender.Logfile1           = Log::Log4perl::Appender::File
    log4perl.appender.Logfile1.filename  = test1.log
    log4perl.appender.Logfile1.layout    = SimpleLayout
    
        # File appender 2 (unsynchronized)
    log4perl.appender.Logfile2           = Log::Log4perl::Appender::File
    log4perl.appender.Logfile2.filename  = test2.log
    log4perl.appender.Logfile2.layout    = SimpleLayout
    
        # Synchronizing appender, using the file appender above
    log4perl.appender.Syncer1            = Log::Log4perl::Appender::Synchronized
    log4perl.appender.Syncer1.appender   = Logfile1
    log4perl.appender.Syncer1.key        = l4p1
        # Synchronizing appender, using the file appender above
    log4perl.appender.Syncer2            = Log::Log4perl::Appender::Synchronized
    log4perl.appender.Syncer2.appender   = Logfile2
    log4perl.appender.Syncer2.key        = l4p2
</pre>
<p>Without the &quot;.key = l4p1&quot; and &quot;.key = l4p2&quot; lines, both Synchronized appenders would be using the default &quot;_l4p&quot; key, causing unnecessary serialization of output written to different files.</p> <h3>Advanced configuration</h3>
<p>To configure the underlying Log::Log4perl::Util::Semaphore module in a different way than with the default settings provided by Log::Log4perl::Appender::Synchronized, use the following parameters:</p>

<pre>    log4perl.appender.Syncer1.destroy  = 1
    log4perl.appender.Syncer1.mode     = sub { 0775 }
    log4perl.appender.Syncer1.uid      = hugo
    log4perl.appender.Syncer1.gid      = 100
</pre>
<p>Valid options are &quot;destroy&quot; (Remove the semaphore on exit), &quot;mode&quot; (permissions on the semaphore), &quot;uid&quot; (uid or user name the semaphore is owned by), and &quot;gid&quot; (group id the semaphore is owned by),</p>
<p>Note that &quot;mode&quot; is usually given in octal and therefore needs to be specified as a perl sub {}, unless you want to calculate what 0755 means in decimal.</p>
<p>Changing ownership or group settings for a semaphore will obviously only work if the current user ID owns the semaphore already or if the current user is &quot;root&quot;. The &quot;destroy&quot; option causes the current process to destroy the semaphore on exit. Spawned children of the process won't inherit this behavior.</p> <h3>Semaphore user and group IDs with mod_perl</h3>
<p>Setting user and group IDs is especially important when the Synchronized appender is used with mod_perl. If Log4perl gets initialized by a startup handler, which runs as root, and not as the user who will later use the semaphore, the settings for uid, gid, and mode can help establish matching semaphore ownership and access rights.</p> <h2>DEVELOPMENT NOTES</h2>
<p>&quot;Log::Log4perl::Appender::Synchronized&quot; is a <i>composite</i> appender. Unlike other appenders, it doesn't log any messages, it just passes them on to its attached sub-appender. For this reason, it doesn't need a layout (contrary to regular appenders). If it defines none, messages are passed on unaltered.</p>
<p>Custom filters are also applied to the composite appender only. They are <i>not</i> applied to the sub-appender. Same applies to appender thresholds. This behaviour might change in the future.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
