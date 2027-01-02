---
title: "Event::ExecFlow::Frontend(3)"
name: "event-execflow-frontend"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-execflow-frontend/"
description: "Event::ExecFlow::Frontend – Abstract base class for custom frontends"
---

<p>Event::ExecFlow::Frontend – Abstract base class for custom frontends</p> <h2>SYNOPSIS</h2>
<pre><code>  #-- Derived from Event::ExecFlow::Frontend
  my $frontend = MyApp::GUI::Frontent-&gt;new();
  my $job      = Event::ExecFlow::Job::Command-&gt;new ( ... );
  $frontend-&gt;start_job($job);
  #-- Later the following methods are called and need to
  #-- by implemented by you
  $frontend-&gt;report_job_start($job);
  $frontend-&gt;report_job_progress($job);
  $frontend-&gt;report_job_error($job);
  $frontend-&gt;report_job_warning($job);
  $frontend-&gt;report_job_finished($job);
  $frontend-&gt;log($message);</code></pre><h2>DESCRIPTION</h2>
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
<dt>Around line 123:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Jörn'. Assuming CP1252</dd>
</dl>
