---
title: "tirex-rendering-control(1)"
name: "tirex-rendering-control"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-rendering-control/"
description: "tirex-rendering-control – send messages to control rendering"
---

<p>tirex-rendering-control – send messages to control rendering</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-rendering-control [OPTIONS] [BUCKET...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Run in debug mode.</dd> 
<dt><b>-c</b>, <b>--config=DIR</b></dt> 
<dd>Use the config directory DIR instead of /etc/tirex.</dd> 
<dt><b>--stop</b></dt> 
<dd>Send stop_rendering_bucket commands to tirex-master for each bucket given on the command line. If no bucket was specified, it is send for all buckets except the one containing the priority 1, which is usually the one getting live requests from the web server. You can specify the special bucket name 'ALL' to send the command for all buckets.</dd> 
<dt><b>--continue</b></dt> 
<dd>Send continue_rendering_bucket commands to tirex-master for each bucket given on the command line. If no bucket was specified (or &quot;ALL&quot;), it is send for all buckets.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sometimes you want to stop rendering tiles temporarily for some reason. For instance because you want to update the database, re-start the rendering daemon or do some resource-intensive job on the machine that would conflict with rendering.</p>
<p>This command sends the running tirex-master commands to stop (or continue) rendering for the specified buckets.</p>
<p>When using --stop, this command will block and wait for currently rendering tiles to be finished. So when the command returns (with return code 0) you can be sure that you can do whatever you want to do without the rendering interfering.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tirex/tirex.conf</i></dt> 
<dd>The configuration file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>tirex-rendering-control returns</p>
<dl> 
<dt>0 if everything was alright,</dt> 
 
<dt>3 if the server could not be reached,</dt> 
 
<dt>4 if there was an error parsing the command line.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>
