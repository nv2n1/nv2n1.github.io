---
title: "IO_URING_CHECK_VERSION(3)"
name: "io_uring_check_version"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_check_version/"
description: "io_uring_check_version – functions and macros to check the liburing version"
---

<p>io_uring_check_version – functions and macros to check the liburing version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
bool io_uring_check_version(int major, int minor);
IO_URING_CHECK_VERSION(major, minor);
int io_uring_major_version(void);
IO_URING_VERSION_MAJOR;
int io_uring_minor_version(void);
IO_URING_VERSION_MINOR;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_check_version</b>(3) function returns <i>false</i> if the liburing library loaded by the dynamic linker is greater-than or equal-to the <i>major</i> and <i>minor</i> numbers provided.</p>

<p>The <b>IO_URING_CHECK_VERSION</b>(3) macro returns <i>0</i> if the liburing library being compiled against is greater-than or equal-to the <i>major</i> and <i>minor</i> numbers provided.</p>

<p>The <b>io_uring_major_version</b>(3) function returns the <i>major</i> version number of the liburing library loaded by the dynamic linker.</p>

<p>The <b>IO_URING_VERSION_MAJOR</b>(3) macro returns the <i>major</i> version number of the liburing library being compiled against.</p>

<p>The <b>io_uring_minor_version</b>(3) function returns the <i>minor</i> version number of the liburing library loaded by the dynamic linker.</p>

<p>The <b>IO_URING_VERSION_MINOR</b>(3) macro returns the <i>minor</i> version number of the liburing library being compiled against.</p>
