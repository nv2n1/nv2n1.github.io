---
title: "Event::ExecFlow::Callbacks(3)"
name: "event-execflow-callbacks"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-execflow-callbacks/"
description: "Event::ExecFlow::Callbacks – Callbacks attached to jobs"
---

<p>Event::ExecFlow::Callbacks – Callbacks attached to jobs</p> <h2>SYNOPSIS</h2>
<pre><code>  #-- Create a new Callbacks object
  my $callbacks = Event::ExecFlow::Callbacks-&gt;new (
    sub { print "sub called\n" },
    sub { print "another sub of this called\n" },
  );
  #-- Attach callbacks to a job
  $job-&gt;set_pre_callbacks($callbacks);
  
  #-- Add more subs
  $callbacks-&gt;add(sub { print "a sub added later\n" });
  $callbacks-&gt;prepend(sub { print "a sub prepended to the list of subs } );
  #-- the execute() methods is executed later by Event::ExecFlow
  $callbacks-&gt;execute($job);</code></pre><h2>DESCRIPTION</h2>
<p>This class represents one or more closures which can be attached as callbacks to an Event::ExecFlow::Job.</p> <h2>OBJECT HIERARCHY</h2>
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
<dt>Around line 112:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Jörn'. Assuming CP1252</dd>
</dl>
