---
title: "TCSETSF2(2)"
name: "tcsetsf2"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tcsetsf2/"
description: "TCGETS, TCSETS, TCSETSW, TCSETSF, TCGETS2, TCSETS2, TCSETSW2, TCSETSF2, TCGETA, TCSETA, TCSETAW, TCSETAF – get and set terminal attributes"
---

<p>TCGETS, TCSETS, TCSETSW, TCSETSF, TCGETS2, TCSETS2, TCSETSW2, TCSETSF2, TCGETA, TCSETA, TCSETAW, TCSETAF – get and set terminal attributes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TC* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TCGETS, struct termios *argp);
int ioctl(int fd, TCSETS, const struct termios *argp);
int ioctl(int fd, TCSETSW, const struct termios *argp);
int ioctl(int fd, TCSETSF, const struct termios *argp);
int ioctl(int fd, TCGETS2, struct termios2 *argp);
int ioctl(int fd, TCSETS2, const struct termios2 *argp);
int ioctl(int fd, TCSETSW2, const struct termios2 *argp);
int ioctl(int fd, TCSETSF2, const struct termios2 *argp);
[[deprecated]] int ioctl(int fd, TCGETA, struct termio *argp);
[[deprecated]] int ioctl(int fd, TCSETA, const struct termio *argp);
[[deprecated]] int ioctl(int fd, TCSETAW, const struct termio *argp);
[[deprecated]] int ioctl(int fd, TCSETAF, const struct termio *argp);
#include &lt;asm/termbits.h&gt;
struct termios;
struct termios2;
struct [[deprecated]] termio;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TCGETS</b></dt> 
<dd>Equivalent to <i>tcgetattr(fd, argp)</i>.</dd>
<dd>Get the current serial port settings.</dd></dl>
<dl> 
<dt><b>TCSETS</b></dt> 
<dd>Equivalent to <i>tcsetattr(fd, TCSANOW, argp)</i>.</dd>
<dd>Set the current serial port settings.</dd></dl>
<dl> 
<dt><b>TCSETSW</b></dt> 
<dd>Equivalent to <i>tcsetattr(fd, TCSADRAIN, argp)</i>.</dd>
<dd>Allow the output buffer to drain, and set the current serial port settings.</dd></dl>
<dl> 
<dt><b>TCSETSF</b></dt> 
<dd>Equivalent to <i>tcsetattr(fd, TCSAFLUSH, argp)</i>.</dd>
<dd>Allow the output buffer to drain, discard pending input, and set the current serial port settings.</dd></dl>
<p>The following four ioctls are just like <b>TCGETS</b>, <b>TCSETS</b>, <b>TCSETSW</b>, <b>TCSETSF</b>, except that they take a <i>struct termios2 *</i> instead of a <i>struct termios *</i>. If the structure member <b>c_cflag</b> contains the flag <b>BOTHER</b>, then the baud rate is stored in the structure members <b>c_ispeed</b> and <b>c_ospeed</b> as integer values. These ioctls are not supported on all architectures.</p> <dl> 
<dt><b>TCGETS2</b></dt> 
<dd></dd> 
<dt><b>TCSETS2</b></dt> 
<dd></dd> 
<dt><b>TCSETSW2</b></dt> 
<dd></dd> 
<dt><b>TCSETSF2</b></dt> 
<dd></dd>
</dl> <p>The following four ioctls are just like <b>TCGETS</b>, <b>TCSETS</b>, <b>TCSETSW</b>, <b>TCSETSF</b>, except that they take a <i>struct termio *</i> instead of a <i>struct termios *</i>.</p> <dl> 
<dt><b>TCGETA</b></dt> 
<dd></dd> 
<dt><b>TCSETA</b></dt> 
<dd></dd> 
<dt><b>TCSETAW</b></dt> 
<dd></dd> 
<dt><b>TCSETAF</b></dt> 
<dd></dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>TCGETS2</b></dt> 
<dd></dd> 
<dt><b>TCSETS2</b></dt> 
<dd></dd> 
<dt><b>TCSETSW2</b></dt> 
<dd></dd> 
<dt><b>TCSETSF2</b></dt> 
<dd>Linux 2.6.20.</dd>
</dl> <h2>CAVEATS</h2>
<p><b>struct termios</b> from <i>&lt;asm/termbits.h&gt;</i> is different and incompatible with <b>struct termios</b> from <i>&lt;termios.h&gt;</i>. These ioctl calls require <b>struct termios</b> from <i>&lt;asm/termbits.h&gt;</i>.</p> <h2>EXAMPLES</h2>
<p>Get or set arbitrary baudrate on the serial port.</p>

<pre>/* SPDX-License-Identifier: GPL-2.0-or-later */
#include &lt;asm/termbits.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
#if !defined BOTHER
    fprintf(stderr, &quot;BOTHER is unsupported\n&quot;);
    /* Program may fallback to TCGETS/TCSETS with Bnnn constants */
    exit(EXIT_FAILURE);
#else
    /* Declare tio structure, its type depends on supported ioctl */
# if defined TCGETS2
    struct termios2 tio;
# else
    struct termios tio;
# endif
    int fd, rc;
    if (argc != 2 &amp;&amp; argc != 3 &amp;&amp; argc != 4) {
        fprintf(stderr, &quot;Usage: %s device [output [input] ]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    fd = open(argv[1], O_RDWR | O_NONBLOCK | O_NOCTTY);
    if (fd &lt; 0) {
        perror(&quot;open&quot;);
        exit(EXIT_FAILURE);
    }
    /* Get the current serial port settings via supported ioctl */
# if defined TCGETS2
    rc = ioctl(fd, TCGETS2, &amp;tio);
# else
    rc = ioctl(fd, TCGETS, &amp;tio);
# endif
    if (rc) {
        perror(&quot;TCGETS&quot;);
        close(fd);
        exit(EXIT_FAILURE);
    }
    /* Change baud rate when more arguments were provided */
    if (argc == 3 || argc == 4) {
        /* Clear the current output baud rate and fill a new value */
        tio.c_cflag &amp;= ~CBAUD;
        tio.c_cflag |= BOTHER;
        tio.c_ospeed = atoi(argv[2]);
        /* Clear the current input baud rate and fill a new value */
        tio.c_cflag &amp;= ~(CBAUD &lt;&lt; IBSHIFT);
        tio.c_cflag |= BOTHER &lt;&lt; IBSHIFT;
        /* When 4th argument is not provided reuse output baud rate */
        tio.c_ispeed = (argc == 4) ? atoi(argv[3]) : atoi(argv[2]);
        /* Set new serial port settings via supported ioctl */
# if defined TCSETS2
        rc = ioctl(fd, TCSETS2, &amp;tio);
# else
        rc = ioctl(fd, TCSETS, &amp;tio);
# endif
        if (rc) {
            perror(&quot;TCSETS&quot;);
            close(fd);
            exit(EXIT_FAILURE);
        }
        /* And get new values which were really configured */
# if defined TCGETS2
        rc = ioctl(fd, TCGETS2, &amp;tio);
# else
        rc = ioctl(fd, TCGETS, &amp;tio);
# endif
        if (rc) {
            perror(&quot;TCGETS&quot;);
            close(fd);
            exit(EXIT_FAILURE);
        }
    }
    close(fd);
    printf(&quot;output baud rate: %u\n&quot;, tio.c_ospeed);
    printf(&quot;input baud rate: %u\n&quot;, tio.c_ispeed);
    exit(EXIT_SUCCESS);
#endif
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b>termios</b>(7)</p>
