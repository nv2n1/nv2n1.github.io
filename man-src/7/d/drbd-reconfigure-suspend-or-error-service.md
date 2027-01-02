---
title: "drbd-reconfigure-suspend-or-error@.service(7)"
name: "drbd-reconfigure-suspend-or-error-service"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drbd-reconfigure-suspend-or-error-service/"
description: "drbd-reconfigure-suspend-or-error@.service – System unit to re-configure specific DRBD aspects"
---

<p>drbd-reconfigure-suspend-or-error@.service – System unit to re-configure specific DRBD aspects</p> <h2>SYNOPSIS</h2>
<pre><code>drbd-reconfigure-suspend-or-error@RESNAME.service</code></pre><h2>DESCRIPTION</h2>
<p>If a disk fails or a replication link goes down and as a consequence DRBD loses &quot;quorum&quot; or access to good data, DRBD can be configured to either <i>suspend-io</i> or return <i>io-errors</i>.</p>
<p><i>io-errors</i> allow file systems and applications to notice and stop themselves or be unmounted. The assumption is that some other node(s) will still have good data and some cluster manager or other monitoring entity will notice the situation and try to bring up services there.</p>
<p><i>suspend-io</i> allows the problematic incident to be hidden from file systems and applications, they would just block until access to good data is restored. This can be useful to cope with supposedly short &quot;network hickup&quot; like incidents without causing service restarts.</p>
<p>But if IO is &quot;suspended&quot; (blocked, frozen, also known as &quot;un-interruptible sleep&quot; or &quot;D state&quot;), applications cannot be killed, file systems cannot be unmounted.</p>
<p>If some other node was told to take over services meanwhile, we need to demote DRBD on the &quot;frozen&quot; node before we can re-integrate it.</p>
<p>In these scenarios it may be useful to configure DRBD for <i>suspend-io</i> during normal operation, so it would mask intermittent problems, but if services had been taken over by some other partition of nodes in the storage cluster, reconfigure for <i>io-error</i>, to be able to bring down services and unmount file systems before trying to re-integrate this node.</p>
<p>This service reconfigures <i>RESNAME</i> for <i>suspend-io</i> when started and for <i>io-error</i> when stopped.</p>
<p>You should test a lot and maybe talk to LINBIT support before using this.</p>
<p>See also the <b>DRBD User’s Guide</b>[1]</p>
 <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH https://linbit.com</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>DRBD User’s Guide</dd>
</dl>
<p>https://linbit.com/drbd-user-guide/drbd-guide-9_0-en/</p>
