---
title: "stropts.h(7)"
name: "stropts-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-stropts-h/"
description: "stropts.h – STREAMS interface (STREAMS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>stropts.h – STREAMS interface (<b>STREAMS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stropts.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>bandinfo</b> structure, which shall include at least the following members:</p>
 <pre>int            bi_flag  Flushing type.
unsigned char  bi_pri   Priority band.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>strpeek</b> structure, which shall include at least the following members:</p>
 <pre>struct strbuf  ctlbuf   The control portion of the message.
struct strbuf  databuf  The data portion of the message.
t_uscalar_t    flags    RS_HIPRI or 0.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>strbuf</b> structure, which shall include at least the following members:</p>
 <pre>char  *buf     Pointer to buffer.
int    len     Length of data.
int    maxlen  Maximum buffer length.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>strfdinsert</b> structure, which shall include at least the following members:</p>
 <pre>struct strbuf  ctlbuf   The control portion of the message.
struct strbuf  databuf  The data portion of the message.
int            fildes   File descriptor of the other STREAM.
t_uscalar_t    flags    RS_HIPRI or 0.
int            offset   Relative location of the stored value.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>strioctl</b> structure, which shall include at least the following members:</p>
 <pre>int    ic_cmd     <i>ioctl</i>() command.
char  *ic_dp      Pointer to buffer.
int    ic_len     Length of data.
int    ic_timout  Timeout for response.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>strrecvfd</b> structure, which shall include at least the following members:</p>
 <pre>int    fd   Received file descriptor.
gid_t  gid  GID of sender.
uid_t  uid  UID of sender.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>uid_t</b> and <b>gid_t</b> types through <b>typedef</b>, as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>t_scalar_t</b> and <b>t_uscalar_t</b> types, respectively, as signed and unsigned opaque types of equal length of at least 32 bits.</p>
<p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>str_list</b> structure, which shall include at least the following members:</p>
 <pre>struct str_mlist  *sl_modlist  STREAMS module names.
int                sl_nmods    Number of STREAMS module names.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define the <b>str_mlist</b> structure, which shall include at least the following member:</p>
 <pre>char  l_name[FMNAMESZ+1]  A STREAMS module name.</pre> <p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constants for use as the <i>request</i> argument to <i>ioctl</i>():</p>
<dl> 
<dt>I_ATMARK</dt> 
<dd>Is the top message ``marked''?</dd> 
<dt>I_CANPUT</dt> 
<dd>Is a band writable?</dd> 
<dt>I_CKBAND</dt> 
<dd>See if any messages exist in a band.</dd> 
<dt>I_FDINSERT</dt> 
<dd>Send implementation-defined information about another STREAM.</dd> 
<dt>I_FIND</dt> 
<dd>Look for a STREAMS module.</dd> 
<dt>I_FLUSH</dt> 
<dd>Flush a STREAM.</dd> 
<dt>I_FLUSHBAND</dt> 
<dd>Flush one band of a STREAM.</dd> 
<dt>I_GETBAND</dt> 
<dd>Get the band of the top message on a STREAM.</dd> 
<dt>I_GETCLTIME</dt> 
<dd>Get close time delay.</dd> 
<dt>I_GETSIG</dt> 
<dd>Retrieve current notification signals.</dd> 
<dt>I_GRDOPT</dt> 
<dd>Get the read mode.</dd> 
<dt>I_GWROPT</dt> 
<dd>Get the write mode.</dd> 
<dt>I_LINK</dt> 
<dd>Connect two STREAMs.</dd> 
<dt>I_LIST</dt> 
<dd>Get all the module names on a STREAM.</dd> 
<dt>I_LOOK</dt> 
<dd>Get the top module name.</dd> 
<dt>I_NREAD</dt> 
<dd>Size the top message.</dd> 
<dt>I_PEEK</dt> 
<dd>Peek at the top message on a STREAM.</dd> 
<dt>I_PLINK</dt> 
<dd>Persistently connect two STREAMs.</dd> 
<dt>I_POP</dt> 
<dd>Pop a STREAMS module.</dd> 
<dt>I_PUNLINK</dt> 
<dd>Dismantle a persistent STREAMS link.</dd> 
<dt>I_PUSH</dt> 
<dd>Push a STREAMS module.</dd> 
<dt>I_RECVFD</dt> 
<dd>Get a file descriptor sent via I_SENDFD.</dd> 
<dt>I_SENDFD</dt> 
<dd>Pass a file descriptor through a STREAMS pipe.</dd> 
<dt>I_SETCLTIME</dt> 
<dd>Set close time delay.</dd> 
<dt>I_SETSIG</dt> 
<dd>Ask for notification signals.</dd> 
<dt>I_SRDOPT</dt> 
<dd>Set the read mode.</dd> 
<dt>I_STR</dt> 
<dd>Send a STREAMS <i>ioctl</i>().</dd> 
<dt>I_SWROPT</dt> 
<dd>Set the write mode.</dd> 
<dt>I_UNLINK</dt> 
<dd>Disconnect two STREAMs.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constant for use with I_LOOK:</p>
<dl> 
<dt>FMNAMESZ</dt> 
<dd>The minimum size in bytes of the buffer referred to by the <i>arg</i> argument.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constants for use with I_FLUSH:</p>
<dl> 
<dt>FLUSHR</dt> 
<dd>Flush read queues.</dd> 
<dt>FLUSHRW</dt> 
<dd>Flush read and write queues.</dd> 
<dt>FLUSHW</dt> 
<dd>Flush write queues.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constants for use with I_SETSIG:</p>
<dl> 
<dt>S_BANDURG</dt> 
<dd>When used in conjunction with S_RDBAND, SIGURG is generated instead of SIGPOLL when a priority message reaches the front of the STREAM head read queue.</dd> 
<dt>S_ERROR</dt> 
<dd>Notification of an error condition reaches the STREAM head.</dd> 
<dt>S_HANGUP</dt> 
<dd>Notification of a hangup reaches the STREAM head.</dd> 
<dt>S_HIPRI</dt> 
<dd>A high-priority message is present on a STREAM head read queue.</dd> 
<dt>S_INPUT</dt> 
<dd>A message, other than a high-priority message, has arrived at the head of a STREAM head read queue.</dd> 
<dt>S_MSG</dt> 
<dd>A STREAMS signal message that contains the SIGPOLL signal reaches the front of the STREAM head read queue.</dd> 
<dt>S_OUTPUT</dt> 
<dd>The write queue for normal data (priority band 0) just below the STREAM head is no longer full. This notifies the process that there is room on the queue for sending (or writing) normal data downstream.</dd> 
<dt>S_RDBAND</dt> 
<dd>A message with a non-zero priority band has arrived at the head of a STREAM head read queue.</dd> 
<dt>S_RDNORM</dt> 
<dd>A normal (priority band set to 0) message has arrived at the head of a STREAM head read queue.</dd> 
<dt>S_WRBAND</dt> 
<dd>The write queue for a non-zero priority band just below the STREAM head is no longer full.</dd> 
<dt>S_WRNORM</dt> 
<dd>Equivalent to S_OUTPUT.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constant for use with I_PEEK:</p>
<dl> 
<dt>RS_HIPRI</dt> 
<dd>Only look for high-priority messages.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constants for use with I_SRDOPT:</p>
<dl> 
<dt>RMSGD</dt> 
<dd>Message-discard mode.</dd> 
<dt>RMSGN</dt> 
<dd>Message-non-discard mode.</dd> 
<dt>RNORM</dt> 
<dd>Byte-STREAM mode, the default.</dd> 
<dt>RPROTDAT</dt> 
<dd>Deliver the control part of a message as data when a process issues a <i>read</i>().</dd> 
<dt>RPROTDIS</dt> 
<dd>Discard the control part of a message, delivering any data part, when a process issues a <i>read</i>().</dd> 
<dt>RPROTNORM</dt> 
<dd>Fail <i>read</i>() with <b>[EBADMSG]</b> if a message containing a control part is at the front of the STREAM head read queue.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constant for use with I_SWOPT:</p>
<dl> 
<dt>SNDZERO</dt> 
<dd>Send a zero-length message downstream when a <i>write</i>() of 0 bytes occurs.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constants for use with I_ATMARK:</p>
<dl> 
<dt>ANYMARK</dt> 
<dd>Check if the message is marked.</dd> 
<dt>LASTMARK</dt> 
<dd>Check if the message is the last one marked on the queue.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define at least the following symbolic constant for use with I_UNLINK:</p>
<dl> 
<dt>MUXID_ALL</dt> 
<dd>Unlink all STREAMs linked to the STREAM associated with <i>fildes</i>.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header shall define the following symbolic constants for <i>getmsg</i>(), <i>getpmsg</i>(), <i>putmsg</i>(), and <i>putpmsg</i>():</p>
<dl> 
<dt>MORECTL</dt> 
<dd>More control information is left in message.</dd> 
<dt>MOREDATA</dt> 
<dd>More data is left in message.</dd> 
<dt>MSG_ANY</dt> 
<dd>Receive any message.</dd> 
<dt>MSG_BAND</dt> 
<dd>Receive message from specified band.</dd> 
<dt>MSG_HIPRI</dt> 
<dd>Send/receive high-priority message.</dd>
</dl>
<p>The <i>&lt;stropts.h&gt;</i> header may make visible all of the symbols from <i>&lt;unistd.h&gt;</i>.</p>
<p>The <i>&lt;stropts.h&gt;</i> header may also define macros for message types using names that start with <i>M_</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int    fattach(int, const char *);
int    fdetach(const char *);
int    getmsg(int, struct strbuf *restrict, struct strbuf *restrict,
           int *restrict);
int    getpmsg(int, struct strbuf *restrict, struct strbuf *restrict,
           int *restrict, int *restrict);
int    ioctl(int, int, ...);
int    isastream(int);
int    putmsg(int, const struct strbuf *, const struct strbuf *, int);
int    putpmsg(int, const struct strbuf *, const struct strbuf *, int,
           int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>close</i>()</i>, <i><i>fattach</i>()</i>, <i><i>fcntl</i>()</i>, <i><i>fdetach</i>()</i>, <i><i>getmsg</i>()</i>, <i><i>ioctl</i>()</i>, <i><i>isastream</i>()</i>, <i><i>open</i>()</i>, <i><i>pipe</i>()</i>, <i><i>read</i>()</i>, <i><i>poll</i>()</i>, <i><i>putmsg</i>()</i>, <i><i>signal</i>()</i>, <i><i>write</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
