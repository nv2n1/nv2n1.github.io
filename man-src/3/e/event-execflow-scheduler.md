---
title: "Event::ExecFlow::Scheduler(3)"
name: "event-execflow-scheduler"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-execflow-scheduler/"
description: "Event::ExecFlow::Scheduler – Abstract class for parallel scheduling"
---

<p>Event::ExecFlow::Scheduler – Abstract class for parallel scheduling</p> <h2>SYNOPSIS</h2>
<pre><code>  #-- Create a new Scheduler object
  my $scheduler = Event::ExecFlow::Scheduler::XYZ-&gt;new ( ... );
  #-- Attach scheduler to a group job with parallel execution
  $group_job-&gt;set_parallel(1);
  $group_job-&gt;set_scheduler($scheduler);
  #-- The following methods gets called by Event::ExecFlow
  #-- at runtime
  $scheduler-&gt;schedule_job($job);
  $scheduler-&gt;job_finished($job);</code></pre><h2>DESCRIPTION</h2>
<p>This abstract base class represents just an interface which needs to be implemented by custom schedulers for controlling the execution of jobs in a Event::ExecFlow::Group which has the parallel option set.</p>
<p>Event::ExecFlow ships a very simple example for a scheduler which just limits the maximum number of parallel executed jobs: Event::ExecFlow::Scheduler::SimpleMax.</p> <h2>OBJECT HIERARCHY</h2>
<pre>  Event::ExecFlow
  Event::ExecFlow::Job
  +--- Event::ExecFlow::Job::Group
  +--- Event::ExecFlow::Job::Command
  +--- Event::ExecFlow::Job::Code
  Event::ExecFlow::Frontend
  Event::ExecFlow::Callbacks
  Event::ExecFlow::Scheduler
  +--- Event::ExecFlow::Scheduler::SimpleMax
</pre> <h2>METHODS</h2>
<p>[ FIXME: describe all methods in detail ]</p> <h2>AUTHORS</h2>
<pre> Jörn Reder &lt;joern at zyn dot de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005-2006 by Jörn Reder.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Library General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU Library General Public License along with this library; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307 USA.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 63:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Jörn'. Assuming CP1252</dd>
</dl>
