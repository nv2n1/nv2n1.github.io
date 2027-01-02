---
title: "Event::ExecFlow::Job::Command(3)"
name: "event-execflow-job-command"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-execflow-job-command/"
description: "Event::ExecFlow::Job::Command – External command for async execution"
---

<p>Event::ExecFlow::Job::Command – External command for async execution</p> <h2>SYNOPSIS</h2>
<pre><code>  Event::ExecFlow::Job::Command-&gt;new (
    command              =&gt; Shell command to be executed,
    fetch_output         =&gt; Boolean if output should be fetched,
    progress_parser      =&gt; A closure or regex for progress parsing,
    configure_callback   =&gt; A closure to configure the command
                            before execution,
    ...
    Event::ExecFlow::Job attributes
  );</code></pre><h2>DESCRIPTION</h2>
<p>Use this module for asynchronous execution of an external command with Event::ExecFlow.</p> <h2>OBJECT HIERARCHY</h2>
<pre>  Event::ExecFlow
  Event::ExecFlow::Job
  +--- Event::ExecFlow::Job::Command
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
<dt>Around line 302:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Jörn'. Assuming CP1252</dd>
</dl>
