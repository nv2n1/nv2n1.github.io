---
title: "dqblk(2)"
name: "dqblk"
section: "2"
letter: "d"
url: "/docs/linux/man/2-dqblk/"
description: "dqblk – disk quota block"
---

<p>dqblk – disk quota block</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
struct dqblk {
	uint64_t  dqb_bhardlimit;
	uint64_t  dqb_bsoftlimit;
	uint64_t  dqb_curspace;
	uint64_t  dqb_ihardlimit;
	uint64_t  dqb_isoftlimit;
	uint64_t  dqb_curinodes;
	uint64_t  dqb_btime;
	uint64_t  dqb_itime;
	uint32_t  dqb_valid;
};
#define QIF_BLIMITS   1
#define QIF_SPACE     2
#define QIF_ILIMITS   4
#define QIF_INODES    8
#define QIF_BTIME     16
#define QIF_ITIME     32
#define QIF_LIMITS    (QIF_BLIMITS | QIF_ILIMITS)
#define QIF_USAGE     (QIF_SPACE | QIF_INODES)
#define QIF_TIMES     (QIF_BTIME | QIF_ITIME)
#define QIF_ALL       (QIF_LIMITS | QIF_USAGE | QIF_TIMES)</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>.dqb_bhardlimit</i></dt> 
 
<dt><i>.dqb_bsoftlimit</i></dt> 
<dd>Absolute and preferred limits on disk quota blocks.</dd> 
<dt><i>.dqb_curspace</i></dt> 
<dd>Current occupied space (in bytes).</dd> 
<dt><i>.dqb_ihardlimit</i></dt> 
 
<dt><i>.dqb_isoftlimit</i></dt> 
<dd>Absolute and preferred limits on number of allocated inodes.</dd> 
<dt><i>.dqb_curinodes</i></dt> 
<dd>Current number of allocated inodes.</dd> 
<dt><i>.dqb_btime</i></dt> 
<dd>Time limit for excessive disk use.</dd> 
<dt><i>.dqb_itime</i></dt> 
<dd>Time limit for excessive files.</dd> 
<dt><i>.dqb_valid</i></dt> 
<dd>Bit mask of <b>QIF_</b><i>*</i> constants. It is set to indicate which fields in the <i>dqblk</i> structure are valid.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.22.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-q_getquota/">Q_GETQUOTA</a></b>(2const), <b><a href="/docs/linux/man/2-q_setquota/">Q_SETQUOTA</a></b>(2const), <b>nextdqblk</b>(2type)</p>
