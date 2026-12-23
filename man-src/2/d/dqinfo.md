---
title: "dqinfo(2)"
name: "dqinfo"
section: "2"
letter: "d"
url: "/docs/linux/man/2-dqinfo/"
description: "dqinfo – disk quota information"
---

<p>dqinfo – disk quota information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
struct dqinfo {
	uint64_t  dqi_bgrace;
	uint64_t  dqi_igrace;
	uint32_t  dqi_flags;
	uint32_t  dqi_valid;
};
/* Quota format QFMT_VFS_OLD */
#define DQF_ROOT_SQUASH (1 &lt;&lt; 0)
/* Quota format QFMT_VFS_V0 / QFMT_VFS_V1 */
#define DQF_SYS_FILE    (1 &lt;&lt; 16)
#define IIF_BGRACE  1
#define IIF_IGRACE  2
#define IIF_FLAGS   4
#define IIF_ALL     (IIF_BGRACE | IIF_IGRACE | IIF_FLAGS)</code></pre><h2>DESCRIPTION</h2> <h3>struct dqinfo</h3>
<dl> 
<dt><i>.dqi_bgrace</i></dt> 
<dd>Time before block soft limit becomes hard limit.</dd> 
<dt><i>.dqi_igrace</i></dt> 
<dd>Time before inode soft limit becomes hard limit.</dd> 
<dt><i>.dqi_flags</i></dt> 
<dd>Flags for quotafile (<b>DQF_<i>*</i></b>). </dd> 
<dt><i>.dqi_valid</i></dt> 
<dd>Bit mask of <b>IIF_</b><i>*</i> constants. It is set to indicate which fields in the <i>dqinfo</i> structure are valid.</dd>
</dl> <h3><b>DQF_</b><i>*</i></h3>
<dl> 
<dt><b>DQF_ROOT_SQUASH</b></dt> 
<dd>Root squash enabled.</dd> 
<dt><b>DQF_SYS_FILE</b></dt> 
<dd>Quota stored in a system file.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.22.</p>
<p>Before Linux 4.0, <b>DQF_ROOT_SQUASH</b> had been defined privately as <b>V1_DQF_RSQUASH</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-q_getinfo/">Q_GETINFO</a></b>(2const), <b><a href="/docs/linux/man/2-q_setinfo/">Q_SETINFO</a></b>(2const)</p>
