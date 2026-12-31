---
title: "tpmunsealstrerror(3)"
name: "tpmunsealstrerror"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmunsealstrerror/"
description: "tpmUnsealFile, tpmUnsealShred, tpmUnsealStrerror – unseal routines"
---

<p><br/>
TPM Management - tpmUnsealFile, tpmUnsealShred, tpmUnsealStrerror
</p><h2>NAME</h2>
<p>tpmUnsealFile, tpmUnsealShred, tpmUnsealStrerror - unseal routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tpm_unseal/tpm_unseal.h&gt;
int tpmUnsealFile(char* file, char** data, int* size);
void tpmUnsealShred(char* data, int size);
char* tpmUnsealStrerror(int rc);</code></pre><h2>DESCRIPTION</h2>
<p>The functions in the tpmUnseal family allow access to a piece of sensitive data that has been sealed to the TPM configuration of a given system if the conditions are right, that is the SRK has not changed and the PCRS (if any) specified at seal time are of the appropriate value.</p>
<p>The tpmUnsealFile function returns the contents of the file unsealed in the data buffer. The memory at *data must be freed by the caller.</p>
<p>The tpmUnsealShred function will zero and free the memory.</p>
<p>The tpmUnsealStrerror function will convert the return code from tpmUnsealFile into a human comprehensible string using and internal errno variable.</p>
 <h2>Return Value</h2>
<p>The tpmUnsealFile function returns 0 on success and a negative number on error. The tpmUnsealStrerror function returns the error string on success and the empty string on an error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_sealdata/">tpm_sealdata</a></b>(1)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
