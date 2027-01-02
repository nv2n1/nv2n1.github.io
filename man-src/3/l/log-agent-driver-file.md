---
title: "Log::Agent::Driver::File(3)"
name: "log-agent-driver-file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver-file/"
description: "Log::Agent::Driver::File – file logging driver for Log::Agent"
---

<p>Log::Agent::Driver::File – file logging driver for Log::Agent</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Agent;
 require Log::Agent::Driver::File;
 my $driver = Log::Agent::Driver::File-&gt;make(
     -prefix     =&gt; "prefix",
     -duperr     =&gt; 1,
     -stampfmt   =&gt; "own",
     -showpid    =&gt; 1,
     -magic_open =&gt; 0,
     -channels   =&gt; {
        error   =&gt; '/tmp/output.err',
        output  =&gt; 'log.out',
        debug   =&gt; '../appli.debug',
     },
     -chanperm   =&gt; {
        error   =&gt; 0777,
        output  =&gt; 0666,
        debug   =&gt; 0644
     }
 );
 logconfig(-driver =&gt; $driver);</code></pre><h2>DESCRIPTION</h2>
<p>The file logging driver redirects <b>logxxx()</b> operations to specified files, one per channel usually (but channels may go to the same file).</p>
<p>The creation routine <b>make()</b> takes the following arguments:</p>
<dl> 
<dt>&quot;-channels&quot; =&gt; <i>hash ref</i></dt> 
<dd>Specifies where channels go. The supplied hash maps channel names (&quot;error&quot;, &quot;output&quot; and &quot;debug&quot;) to filenames. When &quot;-magic_open&quot; is set to true, filenames are allowed magic processing via perl's <b>open()</b>, so this allows things like:  <pre>    -channels =&gt; {
        'error'   =&gt; '&gt;&amp;FILE',
        'output'  =&gt; '&gt;newlog',   # recreate each time, don't append
        'debug'  =&gt; '|mailx -s whatever user',
    }
    </pre> <p>If a channel (e.g. 'output') is not specified, it will go to the 'error' channel, and if that one is not specified either, it will go to STDERR instead.</p> <p>If you have installed the additional &quot;Log::Agent::Rotate&quot; module, it is also possible to override any default rotating policy setup via the &quot;-rotate&quot; argument: instead of supplying the channel as a single string, use an array reference where the first item is the channel file, and the second one is the &quot;Log::Agent::Rotate&quot; configuration:</p>  <pre>    my $rotate = Log::Agent::Rotate-&gt;make(
        -backlog     =&gt; 7,
        -unzipped    =&gt; 2,
        -max_write   =&gt; 100_000,
        -is_alone    =&gt; 1,
    );
    my $driver = Log::Agent::Driver::File-&gt;make(
        ...
        -channels =&gt; {
            'error'  =&gt; ['errors', $rotate],
            'output' =&gt; ['output, $rotate],
            'debug'  =&gt; ['&gt;&amp;FILE, $rotate],    # WRONG
        },
        -magic_open =&gt; 1,
        ...
    );
    </pre> <p>In the above example, the rotation policy for the &quot;debug&quot; channel will not be activated, since the channel is opened via a <i>magic</i> method. See Log::Agent::Rotate for more details.</p> </dd> 
<dt>&quot;-chanperm&quot; =&gt; <i>hash ref</i></dt> 
<dd>Specifies the file permissions for the channels specified by &quot;-channels&quot;. The arguemtn is a hash ref, indexed by channel name, with numeric values. This option is only necessary to override the default permissions used by Log::Agent::Channel::File. It is generally better to leave these permissive and rely on the user's umask. See &quot;umask&quot; in <b>perlfunc</b>(3) for more details..</dd> 
<dt>&quot;-duperr&quot; =&gt; <i>flag</i></dt> 
<dd>When true, all messages normally sent to the &quot;error&quot; channel are also copied to the &quot;output&quot; channel with a prefixing made to clearly mark them as such: &quot;FATAL: &quot; for <b>logdie()</b>, <b>logcroak()</b> and <b>logconfess()</b>, &quot;ERROR: &quot; for <b>logerr()</b> and &quot;WARNING: &quot; for <b>logwarn()</b>. <p>Note that the &quot;duplicate&quot; is the original error string for <b>logconfess()</b> and <b>logcroak()</b>, and is not strictly identical to the message that will be logged to the &quot;error&quot; channel. This is a an accidental feature.</p> <p>Default is false.</p> </dd> 
<dt>&quot;-file&quot; =&gt; <i>file</i></dt> 
<dd>This switch supersedes both &quot;-duperr&quot; and &quot;-channels&quot; by defining a single file for all the channels.</dd> 
<dt>&quot;-perm&quot; =&gt; <i>perm</i></dt> 
<dd>This switch supersedes &quot;-chanperm&quot; by defining consistent for all the channels.</dd> 
<dt>&quot;-magic_open&quot; =&gt; <i>flag</i></dt> 
<dd>When true, channel filenames beginning with '&gt;' or '|' are opened using Perl's <b>open()</b>. Otherwise, <b>sysopen()</b> is used, in append mode. <p>Default is false.</p> </dd> 
<dt>&quot;-prefix&quot; =&gt; <i>prefix</i></dt> 
<dd>The application prefix string to prepend to messages.</dd> 
<dt>&quot;-rotate&quot; =&gt; <i>object</i></dt> 
<dd>This sets a default logfile rotation policy. You need to install the additional &quot;Log::Agent::Rotate&quot; module to use this switch. <p><i>object</i> is the &quot;Log::Agent::Rotate&quot; instance describing the default policy for all the channels. Only files which are not opened via a so-called <i>magic open</i> can be rotated.</p> </dd> 
<dt>&quot;-showpid&quot; =&gt; <i>flag</i></dt> 
<dd>If set to true, the PID of the process will be appended within square brackets after the prefix, to all messages. <p>Default is false.</p> </dd> 
<dt>&quot;-stampfmt&quot; =&gt; (<i>name</i> | <i>CODE</i>)</dt> 
<dd>Specifies the time stamp format to use. By default, my &quot;own&quot; format is used. The following formats are available:  <pre>    date      &quot;[Fri Oct 22 16:23:10 1999]&quot;
    none
    own       &quot;99/10/22 16:23:10&quot;
    syslog    &quot;Oct 22 16:23:10&quot;.
    </pre> <p>You may also specify a CODE ref: that routine will be called every time we need to compute a time stamp. It should not expect any parameter, and should return a string.</p> </dd>
</dl> <h2>CHANNELS</h2>
<p>All the channels go to the specified files. If a channel is not configured, it is redirected to 'error', or STDERR if no 'error' channel was configured either.</p>
<p>Two channels not opened via a <i>magic</i> open and whose logfile name is the same are effectively <i>shared</i>, i.e. the same file descriptor is used for both of them. If you supply distinct rotation policies (e.g. by having a default policy, and supplying another policy to one of the channel only), then the final rotation policy will depend on which one was opened first. So don't do that.</p> <h2>CAVEAT</h2>
<p>Beware of <b>chdir()</b>. If your program uses <b>chdir()</b>, you should always specify logfiles by using absolute paths, otherwise you run the risk of having your relative paths become invalid: there is no anchoring done at the time you specify them. This is especially true when configured for rotation, since the logfiles are recreated as needed and you might end up with many logfiles scattered throughout all the directories you <b>chdir()</b>ed to.</p>
<p>Logging channels with the same pathname are shared, i.e. they are only opened once by &quot;Log::Agent::Driver::File&quot;. Therefore, if you specify different rotation policy to such channels, the channel opening order will determine which of the policies will be used for all such shared channels. Such errors are flagged at runtime with the following message:</p>

<pre> Rotation for 'logfile' may be wrong (shared with distinct policies)
</pre>
<p>emitted in the logs upon subsequent sharing.</p> <h2>AUTHORS</h2>
<p>Originally written by Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;, currently maintained by Mark Rogaski &lt;mrogaski@cpan.org&gt;.</p>
<p>Thanks to Joseph Pepin for suggesting the file permissions arguments to <b>make()</b>.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1999 Raphael Manfredi. Copyright (C) 2002 Mark Rogaski; all rights reserved.</p>
<p>See <b>Log::Agent</b>(3) or the README file included with the distribution for license information.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Driver</b>(3), <b>Log::Agent</b>(3), <b>Log::Agent::Rotate</b>(3).</p>
