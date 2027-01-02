---
title: "Tss2_TctiLdr_Initialize(3)"
name: "tss2_tctildr_initialize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tss2_tctildr_initialize/"
description: "Tss2_TctiLdr_Initialize, Tss2_TctiLdr_Initialize_Ex – Instantiate and initialize a TCTI context."
---

<p>Tss2_TctiLdr_Initialize, Tss2_TctiLdr_Initialize_Ex – Instantiate and initialize a TCTI context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss2/tss2_tctildr.h&gt;
TSS2_RC Tss2_TctiLdr_Initialize (const char *nameConf, TSS2_TCTI_CONTEXT **context);
TSS2_RC Tss2_TctiLdr_Initialize_Ex (const char *name, const char *conf, TSS2_TCTI_CONTEXT **context);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Tss2_TctiLdr_Initialize</b>() and <b>Tss2_TctiLdr_Initialize_Ex</b>() functions initialize a TCTI context used to communicate with the TPM2 or some intermediate component in the TCG TPM2 software stack.</p>
<p><b>Tss2_TctiLdr_Initialize</b>() takes a single string that encodes both the name of the TCTI library the caller wishes to instantiate and its desired configuration in the <i>nameConf</i> parameter. <i>nameConf</i> is a string comprised of two substrings: <i>name</i> and <i>conf</i> parameters respectively. These substrings are combined with <i>name</i> first, separated by a single ':' / colon character: 'name:conf'. Consult the section titled TCTI CONFIG for information about the encoding of these strings. The <i>context</i> parameter is used to return a reference to the TCTI context created by the function.</p>
<p><b>Tss2_TctiLdr_Initialize_Ex</b>() behaves identically to the <b>Tss2_TctiLdr_Initialize</b>() function with the exception that the TCTI name and configuration are passed as separate strings. The encoding of these strings is described in section TCTI_CONFIG.</p> <h2>TCTI CONFIG</h2>
<p>If the <i>name</i> string is NULL or the emptry string then the initialization functions will select a default TCTI appropriate for the platform. On Linux this means first trying to load a library named <i>libtss2-tcti-default.so.</i> This is a placeholder for distros to provide a distro specific default. It is recommended that this be a symlink to another installed TCTI library. If attempts to load this shared object fails the implementation will attempt known TCTIs in the following order:</p>
<dl> 
<dt>•</dt> 
<dd>libtss2-tcti-tabrmd.so.0</dd> 
<dt>•</dt> 
<dd>libtss2-tcti-device.so.0</dd> 
<dt>•</dt> 
<dd>libtss2-tcti-mssim.so.0</dd>
</dl>
<p>When the <i>name</i> string is neither NULL nor the empty string the implementation will attempt to <i>dlopen</i> a library with the given name. If this fails then the implementation assumes it has been passed a shortened name and will attempt to load libraries by name with the following permutations:</p>
<dl> 
<dt>•</dt> 
<dd>&lt;name&gt;</dd> 
<dt>•</dt> 
<dd>libtss2-tcti-&lt;name&gt;.so.0</dd> 
<dt>•</dt> 
<dd>libtss2-tcti-&lt;name&gt;.so</dd>
</dl>
<p>The <i>config</i> string is not interpreted by the TctiLdr init functions and is passed unaltered to the initialization function for the selected TCTI. The format for this string is TCTI specific.</p>
<p>The <b>Tss2_TctiLdr_Initialize</b> function is passed the <i>name</i> and <i>conf</i> strings as a single parameter. In this case the <i>name</i> and <i>conf</i> strings are concatinated with a single ':' / colon character separating them.</p>
<p>For a more thorough discussion of the TCTILDR API see the “TCG TSS 2.0 TPM Command Transmission Interface (TCTI) API Specification”.</p> <h2>RETURN VALUE</h2>
<p>A successful call to this function will return <b>TSS2_RC_SUCCESS.</b> An unsuccessful call will produce a response code described in section <b>ERRORS.</b></p> <h2>ERRORS</h2>
<p><b>TSS2_TCTI_RC_MEMORY</b> is returned if memory allocation fails</p>
<p><b>TSS2_TCTI_RC_NOT_SUPPORTED</b> is returned when the loader is unable to locate a TCTI library with the provided <i>name</i></p>
<p><b>TSS2_TCTI_RC_IO_ERROR</b> is returned if a failure occurs in the underlying library loading mechanism</p>
<p><b>TSS2_TCTI_RC_BAD_REFERENCE</b> is returned if the <i>tctiContext</i> parameter is NULL</p>
 <h2>EXAMPLE</h2>
<p>Example code.</p>

<pre>#include &lt;inttypes.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;tss2/tss2_tctildr.h&gt;
TSS2_TCTI_CONTEXT *ctx = NULL;
TSS2_RC rc = Tss2_TctiLdr_Initialize (NULL, &amp;ctx);
if (rc != TSS2_RC_SUCCESS) {
    fprintf (stderr, &quot;Initialization of default TCTI context failed with &quot;
             &quot;response code: 0x%&quot; PRIx32 &quot;0, rc);
    exit (EXIT_FAILURE);
}
exit (EXIT_SUCCESS);</pre> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
