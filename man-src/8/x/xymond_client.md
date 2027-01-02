---
title: "xymond_client(8)"
name: "xymond_client"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_client/"
description: "xymond_client – xymond worker module for client data"
---

<p>xymond_client – xymond worker module for client data</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=client xymond_client [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_client is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. It receives xymond client messages sent from systems that have the the Xymon client installed, and use the client data to generate the Xymon status messages for the cpu-, disk-, memory- and procs-columns. It also feeds Xymon data messages with the netstat- and vmstat-data collected by the client.</p>
<p>When generating these status messages from the client data, xymond_client will use the configuration rules defined in the <i>analysis.cfg(5)</i> file to determine the color of each status message.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--clear-color=COLOR</dt> 
<dd>Define the color used when sending &quot;msgs&quot;, &quot;files&quot; or &quot;ports&quot; reports and there are no rules to check for these statuses. The default is to show a &quot;clear&quot; status, but some people prefer to have it &quot;green&quot;. If you would rather prefer not to see these status columns at all, then you can use the &quot;--no-clear-msgs&quot;, &quot;--no-clear-files&quot; and &quot;--no-clear-ports&quot; options instead.  </dd> 
<dt>--no-clear-msgs</dt> 
<dd>If there are no logfile checks, the &quot;msgs&quot; column will show a &quot;clear&quot; status. If you would rather avoid having a &quot;msgs&quot; column, this option causes xymond_client to not send in a clear &quot;msgs&quot; status.  </dd> 
<dt>--no-clear-files</dt> 
<dd>If there are no file checks, the &quot;files&quot; column will show a &quot;clear&quot; status. If you would rather avoid having a &quot;files&quot; column, this option causes xymond_client to not send in a clear &quot;files&quot; status.  </dd> 
<dt>--no-clear-ports</dt> 
<dd>If there are no port checks, the &quot;ports&quot; column will show a &quot;clear&quot; status. If you would rather avoid having a &quot;ports&quot; column, this option causes xymond_client to not send in a clear &quot;ports&quot; status.  </dd> 
<dt>--no-ps-listing</dt> 
<dd>Normally the &quot;procs&quot; status message includes the full process-listing received from the client. If you prefer to just have the monitored processes shown, this option will turn off the full ps-listing.  </dd> 
<dt>--no-port-listing</dt> 
<dd>Normally the &quot;ports&quot; status message includes the full netstat-listing received from the client. If you prefer to just have the monitored ports shown, this option will turn off the full netstat-listing.  </dd> 
<dt>--no-cpu-listing</dt> 
<dd>Normally the &quot;cpu&quot; status message includes the full cpu-listing received from the client. If you prefer to just have the monitored cpu load shown, this option will turn off the full cpu-listing.  </dd> 
<dt>--uptime-status</dt> 
<dd>Generate a separate &quot;uptime&quot; status column. The uptime is normally just reported in the &quot;cpu&quot; status column, but if you would like a separate status column for the uptime, you can use this option. It is useful if you want to generate an alert in case of a reboot, without having this alert mixed in with the cpu load alerts.  </dd> 
<dt>--config=FILENAME</dt> 
<dd>Sets the filename for the <i>analysis.cfg</i> file. The default value is &quot;etc/analysis.cfg&quot; below the Xymon server directory.  </dd> 
<dt>--unknownclientosok</dt> 
<dd>Expect and attempt to parse clients with unknown CLIENTOS types. Useful if you're submitting custom host responses with file or msgs data that you'd like to parse.  </dd> 
<dt>--dump-config</dt> 
<dd>Dumps the configuration after parsing it. May be useful to track down problems with configuration file errors.  </dd> 
<dt>--test</dt> 
<dd>Starts an interactive session where you can test the analysis.cfg configuration.  </dd> 
<dt>--collectors=COLLECTOR1[,COLLECTOR2,...]</dt> 
<dd>Limit the set of collector modules that xymond_client will handle. This is not normally used except for running experimental versions of the program.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~xymon/server/etc/analysis.cfg</dt> 

</dl> <h2>BUGS</h2>
<p>The &quot;disk&quot; status cannot handle filesystems containing whitespace in the filesystem (device) name.</p>
 <h2>SEE ALSO</h2>
<p>analysis.cfg(5), xymond(8), xymond_channel(8), xymon(7)</p>
