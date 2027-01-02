---
title: "TPMLIB_SetProfile(3)"
name: "tpmlib_setprofile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_setprofile/"
description: "TPMLIB_SetProfile – Set a profile for a TPM 2"
---

<p>TPMLIB_SetProfile – Set a profile for a TPM 2</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_library.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPMLIB_SetProfile(const char *profile);</code></pre><h2>DESCRIPTION</h2>
<p><b>TPMLIB_SetProfile()</b> is used to apply one of libtpms's provided profiles to a TPM 2 when it is started the first time. <b>TPMLIB_SetProfile()</b> must be called after <b>TPMLIB_ChooseTPMVersion()</b> and before <b>TPMLIB_MainInit()</b>. A profile may only be applied to a TPM 2 and will always fail for a TPM 1.2.</p>
<p>Once a profile has been set it will be used by the TPM 2 from then on and the profile will be carried along with the state of the TPM 2 if the state of the TPM 2 was written using the callback registered with <b>TPMLIB_RegisterCallbacks()</b>. Later attempts to set a different profile for the same TPM 2 instance using this API call will have no effect.</p>
<p>Libtpms v0.10 and later support several built-in profiles. The 'null' profile provides backwards compatibility for libtpms v0.9 and only enables those algorithm and commands that were available at that version of libtpms. The default profile enables all currently available commands and algorithms. Neither one of these profiles allows any modifications by the user. The 'custom' profile is the only one that a user may modify and where the user may disable any commands and/or algorithms that can be disabled.</p>
<p>If a NULL pointer is given as a profile then the 'null' profile will be used and only commands and algorithms of libtpms v0.9 will be enabled. The state of such a TPM 2 instance will be readable by the current version of libtpms as well as later versions of libtpms and allow for downgrading libtpms to version 0.9 from a later version.</p>
<p>Profiles with the prefix 'default' enable as many algorithms and commands as possible. The 'default-v1' profile, introduced with libtpms v0.10, allows to run with libtpms v0.10 and later but will not allow to downgrade to earlier versions of libtpms, such as v0.9.</p>
<p>A profile is a JSON map in string format. It must contain the 'Name' field with the name of a known profile. It may contain a field 'Algorithms' that holds a comma-separated list of algorithms (verbs) to enable or the field 'Commands' that holds a comma-separated list of ranges of command codes to enable.</p>
<p>The following are examples of TPM 2 profiles:</p>

<pre>     {&quot;Name&quot;:&quot;default-v1&quot;}
     {
      &quot;Name&quot;:&quot;custom&quot;,
      &quot;Algorithms&quot;:&quot;rsa,rsa-min-size=1024,tdes-min-size=128,hmac,aes,\
                    aes-min-size=128,mgf1,keyedhash,xor,sha256,sha384,\
                    sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,ecdh,ecdaa,\
                    sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,kdf1-sp800-108,\
                    ecc,ecc-min-size=192,ecc-nist,ecc-nb,symcipher,camellia,\
                    camellia-min-size=128,cmac,ctr,ofb,cbc,cfb,ecb&quot;,
      &quot;StateFormatLevel&quot;:2
     }
</pre>
<p>The first profile selects the current default profile along with all commands and algorithms that are available. The second profile selects the <i>custom</i> profile but restricts the set of algorithms that the TPM 2 provides to those ones that are listed. Since 'sha1' and 'tdes' are missing in the list, it disables those algorithms. Note that the <i>custom</i> profile is the only profile that allows customizations of enabled Algorithms, Commands, and Attributes (not shown here).</p>
<p>Only a subset of the implemented algorithms can be disabled. To determine the list of algorithms that can be disabled, use the list of algorithms return by <i>TPMLIB_GetInfo(TPMLIB_INFO_RUNTIME_ALGORITHMS)</i> in the 'CanBeDisabled' field. Similarly, only a subset of the implemented commands can be disabled and <i>TPMLIB_GetInfo(TPMLIB_INFO_RUNTIME_COMMANDS)</i> can be used to determine the list of 'CanBeDisabled' commands. No attributes are enabled by default, so all of them can be disabled. To see which attributes are implemented and can be enabled, use <i>TPMLIB_GetInfo(TPMLIB_INFO_RUNTIME_ATTRIBUTES)</i>.</p>
<p>Since it is possible to disable algorithms that are mandatory for the PC Client TPM 2, one can create a TPM 2 instance that will cause applications to fail. Therefore, it is necessary to carefully select which algorithms to disable following the requirements of applications that will be used. At the same time the choice of enabled commands is important so that algorithms that are enabled can actually be used with the set of enabled commands and applications do not fail unexpectedly because of disabled commands. Therefore, determining the list of algorithms and commands to enable and disable is left to the user.</p> <h2>StateFormatLevel</h2>
<p>The <i>StateFormatLevel</i> field exists in each profile carried by the state of a TPM 2. The <i>StateFormatLevel</i> is an integer that is increased whenever new TPM 2 commands or algorithms are enabled for profiles. The effect of this parameter is that a profile with <i>StateFormatLevel</i> 'n' will not be accepted by a libtpms version that does not at least implement <i>StateFormatLevel</i> 'n'. This prevents applications that may have used any newly enabled algorithms or commands from failing because they try to use them again with a TPM 2 from a libtpms version that does not support them.</p>
<p>When the above is applied to a virtual machine environment then this means that migrating the state of a TPM 2 is only possible to a libtpms version that implements at least the same StateFormatLevel. Therefore, care must be taken which profile is chosen so that the profile's StateFormatLevel does not become the obstacle for migrating the TPM state between different versions of libtpms. This in turn means that in an environment where older libtpms versions exist, which may be a target for migration, then the oldest libtpms version's supported profile should be chosen. If libtpms v0.9 exists then this should be the 'null' profile, for libtpms v0.10 this can be the the 'default-v1' profile.</p>
<p>The following lists the meaning of <i>StateFormatLevel</i>s:</p>
<dl> 
<dt>1: (since v0.10)</dt> 
<dd>This <i>StateFormatLevel</i> is reserved for the null profile. Only algorithms and commands supported by libtpms v0.9 are enabled. To remain compatible with libtpms v0.9 state format, the null profile will not be written as part of the state.</dd> 
<dt>2: (since v0.10)</dt> 
<dd>This <i>StateFormatLevel</i> enabled the writing of the profile as part of the state.</dd> 
<dt>3: (since v0.10)</dt> 
<dd>This <i>StateFormatLevel</i> enabled the TPM 2 commands ECC_Encrypt (0x199) and ECC_Decrypt (0x19a).</dd> 
<dt>4: (since v0.10)</dt> 
<dd>This <i>StateFormatLevel</i>:</dd>
</dl> <ul> <li>enabled Camellia-192 and AES-192.</li> <li>enabled setting of TPM 2-internal session attribute flag isNameHashDefined that was added; it <i>may</i> slightly change behavior of sessions when for example used by default-v1 profile compared to the null profile (libtpms v0.9).</li>
</ul> 
<dl> 
<dt>5: (since v0.10)</dt> 
<dd>This <i>StateFormatLevel</i> enabled the TPM 2 commands PolicyCapability (0x19b) and PolicyParameters (0x19c).</dd> 
<dt>6: (since v0.10)</dt> 
<dd>This <i>StateFormatLevel</i> made some internal changes to the marshalling and unmarshalling code of an OBJECT. Only RSA key OBJECTS have the private exponent field marshalled and the hierarchy field is also always marshalled now. RSA key OBJECTs may be 4 bytes bigger while others are smaller now.</dd> 
<dt>7: (since v0.10)</dt> 
<dd>This <i>StateFormatLevel</i> enabled the following profile attributes:</dd>
</dl> <ul> <li>no-unpadded-encryption</li> <li>no-sha1-signing</li> <li>no-sha1-verification</li> <li>no-sha1-hmac-creation</li> <li>no-sha1-hmac-verification</li> <li>no-sha1-hmac</li> <li>fips-host</li> <li>drbg-continous-test</li> <li>pct</li> <li>no-ecc-key-derivation</li>
</ul> 
<p>A user may specify the <i>StateFormatLevel</i> when using the <i>custom</i> profile. In this case the given <i>StateFormatLevel</i> serves as the maximum <i>StateFormatLevel</i> that the given algorithms and commands may require (e.g., '2' would not allow to enable the command ECC_Encrypt, which requires '3') or allows to enable key sizes, such as AES-192, when for example <i>StateFormatLevel</i> '4' is given. If <i>StateFormatLevel</i> '3' is given then AES-192 will not be enabled.</p> <h2>Attributes</h2>
<p>A profile may have the <i>Attributes</i> key which is similar to <i>Algorithms</i> or <i>Commands</i>. The following is a list of supported verbs:</p>
<dl> 
<dt><b>no-unpadded-encryption</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Prevents unpadded (raw) RSA encryption and decryption</dd>
</dl> 
<dl> 
<dt><b>no-sha1-signing</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Prevents signature generation with a SHA1 with RSA and ECC algorithms</dd>
</dl> 
<dl> 
<dt><b>no-sha1-verification</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Prevents signature verification with a SHA1 digest with RSA and ECC algorithms</dd>
</dl> 
<dl> 
<dt><b>no-sha1-hmac-creation</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Prevents creation of an HMAC using SHA1</dd>
</dl> 
<dl> 
<dt><b>no-sha1-hmac-verification</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Prevents verification of an HMAC using SHA1</dd>
</dl> 
<dl> 
<dt><b>no-sha1-hmac</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Prevents creation and verification of an HMAC using SHA1</dd>
</dl> 
<dl> 
<dt><b>fips-host</b>: (since v0.10)</dt> 

</dl> <ul> <li>Prevents unpadded (raw) RSA encryption and decryption</li> <li>Prevents signature generation with a SHA1 with RSA and ECC algorithms</li> <li>Prevents signature verification with a SHA1 digest with RSA and ECC algorithms</li>
</ul> <p>By adding this verb to the <i>Attributes</i> a TPM 2 can be run on a FIPS-enabled host where the OpenSSL crypto library may restrict crypto algorithms as shown above (reference is RHEL 9.4+, but varies by distro). Note that usage of this verb does not make a TPM 2 instance compliant with FIPS-140. Also see the section on 'FIPS mode on the host'.</p> <dl> 
<dt><b>drbg-continous-test</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Turns on continuous testing of the DRBG</dd>
</dl> 
<dl> 
<dt><b>pct</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Turns on pairwise consistency test (pct) for RSA keys and EC signing keys</dd>
</dl> 
<dl> 
<dt><b>no-ecc-key-derivation</b>: (since v0.10)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Prevent ECC key derivation</dd>
</dl>  <h2>FIPS mode on the host</h2>
<p>If FIPS mode is enabled on a host (reference is RHEL 9.4+) then the OpenSSL crypto library will not be able to use certain algorithms. In this case the following list of verbs should be omitted from a profile to avoid either selftest failures or having to disable FIPS mode in the OpenSSL instance.</p>
<ul> <li>camellia, camellia-min-size</li> <li>tdes, tdes-min-size</li> <li>rsaes</li> <li>ecc-nist-p192</li> <li>ecc-bn, ecc-bn-p256, ecc-bn-p638</li> <li>ecc-sm2-p256</li>
</ul>
<p>A profile should contain the following verbs for minimum key sizes:</p>
<ul> <li>rsa-min-size=2048</li> <li>ecc-min-size=224</li>
</ul> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>A failure occurred. This may be due to a badly formatted JSON profile, a missing field in the JSON profile, an unknown verb in the JSON profile, or an out of memory error. The log file may show the reason for the failure. <p>A TPM 1.2 cannot have a profile applied and will always respond with this error code.</p> </dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>EXAMPLE</h2>
<pre> #include &lt;stdio.h&gt;
 #include &lt;libtpms/tpm_types.h&gt;
 #include &lt;libtpms/tpm_library.h&gt;
 #include &lt;libtpms/tpm_error.h&gt;
 int main(void) {
     TPM_RESULT res;
     unsigned char *respbuffer = NULL;
     uint32_t resp_size = 0;
     uint32_t respbufsize = 0;
     unsigned char *command;
     uint32_t command_size;
     [...]
     if (TPMLIB_ChooseTPMVersion(TPMLIB_TPM_VERSION_2) != TPM_SUCCESS) {
         fprintf(stderr, &quot;Could not choose a TPM 2.\n&quot;);
         return 1;
     }
     if (TPMLIB_SetProfile(NULL) != TPM_SUCCESS) {
         fprintf(stderr, &quot;Could not set the profile.\n&quot;);
         return 1;
     }
     if (TPMLIB_MainInit() != TPM_SUCCESS) {
         fprintf(stderr, &quot;Could not start the TPM.\n&quot;);
         return 1;
     }
     [...]
     /* build TPM command */
     [...]
     res = TPMLIB_Process(&amp;respbuffer, &amp;resp_size,
                          &amp;respbufsize,
                          command, command_size);
     [...]
     TPMLIB_Terminate();
     return 0;
 }
</pre> <h2>SEE ALSO</h2>
<p><b>TPMLIB_ChooseTPMVersion</b>, <b>TPMLIB_RegisterCallbacks</b>(3), <b>TPMLIB_GetInfo</b>(3)</p>
