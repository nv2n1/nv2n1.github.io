---
title: "ssize_t(3)"
name: "ssize_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssize_t/"
description: "size_t, ssize_t – count of bytes"
---

<p>size_t, ssize_t – count of bytes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
typedef /* ... */  size_t;
#include &lt;sys/types.h&gt;
typedef /* ... */  ssize_t;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>size_t</i></dt> 
<dd>Used for a count of bytes. It is the result of the <i>sizeof</i>() operator. It is an unsigned integer type capable of storing values in the range [<b>0</b>, <b>SIZE_MAX</b>].</dd> 
<dt><i>ssize_t</i></dt> 
<dd>Used for a count of bytes or an error indication. It is a signed integer type capable of storing values at least in the range [<b>-1</b>, <b>SSIZE_MAX</b>].</dd>
</dl> <h3>Use with <a href="/docs/linux/man/3-printf/">printf</a>(3) and <a href="/docs/linux/man/3-scanf/">scanf</a>(3)</h3>
<dl> 
<dt><i>size_t</i></dt> 
<dd>The length modifier for <i>size_t</i> for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and the <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) families of functions is <b>z</b>, resulting commonly in <b>%zu</b> or <b>%zx</b> for printing <i>size_t</i> values.</dd> 
<dt><i>ssize_t</i></dt> 
<dd>glibc and most other implementations provide a length modifier for <i>ssize_t</i> for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and the <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) families of functions, which is <b>z</b>; resulting commonly in <b>%zd</b> or <b>%zi</b> for printing <i>ssize_t</i> values. Although <b>z</b> works for <i>ssize_t</i> on most implementations, portable POSIX programs should avoid using it—for example, by converting the value to <i>intmax_t</i> and using its length modifier (<b>j</b>).</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><i>size_t</i></dt> 
<dd>C11, POSIX.1-2024.</dd> 
<dt><i>ssize_t</i></dt> 
<dd>POSIX.1-2024.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><i>size_t</i></dt> 
<dd>C89, POSIX.1-1990.</dd> 
<dt><i>ssize_t</i></dt> 
<dd>POSIX.1-1990.</dd>
</dl>
<p><i>&lt;aio.h&gt;</i>, <i>&lt;glob.h&gt;</i>, <i>&lt;grp.h&gt;</i>, <i>&lt;iconv.h&gt;</i>, <i>&lt;mqueue.h&gt;</i>, <i>&lt;pwd.h&gt;</i>, <i>&lt;signal.h&gt;</i>, and <i>&lt;sys/socket.h&gt;</i> define <i>size_t</i> since POSIX.1-2008.</p>
<p><i>&lt;aio.h&gt;</i>, <i>&lt;mqueue.h&gt;</i>, and <i>&lt;sys/socket.h&gt;</i> define <i>ssize_t</i> since POSIX.1-2008.</p> <h2>NOTES</h2>
<dl> 
<dt><i>size_t</i></dt> 
<dd>The following headers also provide <i>size_t</i>: <i>&lt;aio.h&gt;</i>, <i>&lt;glob.h&gt;</i>, <i>&lt;grp.h&gt;</i>, <i>&lt;iconv.h&gt;</i>, <i>&lt;monetary.h&gt;</i>, <i>&lt;mqueue.h&gt;</i>, <i>&lt;ndbm.h&gt;</i>, <i>&lt;pwd.h&gt;</i>, <i>&lt;regex.h&gt;</i>, <i>&lt;search.h&gt;</i>, <i>&lt;signal.h&gt;</i>, <i>&lt;stdio.h&gt;</i>, <i>&lt;stdlib.h&gt;</i>, <i>&lt;string.h&gt;</i>, <i>&lt;strings.h&gt;</i>, <i>&lt;sys/mman.h&gt;</i>, <i>&lt;sys/msg.h&gt;</i>, <i>&lt;sys/sem.h&gt;</i>, <i>&lt;sys/shm.h&gt;</i>, <i>&lt;sys/socket.h&gt;</i>, <i>&lt;sys/types.h&gt;</i>, <i>&lt;sys/uio.h&gt;</i>, <i>&lt;time.h&gt;</i>, <i>&lt;unistd.h&gt;</i>, <i>&lt;wchar.h&gt;</i>, and <i>&lt;wordexp.h&gt;</i>.</dd> 
<dt><i>ssize_t</i></dt> 
<dd>The following headers also provide <i>ssize_t</i>: <i>&lt;aio.h&gt;</i>, <i>&lt;monetary.h&gt;</i>, <i>&lt;mqueue.h&gt;</i>, <i>&lt;stdio.h&gt;</i>, <i>&lt;sys/msg.h&gt;</i>, <i>&lt;sys/socket.h&gt;</i>, <i>&lt;sys/uio.h&gt;</i>, and <i>&lt;unistd.h&gt;</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/2-readv/">readv</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3), <b><a href="/docs/linux/man/3-fwrite/">fwrite</a></b>(3), <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), <b>offsetof</b>(3), <b><a href="/docs/linux/man/3-ptrdiff_t/">ptrdiff_t</a></b>(3type)</p>
