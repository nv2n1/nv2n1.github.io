---
title: "Debbugs::Log(3)"
name: "debbugs-log"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-log/"
description: "Debbugs::Log – an interface to debbugs .log files"
---

<p>Debbugs::Log – an interface to debbugs .log files</p> <h2>DESCRIPTION</h2>
<p>The Debbugs::Log module provides a convenient way for scripts to read and write the .log files used by debbugs to store the complete textual records of all bug transactions.</p>
<p>Debbugs::Log does not decode utf8 into perl's internal encoding or encode into utf8 from perl's internal encoding. For html records and all recips, this should probably be done. For other records, this should not be needed.</p> <h3>The .log File Format</h3>
<p>.log files consist of a sequence of records, of one of the following four types. ^A, ^B, etc. represent those control characters.</p>
<dl> 
<dt>incoming-recv</dt> 
<dd> <pre>  ^G
  [mail]
  ^C
    </pre> <p>&quot;[mail]&quot; must start with /^Received: \(at \S+\) by \S+;/, and is copied to the output.</p> </dd> 
<dt>autocheck</dt> 
<dd>Auto-forwarded messages are recorded like this:  <pre>  ^A
  [mail]
  ^C
    </pre> <p>&quot;[mail]&quot; must contain /^X-Debian-Bugs(-\w+)?: This is an autoforward from \S+/. The first line matching that is removed; all lines in the message body that begin with 'X' will be copied to the output, minus the 'X'.</p> <p>Nothing in debbugs actually generates this record type any more, but it may still be in old .logs at some sites.</p> </dd> 
<dt>recips</dt> 
<dd> <pre>  ^B
  [recip]^D[recip]^D[...] OR -t
  ^E
  [mail]
  ^C
    </pre> <p>Each [recip] is output after &quot;Message sent&quot;; &quot;-t&quot; represents the same sendmail option, indicating that the recipients are taken from the headers of the message itself.</p> </dd> 
<dt>html</dt> 
<dd> <pre>  ^F
  [html]
  ^C
    </pre> <p>[html] is copied unescaped to the output. The record immediately following this one is considered &quot;boring&quot; and only shown in certain output modes.</p> <p>(This is a design flaw in the log format, since it makes it difficult to change the HTML presentation later, or to present the data in an entirely different format.)</p> </dd>
</dl>
<p>No other types of records are permitted, and the file must end with a ^C line.</p> <h3>Perl Record Representation</h3>
<p>Each record is a hash. The &quot;type&quot; field is &quot;incoming-recv&quot;, &quot;autocheck&quot;, &quot;recips&quot;, or &quot;html&quot; as above; &quot;text&quot; contains text from &quot;[mail]&quot; or &quot;[html]&quot; as above; &quot;recips&quot; is a reference to an array of recipients (strings), or undef for &quot;-t&quot;.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new log reader based on a .log filehandle.  <pre>      my $log = Debbugs::Log-&gt;new($logfh);
      my $log = Debbugs::Log-&gt;new(bug_num =&gt; $nnn);
      my $log = Debbugs::Log-&gt;new(logfh =&gt; $logfh);
    </pre> <p>Parameters</p> </dd>
</dl> <dl> 
<dt>bug_num -- bug number</dt> 
 
<dt>logfh -- log filehandle</dt> 
 
<dt>log_name -- name of log</dt> 

</dl> <p>One of the above options must be passed.</p> <dl> 
<dt>read_record</dt> 
<dd>Reads and returns a single record from a log reader object. At end of file, returns undef. Throws exceptions using <b>die()</b>, so you may want to wrap this in an <b>eval()</b>.</dd> 
<dt>read_log_records</dt> 
<dd>Takes a .log filehandle as input, and returns an array of all records in that file. Throws exceptions using <b>die()</b>, so you may want to wrap this in an <b>eval()</b>. <p>Uses exactly the same options as Debbugs::Log::new</p> </dd> 
<dt>write_log_records</dt> 
<dd>Takes a filehandle and a list of records as input, and prints the .log format representation of those records to that filehandle.</dd>
</dl> <h3>escape_log</h3>
<pre>     print {$log} escape_log(@log)
</pre>
<p>Applies the log escape regex to the passed logfile.</p> <h2>CAVEATS</h2>
<p>This module does none of the formatting that bugreport.cgi et al do. It's simply a means for extracting and rewriting raw records.</p>
