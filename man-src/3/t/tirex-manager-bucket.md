---
title: "Tirex::Manager::Bucket(3)"
name: "tirex-manager-bucket"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-manager-bucket/"
description: "Tirex::Manager::Bucket – Rendering buckets for different priorities"
---

<p>Tirex::Manager::Bucket – Rendering buckets for different priorities</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::Manager::Bucket;
 my $bucket = Tirex::Manager::Bucket-&gt;new( name =&gt; 'test', minprio =&gt; 1, maxproc =&gt; 8, maxload =&gt; 20 );</code></pre><h2>DESCRIPTION</h2>
<p>To simplify the configuration of rendering parameters for different zoom levels, they are configured through Buckets. One Bucket contains the configuration for a range of zoom levels.</p> <h2>METHODS</h2> <h3>Tirex::Manager::Bucket-&gt;new( name =&gt; $name, minprio =&gt; $minprio, maxproc =&gt; $maxproc, maxload =&gt; $maxload )</h3>
<p>Create new rendering bucket.</p> <h3>$bucket-&gt;add_job($job)</h3>
<p>Add a Tirex::Job to bucket.</p> <h3>$bucket-&gt;remove_job($job)</h3>
<p>Remove a Tirex::Job from bucket.</p> <h3>$bucket-&gt;<b>get_name()</b></h3>
<p>Get name of bucket.</p> <h3>$bucket-&gt;<b>get_numproc()</b></h3>
<p>Returns the number of rendering processes currently working on jobs in this bucket.</p> <h3>$bucket-&gt;<b>get_minprio()</b></h3>
<p>Get minimum priority for this bucket.</p> <h3>$bucket-&gt;<b>get_maxprio()</b></h3>
<p>Get maximum priority for this bucket. The maximum priority has to be set with <b>set_maxprio()</b> before this works.</p> <h3>$bucket-&gt;set_maxprio($maxprio)</h3>
<p>Set maximum priority for this bucket.</p> <h3>$bucket-&gt;<b>get_active()</b></h3>
<p>Get active flag for this bucket.</p> <h3>$bucket-&gt;set_active($active)</h3>
<p>Set active flag for this bucket.</p> <h3>$bucket-&gt;for_prio($prio)</h3>
<p>Check whether this bucket is the right one for the given priority, ie. whether the priority is between min- and maxprio.</p> <h3>$bucket-&gt;can_render($num_rendering, $current_load)</h3>
<p>Finds out if a job in this rendering bucket can be rendered.</p>
<p>Returns</p>

<pre> 1     if it can be rendered
 0     if there are already maxproc or more rendering processes
       or if bucket is not active
 undef if the load is higher or equal than maxload
</pre> <h3>$bucket-&gt;status($num_rendering, $current_load)</h3>
<p>Return status of bucket.</p>
