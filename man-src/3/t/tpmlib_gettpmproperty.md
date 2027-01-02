---
title: "TPMLIB_GetTPMProperty(3)"
name: "tpmlib_gettpmproperty"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_gettpmproperty/"
description: "TPMLIB_GetTPMProperty – Get a runtime property of the TPM"
---

<p>TPMLIB_GetTPMProperty – Get a runtime property of the TPM</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
TPM_RESULT TPMLIB_GetTPMProperty(enum TPMLIB_TPMProperty, int *result);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_GetTPMProperty()</b> call is used to retrieve run-time parameters of the TPM such as the number of authorization sessions it can hold or the maximum sizes of the permanent state, savestate or volatile state blobs.</p>
<p>This function can be called before or after the TPM has been created. The current implementation of libtpms will return the same value before and after the TPM was started.</p>
<p>With the introduction of the function <b>TPMLIB_ChooseTPMVersion()</b>, the call to this function should be executed after the TPM version has been chosen. The reason is that different TPM versions may return different values.</p>
<p>The following properties have been defined:</p>
<dl> 
<dt><b>TPMPROP_TPM_RSA_KEY_LENGTH_MAX</b></dt> 
<dd>The maximum size of an RSA key.</dd> 
<dt><b>TPMPROP_TPM_BUFFER_MAX</b></dt> 
<dd>The maximum sizes of the TPM command and result buffers.</dd> 
<dt><b>TPMPROP_TPM_KEY_HANDLES</b></dt> 
<dd>The number of key slots.</dd> 
<dt><b>TPMPROP_TPM_OWNER_EVICT_KEY_HANDLES</b></dt> 
<dd>The number of owner-evict keys.</dd> 
<dt><b>TPMPROP_TPM_MIN_AUTH_SESSIONS</b></dt> 
<dd>The number of authorization sessions.</dd> 
<dt><b>TPMPROP_TPM_MIN_TRANS_SESSIONS</b></dt> 
<dd>The number of transport sessions.</dd> 
<dt><b>TPMPROP_TPM_MIN_DAA_SESSIONS</b></dt> 
<dd>The number of DAA sessions.</dd> 
<dt><b>TPMPROP_TPM_MIN_SESSION_LIST</b></dt> 
<dd>The size of the session list.</dd> 
<dt><b>TPMPROP_TPM_MIN_COUNTERS</b></dt> 
<dd>The number of monotonic counters.</dd> 
<dt><b>TPMPROP_TPM_NUM_FAMILY_TABLE_ENTRY_MIN</b></dt> 
<dd>The number of family entries.</dd> 
<dt><b>TPMPROP_TPM_NUM_DELEGATE_TABLE_ENTRY_MIN</b></dt> 
<dd>The number of delegate entries.</dd> 
<dt><b>TPMPROP_TPM_SPACE_SAFETY_MARGIN</b></dt> 
<dd>The space safety margin used for the worst-case sizes of the savestate and volatile state blobs. This safety margin is not used for the size of the permanent data blob.</dd> 
<dt><b>TPMPROP_TPM_MAX_NV_SPACE</b></dt> 
<dd>The maximum size of the permanent data blob.</dd> 
<dt><b>TPMPROP_TPM_MAX_SAVESTATE_SPACE</b></dt> 
<dd>The maximum size of the savestate blob (includes the space safety margin).</dd> 
<dt><b>TPMPROP_TPM_MAX_VOLATILESTATE_SPACE</b></dt> 
<dd>The maximum size of the volatile state blob (includes the space saferty margin).</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>An undefined property was queried.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>EXAMPLE</h2>
<pre> #include &lt;stdio.h&gt;
 #include &lt;libtpms/tpm_library.h&gt;
 #include &lt;libtpms/tpm_error.h&gt;
 int main(void) {
     TPM_RESULT res;
     int result;
     int rc = 0;
     if (TPMLIB_MainInit() != TPM_SUCCESS) {
         fprintf(stderr, &quot;Could not start the TPM.\n&quot;);
         return 1;
     }
     if (TPMLIB_GetTPMProperty(TPMPROP_TPM_RSA_KEY_LENGTH_MAX, &amp;result)
         != TPM_SUCCESS) {
         fprintf(stderr, &quot;Could not read the max. size of RSA keys.\n&quot;);
         goto err_exit;
     }
     fprintf(stdout, &quot;Max. size of RSA keys: %d\n&quot;, result);
 err_exit:
     TPMLIB_Terminate();
     return 0;
 }
</pre> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3), <b>TPMLIB_Process</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3), <b>TPMLIB_GetVersion</b>(3), <b>TPMLIB_ChooseTPMVersion</b>(3)</p>
