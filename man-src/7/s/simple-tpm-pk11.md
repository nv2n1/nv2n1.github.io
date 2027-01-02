---
title: "simple-tpm-pk11(7)"
name: "simple-tpm-pk11"
section: "7"
letter: "s"
url: "/docs/linux/man/7-simple-tpm-pk11/"
description: "simple-tpm-pk11 – Simple PKCS11 provider for TPM chips"
---

<p>simple-tpm-pk11 – Simple PKCS11 provider for TPM chips</p> <h2>DESCRIPTION</h2>
<p><i>simple-tpm-pk11</i> Is a PKCS11 provider for TPM chips. Its primary purpose is to protect SSH client keys so that they can’t be copied or stolen if the machine they’re on gets compromised.</p> <h2>OPTIONS</h2>
<p>Since PKCS11 modules are .so files loaded by other binaries, they don’t take command line options. Instead <i>simple-tpm-pk11</i> options can be set up environment variables.</p>
<dl> 
<dt><b>SIMPLE_TPM_PK11_DEBUG</b></dt> 
<dd>If set, enables debug level logging.</dd> 
<dt><b>SIMPLE_TPM_PK11_CONFIG</b>=/path/to/config</dt> 
<dd>Override default config location. Default is ~/.simple-tpm-pk11/config.</dd> 
<dt><b>SIMPLE_TPM_PK11_LOG_STDERR</b></dt> 
<dd>If set, copies all log output to STDERR.  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>Configuration options are of the key/value variety, with comments lines starting with &quot;#&quot;.</p>
<dl> 
<dt>key <i>key file</i></dt> 
<dd>Full path to key file, or relative to ~/.simple-tpm-pk11. This the only required configuration option.</dd> 
<dt>debug</dt> 
<dd>Enable debug level logging.</dd> 
<dt>srk_pin <i>PIN</i></dt> 
<dd>Set SRK PIN. Default is the Well Known Secret (20 nulls).</dd> 
<dt>key_pin <i>PIN</i></dt> 
<dd>Set key PIN.</dd> 
<dt>log <i>log file</i></dt> 
<dd>Full path to log file, or relative to ~/.simple-tpm-pk11.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre># Load key from ~/.simple-tpm-pk11/my.key.
key my.key</pre>
<pre># Load key from /keys/foo/my.key, and the empty string as SRK PIN.
key /keys/foo/my.key
srk_pin</pre><h2>TPM-TROUBLESHOOTING</h2>
<p>TODO.</p> <h2>DIAGNOSTICS</h2>
<p>Most errors will probably be related to interacting with the TPM chip. Resetting the TPM chip and taking ownership should take care of most of them. See the <i>TPM-TROUBLESHOOTING</i> section.</p> <h2>BUGS</h2>
<p>The password is read from stdin without turning off echo. It should be read from the terminal without echo.</p> <h2>SEE ALSO</h2>
<p><b>stpm-keygen(1)</b>, <b>stpm-sign(1)</b></p> <h2>AUTHOR</h2>
<p>Simple-TPM-PK11 was written By Thomas Habets &lt;habets@google.com&gt; / &lt;thomas@habets.se&gt;.</p>
<p>git clone https://github.com/ThomasHabets/simple-tpm-pk11.git</p>
