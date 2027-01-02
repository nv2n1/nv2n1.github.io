---
title: "Log::Agent::Channel::Handle(3)"
name: "log-agent-channel-handle"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-channel-handle/"
description: "Log::Agent::Channel::Handle – I/O handle logging channel for Log::Agent"
---

<p>Log::Agent::Channel::Handle – I/O handle logging channel for Log::Agent</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::Channel::Handle;
 my $driver = Log::Agent::Channel::Handle-&gt;make(
     -prefix     =&gt; "prefix",
     -stampfmt   =&gt; "own",
     -showpid    =&gt; 1,
     -handle     =&gt; \*FILE,
 );</code></pre><h2>DESCRIPTION</h2>
<p>The handle channel performs logging to an already opened I/O handle, along with the necessary prefixing and stamping of the messages.</p>
<p>The creation routine <b>make()</b> takes the following arguments:</p>
<dl> 
<dt>&quot;-handle&quot; =&gt; <i>handle</i></dt> 
<dd>Specifies the I/O <i>handle</i> to use. It can be given as a GLOB reference, such as &quot;\*FILE&quot;, or as an &quot;IO::Handle&quot; object. <p><b>NOTE</b>: Auto-flushing is not enabled on the <i>handle</i>. Even when the channel is closed, the <i>handle</i> is left as-is: we simply stop sending log messages to it.</p> </dd> 
<dt>&quot;-no_newline&quot; =&gt; <i>flag</i></dt> 
<dd>When set to <i>true</i>, never append any &quot;\n&quot; (on Unix) or &quot;\r\n&quot; (on Windows) to log messages. <p>Internally, Log::Agent relies on the channel to delimit logged lines appropriately, so this flag is not used. However, it might be useful for &quot;Log::Agent::Logger&quot; users.</p> <p>Default is <i>false</i>, meaning newline markers are systematically appended.</p> </dd> 
<dt>&quot;-no_prefixing&quot; =&gt; <i>flag</i></dt> 
<dd>When set to <i>true</i>, disable the prefixing logic entirely, i.e. the following options are ignored completely: &quot;-prefix&quot;, &quot;-showpid&quot;, &quot;-no_ucfirst&quot;, &quot;-stampfmt&quot;. <p>Default is <i>false</i>.</p> </dd> 
<dt>&quot;-no_ucfirst&quot; =&gt; <i>flag</i></dt> 
<dd>When set to <i>true</i>, don't upper-case the first letter of the log message entry when there's no prefix inserted before the logged line. When there is a prefix, a &quot;:&quot; character follows, and therefore the leading letter of the message should not be upper-cased anyway. <p>Default is <i>false</i>, meaning uppercasing is performed.</p> </dd> 
<dt>&quot;-prefix&quot; =&gt; <i>prefix</i></dt> 
<dd>The application prefix string to prepend to messages.</dd> 
<dt>&quot;-showpid&quot; =&gt; <i>flag</i></dt> 
<dd>If set to true, the PID of the process will be appended within square brackets after the prefix, to all messages. <p>Default is <i>false</i>.</p> </dd> 
<dt>&quot;-stampfmt&quot; =&gt; (<i>name</i> | <i>CODE</i>)</dt> 
<dd>Specifies the time stamp format to use. By default, my &quot;own&quot; format is used. See Log::Agent::Stamping for a description of the available format names. <p>You may also specify a CODE ref: that routine will be called every time we need to compute a time stamp. It should not expect any parameter, and should return a string.</p> </dd>
</dl> <h2>CAVEAT</h2>
<p>Beware of <b>chdir()</b>. If your program uses <b>chdir()</b>, you should always specify logfiles by using absolute paths, otherwise you run the risk of having your relative paths become invalid: there is no anchoring done at the time you specify them. This is especially true when configured for rotation, since the logfiles are recreated as needed and you might end up with many logfiles scattered throughout all the directories you <b>chdir()</b>ed to.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Logger</b>(3), <b>Log::Agent::Channel</b>(3).</p>
