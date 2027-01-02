---
title: "Tirex::Job(3)"
name: "tirex-job"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-job/"
description: "Tirex::Job – A Tirex rendering job"
---

<p>Tirex::Job – A Tirex rendering job</p> <h2>SYNOPSIS</h2>
<pre><code>my $job = Tirex::Job-&gt;new( metatile =&gt; $metatile, prio =&gt; 5, expire =&gt; time() + 60*60 );</code></pre><h2>DESCRIPTION</h2>
<p>Tirex jobs consist of a metatile, rendering priority and an expire time plus some optional additional info. They are created when rendering requests reach the master and put into the queue.</p> <h2>METHODS</h2> <h3>Tirex::Job-&gt;new( ... )</h3>
<p>Create new job.</p>
<p>A job always needs the following parameters:</p>

<pre> metatile -- the metatile
 prio     -- priority (integer &gt;= 1, 1 is highest priority
</pre>
<p>It can have any or all of the following parameters:</p>

<pre> expire       -- the time when this job will expire (seconds since epoch)
 request_time -- the time when this request came in (seconds since epoch, will be set to current time if not set)
</pre> <h3>$job-&gt;same_tile($other_job)</h3>
<p>Returns true if both jobs concern the same metatile, false otherwise.</p>
<p>The same tile means: same map, same x and y coordinates and same zoom level.</p> <h3>$job-&gt;<b>expired()</b></h3>
<p>Returns 1 if this job is expired, 0 otherwise.</p>
<p>If the job doesn't have an expire time, it returns undef;</p> <h3>$job-&gt;to_s( foo =&gt; 'bar' )</h3>
<p>Creates a message string from the job. It contains the fields id, map, x, y, and z from the job plus all the fields given as argument to this method.</p> <h3>$job-&gt;to_msg( foo =&gt; 'bar' )</h3>
<p>Creates a message from the job. It contains the fields id, map, x, y, z, prio from the job and, if available, the field priority.</p>
<p>All the fields given as argument to this method will also be added. You must give a type argument, otherwise this will croak.</p> <h3>$job-&gt;<b>get_id()</b></h3>
<p>Get unique id of this job.</p> <h3>$job-&gt;<b>get_prio()</b></h3>
<p>Get priority of this job.</p> <h3>$job-&gt;set_prio($prio)</h3>
<p>Set priority of this job.</p> <h3>$job-&gt;<b>get_metatile()</b></h3>
<p>Get metatile of this job.</p> <h3>$job-&gt;<b>get_pos()</b></h3>
<p>Get position of this job in the priority queue. Returns undef if the job is in no queue.</p> <h3>$job-&gt;set_pos($pos)</h3>
<p>Set position of this job in the priority queue. Set to undef if the job is in no queue.</p> <h3>$job-&gt;<b>get_bucket()</b></h3>
<p>Get bucket for this job.</p> <h3>$job-&gt;set_bucket($bucket)</h3>
<p>Set bucket for this job.</p> <h3>$job-&gt;<b>get_success()</b></h3>
<p>Get success flag for this job.</p> <h3>$job-&gt;set_success($success)</h3>
<p>Set success flag for this job.</p> <h3>$job-&gt;<b>hash_key()</b></h3>
<p>Create a hash key (string) from the contents of this job. Only the attributes describing the tile are included. So that this hash key is unique for any tile.</p> <h3>$job-&gt;merge($secondjob)</h3>
<p>Merge two jobs for the same metatile into one. This method will look into both jobs and create a new job from the data. The old jobs are not changed.</p>

<pre> * priority of the new job will be the minimum of the priorities of the old jobs
 * expire will be the maximum of the expire times of the old jobs, if there is no expire time for at least one job, the result will have no expire time either
 * notify will be the concatenation of both notifies
 * request_time will be the minimum of both request times
</pre>
<p>This methods assumes that the metatiles are the same, it does no check.</p> <h3>$job-&gt;add_notify($source)</h3>
<p>Add a Tirex::Source to be notified when this job is done.</p> <h3>$job-&gt;<b>has_notify()</b></h3>
<p>Returns true if any sources are waiting to be notified of this job's completion.</p> <h3>$job-&gt;<b>notify()</b></h3>
<p>Notify all sources that this job is done. Returns an array reference with the result of the notify calls on the sources.</p>
<p>Clears the notify list.</p> <h3>$job-&gt;<b>sources_as_string()</b></h3>
<p>The sources of this job as a string (for logging).</p> <h3>$job-&gt;<b>age()</b></h3>
<p>Returns age of this job in seconds (ie. the difference between current and request time).</p>
