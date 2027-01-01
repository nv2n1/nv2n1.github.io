---
title: "ESYS_CONTEXT(3)"
name: "esys_context"
section: "3"
letter: "e"
url: "/docs/linux/man/3-esys_context/"
description: "ESYS_CONTEXT – Esys Context ESYS_CONTEXT"
---

<p>ESYS_CONTEXT – Esys Context ESYS_CONTEXT</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct ESYS_CONTEXT ESYS_CONTEXT</code></pre><h3>Functions</h3><pre><code>TSS2_RC Esys_Initialize (ESYS_CONTEXT **esys_context, TSS2_TCTI_CONTEXT *tcti, TSS2_ABI_VERSION *abiVersion)
TSS2_RC Esys_GetTcti (ESYS_CONTEXT *esys_context, TSS2_TCTI_CONTEXT **tcti)
TSS2_RC Esys_GetPollHandles (ESYS_CONTEXT *esys_context, TSS2_TCTI_POLL_HANDLE **handles, size_t *count)
TSS2_RC Esys_SetTimeout (ESYS_CONTEXT *esys_context, int32_t timeout)
TSS2_RC Esys_GetSysContext (ESYS_CONTEXT *esys_context, TSS2_SYS_CONTEXT **sys_context)
TSS2_RC Esys_SetCryptoCallbacks (ESYS_CONTEXT *esysContext, ESYS_CRYPTO_CALLBACKS *callbacks)
void Esys_Free (void *__ptr)</code></pre><h2>Detailed Description</h2>
<p>An <b>ESYS_CONTEXT</b> holds tdata for the connection to the TPM as well as the metadata for TPM Resource; such as Transient key, Persistent objects, NV spaces, Sessions or PCRs.</p> <h2>Typedef Documentation</h2> <h3>typedef struct ESYS_CONTEXT ESYS_CONTEXT</h3>
<p>Reference to the <b>ESYS_CONTEXT</b> that holds data for the connection to the TPM as well as the metadata for TPM Resource; such as Transient key, Persistent objects, NV spaces, Sessions or PCRs.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Esys_GetPollHandles (<b>ESYS_CONTEXT</b> * esys_context, TSS2_TCTI_POLL_HANDLE ** handles, size_t * count)</h3>
<p>Return the poll handles of the used TCTI.</p>

<p>The connection to the TPM is held using a TCTI. These may optionally provide handles that can be used to poll for incoming data. This is useful when using the asynchronous function of ESAPI in an event-loop model.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in] The <b>ESYS_CONTEXT</b>.
<br/>
<i>handles</i> [out] The poll handles (callee-allocated, use free())
<br/>
<i>count</i> [out] The number of poll handles.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if esysContext, handles or count is NULL.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack.</p> <h3>TSS2_RC Esys_GetSysContext (<b>ESYS_CONTEXT</b> * esys_context, TSS2_SYS_CONTEXT ** sys_context)</h3>
<p>Helper function that returns sys contest from the give esys context.</p>

<p>Function returns sys contest from the give esys context.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in] ESYS context.
<br/>
<i>sys_context</i> [out] SYS context.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if esys_context of sys_context are NULL.</p> <h3>TSS2_RC Esys_GetTcti (<b>ESYS_CONTEXT</b> * esys_context, TSS2_TCTI_CONTEXT ** tcti)</h3>
<p>Return the used TCTI context.</p>

<p>If a tcti context was passed into Esys_Initialize then this tcti context is return. If NULL was passed in, then NULL will be returned. This function is useful before Esys_Finalize to retrieve the tcti context and perform a clean Tss2_Tcti_Finalize.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in] The <b>ESYS_CONTEXT</b>.
<br/>
<i>tcti</i> [out] The TCTI context used to connect to the TPM (may be NULL).</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if esysContext or tcti is NULL.</p> <h3>TSS2_RC Esys_Initialize (<b>ESYS_CONTEXT</b> ** esys_context, TSS2_TCTI_CONTEXT * tcti, TSS2_ABI_VERSION * abiVersion)</h3>
<p>Initialize an <b>ESYS_CONTEXT</b> for further use.</p>

<p>Initialize an <b>ESYS_CONTEXT</b> that holds all the state and metadata information during an interaction with the TPM. If not specified, load a TCTI in this order: Library libtss2-tcti-default.so (link to the preferred TCTI) Library libtss2-tcti-tabrmd.so (tabrmd) Device /dev/tpmrm0 (kernel resident resource manager) Device /dev/tpm0 (hardware TPM) Device /dev/tcm0 (hardware TCM) TCP socket localhost:2321 (TPM simulator)</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [out] The <b>ESYS_CONTEXT</b>.
<br/>
<i>tcti</i> [in] The TCTI context used to connect to the TPM (may be NULL).
<br/>
<i>abiVersion</i> [in,out] The abi version to check and the abi version supported by this implementation (may be NULL).</p>
<p><b>Return values</b></p>
<p><i>TSS2_ESYS_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if esysContext is NULL.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the ESAPI cannot allocate enough memory to create the context.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.</p> <h3>TSS2_RC Esys_SetCryptoCallbacks (<b>ESYS_CONTEXT</b> * esysContext, <b>ESYS_CRYPTO_CALLBACKS</b> * callbacks)</h3>
<p>Set Crypto Callbacks</p>

<p>This is an advanced functionality that should be used with caution and by those who know exactly what they are doing. This function provides the ability to set and restore to the original state, the cryptographic callbacks that ESAPI uses internally. This is useful for custom builds where runtime configurable cryptography is beneficial over a configure time, --with-crypto=&lt;ossl|mbed&gt; backend.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>callbacks</i> The user define crypto callbacks or NULL for a reset to the ./configure time state.</p>
<p><b>Return values</b></p>
<p><i>TSS2_ESYS_RC_BAD_REFERENCE</i> is esysContext is NULL.
<br/>
<i>TSS2_TSS2_ESYS_RC_CALLBACK_NULL</i> if a required callback pointer is NULL.
<br/>
<i>USER_DEFINED</i> user defined errors if the user callback fails.</p>
<p><b>Note</b></p>
<p>If ./configure --with-crypto=none, ESAPI functions that need crypto will fail with TSS2_TSS2_ESYS_RC_CALLBACK_NULL until the application registers callbacks. Under the same scenario, It will also fail if the application resets the state back to the original state.</p> <h3>TSS2_RC Esys_SetTimeout (<b>ESYS_CONTEXT</b> * esys_context, int32_t timeout)</h3>
<p>Set the timeout of Esys asynchronous functions.</p>

<p>Sets the timeout for the _finish() functions in the asynchronous versions of the Esys commands.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in] The <b>ESYS_CONTEXT</b>.
<br/>
<i>timeout</i> [in] The timeout in ms or -1 to block indefinately.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if esysContext is NULL.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
