---
title: "Log::Agent::File::Rotate(3)"
name: "log-agent-file-rotate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-file-rotate/"
description: "Log::Agent::File::Rotate – a rotating logfile set"
---

<p>Log::Agent::File::Rotate – a rotating logfile set</p> <h2>SYNOPSIS</h2>
<pre><code> #
 # This class is not user-visible.
 #
 # It is documented only for programmers wishing to inherit
 # from it to further extend its behaviour.
 #
 require Log::Agent::Driver::File;
 require Log::Agent::Rotate;
 require Log::Agent::File::Rotate;
 my $config = Log::Agent::Rotate-&gt;make(...);
 my $driver = Log::Agent::Driver::File-&gt;make(...);
 my $fh = Log::Agent::File::Rotate-&gt;make("file", $config, $driver);</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a rotating logfile and is used drivers wishing to rotate their logfiles periodically. From the outside, it exports a single &quot;print&quot; routine, just like &quot;Log::Agent::File::Native&quot;.</p>
<p>Internally, it uses the parameters given by a &quot;Log::Agent::Rotate&quot; object to transparently close the current logfile and cycle the older logs.</p>
<p>Before rotating the current logfile, the string:</p>

<pre>    *** LOGFILE ROTATED ON &lt;local date&gt;
</pre>
<p>is emitted, so that people monitoring the file via &quot;tail -f&quot; know about it and are not surprised by the sudden stop of messages.</p>
<p>Its exported interface is:</p>
<dl> 
<dt>make <i>file</i>, <i>config</i></dt> 
<dd>This is the creation routine. The <i>config</i> object is an instance of &quot;Log::Agent::Rotate&quot;.</dd> 
<dt>print <i>args</i></dt> 
<dd>Prints <i>args</i> to the file. After having printed the data, monitor the file against the thresholds defined in the configuration, and possibly rotate the logfiles according to the parameters held in the same configuration object. <p>When the &quot;is_alone&quot; flag is not set in the configuration, the logfile is checked everytime a &quot;print&quot; is issued to see if its inode changed. Indeed, when several instances of the same program using rotating logfiles are running, each of them may decide to cycle the logs at some point in time, and therefore our opened handle could point to an already renamed or unlinked file.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Originally written by Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;, currently maintained by Mark Rogaski &lt;mrogaski@pobox.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Rotate</b>(3), <b>Log::Agent::Driver::File</b>(3).</p>
