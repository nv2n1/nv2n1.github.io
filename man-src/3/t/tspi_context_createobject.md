---
title: "tspi_context_createobject(3)"
name: "tspi_context_createobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_createobject/"
description: "Tspi_Context_CreateObject – create an empty object and return a handle to that object."
---

<p>Tspi_Context_CreateObject – create an empty object and return a handle to that object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_CreateObject(TSS_HCONTEXT hContext,  TSS_FLAG     objectType,
                                     TSS_FLAG     initFlags, TSS_HOBJECT* phObject);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Context_CreateObject</b> creates and initializes an empty object of the specified type and returns a handle addressing that object. The object is bound to an already opened context <i>hContext</i>.</p> <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The handle of the context object.</p> <h3>objectType</h3>
<p>Flag indicating the object type to create. Possible types are:</p>
<dl> 
<dt><small>TSS_OBJECT_TYPE_POLICY - a policy object.</small></dt> 
 
<dt><small>TSS_OBJECT_TYPE_ENCDATA - an encrypted data object (either sealed or bound data).</small></dt> 
 
<dt><small>TSS_OBJECT_TYPE_RSAKEY - an RSA key.</small></dt> 
 
<dt><small>TSS_OBJECT_TYPE_PCRS - a PCR composite object.</small></dt> 
 
<dt><small>TSS_OBJECT_TYPE_HASH - a hash object.</small></dt> 

</dl> <h3>initFlags</h3>
<p>Flag indicating the default attributes of the object. Attributes for each type of object are:</p>
<dl> 
<dt><small>Policy:</small></dt> 
<dd><b>TSS_POLICY_USAGE</b> - a usage policy (for authorization to use an object). <br/> <b>TSS_POLICY_MIGRATION</b> - a migration policy.</dd> 
<dt><small>Encrypted data objects:</small></dt> 
<dd><b>TSS_ENCDATA_SEAL</b> - A data object used for a Seal operation. <br/> <b>TSS_ENCDATA_BIND</b> - A data object used for a Bind operation. <br/> <b>TSS_ENCDATA_LEGACY</b> - A data object for a bind operation using a legacy key.</dd> 
<dt><small>RSA Keys:</small></dt> 
<dd><b>TSS_KEY_SIZE_DEFAULT</b> - Use the default key size of the TCS you're connected to. <br/> <b>TSS_KEY_SIZE_512</b> - Create a 512 bit key. <br/> <b>TSS_KEY_SIZE_1024</b> - Create a 1024 bit key. <br/> <b>TSS_KEY_SIZE_2048</b> - Create a 2048 bit key. <br/> <b>TSS_KEY_SIZE_4096</b> - Create a 4096 bit key. <br/> <b>TSS_KEY_SIZE_8192</b> - Create a 8192 bit key. <br/> <b>TSS_KEY_SIZE_16384</b> - Create a 16384 bit key. <br/> <b>TSS_KEY_TYPE_STORAGE</b> - Create a storage key. (Used to wrap other keys). <br/> <b>TSS_KEY_TYPE_SIGNING</b> - Create a signing key. <br/> <b>TSS_KEY_TYPE_BIND</b> - Create a binding key. (Used to encrypt data). <br/> <b>TSS_KEY_TYPE_IDENTITY</b> - Create an identity key. (Used for an identity). <br/> <b>TSS_KEY_TYPE_LEGACY</b> - Create a legacy key. (Can be used for signing and binding, created from data external to a TSS). <br/> <b>TSS_KEY_TYPE_AUTHCHANGE</b> - Create an ephemeral key used to change authorization values. <br/> <b>TSS_KEY_VOLATILE</b> - Create a volatile key. (Must be unloaded at startup). <br/> <b>TSS_KEY_NON_VOLATILE</b> - Create a non-volatile key. (May be unloaded at startup). <br/> <b>TSS_KEY_MIGRATABLE</b> - Create a migratable key. <br/> <b>TSS_KEY_NOT_MIGRATABLE</b> - Create a non-migratable key. [DEFAULT] <br/> <b>TSS_KEY_AUTHORIZATION</b> - Key will require authorization. <br/> <b>TSS_KEY_NO_AUTHORIZATION</b> - Key will not require authorization. [DEFAULT] <br/> <b>TSS_KEY_EMPTY_KEY</b> - Key template which will be returned as an object with very few attributes.  </dd> 
<dt><small>PCR composite objects:</small></dt> 
<dd>None.</dd> 
<dt><small>Hash objects:</small></dt> 
<dd><b>TSS_HASH_SHA1</b> - a hash object of type SHA-1. <br/> <b>TSS_HASH_OTHER</b> - a hash object of type other than SHA-1.</dd>
</dl> <h3>phObject</h3>
<p>The handle of the object to be created.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_CreateObject</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hContext</i> or <i>phObject</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_CreateObject</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_closeobject/">Tspi_Context_CloseObject</a></b>(3).</p>
