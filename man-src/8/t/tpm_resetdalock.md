---
title: "tpm_resetdalock(8)"
name: "tpm_resetdalock"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_resetdalock/"
description: "tpm_resetdalock – reset the dictionary attack lock for the user (require owner authentication)"
---

<p><br/>
TPM Management - tpm_resetdalock
</p><h2>NAME</h2>
<p>tpm_resetdalock - reset the dictionary attack lock for the user (require owner authentication)</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_resetdalock</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_resetdalock</b> resets the dictionary attack lock. It prompts for owner authentication and, if password is correct, calls 'tpmSetStatus' which does necessary action to reset dictionary attack lock.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tpm_reset</b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
