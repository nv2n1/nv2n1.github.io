---
title: "readpassphrase(3)"
name: "readpassphrase"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readpassphrase/"
description: "readpassphrase – get a passphrase from the user"
---

<p><code>readpassphrase</code> – get a passphrase from the user</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;readpassphrase.h&gt; (See
    libbsd(7) for include usage.)
  
  char *
  
  readpassphrase(const
    char *prompt, char
    *buf, size_t
    bufsiz, int
  flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>readpassphrase</code>() function displays a prompt to, and reads in a passphrase from, /dev/tty. If this file is inaccessible and the <code>RPP_REQUIRE_TTY</code> flag is not set, <code>readpassphrase</code>() displays the prompt on the standard error output and reads from the standard input. In this case it is generally not possible to turn off echo.</p>
<p>Up to <var>bufsiz</var> - 1 characters (one is for the NUL) are read into the provided buffer <var>buf</var>. Any additional characters and the terminating newline (or return) character are discarded.</p>
<p>The <var>flags</var> argument is the bitwise OR of zero or more of the following values:</p> <pre>RPP_ECHO_OFF		turn off echo (default behavior)
RPP_ECHO_ON		leave echo on
RPP_REQUIRE_TTY		fail if there is no tty
RPP_FORCELOWER		force input to lower case
RPP_FORCEUPPER		force input to upper case
RPP_SEVENBIT		strip the high bit from input
RPP_STDIN		read passphrase from stdin; ignore prompt</pre> <p>The calling process should zero the passphrase as soon as possible to avoid leaving the cleartext passphrase visible in the process's address space.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>readpassphrase</code>() returns a pointer to the NUL-terminated passphrase. If an error is encountered, the terminal state is restored and a null pointer is returned.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/tty</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following code fragment will read a passphrase from /dev/tty into the buffer <var>passbuf</var>.</p> <pre>char passbuf[1024];

...

if (readpassphrase(&quot;Response: &quot;, passbuf, sizeof(passbuf),
    RPP_REQUIRE_TTY) == NULL)
	errx(1, &quot;unable to read passphrase&quot;);

if (compare(transform(passbuf), epass) != 0)
	errx(1, &quot;bad passphrase&quot;);

...

explicit_bzero(passbuf, sizeof(passbuf));</pre> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EINTR</code>]</dt> 
<dd>The <code>readpassphrase</code>() function was interrupted by a signal.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>bufsiz</var> argument was zero.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>The process is a member of a background process attempting to read from its controlling terminal, the process is ignoring or blocking the <code>SIGTTIN</code> signal, or the process group is orphaned.</dd> 
<dt>[<code>EMFILE</code>]</dt> 
<dd>The process has already reached its limit for open file descriptors.</dd> 
<dt>[<code>ENFILE</code>]</dt> 
<dd>The system file table is full.</dd> 
<dt>[<code>ENOTTY</code>]</dt> 
<dd>There is no controlling terminal and the <code>RPP_REQUIRE_TTY</code> flag was specified.</dd>
</dl> <h2>SIGNALS</h2>
<p><code>readpassphrase</code>() will catch the following signals:</p> <pre>SIGALRM		SIGHUP		SIGINT
SIGPIPE		SIGQUIT		SIGTERM
SIGTSTP		SIGTTIN		SIGTTOU</pre> <p>When one of the above signals is intercepted, terminal echo will be restored if it had previously been turned off. If a signal handler was installed for the signal when <code>readpassphrase</code>() was called, that handler is then executed. If no handler was previously installed for the signal then the default action is taken as per <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2).</p>
<p>The <code>SIGTSTP</code>, <code>SIGTTIN</code>, and <code>SIGTTOU</code> signals (stop signals generated from keyboard or due to terminal I/O from a background process) are treated specially. When the process is resumed after it has been stopped, <code>readpassphrase</code>() will reprint the prompt and the user may then enter a passphrase.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/3-getpass/">getpass</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>readpassphrase</code>() function is an BSD extension and should not be used if portability is desired.</p> <h2>HISTORY</h2>
<p>The <code>readpassphrase</code>() function first appeared in OpenBSD 2.9 and FreeBSD 4.6.</p>
