---
title: "fapi-config(5)"
name: "fapi-config"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapi-config/"
description: "fapi-config – FAPI configuration file"
---

<h2>SEE ALSO</h2>
<p><b>fapi-profile</b>(5)</p> <h2>DESCRIPTION</h2>
<p><small><b>FAPI configuration file</b></small></p>
<p>The FAPI parameters which can be adjusted via the configuration file are;</p>
<dl> 
<dt>•</dt> 
<dd>profile_name: Name of the default cryptographic profile chosen from the profile_dir directory.</dd> 
<dt>•</dt> 
<dd>profile_dir: Directory that contains all cryptographic profiles known to FAPI.</dd> 
<dt>•</dt> 
<dd>user_dir: The directory where user objects are stored.</dd> 
<dt>•</dt> 
<dd>system_dir: The directory where system objects, policies, and imported objects are stored.</dd> 
<dt>•</dt> 
<dd>tcti: The TCTI interface which will be used.</dd> 
<dt>•</dt> 
<dd>system_pcrs: The PCR registers which are used by the system.</dd> 
<dt>•</dt> 
<dd>log_dir: The directory for the event log.</dd> 
<dt>•</dt> 
<dd>ek_cert_less: A switch to disable certificate verification (optional).</dd> 
<dt>•</dt> 
<dd>ek_fingerprint: The fingerprint of the endorsement key (optional).</dd>
</dl>
<p>If not otherwise specified during TSS installation, the default location for the exemplary profiles is /etc/tpm2-tss/profiles/ and /etc/tpm2-tss/ for the FAPI configuration file. The environment variable TSS2_FAPICONF can be used to set an alternative pathname for the FAPI configuration file. If the system measurement files (IMA and bios) do not exist /dev/null will be used for firmware_log_file and ima_log_file.</p>
 <h2>EXAMPLES</h2>
<p>The FAPI configuration file is JSON encoded:</p>
<dl> 
 
<dd> <pre>{
     &quot;profile_name&quot;: &quot;P_ECCP256SHA256&quot;,
     &quot;profile_dir&quot;: &quot;/etc/tpm2-tss/fapi-profiles/&quot;,
     &quot;user_dir&quot;: &quot;~/.local/share/tpm2-tss/user/keystore/&quot;,
     &quot;system_dir&quot;: &quot;/home/myhome/keystore/system/keystore&quot;,
     &quot;tcti&quot;: &quot;&quot;,
     &quot;system_pcrs&quot; : [0, 1, 2, 3, 4, 5, 6, 7],
     &quot;log_dir&quot; : &quot;/home/myhome/eventlog/&quot;,
     &quot;firmware_log_file&quot; : &quot;/sys/kernel/security/tpm0/binary_bios_measurements&quot;,
      &quot;ima_log_file&quot; : &quot;/sys/kernel/security/ima/binary_runtime_measurements&quot;
}
    </pre> </dd>
</dl>
<p>For this example the default TCTI of the system will be used. The certificates for the stored endorsement keys will be checked. If the certificate checking is not needed the option:</p>
<p>&quot;ek_cert_less&quot;: &quot;yes&quot; can be added to the config file. Alternative to the standard certificate checking a fingerprint (hash of the public key) for the stored endorsement key can be defined in the config file:</p>
<p>&quot;ek_fingerprint&quot;:  {     &quot;hashAlg&quot; : &quot;sha256&quot;,     &quot;digest&quot; : &quot;9e56...214d&quot;     }</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
