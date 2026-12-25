---
title: "FUTEX_WAKE_OP(2)"
name: "futex_wake_op"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_wake_op/"
description: "futex_wake_op – fast user-space locking"
---

<p>FUTEX_WAKE_OP – fast user-space locking</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAKE_OP, uint32_t val,
             uint32_t val2, uint32_t *uaddr2,
             uint32_t val3);</code></pre><h2>DESCRIPTION</h2>
<p>This operation was added to support some user-space use cases where more than one futex must be handled at the same time. The most notable example is the implementation of <b><a href="/docs/linux/man/3-pthread_cond_signal/">pthread_cond_signal</a></b>(3), which requires operations on two futexes, the one used to implement the mutex and the one used in the implementation of the wait queue associated with the condition variable. <b>FUTEX_WAKE_OP</b> allows such cases to be implemented without leading to high rates of contention and context switching.</p>
<p>The <b>FUTEX_WAKE_OP</b> operation is equivalent to executing the following code atomically and totally ordered with respect to other futex operations on any of the two supplied futex words:</p>

<pre>uint32_t oldval = *(uint32_t *) uaddr2;
*(uint32_t *) uaddr2 = oldval <i>op</i> <i>oparg</i>;
futex(uaddr, FUTEX_WAKE, val, 0, 0, 0);
if (oldval <i>cmp</i> <i>cmparg</i>)
    futex(uaddr2, FUTEX_WAKE, val2, 0, 0, 0);
</pre><p>In other words, <b>FUTEX_WAKE_OP</b> does the following:</p>
<dl> 
<dt>•</dt> 
<dd>saves the original value of the futex word at <i>uaddr2</i> and performs an operation to modify the value of the futex at <i>uaddr2</i>; this is an atomic read-modify-write memory access (i.e., using atomic machine instructions of the respective architecture)</dd> 
<dt>•</dt> 
<dd>wakes up a maximum of <i>val</i> waiters on the futex for the futex word at <i>uaddr</i>; and</dd> 
<dt>•</dt> 
<dd>dependent on the results of a test of the original value of the futex word at <i>uaddr2</i>, wakes up a maximum of <i>val2</i> waiters on the futex for the futex word at <i>uaddr2</i>.</dd>
</dl>
<p>The operation and comparison that are to be performed are encoded in the bits of the argument <i>val3</i>. Pictorially, the encoding is:</p>

<pre>+---+---+-----------+-----------+
|op |cmp|   oparg   |  cmparg   |
+---+---+-----------+-----------+
  4   4       12          12    &lt;== # of bits
</pre><p>Expressed in code, the encoding is:</p>

<pre>#define FUTEX_OP(op, oparg, cmp, cmparg) \
                (((op &amp; 0xf) &lt;&lt; 28) | \
                ((cmp &amp; 0xf) &lt;&lt; 24) | \
                ((oparg &amp; 0xfff) &lt;&lt; 12) | \
                (cmparg &amp; 0xfff))
</pre><p>In the above, <i>op</i> and <i>cmp</i> are each one of the codes listed below. The <i>oparg</i> and <i>cmparg</i> components are literal numeric values, except as noted below.</p>
<p>The <i>op</i> component has one of the following values:</p>

<table> <tr> <td>FUTEX_OP_SET</td> <td>0</td> <td>/* uaddr2 = oparg; */</td> </tr> <tr> <td>FUTEX_OP_ADD</td> <td>1</td> <td>/* uaddr2 += oparg; */</td> </tr> <tr> <td>FUTEX_OP_OR</td> <td>2</td> <td>/* uaddr2 |= oparg; */</td> </tr> <tr> <td>FUTEX_OP_ANDN</td> <td>3</td> <td>/* uaddr2 &amp;= ~oparg; */</td> </tr> <tr> <td>FUTEX_OP_XOR</td> <td>4</td> <td>/* uaddr2 ^= oparg; */</td> </tr>
</table><p>In addition, bitwise ORing the following value into <i>op</i> causes <i>(1 &lt;&lt; oparg)</i> to be used as the operand:</p>

<pre>FUTEX_OP_ARG_SHIFT  8  /* Use (1 &lt;&lt; oparg) as operand */
</pre><p>The <i>cmp</i> field is one of the following:</p>

<pre>FUTEX_OP_CMP_EQ     0  /* if (oldval == cmparg) wake */
FUTEX_OP_CMP_NE     1  /* if (oldval != cmparg) wake */
FUTEX_OP_CMP_LT     2  /* if (oldval &lt; cmparg) wake */
FUTEX_OP_CMP_LE     3  /* if (oldval &lt;= cmparg) wake */
FUTEX_OP_CMP_GT     4  /* if (oldval &gt; cmparg) wake */
FUTEX_OP_CMP_GE     5  /* if (oldval &gt;= cmparg) wake */
</pre><p>The return value of <b>FUTEX_WAKE_OP</b> is the sum of the number of waiters woken on the futex <i>uaddr</i> plus the number of waiters woken on the futex <i>uaddr2</i>.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_WAKE_OP</b> Returns the total number of waiters that were woken up. This is the sum of the woken waiters on the two futexes for the futex words at <i>uaddr</i> and <i>uaddr2</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>uaddr2</i> did not point to a valid user-space address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr2</i> does not point to a valid object—that is, the address is not four-byte-aligned.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state—that is, it detected a waiter which waits in <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) on <i>uaddr</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.14.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
