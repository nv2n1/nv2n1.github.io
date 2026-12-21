---
title: "stdout(3)"
name: "stdout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdout/"
description: "stdin, stdout, stderr – standard I/O streams"
---

<p>stdin, stdout, stderr – standard I/O streams</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
extern FILE  *stdin;
extern FILE  *stdout;
extern FILE  *stderr;</code></pre><h2>DESCRIPTION</h2>
<p>Under normal circumstances every UNIX program has three streams opened for it when it starts up, one for input, one for output, and one for printing diagnostic or error messages. These are typically attached to the user's terminal (see <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4)) but might instead refer to files or other devices, depending on what the parent process chose to set up. (See also the &quot;Redirections&quot; section of <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1).)</p>
<p>The input stream is referred to as &quot;standard input&quot;; the output stream is referred to as &quot;standard output&quot;; and the error stream is referred to as &quot;standard error&quot;. These terms are abbreviated to form the symbols used to refer to these files, namely <i>stdin</i>, <i>stdout</i>, and <i>stderr</i>.</p>
<p>Each of these symbols is a <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3) macro of type pointer to <i>FILE</i>, and can be used with functions like <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3) or <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3).</p>
<p>Since <i>FILE</i>s are a buffering wrapper around UNIX file descriptors, the same underlying files may also be accessed using the raw UNIX file interface, that is, the functions like <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2).</p>
<p>On program startup, the integer file descriptors associated with the streams <i>stdin</i>, <i>stdout</i>, and <i>stderr</i> are 0, 1, and 2, respectively. The preprocessor symbols <b>STDIN_FILENO</b>, <b>STDOUT_FILENO</b>, and <b>STDERR_FILENO</b> are defined with these values in <i>&lt;unistd.h&gt;</i>. (Applying <b><a href="/docs/linux/man/3-freopen/">freopen</a></b>(3) to one of these streams can change the file descriptor number associated with the stream.)</p>
<p>Note that mixing use of <i>FILE</i>s and raw file descriptors can produce unexpected results and should generally be avoided. (For the masochistic among you: POSIX.1, section 8.2.3, describes in detail how this interaction is supposed to work.) A general rule is that file descriptors are handled in the kernel, while stdio is just a library. This means for example, that after an <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3), the child inherits all open file descriptors, but all old streams have become inaccessible.</p>
<p>Since the symbols <i>stdin</i>, <i>stdout</i>, and <i>stderr</i> are specified to be macros, assigning to them is nonportable. The standard streams can be made to refer to different files with help of the library function <b><a href="/docs/linux/man/3-freopen/">freopen</a></b>(3), specially introduced to make it possible to reassign <i>stdin</i>, <i>stdout</i>, and <i>stderr</i>. The standard streams are closed by a call to <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) and by normal program termination.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p>
<p>The standards also stipulate that these three streams shall be open at program startup.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The stream <i>stderr</i> is unbuffered. The stream <i>stdout</i> is line-buffered when it points to a terminal. Partial lines will not appear until <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3) or <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) is called, or a newline is printed. This can produce unexpected results, especially with debugging output. The buffering mode of the standard streams (or any other stream) can be changed using the <b><a href="/docs/linux/man/3-setbuf/">setbuf</a></b>(3) or <b><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></b>(3) call. Note that in case <i>stdin</i> is associated with a terminal, there may also be input buffering in the terminal driver, entirely unrelated to stdio buffering. (Indeed, normally terminal input is line buffered in the kernel.) This kernel input handling can be modified using calls like <b><a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a></b>(3); see also <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), and <b>termios</b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-csh/">csh</a></b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3)</p>
