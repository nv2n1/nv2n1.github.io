---
title: "Child::Link::IPC(3)"
name: "child-link-ipc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-child-link-ipc/"
description: "Child::Link::IPC – Base class for process links that provide IPC."
---

<p>Child::Link::IPC – Base class for process links that provide IPC.</p> <h2>SEE ALSO</h2>
<p>This class inherits from:</p>
<dl> 
<dt>Child::Link</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>$proc-&gt;new( $pid. @shared )</dt> 
<dd>Constructor</dd> 
<dt>$proc-&gt;<b>read()</b></dt> 
<dd>Read a message from the child.</dd> 
<dt>$proc-&gt;write( @MESSAGES )</dt> 
<dd>Send the messages to the child. works like print, you must add &quot;\n&quot;.</dd> 
<dt>$proc-&gt;say( @MESSAGES )</dt> 
<dd>Send the messages to the child. works like say, adds the separator for you (usually &quot;\n&quot;).</dd> 
<dt>$proc-&gt;autoflush( $BOOL )</dt> 
<dd>Turn autoflush on/off for the current processes write handle. This is on by default.</dd> 
<dt>$proc-&gt;<b>flush()</b></dt> 
<dd>Flush the current processes write handle.</dd> 
<dt>$proc-&gt;<b>ipc()</b></dt> 
 
<dt>$proc-&gt;_ipc( $new )</dt> 
<dd>Accessors for you to use or ignore.</dd>
</dl> <h2>ABSTRACT METHODS</h2>
<dl> 
<dt>$proc-&gt;<b>read_handle()</b></dt> 
<dd>Should return a read handle for reading from the child.</dd> 
<dt>$proc-&gt;<b>write_handle()</b></dt> 
<dd>Should return a write handle for writing to the child.</dd> 
<dt>$proc-&gt;init( @shared )</dt> 
<dd>Called by new during construction</dd>
</dl> <h2>HISTORY</h2>
<p>Most of this was part of Parallel::Runner intended for use in the Fennec project. Fennec is being broken into multiple parts, this is one such part.</p> <h2>FENNEC PROJECT</h2>
<p>This module is part of the Fennec project. See Fennec for more details. Fennec is a project to develop an extendable and powerful testing framework. Together the tools that make up the Fennec framework provide a potent testing environment.</p>
<p>The tools provided by Fennec are also useful on their own. Sometimes a tool created for Fennec is useful outside the greater framework. Such tools are turned into their own projects. This is one such project.</p>
<dl> 
<dt>Fennec - The core framework</dt> 
<dd>The primary Fennec project that ties them all together.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Child is free software; Standard perl licence.</p>
<p>Child is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
