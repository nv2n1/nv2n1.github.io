---
title: "mandocd(8)"
name: "mandocd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mandocd/"
description: "mandocd – server process to format manual pages in batch mode"
---

<p><code>mandocd</code> – server process to format manual pages in batch mode</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mandocd</code></td> <td>[<code>-I</code> <code>os</code>=<var>name</var>] [<code>-T</code> <var>output</var>] <var>socket_fd</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mandocd</code> utility formats many manual pages without requiring <a href="/docs/linux/man/2-fork/">fork</a>(2) and <a href="/docs/linux/man/3-exec/">exec</a>(3) overhead in between. It does not require listing all the manuals to be formatted on the command line, and it supports writing each formatted manual to its own file descriptor.</p>
<p>This server requires that a connected UNIX domain <a href="/docs/linux/man/2-socket/">socket</a>(2) is already present at <a href="/docs/linux/man/3-exec/">exec</a>(3) time. Consequently, it cannot be started from the <a href="/docs/linux/man/1-sh/">sh</a>(1) command line because the shell cannot supply such a socket. Typically, the socket is created by the parent process using <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2) before calling <a href="/docs/linux/man/2-fork/">fork</a>(2) and <a href="/docs/linux/man/3-exec/">exec</a>(3) on <code>mandocd</code>. The parent process will pass the file descriptor number as an argument to <a href="/docs/linux/man/3-exec/">exec</a>(3), formatted as a decimal ASCII-encoded integer. See <a href="/docs/linux/man/8-catman/">catman</a>(8) for a typical implementation of a parent process.</p>
<p><code>mandocd</code> loops reading one-byte messages with <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) from the file descriptor number <var>socket_fd</var>. It ignores the byte read and only uses the out-of-band auxiliary <var>struct cmsghdr</var> control data, typically supplied by the calling process using <a href="/docs/linux/man/3-cmsg_firsthdr/">CMSG_FIRSTHDR</a>(3). The parent process is expected to pass three file descriptors with each dummy byte. The first one is used for <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) or <a href="/docs/linux/man/7-man/">man</a>(7) input, the second one for formatted output, and the third one for error output.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-I</code> <code>os</code>=<var>name</var></dt> 
<dd>Override the default operating system <var>name</var> for the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) <code>Os</code> and for the <a href="/docs/linux/man/7-man/">man</a>(7) <code>TH</code> macro.</dd> 
<dt><code>-T</code> <var>output</var></dt> 
<dd>Output format. The <var>output</var> argument can be <code>ascii</code>, <code>utf8</code>, or <code>html</code>; see <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). In <code>html</code> output mode, the <code>fragment</code> output option is implied. Other output options are not supported.</dd>
</dl>
<p>After exhausting one input file descriptor, all three file descriptors are closed before reading the next dummy byte and control message.</p>
<p>When a zero-byte message is read, when the <var>socket_fd</var> is closed by the parent process, or when an error occurs, <code>mandocd</code> exits.</p> <h2>EXIT STATUS</h2>
<p>The <code>mandocd</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>A zero-byte message or a closed <var>socket_fd</var> is considered success. Possible errors include:</p>
<ul> <li>missing, invalid, or excessive <a href="/docs/linux/man/3-exec/">exec</a>(3) arguments</li> <li><a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) failure, for example due to <code>EMSGSIZE</code></li> <li>missing or unexpected control data, in particular a <var>cmsg_level</var> in the <var>struct cmsghdr</var> that differs from <code>SOL_SOCKET</code>, a <var>cmsg_type</var> that differs from <code>SCM_RIGHTS</code>, or a <var>cmsg_len</var> that is not three times the size of an <var>int</var></li> <li>invalid file descriptors passed in the <a href="/docs/linux/man/3-cmsg_data/">CMSG_DATA</a>(3)</li> <li>resource exhaustion, in particular <a href="/docs/linux/man/2-dup/">dup</a>(2) or <a href="/docs/linux/man/3-malloc/">malloc</a>(3) failure</li>
</ul>
<p>Except for memory exhaustion and similar system-level failures, parsing and formatting errors do not cause <code>mandocd</code> to return an error exit status. Even after severe parsing errors, <code>mandocd</code> will simply accept and process the next input file descriptor.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), mandoc(3), <a href="/docs/linux/man/8-catman/">catman</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>mandocd</code> utility appeared in version 1.14.1 or the <b>mandoc</b> toolkit.</p> <h2>AUTHORS</h2>
<p>The concept was designed and implemented by Michael Stapelberg &lt;<a href="mailto:stapelberg@debian.org">stapelberg@debian.org</a>&gt;. The mandoc(3) glue needed to make it a stand-alone process was added by Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>If the parsed manual pages contain <a href="/docs/linux/man/7-roff/">roff</a>(7) .<code>so</code> requests, <code>mandocd</code> needs to be started with the current working directory set to the root of the manual page tree. Avoid starting it in directories that contain secret files in any subdirectories, in particular in the user starting it has read access to these secret files.</p>
