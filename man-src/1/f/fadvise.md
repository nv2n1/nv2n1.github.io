---
title: "fadvise(1)"
name: "fadvise"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fadvise/"
description: "fadvise – utility to use the *posix_fadvise*(2) system call"
---

<p>fadvise – utility to use the *posix_fadvise*(2) system call</p> <h2>SYNOPSIS</h2>
<p>fadvise [-a advice] [-o offset] [-l length] filename</p><p>fadvise [-a advice] [-o offset] [-l length] -d file-descriptor</p><h2>DESCRIPTION</h2>
<p><b>fadvise</b> is a simple command wrapping <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2) system call that is for predeclaring an access pattern for file data.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--fd</b> <i>file-descriptor</i></p>
<p>Apply the advice to the file specified with the file descriptor instead of open a file specified with a file name.</p>
<p><b>-a</b>, <b>--advice</b> <i>advice</i></p>
<p>See the command output with <b>--help</b> option for available values for advice. If this option is omitted, &quot;dontneed&quot; is used as default advice.</p>
<p><b>-o</b>, <b>--offset</b> <i>offset</i></p>
<p>Specifies the beginning offset of the range, in bytes. If this option is omitted, 0 is used as default advice.</p>
<p><b>-l</b>, <b>--length</b> <i>length</i></p>
<p>Specifies the length of the range, in bytes. If this option is omitted, 0 is used as default advice.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>fadvise</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>unspecified failure</p> <h2>AUTHORS</h2>
<p><i>Masatake YAMATO</i> &lt;yamato@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>fadvise</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
