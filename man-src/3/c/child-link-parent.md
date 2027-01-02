---
title: "Child::Link::Parent(3)"
name: "child-link-parent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-child-link-parent/"
description: "Child::Link::Proc – Proc object used by Child."
---

<p>Child::Link::Proc – Proc object used by Child.</p> <h2>SEE ALSO</h2>
<p>This class inherits from:</p>
<dl> 
<dt>Child::Link</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>$proc-&gt;<b>pid()</b></dt> 
<dd>Returns the parent process PID.</dd> 
<dt>$proc-&gt;<b>detach()</b></dt> 
<dd>Detach the from the parent. uses <b>POSIX::setsid()</b>. Not available in windows.</dd>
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
