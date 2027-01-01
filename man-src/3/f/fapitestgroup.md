---
title: "FapiTestgroup(3)"
name: "fapitestgroup"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapitestgroup/"
description: "FapiTestgroup – Fapi-Testing"
---

<p>FapiTestgroup – Fapi-Testing</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int test_fapi_data_crypt (FAPI_CONTEXT *context)
int test_fapi_duplicate (FAPI_CONTEXT *context)
int test_fapi_ext_public_key (FAPI_CONTEXT *context)
int test_fapi_get_random (FAPI_CONTEXT *context)
int test_fapi_info (FAPI_CONTEXT *context)
int test_fapi_key_change_auth (FAPI_CONTEXT *context)
int test_fapi_key_create_ckda_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_policies_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_policy_authorize_nv (FAPI_CONTEXT *context)
int test_fapi_key_create_policy_authorize_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_policy_nv_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_policy_or_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_policy_pcr_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_policy_secret_nv_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_policy_signed (FAPI_CONTEXT *context)
int test_fapi_key_create_sign (FAPI_CONTEXT *context)
int test_fapi_key_create_sign_password_provision (FAPI_CONTEXT *context)
int test_fapi_key_create_sign_policy_provision (FAPI_CONTEXT *context)
int test_fapi_nv_extend (FAPI_CONTEXT *context)
int test_fapi_nv_increment (FAPI_CONTEXT *context)
int test_fapi_nv_ordinary (FAPI_CONTEXT *context)
int test_fapi_nv_set_bits (FAPI_CONTEXT *context)
int test_fapi_nv_written_policy (FAPI_CONTEXT *context)
int test_fapi_pcr_test (FAPI_CONTEXT *context)
int test_fapi_platform_certificates (FAPI_CONTEXT *context)
int test_fapi_quote (FAPI_CONTEXT *context)
int test_fapi_unseal (FAPI_CONTEXT *context)</code></pre><h2>Detailed Description</h2>
<p>Testing of FAPI functionality. The tested FAPI functions are listed in each of the testcase functions' descriptions.</p> <h2>Function Documentation</h2> <h3>int test_fapi_data_crypt (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for encryption and decryption.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_SetSignCB()</b></li> <li><b>Fapi_Encrypt()</b></li> <li><b>Fapi_Decrypt()</b></li> <li><b>Fapi_Free()</b></li>
</ul>
<p>Tested Policies:</p>
<dl> 
<dt>•</dt> 
<dd>PolicySigned</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_duplicate (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for key duplication.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_ExportKey()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p>Tested Policies:</p>
<dl> 
<dt>•</dt> 
<dd>PolicyDuplicationSelect</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_ext_public_key (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions use an external public key for signature and quote verify without TPM.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Import()</b></li> <li><b>Fapi_VerifySignature()</b></li> <li><b>Fapi_SetCertificate()</b></li> <li><b>Fapi_GetCertificate()</b></li> <li><b>Fapi_List()</b></li> <li><b>Fapi_VerifyQuote()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_get_random (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI function FAPI_GetRandom and async invocations.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_GetRandom_Async()</b></li> <li><b>Fapi_GetRandom_Finish()</b></li> <li><b>Fapi_GetPollHandles()</b></li> <li><b>Fapi_GetRandom()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_info (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for GetInfo.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_GetInfo()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_change_auth (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI function for changing key authorizations.</p>

<p>The setting of the authorization callback and usage of the key with Fapi_Sign afterwards is also tested.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_ChangeAuth()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_ckda_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for key creation and usage with noda and da flag.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_policies_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test several FAPI policies by usage of signing key.</p>

<p>Which test case will be executed is determined by the compiler switches: TEST_POLICY_PASSWORD, TEST_POLICY_AUTH_VALUE, TEST_POLICY_LOCALITY TEST_POLICY_PHYSICAL_PRESENCE, TEST_POLICY_COMMAND_CODE, TEST_POLICY_COUNTERTIMER.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p>Tested Policies:</p>
<ul> <li>PolicyPassword</li> <li>PolicyAuthValue</li> <li>PolicyLocality</li> <li>PolicyPhysicalPresence</li> <li>PolicyCommandCode</li> <li>PolicyCounterTimer</li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_policy_authorize_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for PolicyAuthoirze with signing.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_SetBranchCB()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_AuthorizePolicy()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_List()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p>Tested Policies:</p>
<ul> <li>PolicyNameHash</li> <li>PolicyAuthorize</li> <li>PolicyCpHash (Not entered, only as alternative branch)</li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_policy_nv_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for NV writing and key usage.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_NvWrite()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p>Tested Policies:</p>
<dl> 
<dt>•</dt> 
<dd>PolicyNv</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_policy_or_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI for PolicyOr using signing.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_SetBranchCB()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p>Tested Policies:</p>
<ul> <li>PolicyOr</li> <li>PolicyPcr</li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_policy_pcr_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for PolicyPCR with key creation and usage.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_ExportPolicy()</b></li> <li><b>Fapi_Delete()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_List()</b></li>
</ul>
<p>Tested Policies:</p>
<dl> 
<dt>•</dt> 
<dd>PolicyPcr (with currentPCRs set)</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_policy_secret_nv_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI PolicySecret and PolicyAuthValue handling.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateNv()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p>Tested Policies:</p>
<ul> <li>PolicySecret</li> <li>PolicyAuthValue</li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_policy_signed (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for key creation and usage with a PolicySigned.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_SetSignCB()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_Delete()</b></li> <li><b>Fapi_List()</b></li>
</ul>
<p>Tested Policies:</p>
<dl> 
<dt>•</dt> 
<dd>PolicySigned</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_sign (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for TpmBlobs and certificates.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_GetTpmBlobs()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_VerifySignature()</b></li> <li><b>Fapi_SetCertificate()</b></li> <li><b>Fapi_List()</b></li> <li><b>Fapi_ChangeAuth()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_sign_password_provision (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for key creation and usage with an SH password.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_GetTpmBlobs()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_SetCertificate()</b></li> <li><b>Fapi_List()</b></li> <li><b>Fapi_ChangeAuth()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_key_create_sign_policy_provision (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for key creation and usage.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_GetTpmBlobs()</b></li> <li><b>Fapi_Sign()</b></li> <li><b>Fapi_SetCertificate()</b></li> <li><b>Fapi_List()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_nv_extend (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI function FAPI_NvExtend.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateNv()</b></li> <li><b>Fapi_NvExtend()</b></li> <li><b>Fapi_Delete()</b></li> <li><b>Fapi_SetAuthCB()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_nv_increment (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI function FAPI_NvIncrement.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_CreateNv()</b></li> <li><b>Fapi_SetAuthCB()</b></li> <li><b>Fapi_ChangeAuth()</b></li> <li><b>Fapi_Delete()</b></li> <li><b>Fapi_NvIncrement()</b></li>
</ul>
<p>Tested Policies:</p>
<ul> <li>PolicyAuthValue</li> <li>PolicyCommandCode</li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_nv_ordinary (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI NV functions.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_SetPolicyActionCB()</b></li> <li><b>Fapi_CreateNv()</b></li> <li><b>Fapi_NvWrite()</b></li> <li><b>Fapi_NvRead()</b></li> <li><b>Fapi_Delete()</b></li> <li><b>Fapi_SetDescription()</b></li> <li><b>Fapi_GetDescription()</b></li> <li><b>Fapi_SetAuthCB()</b></li>
</ul>
<p>Tested Policies:</p>
<dl> 
<dt>•</dt> 
<dd>PolicyAction</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_nv_set_bits (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI function Fapi_NvSetBits.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateNv()</b></li> <li><b>Fapi_NvSetBits()</b></li> <li><b>Fapi_Delete()</b></li> <li><b>Fapi_SetAuthCB()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_nv_written_policy (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI policy PolicyNvWritten.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateNv()</b></li> <li><b>Fapi_SetAppData()</b></li> <li><b>Fapi_GetAppData()</b></li> <li><b>Fapi_NvWrite()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p>Tested Policies:</p>
<dl> 
<dt>•</dt> 
<dd>PolicyNvWritten</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_pcr_test (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI function FAPI_PcrExtend and Read.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_PcrExtend()</b></li> <li><b>Fapi_PcrRead()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_platform_certificates (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for platform certificates.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_GetPlatformCertificates()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_quote (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for quote commands.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateKey()</b></li> <li><b>Fapi_PcrExtend()</b></li> <li><b>Fapi_Quote()</b></li> <li><b>Fapi_ExportKey()</b></li> <li><b>Fapi_Import()</b></li> <li><b>Fapi_PcrRead()</b></li> <li><b>Fapi_VerifyQuote()</b></li> <li><b>Fapi_List()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h3>int test_fapi_unseal (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Test the FAPI functions for sealing.</p>

<p>Tested FAPI commands:</p>
<ul> <li><b>Fapi_Provision()</b></li> <li><b>Fapi_CreateSeal()</b></li> <li><b>Fapi_Unseal()</b></li> <li><b>Fapi_Delete()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>.</p>
<p><b>Return values</b></p>
<p><i>EXIT_FAILURE</i>
<br/>
<i>EXIT_SUCCESS</i></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
