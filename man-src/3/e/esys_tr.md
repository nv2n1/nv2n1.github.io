---
title: "ESYS_TR(3)"
name: "esys_tr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-esys_tr/"
description: "ESYS_TR – Esys Tpm Resource ESYS_TR"
---

<p>ESYS_TR – Esys Tpm Resource ESYS_TR</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Global ESYS_TR objects</p><h3>Typedefs</h3><pre><code>typedef uint32_t ESYS_TR</code></pre><h3>Functions</h3><pre><code>TSS2_RC Esys_TR_SetAuth (ESYS_CONTEXT *esysContext, ESYS_TR handle, TPM2B_AUTH const *authValue)
TSS2_RC Esys_TR_GetName (ESYS_CONTEXT *esysContext, ESYS_TR handle, TPM2B_NAME **name)
TSS2_RC Esys_TR_FromTPMPublic_Async (ESYS_CONTEXT *esysContext, TPM2_HANDLE tpm_handle, ESYS_TR optionalSession1, ESYS_TR optionalSession2, ESYS_TR optionalSession3)
TSS2_RC Esys_TR_FromTPMPublic_Finish (ESYS_CONTEXT *esysContext, ESYS_TR *object)
TSS2_RC Esys_TR_FromTPMPublic (ESYS_CONTEXT *esysContext, TPM2_HANDLE tpm_handle, ESYS_TR optionalSession1, ESYS_TR optionalSession2, ESYS_TR optionalSession3, ESYS_TR *object)
TSS2_RC Esys_TR_Serialize (ESYS_CONTEXT *esys_context, ESYS_TR object, uint8_t **buffer, size_t *buffer_size)
TSS2_RC Esys_TR_Deserialize (ESYS_CONTEXT *esys_context, uint8_t const *buffer, size_t buffer_size, ESYS_TR *esys_handle)
TSS2_RC Esys_TR_Close (ESYS_CONTEXT *esys_context, ESYS_TR *rsrc_handle)
TSS2_RC Esys_TRSess_GetAttributes (ESYS_CONTEXT *esysContext, ESYS_TR session, TPMA_SESSION *flags)
TSS2_RC Esys_TRSess_SetAttributes (ESYS_CONTEXT *esysContext, ESYS_TR session, TPMA_SESSION flags, TPMA_SESSION mask)</code></pre><h2>Detailed Description</h2>
<p>Virtual objects with meta data for Tpm Resources. The Esys TPM Resources are the virtual objects inside the ESYSCONTEXT that hold the metadata for corresponding TPM Resources.</p>

<p>There are a set of global <b>ESYS_TR</b> objects such as ESYS_TR_NON or for the various PCRs and hierarchies. ESYS_TR_MIN_OBJECT denotes the first non-global <b>ESYS_TR</b> object.</p> <h2>Typedef Documentation</h2> <h3>typedef uint32_t <b>ESYS_TR</b></h3>
<p>Reference to the virtual object inside the <b>ESYS_CONTEXT</b> that holds the metadata for the corresponding TPM Resource. Such can be Transient key, Persistent objects, NV spaces, Sessions or PCRs.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Esys_TR_Close (<b>ESYS_CONTEXT</b> * esys_context, <b>ESYS_TR</b> * object)</h3>
<p>Close an <b>ESYS_TR</b> without removing it from the TPM.</p>

<p>This function deletes an <b>ESYS_TR</b> object from an <b>ESYS_CONTEXT</b> without deleting it from the TPM. This is useful for NV-Indices or persistent keys, after Esys_TR_Serialize has been called. Transient objects should be deleted using Esys_FlushContext.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>
<br/>
<i>object</i> [out] <b>ESYS_TR</b> metadata object to be deleted from <b>ESYS_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext is NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if the <b>ESYS_TR</b> object is unknown to the <b>ESYS_CONTEXT</b>.</p> <h3>TSS2_RC Esys_TR_Deserialize (<b>ESYS_CONTEXT</b> * esys_context, uint8_t const * buffer, size_t buffer_size, <b>ESYS_TR</b> * esys_handle)</h3>
<p>Deserialization of an <b>ESYS_TR</b> from a byte buffer.</p>

<p>Deserialize the metadata of an <b>ESYS_TR</b> object from a byte buffer that was stored on disk for later use by a different program or context. An object can be deserialized using Esys_TR_Deserialize.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>.
<br/>
<i>buffer</i> [in] The buffer containing the metadata of the <b>ESYS_TR</b> object.
<br/>
<i>buffer_size</i> [in] The size of the buffer parameter.
<br/>
<i>esys_handle</i> [out] The <b>ESYS_TR</b> object to deserialize.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the object can not be allocated.
<br/>
<i>TSS2_ESYS_RC_INSUFFICIENT_BUFFER</i> if the buffer for unmarshalling.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext is NULL.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack.</p> <h3>TSS2_RC Esys_TR_FromTPMPublic (<b>ESYS_CONTEXT</b> * esys_context, TPM2_HANDLE tpm_handle, <b>ESYS_TR</b> shandle1, <b>ESYS_TR</b> shandle2, <b>ESYS_TR</b> shandle3, <b>ESYS_TR</b> * object)</h3>
<p>Creation of an <b>ESYS_TR</b> object from TPM metadata.</p>

<p>This function can be used to create <b>ESYS_TR</b> object for Tpm Resources that are not created or loaded (e.g. using ESys_CreatePrimary or ESys_Load) but pre-exist inside the TPM. Examples are NV-Indices or persistent object.</p>

<p>Note: For PCRs and hierarchies, please use the global <b>ESYS_TR</b> identifiers. Note: If a session is provided the TPM is queried for the metadata twice. First without a session to retrieve some metadata then with the session where this metadata is used in the session HMAC calculation and thereby verified.</p>

<p>Since man in the middle attacks should be prevented as much as possible it is recommended to pass a session.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>
<br/>
<i>tpm_handle</i> [in] The handle of the TPM object to represent as <b>ESYS_TR</b>.
<br/>
<i>shandle1</i> [in,out] A session for securing the TPM command (optional).
<br/>
<i>shandle2</i> [in,out] A session for securing the TPM command (optional).
<br/>
<i>shandle3</i> [in,out] A session for securing the TPM command (optional).
<br/>
<i>object</i> [out] The newly created <b>ESYS_TR</b> metadata object.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on success
<br/>
<i>ESYS_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext or required input pointers or required output handle references are NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_CONTEXT</i> if esysContext corruption is detected.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the ESAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_ESYS_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_ESYS_RC_INSUFFICIENT_RESPONSE</i> if the TPM's response does not at least contain the tag, response length, and response code.
<br/>
<i>TSS2_ESYS_RC_MALFORMED_RESPONSE</i> if the TPM's response is corrupted.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_DECRYPT_SESSIONS</i> if more than one session has the 'decrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_ENCRYPT_SESSIONS</i> if more than one session has the 'encrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_NO_DECRYPT_PARAM</i> if one of the sessions has the 'decrypt' attribute set and the command does not support encryption of the first command parameter.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.</p> <h3>TSS2_RC Esys_TR_FromTPMPublic_Async (<b>ESYS_CONTEXT</b> * esys_context, TPM2_HANDLE tpm_handle, <b>ESYS_TR</b> shandle1, <b>ESYS_TR</b> shandle2, <b>ESYS_TR</b> shandle3)</h3>
<p>Start synchronous creation of an <b>ESYS_TR</b> object from TPM metadata.</p>

<p>This function starts the asynchronous retrieval of metadata from the TPM in order to create a new <b>ESYS_TR</b> object.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>
<br/>
<i>tpm_handle</i> [in] The handle of the TPM object to represent as <b>ESYS_TR</b>.
<br/>
<i>shandle1</i> [in,out] A session for securing the TPM command (optional).
<br/>
<i>shandle2</i> [in,out] A session for securing the TPM command (optional).
<br/>
<i>shandle3</i> [in,out] A session for securing the TPM command (optional).</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on success
<br/>
<i>ESYS_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext is NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_CONTEXT</i> if esysContext corruption is detected.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the ESAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_DECRYPT_SESSIONS</i> if more than one session has the 'decrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_ENCRYPT_SESSIONS</i> if more than one session has the 'encrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_NO_DECRYPT_PARAM</i> if one of the sessions has the 'decrypt' attribute set and the command does not support encryption of the first command parameter.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.</p> <h3>TSS2_RC Esys_TR_FromTPMPublic_Finish (<b>ESYS_CONTEXT</b> * esys_context, <b>ESYS_TR</b> * object)</h3>
<p>Finish asynchronous creation of an <b>ESYS_TR</b> object from TPM metadata.</p>

<p>This function finishes the asynchronous retrieval of metadata from the TPM in order to create a new <b>ESYS_TR</b> object.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>
<br/>
<i>object</i> [out] The newly created <b>ESYS_TR</b> metadata object.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on success
<br/>
<i>ESYS_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext or required input pointers or required output handle references are NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_CONTEXT</i> if esysContext corruption is detected.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the ESAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_ESYS_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_ESYS_RC_TRY_AGAIN</i> if the timeout counter expires before the TPM response is received.
<br/>
<i>TSS2_ESYS_RC_INSUFFICIENT_RESPONSE</i> if the TPM's response does not at least contain the tag, response length, and response code.
<br/>
<i>TSS2_ESYS_RC_MALFORMED_RESPONSE</i> if the TPM's response is corrupted.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.</p> <h3>TSS2_RC Esys_TR_GetName (<b>ESYS_CONTEXT</b> * esys_context, <b>ESYS_TR</b> esys_handle, TPM2B_NAME ** name)</h3>
<p>Retrieve the TPM public name of an Esys_TR object.</p>

<p>Some operations (i.e. Esys_PolicyNameHash) require the name of a TPM object to be passed. Esys_TR_GetName provides this name to the caller.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>.
<br/>
<i>esys_handle</i> [in,out] The <b>ESYS_TR</b> for which to retrieve the name.
<br/>
<i>name</i> [out] The name of the object (caller-allocated; use free()).</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if needed memory can't be allocated.
<br/>
<i>TSS2_ESYS_RC_GENERAL_FAILURE</i> for errors of the crypto library.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext is NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if the handle is invalid.
<br/>
<i>TSS2_SYS_RC_*</i> for SAPI errors.</p> <h3>TSS2_RC Esys_TR_Serialize (<b>ESYS_CONTEXT</b> * esys_context, <b>ESYS_TR</b> esys_handle, uint8_t ** buffer, size_t * buffer_size)</h3>
<p>Serialization of an <b>ESYS_TR</b> into a byte buffer.</p>

<p>Serialize the metadata of an <b>ESYS_TR</b> object into a byte buffer such that it can be stored on disk for later use by a different program or context. The serialized object can be deserialized using Esys_TR_Deserialize.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>.
<br/>
<i>esys_handle</i> [in] The <b>ESYS_TR</b> object to serialize.
<br/>
<i>buffer</i> [out] The buffer containing the serialized metadata. (caller-callocated) Shall be freed using free().
<br/>
<i>buffer_size</i> [out] The size of the buffer parameter.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if the <b>ESYS_TR</b> object is unknown to the <b>ESYS_CONTEXT</b>.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the buffer for marshaling the object can't be allocated.
<br/>
<i>TSS2_ESYS_RC_BAD_VALUE</i> For invalid ESYS data to be marshaled.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack.</p> <h3>TSS2_RC Esys_TR_SetAuth (<b>ESYS_CONTEXT</b> * esys_context, <b>ESYS_TR</b> esys_handle, TPM2B_AUTH const * authValue)</h3>
<p>Set the authorization value of an <b>ESYS_TR</b>.</p>

<p>Authorization values are associated with <b>ESYS_TR</b> Tpm Resource object. They are then picked up whenever an authorization is needed.</p>

<p>Note: The authorization value is not stored in the metadata during Esys_TR_Serialize. Therefor Esys_TR_SetAuth needs to be called again after every Esys_TR_Deserialize.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>.
<br/>
<i>esys_handle</i> [in,out] The <b>ESYS_TR</b> for which to set the auth value.
<br/>
<i>authValue</i> [in] The auth value to set for the <b>ESYS_TR</b> or NULL to zero the auth.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext is NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if the <b>ESYS_TR</b> object is unknown to the <b>ESYS_CONTEXT</b> or it equals ESYS_TR_NONE.</p> <h3>TSS2_RC Esys_TRSess_GetAttributes (<b>ESYS_CONTEXT</b> * esys_context, <b>ESYS_TR</b> esys_handle, TPMA_SESSION * flags)</h3>
<p>Retrieve the Session Attributes of the <b>ESYS_TR</b> session.</p>

<p>Sessions possess attributes, such as whether they shall continue of be flushed after the next command, or whether they are used to encrypt parameters. Note: this function only applies to <b>ESYS_TR</b> objects that represent sessions.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>.
<br/>
<i>esys_handle</i> [in,out] The <b>ESYS_TR</b> of the session.
<br/>
<i>flags</i> [out] The attributes of the session.</p>
<p><b>Return values</b></p>
<p><i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext is NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if the <b>ESYS_TR</b> object is unknown to the <b>ESYS_CONTEXT</b> or <b>ESYS_TR</b> object is not a session object.</p> <h3>TSS2_RC Esys_TRSess_SetAttributes (<b>ESYS_CONTEXT</b> * esys_context, <b>ESYS_TR</b> esys_handle, TPMA_SESSION flags, TPMA_SESSION mask)</h3>
<p>Set session attributes</p>

<p>Set or unset a session's attributes according to the provided flags and mask.</p>

<pre>new_attributes = old_attributes &amp; ~mask | flags &amp; mask </pre>
<p> <br/> Note: this function only applies to <b>ESYS_TR</b> objects that represent sessions.</p>
<p><b>Parameters</b></p>
<p><i>esys_context</i> [in,out] The <b>ESYS_CONTEXT</b>.
<br/>
<i>esys_handle</i> [in,out] The <b>ESYS_TR</b> of the session.
<br/>
<i>flags</i> [in] The flags to be set or unset for the session.
<br/>
<i>mask</i> [in] The mask for the flags to be set or unset.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on Success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext is NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if the <b>ESYS_TR</b> object is unknown to the <b>ESYS_CONTEXT</b> or <b>ESYS_TR</b> object is not a session object.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
