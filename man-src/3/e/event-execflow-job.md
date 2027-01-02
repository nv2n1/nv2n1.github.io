---
title: "Event::ExecFlow::Job(3)"
name: "event-execflow-job"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-execflow-job/"
description: "Event::ExecFlow::Job – Abstract base class for all job classes"
---

<p>Event::ExecFlow::Job – Abstract base class for all job classes</p> <h2>SYNOPSIS</h2>
<pre><code>  Event::ExecFlow::Job-&gt;new (
    title                =&gt; Descriptive title,
    name                 =&gt; Internal short name,
    depends_on           =&gt; Names of jobs, this job depends on,
    progress_max         =&gt; Maximum expected progress value,
    progress_ips         =&gt; String to show as "items per second",
    no_progress          =&gt; Job has no progress state at all,
    pre_callbacks        =&gt; Callbacks executed before job starts,
    post_callbacks       =&gt; Callbacks executed after job finished,
    error_callbacks      =&gt; Callbacks executed if job had errors,
    warning_callbacks    =&gt; Callbacks executed if job had warnings,
    stash                =&gt; A custom data hash stored with the job,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class and usually not used directly from the application. For daily programming the attributes defined in this class are most important, since they are common to all Jobs of the Event::ExecFlow framework.</p> <h2>OBJECT HIERARCHY</h2>
<pre>  Event::ExecFlow
  Event::ExecFlow::Job
  +--- Event::ExecFlow::Job::Group
  +--- Event::ExecFlow::Job::Command
  +--- Event::ExecFlow::Job::Code
  Event::ExecFlow::Frontend
  Event::ExecFlow::Callbacks
  Event::ExecFlow::Scheduler
  +--- Event::ExecFlow::Scheduler::SimpleMax
</pre> <h2>ATTRIBUTES</h2>
<p>Attributes may be set with the <b>new()</b> constructor passed as a hash and accessed at runtime using the common <b>get_ATTR()</b>, <b>set_ATTR()</b> style accessors.</p>
<p>[ FIXME: describe all attributes in detail ]</p> <h2>METHODS</h2>
<p>[ FIXME: describe all methods in detail ]</p> <h2>AUTHORS</h2>
<pre> Jörn Reder &lt;joern at zyn dot de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005-2006 by Jörn Reder.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Library General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU Library General Public License along with this library; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307 USA.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 574:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Jörn'. Assuming CP1252</dd>
</dl>
