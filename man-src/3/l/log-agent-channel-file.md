---
title: "Log::Agent::Channel::File(3)"
name: "log-agent-channel-file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-channel-file/"
description: "Log::Agent::Channel::File – file logging channel for Log::Agent"
---

<p>Log::Agent::Channel::File – file logging channel for Log::Agent</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::Channel::File;
 my $driver = Log::Agent::Channel::File-&gt;make(
     -prefix     =&gt; "prefix",
     -stampfmt   =&gt; "own",
     -showpid    =&gt; 1,
     -magic_open =&gt; 0,
     -filename   =&gt; "/tmp/output.err",
     -fileperm   =&gt; 0640,
     -share      =&gt; 1,
 );</code></pre><h2>DESCRIPTION</h2>
<p>The file channel performs logging to a file, along with the necessary prefixing and stamping of the messages.</p>
<p>Internally, the &quot;Log::Agent::Driver::File&quot; driver creates such objects for each logging channel defined at driver creation time.</p>
<p>The creation routine <b>make()</b> takes the following arguments:</p>
<dl> 
<dt>&quot;-filename&quot; =&gt; <i>file</i></dt> 
<dd>The file name where output should go. The file is opened in append mode and autoflushing is turned on. See also the &quot;-magic_open&quot; flag.</dd> 
<dt>&quot;-fileperm&quot; =&gt; <i>perm</i></dt> 
<dd>The permissions that the file should be opened with (XOR'd with the user's umask). Due to the nature of the underlying <b>open()</b> and <b>sysopen()</b>, the value is limited to less than or equal to 0666. See &quot;umask&quot; in <b>perlfunc</b>(3) for more details.</dd> 
<dt>&quot;-magic_open&quot; =&gt; <i>flag</i></dt> 
<dd>When true, channel filenames beginning with '&gt;' or '|' are opened using Perl's <b>open()</b>. Otherwise, <b>sysopen()</b> is used, in append mode. <p>Default is <i>false</i>.</p> </dd> 
<dt>&quot;-no_newline&quot; =&gt; <i>flag</i></dt> 
<dd>When set to <i>true</i>, never append any &quot;\n&quot; (on Unix) or &quot;\r\n&quot; (on Windows) to log messages. <p>Internally, Log::Agent relies on the channel to delimit logged lines appropriately, so this flag is not used. However, it might be useful for &quot;Log::Agent::Logger&quot; users.</p> <p>Default is <i>false</i>, meaning newline markers are systematically appended.</p> </dd> 
<dt>&quot;-no_prefixing&quot; =&gt; <i>flag</i></dt> 
<dd>When set to <i>true</i>, disable the prefixing logic entirely, i.e. the following options are ignored completely: &quot;-prefix&quot;, &quot;-showpid&quot;, &quot;-no_ucfirst&quot;, &quot;-stampfmt&quot;. <p>Default is <i>false</i>.</p> </dd> 
<dt>&quot;-no_ucfirst&quot; =&gt; <i>flag</i></dt> 
<dd>When set to <i>true</i>, don't upper-case the first letter of the log message entry when there's no prefix inserted before the logged line. When there is a prefix, a &quot;:&quot; character follows, and therefore the leading letter of the message should not be upper-cased anyway. <p>Default is <i>false</i>, meaning uppercasing is performed.</p> </dd> 
<dt>&quot;-prefix&quot; =&gt; <i>prefix</i></dt> 
<dd>The application prefix string to prepend to messages.</dd> 
<dt>&quot;-rotate&quot; =&gt; <i>object</i></dt> 
<dd>This sets a default logfile rotation policy. You need to install the additional &quot;Log::Agent::Rotate&quot; module to use this switch. <p><i>object</i> is the &quot;Log::Agent::Rotate&quot; instance describing the rotating policy for the channel. Only files which are not opened via a so-called <i>magic open</i> can be rotated.</p> </dd> 
<dt>&quot;-share&quot; =&gt; <i>flag</i></dt> 
<dd>When <i>true</i>, this flag records the channel in a global pool indexed by filenames. An existing file handle for the same filename may be then be shared amongst several file channels. <p>However, you will get this message in the file</p>  <pre> Rotation for 'filename' may be wrong (shared with distinct policies)
    </pre> <p>when a rotation policy different from the one used during the initial opening is given. Which policy will be used is unspecified, on purpose.</p> </dd> 
<dt>&quot;-showpid&quot; =&gt; <i>flag</i></dt> 
<dd>If set to true, the PID of the process will be appended within square brackets after the prefix, to all messages. <p>Default is <i>false</i>.</p> </dd> 
<dt>&quot;-stampfmt&quot; =&gt; (<i>name</i> | <i>CODE</i>)</dt> 
<dd>Specifies the time stamp format to use. By default, my &quot;own&quot; format is used. See Log::Agent::Stamping for a description of the available format names. <p>You may also specify a CODE ref: that routine will be called every time we need to compute a time stamp. It should not expect any parameter, and should return a string.</p> </dd>
</dl> <h2>CAVEAT</h2>
<p>Beware of <b>chdir()</b>. If your program uses <b>chdir()</b>, you should always specify logfiles by using absolute paths, otherwise you run the risk of having your relative paths become invalid: there is no anchoring done at the time you specify them. This is especially true when configured for rotation, since the logfiles are recreated as needed and you might end up with many logfiles scattered throughout all the directories you <b>chdir()</b>ed to.</p> <h2>AUTHORS</h2>
<p>Originally written by Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;, currently maintained by Mark Rogaski &lt;mrogaski@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1999 Raphael Manfredi. Copyright (C) 2002 Mark Rogaski, mrogaski@cpan.org; all rights reserved.</p>
<p>See <b>Log::Agent</b>(3) or the README file included with the distribution for license information.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Logger</b>(3), <b>Log::Agent::Channel</b>(3).</p>
