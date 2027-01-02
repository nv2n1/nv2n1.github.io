---
title: "tirex-send(1)"
name: "tirex-send"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-send/"
description: "tirex-send – send messages to a tirex daemon"
---

<p>tirex-send – send messages to a tirex daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-send [OPTIONS] TYPE [KEY=VALUE ...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Run in debug mode. You'll see the actual messages sent and received.</dd> 
<dt><b>-c</b>, <b>--config=DIR</b></dt> 
<dd>Use the config directory DIR instead of /etc/tirex.</dd> 
<dt><b>-t</b>, <b>--to=DESTINATION</b></dt> 
<dd>Talk to DESTINATION, which can be 'master' (default), 'syncd', or a port number.</dd> 
<dt><b>-w</b>, <b>--wait=SECONDS</b></dt> 
<dd>Wait SECONDS for the answer after sending the message. Default is 5 seconds. If set to 0, don't wait for an answer at all. This is the default when the destination is set to syncd.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>tirex-send sends a message through a UDP socket to a tirex daemon running on the local machine and waits for the answer. It can be used to check whether a daemon is running, activate debugging in the daemon, send a render request, etc.</p>
<p>Messages are normally sent to the tirex-master daemon, but can also be sent to a sync daemon or one of the rendering backends.</p>
<p>You have to give the TYPE of the message on the command line and optionally some fields in the format KEY=VALUE.</p> <h2>MESSAGES FOR MASTER</h2>
<p>The following messages can be send to a master daemon:</p>
<dl> 
<dt>ping</dt> 
<dd>Check whether server is alive.</dd> 
<dt>debug</dt> 
<dd>Activate debugging in the daemon.</dd> 
<dt>nodebug</dt> 
<dd>Deactivate debugging in the daemon.</dd> 
<dt>quit</dt> 
<dd>Quit server now (unclean!).</dd> 
<dt>shutdown</dt> 
<dd>Clean shutdown (no yet implemented XXX)</dd> 
<dt>reload_config</dt> 
<dd>Reload renderer and map config.</dd> 
<dt>reset_max_queue_size</dt> 
<dd>Reset max queue size indicator in shared memory.</dd> 
<dt>stop_rendering_bucket</dt> 
<dd>Stop feeding jobs from a bucket to the renderer. Currently rendering jobs are unaffected. Give the name of the bucket as &quot;bucket=NAME&quot;.</dd> 
<dt>continue_rendering_bucket</dt> 
<dd>Continue rendering jobs from this bucket. Give the name of the bucket as &quot;bucket=NAME&quot;.</dd> 
<dt>metatile_enqueue_request</dt> 
<dd>Add metatile to job queue.</dd> 
<dt>metatile_remove_request</dt> 
<dd>Remove job from queue.</dd>
</dl> <h2>MESSAGES FOR SYNCD</h2>
<p>The following messages can be send to a syncd server:</p>
<dl> 
<dt>metatile_render_request</dt> 
<dd>Syncs the metatile file.</dd>
</dl> <h2>MESSAGES TO BACKENDS</h2>
<p>The following messages can be send to a rendering backend:</p>
<dl> 
<dt>metatile_render_request</dt> 
<dd>Renders the metatile requested.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tirex/tirex.conf</i></dt> 
<dd>The configuration file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>tirex-send returns</p>
<dl> 
<dt>0 if the message was answered with 'ok',</dt> 
 
<dt>1 if the message was answered with an error,</dt> 
 
<dt>2 if the error was 'unknown_message_type',</dt> 
 
<dt>3 if the message could not be sent or if there was a timeout waiting for the answer,</dt> 
 
<dt>4 if there was an error parsing the command line.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>
