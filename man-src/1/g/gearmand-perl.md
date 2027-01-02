---
title: "gearmand-perl(1)"
name: "gearmand-perl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gearmand-perl/"
description: "gearmand-perl – Gearman client/worker connector."
---

<p>gearmand-perl – Gearman client/worker connector.</p> <h2>SYNOPSIS</h2>
<pre><code> gearmand-perl --daemon</code></pre><h2>DESCRIPTION</h2>
<p>This is the main executable for Gearman::Server. It provides command-line configuration of port numbers, pidfiles, and daemonization.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--daemonize / -d</dt> 
<dd>Make the daemon run in the background (good for init.d scripts, bad for running under daemontools/supervise).</dd> 
<dt>--port=4730 / -p 4730</dt> 
<dd>Set the port number, defaults to 4730.</dd> 
<dt>--listen hostname / -L hostname</dt> 
<dd>Address the server should listen on. <p>Default is</p> </dd> 
<dt>--pidfile=/some/dir/gearmand-perl.pid</dt> 
<dd>Write a pidfile when starting up</dd> 
<dt>--debug=1</dt> 
<dd>Enable debugging (currently the only debug output is when a client or worker connects).</dd> 
<dt>--accept=10</dt> 
<dd>Number of new connections to accept each time we see a listening socket ready. This doesn't usually need to be tuned by anyone, however in dire circumstances you may need to do it quickly.</dd> 
<dt>--wakeup=3</dt> 
<dd>Number of workers to wake up per job inserted into the queue. <p>Zero (0) is a perfectly acceptable answer, and can be used if you don't care much about job latency. This would bank on the base idea of a worker checking in with the server every so often.</p> <p>Negative One (-1) indicates that all sleeping workers should be woken up.</p> <p>All other negative numbers will cause the server to throw exception and not start.</p> </dd> 
<dt>--wakeup-delay=</dt> 
<dd>Time interval before waking up more workers (the value specified by --wakeup) when jobs are still in the queue. <p>Zero (0) means go as fast as possible, but not all at the same time. Similar to -1 on --wakeup, but is more cooperative in gearmand's multitasking model.</p> <p>Negative One (-1) means that this event won't happen, so only the initial workers will be woken up to handle jobs in the queue.</p> </dd> 
<dt>--version</dt> 
<dd>Display the version and exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2007, Danga Interactive</p>
<p>You are granted a license to use it under the same terms as Perl itself.</p> <h2>WARRANTY</h2>
<p>This is free software. IT COMES WITHOUT WARRANTY OF ANY KIND.</p> <h2>AUTHORS</h2>
<p>Brad Fitzpatrick &lt;brad@danga.com&gt;</p>
<p>Brad Whitaker &lt;whitaker@danga.com&gt;</p> <h2>SEE ALSO</h2>
<p>Gearman::Server</p>
<p>Gearman::Client</p>
<p>Gearman::Worker</p>
<p>Gearman::Client::Async</p>
