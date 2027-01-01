---
title: "ibrpp(3)"
name: "ibrpp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibrpp/"
description: "ibrpp – perform a parallel poll (board or device)"
---

<p>ibrpp – perform a parallel poll (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibrpp(int ud, char *ppoll_result);</code></pre><h2>DESCRIPTION</h2>
<p>ibrpp() causes the interface board to perform a parallel poll, and stores the resulting parallel poll byte in the location specified by <i>ppoll_result</i>. Bits 0 to 7 of the parallel poll byte correspond to the dio lines 1 to 8, with a 1 indicating the corresponding dio line is asserted. The devices on the bus you wish to poll should be configured beforehand with ibppc(). The board which performs the parallel poll must be controller-in-charge, and is specified by the descriptor <i>ud</i>. If <i>ud</i> is a device descriptor instead of a board descriptor, the device's access board performs the parallel poll.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
