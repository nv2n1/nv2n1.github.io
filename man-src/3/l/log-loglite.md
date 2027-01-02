---
title: "Log::LogLite(3)"
name: "log-loglite"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-loglite/"
description: "Log::LogLite – The \"Log::LogLite\" class helps us create simple logs for our application."
---

<p>Log::LogLite – The &quot;Log::LogLite&quot; class helps us create simple logs for our application.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::LogLite;
  my $LOG_DIRECTORY = "/where/ever/our/log/file/should/be"; 
  my $ERROR_LOG_LEVEL = 6; 
               
  # create new Log::LogLite object
  my $log = new Log::LogLite($LOG_DIRECTORY."/error.log", $ERROR_LOG_LEVEL);
  ...
  # we had an error
  $log-&gt;write("Could not open the file ".$file_name.": $!", 4);</code></pre><h2>DESCRIPTION</h2>
<p>In order to have a log we have first to create a &quot;Log::LogLite&quot; object. The c&lt;Log::LogLite&gt; object is created with a logging level. The default logging level is 5. After the &quot;Log::LogLite&quot; object is created, each call to the &quot;write&quot; method may write a new line in the log file. If the level of the message is lower or equal to the logging level, the message will be written to the log file. The format of the logging messages can be controlled by changing the template, and by defining a default message. The class uses the IO::LockedFile class.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( FILEPATH [,LEVEL [,DEFAULT_MESSAGE ]] )</dt> 
<dd>The constructor. FILEPATH is the path of the log file. LEVEL is the defined logging level - the LEVEL data member. DEFAULT_MESSAGE will define the DEFAULT_MESSAGE data member - a message that will be added to the message of each entry in the log (according to the TEMPLATE data member, see below). <p>The levels can be any levels that the user chooses to use. There are, though, recommended levels: <br/> 0 the application is unusable <br/> 1 the application is going to be unusable <br/> 2 critical conditions <br/> 3 error conditions <br/> 4 warning conditions <br/> 5 normal but significant condition <br/> 6 informational <br/> 7+ debug-level messages</p> <p>The default value of LEVEL is 5. The default value of DEFAULT_MESSAGE is &quot;&quot;. Returns the new object.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>write( MESSAGE [, LEVEL ] )</dt> 
<dd>If LEVEL is less or equal to the LEVEL data member, or if LEVEL is undefined, the string in MESSAGE will be written to the log file. Does not return anything.</dd> 
<dt>level( [ LEVEL ] )</dt> 
<dd>Access method to the LEVEL data member. If LEVEL is defined, the LEVEL data member will get its value. Returns the value of the LEVEL data member.</dd> 
<dt>default_message( [ MESSAGE ] )</dt> 
<dd>Access method to the DEFAULT_MESSAGE data member. If MESSAGE is defined, the DEFAULT_MESSAGE data member will get its value. Returns the value of the DEFAULT_MESSAGE data member.</dd> 
<dt>log_line_numbers( [ BOOLEAN ] )</dt> 
<dd>If this flag is set to true, the &lt;called_by&gt; string will hold the file that calls the subroutine and the line where the call is issued. The default value is zero.</dd> 
<dt>template( [ TEMPLATE ] )</dt> 
<dd>Access method to the TEMPLATE data member. The TEMPLATE data member is a string that defines how the log entries will look like. The default TEMPLATE is: <p>'[&lt;date&gt;] &lt;&lt;level&gt;&gt; &lt;called_by&gt;&lt;default_message&gt;&lt;message&gt;'</p> <p>Where:</p>  <pre>      &lt;date&gt;           will be replaced by a string that represent 
                        the date. For example: 09/01/2000 17:00:13
      &lt;level&gt;          will be replaced by the level of the entry.
      &lt;called_by&gt;       will be replaced by a call trace string. For 
                        example:
                        CGIDaemon::listen &gt; MyCGIDaemon::accepted 
      &lt;default_message&gt; will be replaced by the value of the 
                        DEFAULT_MESSAGE data member.
      &lt;message&gt;         will be replaced by the message string that 
                        is sent to the C&lt;write&gt; method.
    </pre> <p>Returns the value of the TEMPLATE data member.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Rani Pinchuk, rani@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2002 Ockham Technology N.V. &amp; Rani Pinchuk. All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>IO::LockedFile</b>(3)</p>
