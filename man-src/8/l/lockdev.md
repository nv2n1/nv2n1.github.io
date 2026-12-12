---
title: "lockdev(8)"
name: "lockdev"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lockdev/"
description: "Lockdev is a setgid binary, which provides a reliable way to put an exclusive lock in /var/lock to devices (e.g. ttyS0) using both FSSTND and SVr4 methods, so regular users don't need write access ..."
---

<p><code>Lockdev</code> is a setgid binary, which provides a reliable way to put an exclusive lock in /var/lock to devices (e.g. ttyS0) using both FSSTND and SVr4 methods, so regular users don&#8217;t need write access there. This task is achieved through calls to the </p>
<p>liblockdev(3) API. </p>
<h2>Synopsis</h2>
<p><code>/usr/sbin/lockdev</code> [&lt;<code>operation</code>&gt;] &lt;<code>device</code>&gt; </p>
<h2>Description</h2>
<p>The <code>lockdev</code> command can perform one of the following operations (calls to liblockdev(3) API): <code>-l</code> &#8211; lock device with <code>dev_lock()</code> function <code>-u</code> &#8211; unlock device with <code>dev_unlock()</code> function <code>no operation</code> &#8211; test lock with <code>dev_testlock()</code> function </p>
<h2>Return Values</h2>
<p>Value&nbsp;&nbsp;dev_lock&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;dev_unlock&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;dev_testlock<br/>
0&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;OK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;OK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;not locked<br/>
1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;locked other&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;locked other&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;locked<br/>
2&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;EACCES<br/>
3&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;EROFS<br/>
4&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;EFAULT<br/>
5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;EINVAL<br/>
6&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ENAMETOOLONG<br/>
7&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ENOENT<br/>
8&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ENOTDIR<br/>
9&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ENOMEM<br/>
&nbsp;&nbsp;10&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ELOOP<br/>
&nbsp;&nbsp;11&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;EIO<br/>
&nbsp;&nbsp;12&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;EPERM<br/>
&nbsp;255&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;error&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;error&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;error</p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/3-lockdev/">lockdev</a></code>(3). </p>
