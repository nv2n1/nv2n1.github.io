---
title: "TPMLIB_GetInfo(3)"
name: "tpmlib_getinfo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_getinfo/"
description: "TPMLIB_GetInfo – Get Information about the TPM implementation"
---

<p>TPMLIB_GetInfo – Get Information about the TPM implementation</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
char *TPMLIB_GetInfo(TPMLIB_InfoFlags flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_GetInfo()</b> function allows to query for TPM implementation specifics and get a JSON string in return. Which data is to be returned can be specified in the flags parameter that may be a logical 'or' concatenation of flags. If passed flags are not supported, nothing is returned . If a 0 is passed in, an empty JSON Object '{}' is returned.</p>
<p>The following flags are defined and return JSON objects as shown:</p>
<dl> 
<dt><b>TPMLIB_INFO_TPMSPECIFICATION</b></dt> 
<dd>{&quot;TPMSpecification&quot;:{&quot;family&quot;:&quot;1.2&quot;,&quot;level&quot;:2,&quot;revision&quot;:116}}</dd> 
<dt><b>TPMLIB_INFO_TPMATTRIBUTES</b></dt> 
<dd>{&quot;TPMAttributes&quot;:{&quot;manufacturer&quot;:&quot;id:00001014&quot;,&quot;version&quot;:&quot;id:00740001&quot;,&quot;model&quot;:&quot;swtpm&quot;}}</dd> 
<dt><b>TPMLIB_INFO_TPMFEATURES</b> (since v0.8.0)</dt> 
<dd>{&quot;TPMFeatures&quot;:{&quot;RSAKeySizes&quot;:[1024,2048,3072]}} <p>This JSON object may be extended in the future.</p> </dd> 
<dt><b>TPMLIB_INFO_RUNTIME_ALGORITHMS</b> (since v0.10.0)</dt> 
<dd> <pre> {
   &quot;RuntimeAlgorithms&quot;: {
     &quot;Implemented&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,hmac,&quot; \
                    &quot;aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,sha384,&quot; \
                    &quot;sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,ecdh,ecdaa,&quot; \
                    &quot;sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,kdf1-sp800-108,&quot; \
                    &quot;ecc,ecc-min-size=192,ecc-nist,ecc-bn,ecc-nist-p192,&quot; \
                    &quot;ecc-nist-p224,ecc-nist-p256,ecc-nist-p384,&quot; \
                    &quot;ecc-nist-p521,&quot;ecc-bn-p256,ecc-bn-p638,ecc-sm2-p256,&quot; \
                    &quot;symcipher,camellia,camellia-min-size=128,cmac,ctr,ofb,&quot; \
                    &quot;cbc,cfb,ecb&quot;,
     &quot;CanBeDisabled&quot;: &quot;tdes,sha1,sha512,rsassa,rsaes,rsapss,ecmqv,ecc-nist,&quot; \
                      &quot;ecc-bn,ecc-nist-p192,ecc-nist-p224,ecc-nist-p521,&quot; \
                      &quot;ecc-bn-p256,ecc-bn-p638,ecc-sm2-p256,camellia,cmac,&quot; \
                      &quot;ctr,ofb,cbc,ecb&quot;,
     &quot;Enabled&quot;: &quot;rsa,rsa-min-size=1024,hmac,aes,aes-min-size=128,mgf1,&quot; \
                &quot;keyedhash,xor,sha256,sha384,null,oaep,ecdsa,ecdh,ecdaa,&quot; \
                &quot;sm2,ecschnorr,kdf1-sp800-56a,kdf2,kdf1-sp800-108,ecc,&quot; \
                &quot;ecc-min-size=192,ecc-bn,ecc-nist-p192,ecc-nist-p224,&quot; \
                &quot;ecc-nist-p256,ecc-nist-p384,ecc-nist-p521,ecc-bn-p256,&quot; \
                &quot;ecc-bn-p638,ecc-sm2-p256,symcipher,camellia,&quot; \
                &quot;camellia-min-size=128,cmac,ctr,ofb,cbc,cfb,ecb&quot;,
     &quot;Disabled&quot;: &quot;tdes,sha1,sha512,rsassa,rsaes,rsapss,ecmqv,ecc-nist&quot;
   }
 }
    </pre> <p>This JSON object enumerates all <i>implemented</i> algorithms as well as supported elliptic curve cryptography (ECC) curves. Those verbs enumerated under <i>CanBeDisabled</i> represent algorithms and ECC curves that a user may omit from a profile, thus making them unavailable to applications. The verbs enumerated under <i>Enabled</i> and <i>Disabled</i> represent algorithms that are enabled and disabled in the currently active profile.</p> <p>The verbs <i>ecc-nist</i> and <i>ecc-bn</i> are shortcuts enabling all currently implemented ECC NIST curves (ecc-nist-p192, ecc-nist-p256, ...) and BN (Baretto-Naehrig) curves (ecc-bn-p256, ecc-bn-p638). If omitted then the individual curves can still be enumerated individually to enable them. Since <i>ecc-nist-p256</i> and <i>ecc-nist-p384</i> cannot be disabled, they must be enumerated if the <i>ecc-nist</i> shortcut is not used.</p> <p>Minimum key sizes for rsa, ecc, tdes, aes, and camellia are also described.</p> <p>When new algorithms and ECC curves are added to the TPM in the future, then this JSON object will return more algorithms.</p> </dd> 
<dt><b>TPMLIB_INFO_RUNTIME_COMMANDS</b> (since v0.10.0)</dt> 
<dd>{ <br/> &quot;RuntimeCommands&quot;: { <br/> &quot;Implemented&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,&quot; \ <br/> &quot;0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,&quot; \ <br/> &quot;0x17a-0x193,0x197,0x199-0x19a&quot;, <br/> &quot;CanBeDisabled&quot;: &quot;0x11f,0x121-0x122,0x124-0x128,0x12a-0x12e,0x130,&quot; \ <br/> &quot;0x132-0x13b,0x13d-0x140,0x142,0x146-0x147,0x149-0x14d,&quot; \ <br/> &quot;0x14f-0x152,0x154-0x155,0x159,0x15b,0x15d-0x15e,&quot; \ <br/> &quot;0x160-0x164,0x167-0x168,0x16a-0x172,0x174,0x177-0x178,&quot; \ <br/> &quot;0x17b,0x17f-0x181,0x183-0x184,0x187-0x193,0x197,&quot; \ <br/> 0x199-0x19a&quot;, <br/> &quot;Enabled&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,0x15b-0x15e,&quot; \ <br/> &quot;0x160-0x165,0x167-0x174,0x176-0x178,0x17a-0x193,0x197,&quot; \ <br/> &quot;0x199-0x19a&quot;, <br/> &quot;Disabled&quot;: &quot;&quot; <br/> } } <p>This JSON object enumerates all <i>implemented</i> commands by their hexadecimal numbers and shows which ones can be disabled, which ones are currently enabled and which ones are disabled.</p> </dd> 
<dt><b>TPMLIB_INFO_ACTIVE_PROFILE</b> (since v0.10.0)</dt> 
<dd>This JSON object shows the currently active profile.  <pre> {
   &quot;ActiveProfile&quot;: {
     &quot;Name&quot;: &quot;null&quot;,
     &quot;StateFormatLevel&quot;: 1,
     &quot;Commands&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,&quot; \
                 &quot;0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,&quot; \
                 &quot;0x17a-0x193,0x197&quot;,
     &quot;Algorithms&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,hmac,&quot; \
                   &quot;aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,sha384,&quot; \
                   &quot;sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,ecdh,ecdaa,&quot; \
                   &quot;sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,kdf1-sp800-108,&quot; \
                   &quot;ecc,ecc-min-size=192,ecc-nist,ecc-bn,symcipher,camellia,&quot; \
                   &quot;camellia-min-size=128,cmac,ctr,ofb,cbc,cfb,ecb&quot;,
     &quot;Description&quot;: &quot;The profile enables the commands and algorithms that &quot; \
                    &quot;were enabled in libtpms v0.9. This profile is &quot; \
                    &quot;automatically used when the state does not have a &quot; \
                    &quot;profile, for example when it was created by &quot; \
                    &quot;libtpms v0.9 or before.&quot;
   }
 }
    </pre> <p>The above profile is the 'null' profile. If the null profile is used then the state will again be readable by libtpms v0.9.</p> </dd> 
<dt><b>TPMLIB_INFO_AVAILABLE_PROFILES</b> (since v0.10.0)</dt> 
<dd>This JSON object enumerates available profiles.  <pre> {
   &quot;AvailableProfiles&quot;: [
     {
       &quot;Name&quot;: &quot;default-v1&quot;,
       &quot;StateFormatLevel&quot;: 4,
       &quot;Commands&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,...&quot;,
       &quot;Algorithms&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,...&quot;,
       &quot;Description&quot;: &quot;This profile enables all currently supported ...&quot;,
     },
     {
       &quot;Name&quot;: &quot;null&quot;,
       &quot;StateFormatLevel&quot;: 1,
       &quot;Commands&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,...&quot;,
       &quot;Algorithms&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,...&quot;,
       &quot;Description&quot;: &quot;The profile enables the commands and algorithms ...&quot;,
     },
     ....
   ]
 }
    </pre> <p>Future versions of libtpms may enumerate other profiles.</p> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>This function returns a JSON string on success and a NULL pointer if a memory allocation failure occurred.</p>
<p>The caller must <b>free()</b> the returned string.</p>
