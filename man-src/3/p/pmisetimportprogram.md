---
title: "pmiSetImportProgram(3)"
name: "pmisetimportprogram"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmisetimportprogram/"
description: "pmiSetImportProgram – register an import tool with pmdapmimport"
---

<p><b>pmiSetImportProgram</b> - register an import tool with pmdapmimport</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiSetImportProgram(const char *<i>tool</i>, const char *<i>version</i>, const char *<i>args</i>, const char *<i>archive</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiSetImportProgram</b> registers the running import tool with <b>pmdapmimport</b>(1) so that its status is visible through the <b>pmimport.*</b> metric family.</p>
<p>The function writes a sidecar status file to <b>PCP_IMPORTRUN_DIR</b> (typically <i>/run/pmimport</i>) named after <i>tool</i>. The file is a simple <i>key=value</i> text format containing a subset of the following fields:</p>
<dl> 
<dt><b>pid=</b></dt> 
<dd>The process ID of the import tool, written only when the <b>PMI_PROCESS</b> flag was passed to <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3). Long-running daemons should use this flag so that <b>pmdapmimport</b>(1) can detect and suppress stale entries left by an unclean exit. One-shot tools (e.g. those invoked periodically from a cron job) should omit the flag; their sidecar files persist between invocations and are always considered live.</dd> 
<dt><b>version=</b></dt> 
<dd>The <i>version</i> string supplied by the caller (skipped if NULL or empty).</dd> 
<dt><b>args=</b></dt> 
<dd>The <i>args</i> string supplied by the caller (skipped if NULL or empty). Typically a summary of the subsystems or data sources being imported, for display by <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1).</dd> 
<dt><b>archive=</b></dt> 
<dd>The <i>archive</i> base path supplied by the caller (skipped if NULL or empty).</dd>
</dl>
<p>The sidecar file is removed automatically when <b><a href="/docs/linux/man/3-pmiend/">pmiEnd</a></b>(3) is called, so no explicit cleanup is required on a clean exit.</p>
<p><b>pmiSetImportProgram</b> should be called once after <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3) and before the first call to <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3). Calling it again with updated arguments (e.g. after an archive rotation) is permitted and overwrites the existing sidecar file.</p> <h2>DIAGNOSTICS</h2>
<p>Returns zero on success. <b>PM_ERR_NOCONTEXT</b> is returned if there is no current import context. <b>PM_ERR_CONV</b> is returned if <i>tool</i> is NULL or empty. Any error opening or writing the sidecar file causes the corresponding negated <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) value to be returned.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_IMPORTRUN_DIR/&lt;tool&gt;</i></dt> 
<dd>Sidecar status file for the named import tool.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b>pmdapmimport</b>(1), <b><a href="/docs/linux/man/3-pmiend/">pmiEnd</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3), <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3) and <b>pmiWriteNow</b>(3).</p>
