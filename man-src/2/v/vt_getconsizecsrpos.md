---
title: "VT_GETCONSIZECSRPOS(2)"
name: "vt_getconsizecsrpos"
section: "2"
letter: "v"
url: "/docs/linux/man/2-vt_getconsizecsrpos/"
description: "ioctl_vt – ioctls for console terminal and virtual consoles"
---

<p>ioctl_vt – ioctls for console terminal and virtual consoles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/vt.h&gt;  /* Definition of VT_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op, void *argp);</code></pre><h2>DESCRIPTION</h2>
<p>The following Linux-specific <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are supported for console terminals and virtual consoles.</p>
<dl> 
<dt><b>VT_OPENQRY</b></dt> 
<dd>Returns the first available (non-opened) console. <i>argp</i> points to an <i>int</i> which is set to the number of the vt (1 &lt;= <i>*argp</i> &lt;= MAX_NR_CONSOLES).</dd> 
<dt><b>VT_GETMODE</b></dt> 
<dd>Get mode of active vt. <i>argp</i> points to a</dd>
<dd><pre>struct vt_mode {
    char  mode;    /* vt mode */
    char  waitv;   /* if set, hang on writes if not active */
    short relsig;  /* signal to raise on release op */
    short acqsig;  /* signal to raise on acquisition */
    short frsig;   /* unused (set to 0) */
};
    </pre> </dd> 
 
<dd>which is set to the mode of the active vt. <i>mode</i> is set to one of these values: <table> <tr> <td>VT_AUTO</td> <td>auto vt switching</td> </tr> <tr> <td>VT_PROCESS</td> <td>process controls switching</td> </tr> <tr> <td>VT_ACKACQ</td> <td>acknowledge switch</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>VT_SETMODE</b></dt> 
<dd>Set mode of active vt. <i>argp</i> points to a <i>struct vt_mode</i>.</dd> 
<dt><b>VT_GETSTATE</b></dt> 
<dd>Get global vt state info. <i>argp</i> points to a</dd>
<dd><pre>struct vt_stat {
    unsigned short v_active;  /* active vt */
    unsigned short v_signal;  /* signal to send */
    unsigned short v_state;   /* vt bit mask */
};
    </pre> </dd> 
 
<dd>For each vt in use, the corresponding bit in the <i>v_state</i> member is set. (Linux 1.0 through Linux 1.1.92.)</dd></dl>
<dl> 
<dt><b>VT_RELDISP</b></dt> 
<dd>Release a display.</dd> 
<dt><b>VT_ACTIVATE</b></dt> 
<dd>Switch to vt <i>argp</i> (1 &lt;= <i>argp</i> &lt;= MAX_NR_CONSOLES).</dd> 
<dt><b>VT_WAITACTIVE</b></dt> 
<dd>Wait until vt <i>argp</i> has been activated.</dd> 
<dt><b>VT_DISALLOCATE</b></dt> 
<dd>Deallocate the memory associated with vt <i>argp</i>. (Since Linux 1.1.54.)</dd> 
<dt><b>VT_RESIZE</b></dt> 
<dd>Set the kernel's idea of screensize. <i>argp</i> points to a</dd>
<dd><pre>struct vt_sizes {
    unsigned short v_rows;       /* # rows */
    unsigned short v_cols;       /* # columns */
    unsigned short v_scrollsize; /* no longer used */
};
    </pre> </dd> 
 
<dd>Note that this does not change the videomode. See <b><a href="/docs/linux/man/8-resizecons/">resizecons</a></b>(8). (Since Linux 1.1.54.)</dd></dl>
<dl> 
<dt><b>VT_RESIZEX</b></dt> 
<dd>Set the kernel's idea of various screen parameters. <i>argp</i> points to a</dd>
<dd><pre>struct vt_consize {
    unsigned short v_rows;  /* number of rows */
    unsigned short v_cols;  /* number of columns */
    unsigned short v_vlin;  /* number of pixel rows
                               on screen */
    unsigned short v_clin;  /* number of pixel rows
                               per character */
    unsigned short v_vcol;  /* number of pixel columns
                               on screen */
    unsigned short v_ccol;  /* number of pixel columns
                               per character */
};
    </pre> </dd> 
 
<dd>Any parameter may be set to zero, indicating &quot;no change&quot;, but if multiple parameters are set, they must be self-consistent. Note that this does not change the videomode. See <b><a href="/docs/linux/man/8-resizecons/">resizecons</a></b>(8). (Since Linux 1.3.3.)</dd></dl>
<dl> 
<dt><b>VT_GETCONSIZECSRPOS</b></dt> 
<dd>Get console size and cursor position. <i>argp</i> points to a</dd>
<dd><pre>struct vt_consizecsrpos {
    __u16 con_rows;  /* number of console rows */
    __u16 con_cols;  /* number of console columns */
    __u16 csr_row;   /* current cursor's row */
    __u16 csr_col;   /* current cursor's column */
};
    </pre> </dd> 
 
<dd>(Since Linux 6.16.)</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned (except where indicated). On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>argp</i> is invalid.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2)</p>
