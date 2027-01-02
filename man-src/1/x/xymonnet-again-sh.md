---
title: "xymonnet-again.sh(1)"
name: "xymonnet-again-sh"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xymonnet-again-sh/"
description: "xymonnet-again.sh – Xymon network re-test tool"
---

<p>xymonnet-again.sh – Xymon network re-test tool</p> <h2>SYNOPSIS</h2>
<pre><code>xymonnet-again.sh</code></pre><h2>DESCRIPTION</h2>
<p><b>xymonnet-again.sh</b> is an extension script for Xymon that runs on the network test server. It picks up the failing network tests executed by the <i>xymonnet(1)</i> program, and repeats these tests with a faster test cycle than the normal xymonnet schedule. This means that when the server recovers and the network service becomes available again, this is detected quicker resulting in less reported downtime.</p>
<p>Only tests whose first failure occurred within 30 minutes are included in the tests that are run by xymonnet-again.sh. The 30 minute limit is there to avoid hosts that are down for longer periods of time to bog down xymonnet-again.sh. You can change this limit with the &quot;--frequenttestlimit=SECONDS&quot; when you run xyxmonnet.</p>

 <h2>INSTALLATION</h2>
<p>This script runs by default from your <i>tasks.cfg(5)</i> file.</p>

 <h2>FILES</h2>
<dl> 
<dt>$XYMONTMP/TESTNAME.LOCATION.status</dt> 
<dd>Temporary status file managed by xyxmonnet with status of tests that have currently failed.</dd> 
<dt>$XYMONTMP/frequenttests.LOCATION</dt> 
<dd>Temporary file managed by xymonnet with the hostnames that xymonnet-again.sh should test.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymonnet(1), xymon(7), tasks.cfg(5)</p>
