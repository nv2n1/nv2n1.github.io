---
title: "stderr(4)"
name: "stderr"
section: "4"
letter: "s"
url: "/docs/linux/man/4-stderr/"
description: "fd, stdin, stdout, stderr – file descriptor files"
---

<p><code>fd</code>, <code>stdin</code>, <code>stdout</code>, <code>stderr</code> – file descriptor files</p> <h2>DESCRIPTION</h2>
<p>The files /dev/fd/0 through /dev/fd/# refer to file descriptors which can be accessed through the file system. If the file descriptor is open and the mode the file is being opened with is a subset of the mode of the existing descriptor, the call:</p> <pre>fd = open(&quot;/dev/fd/0&quot;, mode);</pre> <p>and the call:</p> <pre>fd = fcntl(0, F_DUPFD, 0);</pre> <p>are equivalent.</p>
<p>Opening the files /dev/stdin, /dev/stdout and /dev/stderr is equivalent to the following calls:</p> <pre>fd = fcntl(STDIN_FILENO,  F_DUPFD, 0);
fd = fcntl(STDOUT_FILENO, F_DUPFD, 0);
fd = fcntl(STDERR_FILENO, F_DUPFD, 0);</pre> <p>Flags to the <a href="/docs/linux/man/2-open/">open</a>(2) call other than <code>O_RDONLY</code>, <code>O_WRONLY</code> and <code>O_RDWR</code> are ignored.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>By default, /dev/fd is provided by devfs(5), which provides nodes for the first three file descriptors. Some sites may require nodes for additional file descriptors; these can be made available by mounting fdescfs(5) on /dev/fd.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/fd/#</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/stdin</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/stdout</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/stderr</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), devfs(5), fdescfs(5)</p>
