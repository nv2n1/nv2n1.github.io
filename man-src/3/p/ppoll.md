---
title: "PPoll(3)"
name: "ppoll"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppoll/"
description: "PPoll – parallel poll devices"
---

<p>PPoll – parallel poll devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void PPoll(int board_desc, short *result);</code></pre><h2>DESCRIPTION</h2>
<p>PPoll() is similar to the 'traditional' API function ibrpp(). It causes the interface board to perform a parallel poll, and stores the parallel poll byte in the location specified by <i>result</i>. Bits 0 to 7 of the parallel poll byte correspond to the dio lines 1 to 8, with a 1 indicating the corresponding dio line is asserted. The devices on the bus you wish to poll should be configured beforehand with PPollConfig(). The board must be controller-in-charge to perform a parallel poll.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
