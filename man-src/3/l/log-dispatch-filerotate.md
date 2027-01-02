---
title: "Log::Dispatch::FileRotate(3)"
name: "log-dispatch-filerotate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-filerotate/"
description: "Log::Dispatch::FileRotate – Log to Files that Archive/Rotate Themselves"
---

<p>Log::Dispatch::FileRotate – Log to Files that Archive/Rotate Themselves</p> <h2>VERSION</h2>
<p>version 1.38</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch::FileRotate;
  my $logger = Log::Dispatch::FileRotate-&gt;new(
      name      =&gt; 'file1',
      min_level =&gt; 'info',
      filename  =&gt; 'Somefile.log',
      mode      =&gt; 'append' ,
      size      =&gt; 10*1024*1024,
      max       =&gt; 6);
  # or for a time based rotation
  my $logger = Log::Dispatch::FileRotate-&gt;new(
      name      =&gt; 'file1',
      min_level =&gt; 'info',
      filename  =&gt; 'Somefile.log',
      mode      =&gt; 'append' ,
      TZ        =&gt; 'AEDT',
      DatePattern =&gt; 'yyyy-dd-HH');
  # and attach to Log::Dispatch
  my $dispatcher = Log::Dispatch-&gt;new;
  $dispatcher-&gt;add($logger);
  $dispatcher-&gt;log( level =&gt; 'info', message =&gt; "your comment\n" );</code></pre><h2>DESCRIPTION</h2>
<p>This module extends the base class Log::Dispatch::Output to provides a simple object for logging to files under the Log::Dispatch::* system, and automatically rotating them according to different constraints. This is basically a Log::Dispatch::File wrapper with additions.</p> <h3>Rotation</h3>
<p>There are three different constraints which decide when a file must be rotated.</p>
<p>The first is by size: when the log file grows more than a specified size, then it's rotated.</p>
<p>The second constraint is with occurrences. If a &quot;DatePattern&quot; is defined, a file rotation ignores size constraint (unless &quot;check_both&quot;) and uses the defined date pattern constraints. When using &quot;DatePattern&quot; make sure TZ is defined correctly and that the TZ you use is understood by Date::Manip. We use Date::Manip to generate our recurrences. Bad TZ equals bad recurrences equals surprises! Read the Date::Manip man page for more details on TZ. &quot;DatePattern&quot; will default to a daily rotate if your entered pattern is incorrect. You will also get a warning message.</p>
<p>You can also check both constraints together by using the &quot;check_both&quot; parameter.</p>
<p>The latter constraint is a user callback. This function is called outside the restricted area (see &quot;Concurrency&quot;) and, if it returns a true value, a rotation will happen unconditionally.</p>
<p>All check are made before logging. The &quot;rotate&quot; method leaves us check these constraints without logging anything.</p>
<p>To let more power at the user, a &quot;post_rotate&quot; callback it'll call after every rotation.</p> <h3>Concurrency</h3>
<p>Multiple writers are allowed by this module. There is a restricted area where only one writer can be inside. This is done by using an external lock file, which name is &quot;&quot;.filename.LCK&quot;&quot; (never deleted).</p>
<p>The user constraint and the &quot;DatePattern&quot; constraint are checked outside this restricted area. So, when you write a callback, don't rely on the logging file because it can disappear under your feet.</p>
<p>Within this restricted area we:</p>
<ul> <li>check the size constraint</li> <li>eventually rotate the log file</li> <li>if it's defined, call the &quot;post_rotate&quot; function</li> <li>write the log message</li>
</ul> <h2>METHODS</h2> <h3>new(%p)</h3>
<p>The constructor takes the following parameters in addition to parameters documented in Log::Dispatch::File:</p>
<dl> 
<dt>max ($)</dt> 
<dd>The maximum number of log files to create. Default 1.</dd> 
<dt>size ($)</dt> 
<dd>The maximum (or close to) size the log file can grow too. Default 10M.</dd> 
<dt>DatePattern ($)</dt> 
<dd>The &quot;DatePattern&quot; as defined above.</dd> 
<dt>TZ ($)</dt> 
<dd>The TimeZone time based calculations should be done in. This should match Date::Manip's concept of timezones and of course your machines timezone.</dd> 
<dt>check_both ($)</dt> 
<dd>1 for checking &quot;DatePattern&quot; and size concurrently, 0 otherwise. Default 0.</dd> 
<dt>user_constraint (\&amp;)</dt> 
<dd>If this callback is defined and returns true, a rotation will happen unconditionally.</dd> 
<dt>post_rotate (\&amp;)</dt> 
<dd>This callback is called after that all files were rotated. Will be called one time for every rotated file (in reverse order) with this arguments:</dd>
</dl> <dl> 
<dt>&quot;filename&quot;</dt> 
<dd>the path of the rotated file</dd> 
<dt>&quot;index&quot;</dt> 
<dd>the index of the rotated file from &quot;max&quot;-1 to 0, in the latter case &quot;filename&quot; is the new, empty, log file</dd> 
<dt>&quot;fileRotate&quot;</dt> 
<dd>a object reference to this instance</dd>
</dl> <p>With this, you can have infinite files renaming each time the rotated file log. E.g:</p>

<pre>  my $file = Log::Dispatch::FileRotate
  -&gt;new(
        ...
        post_rotate =&gt; sub {
          my ($filename, $idx, $fileRotate) = @_;
          if ($idx == 1) {
            use POSIX qw(strftime);
            my $basename = $fileRotate-&gt;filename();
            my $newfilename =
              $basename . '.' . strftime('%Y%m%d%H%M%S', localtime());
            $fileRotate-&gt;debug(&quot;moving $filename to $newfilename&quot;);
            rename($filename, $newfilename);
          }
        },
       );
</pre>
<p><b>Note</b>: this is called within the restricted area (see &quot;Concurrency&quot;). This means that any other concurrent process is locked in the meanwhile. For the same reason, don't use the log() or log_message() methods because you will get a deadlock!</p> <dl> 
<dt>DEBUG ($)</dt> 
<dd>Turn on lots of warning messages to STDERR about what this module is doing if set to 1. Really only useful to me.</dd>
</dl> <h3><b>filename()</b></h3>
<p>Returns the log filename.</p> <h3>setDatePattern( $ or [ $, $, ... ] )</h3>
<p>Set a new suite of recurrances for file rotation. You can pass in a single string or a reference to an array of strings. Multiple recurrences can also be define within a single string by seperating them with a semi-colon (;)</p>
<p>See the discussion above regarding the setDatePattern paramater for more details.</p> <h3>log_message( message =&gt; $ )</h3>
<p>Sends a message to the appropriate output. Generally this shouldn't be called directly but should be called through the log() method (in Log::Dispatch::Output).</p> <h3><b>rotate()</b></h3>
<p>Rotates the file, if it has to be done. You can call this method if you want to check, and eventually do, a rotation without logging anything.</p>
<p>Returns 1 if a rotation was done, 0 otherwise. &quot;undef&quot; on error.</p> <h3>debug($)</h3>
<p>If &quot;DEBUG&quot; is true, prints a standard warning message.</p> <h2>Tip</h2>
<p>If you have multiple writers that were started at different times you will find each writer will try to rotate the log file at a recurrence calculated from its start time. To sync all the writers just use a config file and update it after starting your last writer. This will cause new() to be called by each of the writers close to the same time, and if your recurrences aren't too close together all should sync up just nicely.</p>
<p>I initially assumed a long running process but it seems people are using this module as part of short running CGI programs. So, now we look at the last modified time stamp of the log file and compare it to a previous occurance of a &quot;DatePattern&quot;, on startup only. If the file stat shows the mtime to be earlier than the previous recurrance then I rotate the log file.</p> <h2>DatePattern</h2>
<p>As I said earlier we use Date::Manip for generating our recurrence events. This means we can understand Date::Manip's recurrence patterns and the normal log4j DatePatterns. We don't use DatePattern to define the extension of the log file though.</p>
<p>DatePattern can therefore take forms like:</p>

<pre>      Date::Manip style
            0:0:0:0:5:30:0       every 5 hours and 30 minutes
            0:0:0:2*12:30:0      every 2 days at 12:30 (each day)
            3*1:0:2:12:0:0       every 3 years on Jan 2 at noon
      DailyRollingFileAppender log4j style
            yyyy-MM              every month
            yyyy-ww              every week
            yyyy-MM-dd           every day
            yyyy-MM-dd-a         every day at noon
            yyyy-MM-dd-HH        every hour
            yyyy-MM-dd-HH-MM     every minute
</pre>
<p>To specify multiple recurrences in a single string separate them with a semicolon: <br/> yyyy-MM-dd; 0:0:0:2*12:30:0</p>
<p>This says we want to rotate every day AND every 2 days at 12:30. Put in as many as you like.</p>
<p>A complete description of Date::Manip recurrences is beyond us here except to quote (from the man page):</p>

<pre>           A recur description is a string of the format
           Y:M:W:D:H:MN:S .  Exactly one of the colons may
           optionally be replaced by an asterisk, or an asterisk
           may be prepended to the string.
           Any value &quot;N&quot; to the left of the asterisk refers to
           the &quot;Nth&quot; one.  Any value to the right of the asterisk
           refers to a value as it appears on a calendar/clock.
           Values to the right can be listed a single values,
           ranges (2 numbers separated by a dash &quot;-&quot;), or a comma
           separated list of values or ranges.  In a few cases,
           negative values are appropriate.
           This is best illustrated by example.
             0:0:2:1:0:0:0        every 2 weeks and 1 day
             0:0:0:0:5:30:0       every 5 hours and 30 minutes
             0:0:0:2*12:30:0      every 2 days at 12:30 (each day)
             3*1:0:2:12:0:0       every 3 years on Jan 2 at noon
             0:1*0:2:12,14:0:0    2nd of every month at 12:00 and 14:00
             1:0:0*45:0:0:0       45th day of every year
             0:1*4:2:0:0:0        4th tuesday (day 2) of every month
             0:1*-1:2:0:0:0       last tuesday of every month
             0:1:0*-2:0:0:0       2nd to last day of every month
</pre> <h2>TODO</h2>
<p>compression, signal based rotates, proper test suite</p>
<p>Could possibly use Logfile::Rotate as well/instead.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Log::Dispatch::File::Stamped <p>Log directly to timestamped files.</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Originally written by Mark Pfeiffer, &lt;markpf at mlp-consulting dot com dot au&gt; inspired by Dave Rolsky's, &lt;autarch at urth dot org&gt;, code :-)</p>
<p>Kevin Goess &lt;cpan at goess dot org&gt; suggested multiple writers should be supported. He also conned me into doing the time based stuff. Thanks Kevin! :-)</p>
<p>Thanks also to Dan Waldheim for helping with some of the locking issues in a forked environment.</p>
<p>And thanks to Stephen Gordon for his more portable code on lockfile naming.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://https://github.com/mschout/perl-log-dispatch-filerotate&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-log-dispatch-filerotate.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-log-dispatch-filerotate/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Mark Pfeiffer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
