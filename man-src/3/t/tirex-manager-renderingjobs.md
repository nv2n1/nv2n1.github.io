---
title: "Tirex::Manager::RenderingJobs(3)"
name: "tirex-manager-renderingjobs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-manager-renderingjobs/"
description: "Tirex::Manager::Rendering – Hold currently rendering jobs"
---

<p>Tirex::Manager::Rendering – Hold currently rendering jobs</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::Manager:RenderingJobs;</code></pre><h2>DESCRIPTION</h2>
<p>Keeps the list of currently rendering jobs.</p> <h2>METHODS</h2> <h3>Tirex::Manager::RenderingJobs-&gt;new( timeout =&gt; 120 )</h3>
<p>Create new object.</p> <h3>$rj-&gt;<b>count()</b></h3>
<p>Returns the number of jobs currently rendering.</p> <h3>$rj-&gt;add($job)</h3>
<p>Add a job. Returns the job added.</p> <h3>$rj-&gt;remove($job)</h3>
<p>Remove a job. Returns the job removed.</p> <h3>$rj-&gt;find_by_id($id)</h3>
<p>Find a currently rendering job by its id.</p> <h3>$rj-&gt;find_by_metatile($hash)</h3>
<p>Find a currently rendering job for some metatile by the metatile hash.</p> <h3>$rj-&gt;<b>check_timeout()</b></h3>
<p>Check if there are any jobs older than the timeout and remove them. They will have been killed by tirex-backend-manager in the mean time.</p>
<p>Returns the number of jobs removed.</p> <h3>$rj-&gt;<b>status()</b></h3>
<p>Return status.</p>
