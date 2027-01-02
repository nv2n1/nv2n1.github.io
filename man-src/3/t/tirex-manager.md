---
title: "Tirex::Manager(3)"
name: "tirex-manager"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-manager/"
description: "Tirex::Manager – Rendering manager"
---

<p>Tirex::Manager – Rendering manager</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::Manager;
 my $queue = Tirex::Queue-&gt;new();
 my $rm = Tirex::Manager-&gt;new( queue =&gt; $queue );</code></pre><h2>DESCRIPTION</h2>
<p>The rendering manager takes jobs from the queue and runs them. It takes into account how many parallel renderings are allowed, the priority of the jobs etc.</p> <h2>METHODS</h2> <h3>Tirex::Manager-&gt;new( queue =&gt; $queue )</h3>
<p>Create a new rendering manager. Parameters are:</p>

<pre> queue   the queue with the rendering requests (see Tirex::Queue)
</pre> <h3>$rm-&gt;add_bucket(name =&gt; $name, minprio =&gt; $minprio, maxproc =&gt; $maxproc, maxload =&gt; $maxload)</h3>
<p>Creates and adds a bucket with the given config. It always keeps buckets sorted according to minprio.</p>
<p>Returns the created bucket or undef on error.</p> <h3>$rm-&gt;set_active_flag_on_bucket($active, $bucketname)</h3>
<p>Returns true if successful, ie. the bucket did exists, false if unsuccessful.</p> <h3>$rm-&gt;<b>get_socket()</b></h3>
<p>Return socket where the rendering manager expects responses from the rendering backends. This should be added to select calls in main loop.</p> <h3>$rm-&gt;<b>schedule()</b></h3>
<p>Runs as many jobs as there are in the queue (as long as the resources don't run out).</p>
<p>This will also check for timeouts on the jobs that are currently rendering.</p> <h3>$rm-&gt;<b>run()</b></h3>
<p>Check whether there is a job that can be rendered and that there are enough resources and then render the job.</p>
<p>Returns</p>

<pre> undef if there is no job to run
 0     if there aren't enough resources
 1     if a job was started
 2     if a job was expired
</pre> <h3>$rm-&gt;send($job)</h3>
<p>Send a job to the rendering daemon.</p> <h3>$rm-&gt;done($msg)</h3>
<p>This is called when a message comes back from the backend that a job was rendered.</p>
<p>Returns the job or undef if the job was not found.</p> <h3>$rm-&gt;<b>log_stats()</b></h3>
<p>Write statistics to log file.</p> <h3>$rm-&gt;<b>status()</b></h3>
<p>Return status of the rendering manager.</p> <h3>$rm-&gt;<b>get_load_from_uptime()</b></h3>
<p>Get system load by calling the 'uptime' command. This is called by <b>get_load()</b> if /proc/loadavg is not available.</p> <h3>$rm-&gt;<b>get_load()</b></h3>
<p>Get current load on the machine. If /proc/loadavg is not readable for some reason, it always returns 0.</p> <h2>SEE ALSO</h2>
<p>Tirex::Manager::Test</p>
