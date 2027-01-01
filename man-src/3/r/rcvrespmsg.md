---
title: "RcvRespMsg(3)"
name: "rcvrespmsg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rcvrespmsg/"
description: "RcvRespMsg – read data"
---

<p>RcvRespMsg – read data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void RcvRespMsg(int board_desc, void *buffer, long count, int termination);</code></pre><h2>DESCRIPTION</h2>
<p>RcvRespMsg() reads data from the bus. A device must have already been addressed as talker (and the board as listener) before calling this function. Addressing may be accomplished with the ReceiveSetup() function.</p>
<p>Up to <i>count</i> bytes are read into the array specified by <i>buffer</i>. The <i>termination</i> argument specifies the 8-bit end-of-string character (which must be a value from 0 to 255) whose reception will terminate a read. <i>termination</i> can also be set to the 'STOPend' constant, in which case no end-of-string character will be used. Assertion of the EOI line will always end a read.</p>
<p>You may find it simpler to use the slightly higher level function Receive(), since it does not require addressing and reading of data to be performed separately.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
