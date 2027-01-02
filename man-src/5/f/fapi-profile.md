---
title: "fapi-profile(5)"
name: "fapi-profile"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapi-profile/"
description: "fapi-profile – FAPI Cryptographic Profile"
---

<h2>SEE ALSO</h2>
<p><b>fapi-config</b>(5)</p> <h2>DESCRIPTION</h2>
<p><small><b>FAPI Cryptographic Profile</b></small></p>
<p>Cryptographic profiles determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction. The values affected by these profiles are:</p>
<dl> 
<dt>•</dt> 
<dd>the name hash algorithm</dd> 
<dt>•</dt> 
<dd>asymmetric signature algorithm, scheme and parameters (such as curve, keysize, default padding, hash, etc)</dd> 
<dt>•</dt> 
<dd>PCR bank selection (which PCR banks shall be extended, quoted and read)</dd>
</dl>
<p>Two exemplary profiles for RSA and ECC are installed with the TSS. By default, the RSA cryptographic profile is activated. The user is free to create own cryptographic profiles according to his needs.</p>
<p>Specific profiles are activated in the FAPI configuration file. If not otherwise specified during TSS installation, the default location for the exemplary profiles is /etc/tpm2-tss/profiles/ and /etc/tpm2-tss/ for the FAPI configuration file.</p>
<p>The parameters of the profile are:</p>
<dl> 
<dt>•</dt> 
<dd>type: The asymmetric algorithm used for this profile.</dd> 
<dt>•</dt> 
<dd>nameAlg: The hash algorithm which will be used for sessions and keys.</dd> 
<dt>•</dt> 
<dd>srk_template: The type definition for the /SRK object. See the type parameter of Fapi_CreateKey.</dd> 
<dt>•</dt> 
<dd>srk_description: The description to be set for the /EK object. See Fapi_GetDescription.</dd> 
<dt>•</dt> 
<dd>ek_template: The type definition for the /EK object. See the type parameter of Fapi_CreateKey.</dd> 
<dt>•</dt> 
<dd>ek_description: The description to be set for the /SRK object. See Fapi_GetDescription.</dd> 
<dt>•</dt> 
<dd>ecc_signing_scheme: The signing scheme used for ECC keys.</dd> 
<dt>•</dt> 
<dd>rsa_signing_scheme: The signing scheme used for RSA keys.</dd> 
<dt>•</dt> 
<dd>keyBits: The key size for RSA keys.</dd> 
<dt>•</dt> 
<dd>exponent: The exponent of RSA keys.</dd> 
<dt>•</dt> 
<dd>sym_mode: The block cipher mode for symmetric encryption.</dd> 
<dt>•</dt> 
<dd>sym_parameters: The algorithm and parameters used for symmetric encryption.</dd> 
<dt>•</dt> 
<dd>sym_block_size: The block size used for symmetric encryption.</dd> 
<dt>•</dt> 
<dd>session_symmetric: The algorithm and parameters used for parameter encryption of a session (The same format and default as sym_parameters).</dd> 
<dt>•</dt> 
<dd>pcr_selection: The PCR registers and banks used by FAPI.</dd> 
<dt>•</dt> 
<dd>curveID: The curve ID for ECC keys.</dd> 
<dt>•</dt> 
<dd>ek_policy: The JSON encoded policy for the /EK object.</dd> 
<dt>•</dt> 
<dd>srk_policy: The JSON encoded policy for the /SRK object.</dd> 
<dt>•</dt> 
<dd>eh_policy: The JSON encoded policy for the endorsement hierarchy /HE.</dd> 
<dt>•</dt> 
<dd>sh_policy: The JSON encoded policy for the owner hierarchy /HS.</dd> 
<dt>•</dt> 
<dd>lockout_policy: The JSON encoded policy for the lockout hierarchy /LOCKOUT.</dd> 
<dt>•</dt> 
<dd>newMaxTries: Count of authorization failures before the lockout is imposed. If not set the default is 5.</dd> 
<dt>•</dt> 
<dd>newRecoveryTime: Time in seconds before the authorization failure count is automatically decremented. A value of zero indicates that DA protection is disabled. If not set the default is 1000.</dd> 
<dt>•</dt> 
<dd>lockoutRecovery: Time in seconds after a lockoutAuth failure before use of lockoutAuth is allowed A value of zero indicates that a reboot is required. If not set the default is 1000.</dd> 
<dt>•</dt> 
<dd>ignore_ek_template: Ignore EK template stored in NV ram. If not set the default is &quot;no&quot;.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following JSON encoded example shows the standard profile for ECC keys:</p>
<dl> 
 
<dd> <pre>{
    &quot;type&quot;: &quot;TPM2_ALG_ECC&quot;,
    &quot;nameAlg&quot;:&quot;TPM2_ALG_SHA256&quot;,
    &quot;srk_template&quot;: &quot;system,restricted,decrypt,0x81000001&quot;,
    &quot;srk_description&quot;: &quot;Storage root key SRK&quot;,
    &quot;ek_template&quot;:  &quot;system,restricted,decrypt&quot;,
    &quot;ek_description&quot;: &quot;Endorsement key EK&quot;,
    &quot;ecc_signing_scheme&quot;: {
        &quot;scheme&quot;:&quot;TPM2_ALG_ECDSA&quot;,
        &quot;details&quot;:{
            &quot;hashAlg&quot;:&quot;TPM2_ALG_SHA256&quot;
        },
    },
    &quot;sym_mode&quot;:&quot;TPM2_ALG_CFB&quot;,
    &quot;sym_parameters&quot;: {
        &quot;algorithm&quot;:&quot;TPM2_ALG_AES&quot;,
        &quot;keyBits&quot;:&quot;128&quot;,
        &quot;mode&quot;:&quot;TPM2_ALG_CFB&quot;
    },
    &quot;sym_block_size&quot;: 16,
    &quot;pcr_selection&quot;: [
       { &quot;hash&quot;: &quot;TPM2_ALG_SHA1&quot;,
         &quot;pcrSelect&quot;: [ ],
       },
       { &quot;hash&quot;: &quot;TPM2_ALG_SHA256&quot;,
         &quot;pcrSelect&quot;: [ 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 ]
       }
    ],
    &quot;curveID&quot;: &quot;TPM2_ECC_NIST_P256&quot;,
    &quot;ek_policy&quot;: {
        &quot;description&quot;: &quot;Endorsement hierarchy used for policy secret.&quot;,
        &quot;policy&quot;:[
            {
                &quot;type&quot;:&quot;POLICYSECRET&quot;,
                &quot;objectName&quot;: &quot;4000000b&quot;,
            }
        ]
    }
}
    </pre> </dd>
</dl>
<p>Beside the cryptographic parameters descriptions for the storage root key and the endorsement key can be set. For the endorsement hierarchy the policy &quot;ek_policy&quot; is set according to the TCG Credential profile EK 2.0. The values of the constants are the same as the constants defined in the TSS header files, where the prefix TPM2_ can be omitted.</p>
<p>The key type of the storage root key and the endorsement key is defined by the JSON fields srk_template and ek_template. The type consists of a list of comma and/or space separated keywords. If a keyword is not present the inverse of the reference TPM attribute bits SHALL be set or cleared. The keywords are:</p>
<dl> 
<dt>•</dt> 
<dd>sign: Sets the sign attribute of a key.</dd> 
<dt>•</dt> 
<dd>decrypt: Sets the decrypt attribute of a key.</dd> 
<dt>•</dt> 
<dd>If neither sign nor decrypt are provided, both attributes SHALL be set.</dd> 
<dt>•</dt> 
<dd>restricted: Sets the restricted attribute of a key.</dd> 
<dt>•</dt> 
<dd>If restricted is set, either sign or decrypt (but not both) SHALL be set.</dd> 
<dt>•</dt> 
<dd>noda: Sets the noda attribute of a key or NV index.</dd> 
<dt>•</dt> 
<dd>A hexadecimal number: Marks a key object to be made persistent and sets the persistent object handle to this value.</dd>
</dl>
<p>The RSA profile has specific values for the signing scheme and the decrypt scheme:</p>
<dl> 
 
<dd> <pre>      &quot;rsa_signing_scheme&quot;: {
        &quot;scheme&quot;:&quot;TPM2_ALG_RSAPSS&quot;,
        &quot;details&quot;:{
            &quot;hashAlg&quot;:&quot;TPM2_ALG_SHA256&quot;
        }
    &quot;rsa_decrypt_scheme&quot;: {
        &quot;scheme&quot;:&quot;TPM2_ALG_OAEP&quot;,
        &quot;details&quot;:{
            &quot;hashAlg&quot;:&quot;TPM2_ALG_SHA256&quot;
        }
    },
    </pre> </dd>
</dl>
<p>Possible values for the signing schemes are:</p>
<dl> 
<dt>•</dt> 
<dd>RSA: RSASSA, RSAPSS</dd> 
<dt>•</dt> 
<dd>ECC: ECDSA, ECDAA</dd>
</dl>
<p>Possible modes for symmetric encryption are:</p>
<dl> 
<dt>•</dt> 
<dd>CTR, OFB, CBC, CFB, ECB, NULL</dd>
</dl>
<p>Possible modes for the RSA decrypt scheme are:</p>
<dl> 
<dt>•</dt> 
<dd>RSAES, OAEP</dd>
</dl>
<p>The following curve ids can be used:</p>
<dl> 
<dt>•</dt> 
<dd>ECC_NIST_P192, ECC_NIST_P224, ECC_NIST_P256, ECC_NIST_P384, ECC_NIST_P521, ECC_BN_P256, ECC_BN_P638, ECC_SM2_P256  </dd>
</dl>

<pre>If the PCR registers 0 to 10 are extended by BIOS and IMA in the SHA1 bank the following PCR selection should
be used to enable the use of FAPI quote and verify quote:
    &quot;pcr_selection&quot;: [
       { &quot;hash&quot;: &quot;TPM2_ALG_SHA1&quot;,
         &quot;pcrSelect&quot;: [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ],
       },
       { &quot;hash&quot;: &quot;TPM2_ALG_SHA256&quot;,
         &quot;pcrSelect&quot;: [ 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 ]
       }
    ],
</pre> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
