---
title: "policy.conf(5)"
name: "policy-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-policy-conf/"
description: "policy.conf – Configuration file for openCryptoki policies."
---

<p>policy.conf – Configuration file for openCryptoki policies.</p>
 <h2>DESCRIPTION</h2>
<p>openCryptoki uses a policy configuration file at /etc/opencryptoki/policy.conf</p>
<p>This configuration file restricts the operations of openCryptoki to a specific set of allowed operations. The policy allows users to restrict keys to a minimal cryptographic strength, restrict supported elliptic curves, mechanisms, MGFs, KDFs, or PRFs.</p>
 <h2>SYNTAX</h2>
<p>This file starts with a version specification of the form <b>version policy-0</b> followed by policy constraints.</p>

<p>A policy constraint assigns a value to a configuration key. The syntax depends of the value of the key:</p>

<dl> 
<dt><b>strength</b></dt> 
<dd> <p>This key defines the minimal required strength for keys, and digest and signature sizes. It corresponds to the definition in /etc/opencryptoki/strength.conf. Valid values are 0, 112, 128, 192, and 256. The special value 0 allows every key and arbitrary size of digests and signatures. The format is a simple assignment:</p> <p>strength = number</p> <p>If other values are used, they are rounded up to the next supported value. Values greater than 256 are rounded down to 256.</p>  </dd> 
<dt><b>allowedmechs</b></dt> 
<dd> <p>This key specifies a list of mechanisms that are allowed by this policy. The list should contain a comma-separated list of <b>CKM_</b> constants supported by openCryptoki. The list is placed inside brackets:</p> <p>allowedmechs ( mech1, mech2 )</p> <p>Note: This key is optional. If not present, all mechanisms are allowed. If an empty list is provided, no mechanism would be allowed.</p> </dd> 
<dt><b>allowedcurves</b></dt> 
<dd> <p>This key specifies a list of allowed elliptic curves. Keys that do not belong to any of the allowed curves cannot be created or used. The list has the same format as the <b>allowedmechs</b> key:</p> <p>allowedcurves ( curve1, curve2 )</p> <p>Valid curve names are:</p>  </dd>
</dl> <ul> <li>BRAINPOOL_P160R1</li> <li>BRAINPOOL_P160T1</li> <li>BRAINPOOL_P192R1</li> <li>BRAINPOOL_P192T1</li> <li>BRAINPOOL_P224R1</li> <li>BRAINPOOL_P224T1</li> <li>BRAINPOOL_P256R1</li> <li>BRAINPOOL_P256T1</li> <li>BRAINPOOL_P320R1</li> <li>BRAINPOOL_P320T1</li> <li>BRAINPOOL_P384R1</li> <li>BRAINPOOL_P384T1</li> <li>BRAINPOOL_P512R1</li> <li>BRAINPOOL_P512T1</li> <li>PRIME192V1</li> <li>SECP224R1</li> <li>PRIME256V1</li> <li>SECP384R1</li> <li>SECP521R1</li> <li>SECP256K1</li> <li>CURVE25519</li> <li>CURVE448</li> <li>ED25519</li> <li>ED448</li>
</ul> <p>Note: This key is optional. If not present, all curves are allowed. An empty list allows no curve.</p>
<dl> 
<dt><b>allowedmgfs</b></dt> 
<dd> <p>This key specifies the allowed Message Generation Functions (MGFs) for use in RSA OAEP and RSA PSS. The value is a list of <b>CKG_</b> constants supported by openCryptoki. The list has the same format as the <b>allowedmechs</b> key:</p> <p>allowedmgfs ( mgf1, mgf2 )</p> <p>Note: This key is optional. If not present, all MGFs are allowed. An empty list allows no MGF.</p> </dd> 
<dt><b>allowedkdfs</b></dt> 
<dd> <p>This key specifies the allowed Key Derivation Functions (KDFs) for use in ECDH key derivation and Kyber KEM. The value is a list of <b>CKD_</b> constants supported by openCryptoki. This list has the same format as the <b>allowedmechs</b> key:</p> <p>allowedkdfs ( kdf1, kdf2 )</p> <p>Note: This key is optional. If not present, all KDFs are allowed. An empty list allows no KDF.</p> </dd> 
<dt><b>allowedprfs</b></dt> 
<dd> <p>This key specifies the allowed Pseudo-Random Functions (PRFs) for use in PKCS #5 PBKDF. The value is a list of PRFs. Currently, the only supported value is <b>CKP_PKCS5_PBKD2_HMAC_SHA256</b> <b>CKP_PKCS5_PBKD2_HMAC_SHA512</b> which leads to the list</p> <p>allowedprfs ( CKP_PKCS5_PBKD2_HMAC_SHA512, CKP_PKCS5_PBKD2_HMAC_SHA256 )</p> <p>Note: This key is optional. If not present, all PRFs are allowed. An empty list allows no PRF.</p>  </dd>
</dl> <h2>NOTES</h2>
<p>The policy configuration file has to be owned by <b>root:pkcs11</b> and have mode 0640. Otherwise, openCryptoki will return <b>CKR_FUNCTION_FAILED</b> on <b>C_Initialize</b> and log the reason into syslog.</p>

<p>The pound sign ('#') is used to indicate a comment. Both the comment character and any text after it, up to the end of the line, are ignored. The comment character can be used at the beginning of a line (including before the file version specification), after the strength value, after a comma, and before and after the bracket.</p>

<p>Since the policy indirectly refers to a strength configuration, a strength configuration has to exist and be valid. If no strength configuration exists, no policy will be enforced. If an existing policy configuration is invalid, openCryptoki cannot be used.</p>

<p>openCryptoki uses some cryptographic operations to store token objects. These operations have to be allowed by the policy. Which operations are needed depends on the token store format and the token (since the ICSF Token as a remote token uses different crypto operations to store its management data):</p>
 <dl> 
<dt>FIPS compliant format</dt> 
<dd>Token stores in the FIPS compliant format need the mechanisms <b>CKM_AES_KEY_GEN,</b> <b>CKM_AES_KEY_WRAP,</b> <b>CKM_AES_GCM,</b> <b>CKM_PKCS5_PBKD2,</b> the PRF <b>CKP_PKCS5_PBKD2_HMAC_SHA512,</b> and must allow 256 bit AES keys.</dd> 
<dt>legacy format</dt> 
<dd>Token stores in legacy format need the mechanisms <b>CKM_DES3_KEY_GEN,</b> <b>CKM_DES3_CBC,</b> <b>CKM_AES_KEY_GEN,</b> <b>CKM_AES_CBC,</b> <b>CKM_SHA1,</b> <b>CKM_MD5</b> and must allow 2-key TDES keys (80 bit symmetric keys with 64 bit signatures).</dd> 
<dt>ICSF Token store</dt> 
<dd><b>CKM_AES_KEY_GEN,</b> <b>CKM_AES_CBC,</b> <b>CKM_SHA1,</b> <b>CKM_MD5</b> <b>CKM_PKCS5_PBKD2,</b> the PRF <b>CKP_PKCS5_PBKD2_HMAC_SHA256,</b> and must allow 256 bit AES keys.</dd>
</dl> <p>Tokens cannot be loaded if their token store format is not supported by the policy. If a token cannot be loaded, a message is printed into syslog detailing the policy violation. To fix this problem, make sure the token format is allowed by your policy (either by satisfying above constraints or by temporarily removing /etc/opencryptoki/policy.conf) and migrate your token store, e.g., to the FIPS-compliant format.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b>strength.conf</b>(5),</dt> 
 
<dt><b><a href="/docs/linux/man/7-opencryptoki/">opencryptoki</a></b>(7),</dt> 
 
<dt><b><a href="/docs/linux/man/1-pkcstok_migrate/">pkcstok_migrate</a></b>(1),</dt> 
 
<dt>/usr/share/doc/opencryptoki/policy-example.conf</dt> 

</dl>
