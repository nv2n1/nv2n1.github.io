---
title: "ibloc(3)"
name: "ibloc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibloc/"
description: "ibloc – go to local mode (board or device)"
---

<p>ibloc – go to local mode (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibloc(int ud);</code></pre><h2>DESCRIPTION</h2>
<p>Causes the board or device specified by the descriptor <i>ud</i> to go to local mode. If <i>ud</i> is a board descriptor, and the board is in local lockout, then the function will fail.</p>
<p>Note, if the system controller is asserting the REN line, then devices on the bus will return to remote mode the next time they are addressed by the controller in charge.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
