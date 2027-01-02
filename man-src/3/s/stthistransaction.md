---
title: "stThisTransaction(3)"
name: "stthistransaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stthistransaction/"
description: "stAbortThis, stThisTransaction – simple transaction handling"
---

<p>stAbortThis, stThisTransaction – simple transaction handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h&gt;
void stAbortThis (int domsg);
struct stTransaction stThisTransaction;</code></pre><h2>DESCRIPTION</h2>
<p><i>stAbortThis</i> is part of a simple transaction mechanism on the basis of <a href="/docs/linux/man/3-setjmp/">setjmp</a>(3) and <a href="/docs/linux/man/3-longjmp/">longjmp</a>(3). A transacion is started by setting a return point calling <a href="/docs/linux/man/3-setjmp/">setjmp</a>(3) and may be aborted by calling stAbortThis. This outputs a short abort message, cleans up the temporary files (stRmRegisteredFiles(3)) and performs a <a href="/docs/linux/man/3-longjmp/">longjmp</a>(3) operation, returning to the transaction start point.</p>
<p>The structure variable <i>stThisTransaction</i> carries information about the current transaction. It has the following fields:</p>
<pre>struct stTransaction {
  char tr_fname[MAXPATHLEN+1];
  int tr_done;
  int tr_seqno;
  int tr_rc;
  jmp_buf tr_env;
};<i></i></pre>
<p>When setting the transaction return point by calling <a href="/docs/linux/man/3-setjmp/">setjmp</a>(3) the <i>tr_env</i> field must be used as argument to setjmp. The name of the concerned file should be stored in <i>tr_fname</i> field and the <i>tr_done</i> flag should be cleared. <i>tr_seqno</i> is the serial number of the current transaction and must be increased at the beginning of each new transaction. The <i>tr_rc</i> return code can be set to an appropriate return code when something went wrong and the transaction was aborted. When not set by the application, <i>tr_rc</i> will be set nun null by stAbortThis on abortion of the transaction. On successful completion, <i>tr_done</i> should be set TRUE.</p> <h2>SEE ALSO</h2>
<p>stRmRegisteredFiles(3), <a href="/docs/linux/man/3-setjmp/">setjmp</a>(3), <a href="/docs/linux/man/3-longjmp/">longjmp</a>(3).</p>
