---
title: "TPMLIB_ValidateState(3)"
name: "tpmlib_validatestate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_validatestate/"
description: "TPMLIB_ValidateState – Validate the state blobs of the TPM"
---

<p>TPMLIB_ValidateState – Validate the state blobs of the TPM</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
uint32_t TPMLIB_ValidateState(TPMLIB_StateType st,
unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_ValidateState()</b> function allows to validate the state blobs that the TPM would read upon <b>TPMLIB_MainInit()</b> or once the TPM_Startup command has been sent to it.</p>
<p>This function is useful for TPM state migration between possibly different version of libtpms. Here the target libtpms needs to be able to determine whether it can support the version of blobs that were migrated and if this is not the case, the caller can refuse the migration.</p>
<p>The <b>tpmlib_state</b> parameter can be a logical 'or' of one or multiple of of the following: <b>TPMLIB_STATE_PERMANENT</b>, <b>TPMLIB_STATE_VOLATILE</b>, or <b>TPMLIB_STATE_SAVE_STATE</b>. The <b>flags</b> parameter is currently not used and should be set to 0.</p>
<p>The first state blob that should be loaded is the permanent state, since for example the volatile state requires it to be available for validation.</p>
<p>This function should be called before <b>TPMLIB_MainInit()</b> is invoked.</p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3)</p>
