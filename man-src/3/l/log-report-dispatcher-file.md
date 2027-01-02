---
title: "Log::Report::Dispatcher::File(3)"
name: "log-report-dispatcher-file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher-file/"
description: "Log::Report::Dispatcher::File – send messages to a file or file-handle"
---

<p>Log::Report::Dispatcher::File – send messages to a file or file-handle</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher::File
   is a Log::Report::Dispatcher
</pre> <h2>SYNOPSIS</h2>
<pre><code>  dispatcher Log::Report::Dispatcher::File =&gt; 'stderr',
    to =&gt; \*STDERR, accept =&gt; 'NOTICE-';
  # close a dispatcher
  dispatcher close =&gt; 'stderr';
  # let dispatcher open and close the file
  dispatcher FILE =&gt; 'mylog', to =&gt; '/var/log/mylog', charset =&gt; 'utf-8';
  ...
  dispatcher close =&gt; 'mylog';  # will close file
  # open yourself, then also close yourself
  open OUT, "&gt;:encoding('iso-8859-1')", '/var/log/mylog'
      or fault "...";
  dispatcher FILE =&gt; 'mylog', to =&gt; \*OUT;
  ...
  dispatcher close =&gt; 'mylog';
  close OUT;
  # dispatch into a scalar
  my $output = '';
  open $outfile, '&gt;', \$output;
  dispatcher FILE =&gt; 'into-scalar', to =&gt; \$outfile;
  ...
  dispatcher close =&gt; 'into-scalar';
  print $output;</code></pre><h2>DESCRIPTION</h2>
<p>This basic file logger accepts an file-handle or filename as destination.</p>
<p>[1.00] writing to the file protected by a lock, so multiple processes can write to the same file.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Dispatcher.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Dispatcher.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$class-&gt;<b>new</b>($type, $name, %options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Dispatcher  <pre> -Option       --Defined in             --Default
  accept         Log::Report::Dispatcher  depend on mode
  charset        Log::Report::Dispatcher  LC_CTYPE
  format                                  &lt;adds timestamp&gt;
  format_reason  Log::Report::Dispatcher  'LOWERCASE'
  locale         Log::Report::Dispatcher  &lt;system locale&gt;
  mode           Log::Report::Dispatcher  'NORMAL'
  replace                                 false
  to                                      &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>accept =&gt; $reasons|\@reasons</dt> 
 
<dt>charset =&gt; CHARSET</dt> 
 
<dt>format =&gt; CODE|'LONG'</dt> 
<dd>[1.00] process each printed line. By default, this adds a timestamp, but you may want to add hostname, process number, or more.  <pre>  format =&gt; sub { '['.localtime().'] '.$_[0] }
  format =&gt; sub { shift }   # no timestamp
  format =&gt; 'LONG'
    </pre> <p>The first parameter to format is the string to print; it is already translated and trailed by a newline. The second parameter is the text-domain (if known).</p> <p>[1.10] As third parameter, you get the message raw object as well (maybe you want to use the message context?)</p> <p>[1.19] After the three positional parameters, there may be a list of pairs providing additional facts about the exception. It may contain &quot;location&quot; information.</p> <p>The &quot;LONG&quot; format is equivalent to:</p>  <pre>  my $t = strftime &quot;%FT%T&quot;, gmtime;
  &quot;[$t $$] $_[1] $_[0]&quot;
    </pre> <p>Use of context:</p>  <pre>  format =&gt; sub { my ($msgstr, $domain, $msg, %more) = @_;
     my $host = $msg-&gt;context-&gt;{host};
     &quot;$host $msgstr&quot;;
  }
    </pre> </dd> 
<dt>format_reason =&gt; 'UPPERCASE'|'LOWERCASE'|'UCFIRST'|'IGNORE'|CODE</dt> 
 
<dt>locale =&gt; LOCALE</dt> 
 
<dt>mode =&gt; 'NORMAL'|'VERBOSE'|'ASSERT'|'DEBUG'|0..3</dt> 
 
<dt>replace =&gt; BOOLEAN</dt> 
<dd>Only used in combination with a &quot;to&quot; filename: throw away the old file if it exists. Probably you wish to append to existing information. <p>Use the locale setting by default, which is LC_CTYPE or LC_ALL or LANG (in that order). If these contain a character-set which Perl understands, then that is used, otherwise silently ignored.</p> </dd> 
<dt>to =&gt; $file|$fh|OBJECT|CODE</dt> 
<dd>You can either specify a $file by name, which is opened in append mode with autoflush on. Or pass any kind of file handle $fh, or some OBJECT which implements a print() method. You probably want to have autoflush enabled on your file-handles. <p>When cleaning-up the dispatcher, the file will only be closed in case of a named $file.</p> <p>[1.10] When you pass a CODE, then for each log message the function is called with two arguments: this dispatcher object and the message object. In some way (maybe via the message context) you have to determine the log filename. This means that probably many log-files are open at the same time.</p>  <pre>  # configuration time
  dispatcher FILE =&gt; 'logfile', to =&gt;
     sub { my ($disp, $msg) = @_; $msg-&gt;context-&gt;{logfile} };
  # whenever you want to change the logfile
  textdomain-&gt;updateContext(logfile =&gt; '/var/log/app');
  (textdomain 'mydomain')-&gt;setContext(logfile =&gt; '/var/log/app');
  # or
  error __x&quot;help&quot;, _context =&gt; {logfile =&gt; '/dev/tty'};
  error __x&quot;help&quot;, _context =&gt; &quot;logfile=/dev/tty&quot;;
    </pre> </dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Returns the name of the opened file, or &quot;undef&quot; in case this dispatcher was started from a file-handle or file-object.</dd> 
<dt>$obj-&gt;<b>format</b>()</dt> 
 
<dt>$obj-&gt;<b>isDisabled</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>mode</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>needs</b>( [$reason] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>output</b>($msg)</dt> 
<dd>Returns the file-handle to write the log lines to. [1.10] This may depend on the $msg (especially message context)</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Dispatcher</dd>
</dl> <h3>File maintenance</h3>
<dl> 
<dt>$obj-&gt;<b>rotate</b>($filename|CODE)</dt> 
<dd>[1.00] Move the current file to $filename, and start a new file.</dd>
</dl> <h3>Logging</h3>
<p>Extends &quot;Logging&quot; in Log::Report::Dispatcher.</p>
<dl> 
<dt>$any-&gt;<b>addSkipStack</b>(@CODE)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>close</b>()</dt> 
<dd>Only when initiated with a FILENAME, the file will be closed. In any other case, nothing will be done. Improves base, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>collectLocation</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>collectStack</b>( [$maxdepth] )</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>log</b>(\%options, $reason, $message, $domain)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>skipStack</b>()</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$any-&gt;<b>stackTraceLine</b>(%options)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd> 
<dt>$obj-&gt;<b>translate</b>(\%options, $reason, $message)</dt> 
<dd>Inherited, see &quot;Logging&quot; in Log::Report::Dispatcher</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Dispatcher.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot rotate log file which was opened as file-handle</dt> 
<dd>Cast by rotate()</dd> 
<dt>Fault: cannot write log into $file: $!</dt> 
<dd>Cast by rotate()</dd> 
<dt>Error: dispatcher $name needs parameter 'to'</dt> 
<dd>Cast by new()</dd> 
<dt>Fault: unable to rotate logfile $fn to $oldfn: $!</dt> 
<dd>Cast by rotate()</dd> 
<dt>Error: unknown format parameter `$what'</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
