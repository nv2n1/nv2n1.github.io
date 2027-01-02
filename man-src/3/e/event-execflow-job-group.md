---
title: "Event::ExecFlow::Job::Group(3)"
name: "event-execflow-job-group"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-execflow-job-group/"
description: "Event::ExecFlow::Job::Group – Build a group of jobs"
---

<p>Event::ExecFlow::Job::Group – Build a group of jobs</p> <h2>SYNOPSIS</h2>
<pre><code>  Event::ExecFlow::Job::Group-&gt;new (
    jobs              =&gt; List of job group members,
    fail_with_members =&gt; Boolean whether group should fail with its members,
    stop_on_failure   =&gt; Boolean whether execuction should stop on failure,
    parallel          =&gt; Boolean whether members may be executed in parallel,
    scheduler         =&gt; Scheduler object for add. control of par. execution,
    ...
    Event::ExecFlow::Job attributes
  );</code></pre><h2>DESCRIPTION</h2>
<p>Use this module to group together jobs of any type, including groups, which results in arbitrary complex nested job plans.</p> <h2>OBJECT HIERARCHY</h2>
<pre>  Event::ExecFlow
  Event::ExecFlow::Job
  +--- Event::ExecFlow::Job::Group
  Event::ExecFlow::Frontend
  Event::ExecFlow::Callbacks
</pre> <h2>ATTRIBUTES</h2>
<p>Attributes can by accessed at runtime using the common <b>get_ATTR()</b>, <b>set_ATTR()</b> style accessors.</p>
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
<dt>Around line 691:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Jörn'. Assuming CP1252</dd>
</dl>
