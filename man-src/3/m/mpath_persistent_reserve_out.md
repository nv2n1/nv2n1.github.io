---
title: "mpath_persistent_reserve_out(3)"
name: "mpath_persistent_reserve_out"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpath_persistent_reserve_out/"
description: "mpath_persistent_reserve_out – send PROUT command to DM device"
---

<p>mpath_persistent_reserve_out – send PROUT command to DM device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mpath_persist.h&gt;
int mpath_persistent_reserve_out(int fd, int rq_servact, int rq_scope, unsigned int rq_type, struct prout_param_descriptor *paramp, int noisy, int verbose)</code></pre><h2>DESCRIPTION</h2>
<p>The function in the <b>mpath_persistent_reserve_out ()</b> sends PROUT command to the DM device and gets the response.</p>
<dl> 
<dt><b>Parameters:</b></dt> 

</dl> <dl> 
<dt><i>fd</i></dt> 
<dd>The file descriptor of a multipath device. Input argument.</dd> 
<dt><i>rq_servact</i></dt> 
<dd>PROUT command service action. Input argument.</dd> 
<dt><i>rq_scope</i></dt> 
<dd>Persistent reservation scope. The value should be always LU_SCOPE (0h).</dd> 
<dt><i>rq_type</i></dt> 
<dd>Persistent reservation type. The valid values of persistent reservation types are:</dd>
<dd>5h (Write exclusive - registrants only).</dd> 
 
<dd>6h (Exclusive access - registrants only).</dd> 
 
<dd>7h (Write exclusive - All registrants).</dd> 
 
<dd>8h (Exclusive access - All registrants).</dd></dl> <dl> 
<dt><i>paramp</i></dt> 
<dd>PROUT command parameter data. The paramp is a struct which describes PROUT parameter list. Caller should manage the memory allocation of this structure.</dd> 
<dt><i>noisy</i></dt> 
<dd>Turn on debugging trace: Input argument. 0-&gt;Disable, 1-&gt;Enable.</dd> 
<dt><i>verbose</i></dt> 
<dd>Set verbosity level. Input argument. value: 0 to 3. 0-&gt;Errors, 1-&gt;Warnings, 2-&gt;Info, 3-&gt;Debug.</dd>
</dl> <h2>RETURNS</h2>
<dl> 
<dt><b>MPATH_PR_SUCCESS</b></dt> 
<dd>If PR command successful else returns any one of the status mentioned below.</dd> 
<dt><b>MPATH_PR_SYNTAX_ERROR</b></dt> 
<dd>If syntax error or invalid parameter.</dd> 
<dt><b>MPATH_PR_SENSE_NOT_READY</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0x2,*,*].</dd> 
<dt><b>MPATH_PR_SENSE_MEDIUM_ERROR</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0x3,*,*].</dd> 
<dt><b>MPATH_PR_SENSE_HARDWARE_ERROR</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0x4,*,*].</dd> 
<dt><b>MPATH_PR_SENSE_INVALID_OP</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0x5,0x20,0x0].</dd> 
<dt><b>MPATH_PR_ILLEGAL_REQ</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0x5,*,*].</dd> 
<dt><b>MPATH_PR_SENSE_UNIT_ATTENTION</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0x6,*,*].</dd> 
<dt><b>MPATH_PR_SENSE_ABORTED_COMMAND</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0xb,*,*].</dd> 
<dt><b>MPATH_PR_NO_SENSE</b></dt> 
<dd>If command fails with [sk,asc,ascq: 0x0,*,*].</dd> 
<dt><b>MPATH_PR_SENSE_MALFORMED</b></dt> 
<dd>If command fails with SCSI command malformed.</dd> 
<dt><b>MPATH_PR_FILE_ERROR</b></dt> 
<dd>If command fails while accessing file (device node) problems(e.g. not found).</dd> 
<dt><b>MPATH_PR_DMMP_ERROR</b></dt> 
<dd>If Device Mapper related error.(e.g Error in getting dm info).</dd> 
<dt><b>MPATH_PR_OTHER</b></dt> 
<dd>If other error/warning has occurred(e.g transport or driver error).</dd> 
<dt><b>MPATH_PR_RESERV_CONFLICT</b></dt> 
<dd>If command fails with reservation conflict.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mpathpersist/">mpathpersist</a></b>(8).</p> <h2>AUTHORS</h2>
<p><i>multipath-tools</i> was developed by Christophe Varoqui &lt;christophe.varoqui@opensvc.com&gt; and others.</p>
