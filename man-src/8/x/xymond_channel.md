---
title: "xymond_channel(8)"
name: "xymond_channel"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_channel/"
description: "xymond_channel – Feed a xymond channel to a worker module"
---

<p>xymond_channel – Feed a xymond channel to a worker module</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=CHANNEL [options] workerprogram [worker-options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_channel hooks into one of the <i>xymond(8)</i> channels that provide information about events occurring in the Xymon system. It retrieves messages from the xymond daemon, and passes them on to the <b>workerprogram</b> on the STDIN (file descripter 1) of the worker program. Worker programs can then handle messages as they like.</p>
<p>A number of worker programs are shipped with xymond, e.g. <i>xymond_filestore(8)</i> <i>xymond_history(8)</i> <i>xymond_alert(8)</i> <i>xymond_rrd(8)</i></p>
<p>If you want to write your own worker module, a sample worker module is provided as part of the xymond distribution in the xymond_sample.c file. This illustrates how to easily fetch and parse messages.</p>
 <h2>OPTIONS</h2>
<p>xymond_channel accepts a few options.</p>

<dl> 
<dt>--channel=CHANNELNAME</dt> 
<dd>Specifies the channel to receive messages from, only one channel can be used. This option is required. The following channels are available: <br/> &quot;status&quot; receives all Xymon status- and summary-messages <br/> &quot;stachg&quot; receives information about status changes <br/> &quot;page&quot; receives information about statuses triggering alerts <br/> &quot;data&quot; receives all Xymon &quot;data&quot; messages <br/> &quot;notes&quot; receives all Xymon &quot;notes&quot; messages <br/> &quot;enadis&quot; receives information about hosts being disabled or enabled.  </dd> 
<dt>--filter=EXPRESSION</dt> 
<dd>EXPRESSION is a Perl-compatible regular expression. xymond_channel will match the first line of each message against this expression, and silently drops any message that does not match the expression. Especially useful for custom worker modules and during testing, to limit the amount of data that the module must process. <br/> Note that messages for &quot;logrotate&quot;, &quot;shutdown&quot;, &quot;drophost&quot;, &quot;renamehost&quot;, &quot;droptest&quot; and &quot;renametest&quot; are always forwarded by xymond_channel, whether they match the filter or not.  </dd> 
<dt>--msgtimeout=TIMEOUT</dt> 
<dd>Modify the default timeout (30 seconds) for the worker module to handle a message. If a message is not handled within this time, it is considered lost. You normally do not have to modify this unless you have an extremely busy server.  </dd> 
<dt>--daemon</dt> 
<dd>xymond_channel is normally started by <i>xymonlaunch(8)</i> as a task defined in the <i>tasks.cfg(5)</i> file. If you are not using xymonlaunch, then starting xymond_channel with this option causes it to run as a stand-alone background task.  </dd> 
<dt>--pidfile=FILENAME</dt> 
<dd>If running as a stand-alone daemon, xymond_channel will save the process-ID of the daemon in FILENAME. This is useful for automated startup- and shutdown- scripts.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment variables defined in FILENAME before starting xymond_channel. This is normally used only when running as a stand-alone daemon; if xymond_channel is started by xymonlaunch, then the environment is controlled by the task definition in the <i>tasks.cfg(5)</i> file.  </dd> 
<dt>--log=FILENAME</dt> 
<dd>Redirect output to this log-file.  </dd> 
<dt>--md5 / --no-md5</dt> 
<dd>Enable/disable checksumming of messages passed from xymond_channel to the worker module. This may be useful if you suspect that data may be corrupted, e.g. when sent to a remote worker module. Note that enabling this may break communication with old versions of Xymon worker modules. Default: Disabled.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>FILES</h2>
<p>This program does not use any configuration files.</p>
 <h2>SEE ALSO</h2>
<p>xymond(8), xymon(7)</p>
