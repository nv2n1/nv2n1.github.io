---
title: "swtpm_setup(8)"
name: "swtpm_setup"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swtpm_setup/"
description: "swtpm_setup – Swtpm tool to simulate the manufacturing of a TPM 1.2 or 2.0"
---

<p>swtpm_setup – Swtpm tool to simulate the manufacturing of a TPM 1.2 or 2.0</p> <h2>SYNOPSIS</h2>
<pre><code>swtpm_setup [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>swtpm_setup</b> is a tool that prepares the initial state for a libtpms-based TPM.</p>
<p>The following options are supported:</p>
<dl> 
<dt><b>--runas &lt;userid</b>&gt;</dt> 
<dd>Use this userid to run swtpm_setup as. Only 'root' can use this option.</dd> 
<dt><b>--config &lt;file</b>&gt;</dt> 
<dd>Path to configuration file containing the tool to use for creating certificates; see also <b>swtpm_setup.conf</b> <p>If this parameter is not provided, the default configuration file will be used. The search order for the default configuration file is as follows. If the environment variable XDG_CONFIG_HOME is set, ${XDG_CONFIG_HOME}/swtpm_setup.conf will be used if available, otherwise if the environment variable HOME is set, ${HOME}/.config/swtpm_setup.conf will be used if available. If none of the previous ones are available, /etc/swtpm_setup.conf will be used.</p> </dd> 
<dt><b>--tpm-state &lt;dir</b>&gt; or <b>--tpmstate &lt;dir</b>&gt;</dt> 
<dd>Path where the TPM's state will be written to; this is a mandatory argument. Prefix with dir:// to use directory backend, or file:// to use linear file.</dd> 
<dt><b>--tpm &lt;path to executable</b>&gt;</dt> 
<dd>Path to the TPM executable; this is an optional argument and by default the swtpm executable found in the PATH will be used.</dd> 
<dt><b>--tpm2</b></dt> 
<dd>Do setup on a TPM 2; by default a TPM 1.2 is setup.</dd> 
<dt><b>--createek</b></dt> 
<dd>Create an endorsement key (EK).</dd> 
<dt><b>--allow-signing</b></dt> 
<dd>Create an EK that can sign. This option requires --tpm2. <p>This option will create a non-standard EK. When re-creating the EK, TPM 2 tools have to use the EK Template that is written at an NV index corresponding to the created EK (e.g., NV index 0x01c00004 for RS 2048 EK). Otherwise the tool-created EK will not correspond to the actual key being used or the modulus shown in the EK certificate.</p> <p>Note that the TCG specification &quot;EK Credential Profile For TPM Family 2.0; Level 0&quot; suggests in its section on &quot;EK Usage&quot; that &quot;the Endorsement Key can be a created as a decryption or signing key.&quot; However, some platforms will not accept an EK as a signing key, or as a signing and encryption key, and therefore this option should be used very carefully.</p> </dd> 
<dt><b>--decryption</b></dt> 
<dd>Create an EK that can be used for key encipherment. This is the default unless --allow-signing is passed. This option requires --tpm2.</dd> 
<dt><b>--ecc</b></dt> 
<dd>Create elliptic curve crypto (ECC) keys; by default RSA keys are generated.</dd> 
<dt><b>--take-ownership</b></dt> 
<dd>Take ownership; this option implies --createek. This option is only available for TPM 1.2.</dd> 
<dt><b>--ownerpass &lt;password</b>&gt;</dt> 
<dd>Provide custom owner password; default is 'ooo'. This option is only available for TPM 1.2.</dd> 
<dt><b>--owner-well-known</b></dt> 
<dd>Use a password of all zeros (20 bytes of zeros) as the owner password. This option is only available for TPM 1.2.</dd> 
<dt><b>--srkpass &lt;password</b>&gt;</dt> 
<dd>Provide custom SRK password; default is 'sss'. This option is only available for TPM 1.2.</dd> 
<dt><b>--srk-well-known</b></dt> 
<dd>Use a password of all zeros (20 bytes of zeros) as the SRK password. This option is only available for TPM 1.2.</dd> 
<dt><b>--create-ek-cert</b></dt> 
<dd>Create an EK certificate; this implies --createek.</dd> 
<dt><b>--create-platform-cert</b></dt> 
<dd>Create a platform certificate; this implies --create-ek-cert.</dd> 
<dt><b>--lock-nvram</b></dt> 
<dd>Lock NVRAM access to all NVRAM locations that were written to.</dd> 
<dt><b>--display</b></dt> 
<dd>At the end display as much info as possible about the configuration of the TPM.</dd> 
<dt><b>--logfile &lt;logfile</b>&gt;</dt> 
<dd>The logfile to log to. By default logging goes to stdout and stderr.</dd> 
<dt><b>--keyfile &lt;keyfile</b>&gt;</dt> 
<dd>The key file contains an ASCII hex key consisting of 32 hex digits with an optional leading '0x'. This is the key to be used by the TPM emulator for encrypting the state of the TPM.</dd> 
<dt><b>--keyfile-fd &lt;file descriptor</b>&gt;</dt> 
<dd>Like <b>--keyfile</b> but the key will be read from the file descriptor.</dd> 
<dt><b>--pwdfile &lt;passphrase file</b>&gt;</dt> 
<dd>The passphrase file contains a passphrase from which the TPM emulator will derive the encryption key from and use the key for encrypting the TPM state.</dd> 
<dt><b>--pwdfile-fd &lt;file descriptor</b>&gt;</dt> 
<dd>Like <b>--pwdfile</b> but the passphrase will be read from the file descriptor.</dd> 
<dt><b>--ciper &lt;cipher</b>&gt;</dt> 
<dd>The cipher may be either aes-cbc or aes-128-cbc for 128 bit AES encryption, or aes-256-cbc for 256 bit AES encryption. The same cipher must be used on the <i>swtpm</i> command line later on.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite existing TPM state. All previous state will be erased. If this option is not given and an existing state file is found, an error code is returned.</dd> 
<dt><b>--not-overwrite</b></dt> 
<dd>Do not overwrite existing TPM state. If existing TPM state is found, the program ends without an error.</dd> 
<dt><b>--vmid &lt;VM ID</b>&gt;</dt> 
<dd>Optional VM ID that can be used to keep track of certificates issued for VMs (or containers). This parameter will be passed through to the tool used for creating the certificates and may be required by that tool.</dd> 
<dt><b>--pcr-banks &lt;PCR banks</b>&gt;</dt> 
<dd>Optional comma-separated list of PCR banks to activate. Providing '-' allows a user to skip the selection and activates all PCR banks. If this option is not provided, the <i>swtpm_setup.conf</i> configuration file will be consulted for the active_pcr_banks entry. If no such entry is found then the default set of PCR banks will be activated. The default set of PCR banks can be determined using the <i>--help</i> option.</dd> 
<dt><b>--swtpm_ioctl &lt;executable</b>&gt;</dt> 
<dd>Pass the path to the swtpm_ioctl executable. By default the swtpm_ioctl in the PATH is used.</dd> 
<dt><b>--tcsd-system-ps-file &lt;file</b>&gt;</dt> 
<dd>This option is deprecated and has no effect (since v0.4).</dd> 
<dt><b>--rsa-keysize &lt;keysize</b>&gt; (since v0.4)</dt> 
<dd>This option allows to pass the size of a TPM 2 RSA EK key, such as 2048 or 3072. The supported keysizes for a TPM 2 can be queried for using the <i>--print-capabilities</i> option. The default size is 2048 bits for both TPM 1.2 and TPM 2. If 'max' is passed, the largest possible key size is used.</dd> 
<dt><b>--reconfigure</b> (since v0.7)</dt> 
<dd>This option allows the reconfiguration of the active PCR banks of a TPM 2 using the <i>--pcr-banks</i> option.</dd> 
<dt><b>--profile &lt;json-profile</b>&gt; (since v0.10)</dt> 
<dd>Configure a TPM 2 with the given profile. Example profiles look like this:  <pre>    {&quot;Name&quot;: &quot;null&quot;}
    {&quot;Name&quot;: &quot;default-v1&quot;}
    {
     &quot;Name&quot;: &quot;custom&quot;,
     &quot;Algorithms&quot;:&quot;rsa,rsa-min-size=1024,tdes-min-size=128,hmac,aes,\
                   aes-min-size=128,mgf1,keyedhash,xor,sha256,sha384,\
                   sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,ecdh,ecdaa,\
                   sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,kdf1-sp800-108,\
                   ecc,ecc-min-size=192,ecc-nist,ecc-bn,symcipher,camellia,\
                   camellia-min-size=128,cmac,ctr,ofb,cbc,cfb,ecb&quot;
    }
    </pre> <p>The JSON profile must contain the 'name' field with a name of a profile supported by libtpms. Only the 'custom' profile, or profiles whose name starts with 'custom:', are modifiable and may contain Algorithms, Commands, or Attributes fields with user selections. Unknown fields in the JSON profile will be ignored. For further information see the swtpm man page.</p> </dd> 
<dt><b>--profile-name &lt;profile filename| built-in profile name</b> (since v0.10)</dt> 
<dd>Configure a TPM 2 with a profile loaded from either one of the following locations in the shown order, unless qualified by a prefix:</dd>
</dl> <ul> <li>local profiles dir specified in swtpm_setup.conf as 'local_profiles_dir'; to force loading the profile from this directory, prefix the name with 'local:'</li> <li>distro profile dir, which is typically /usr/share/swtpm/profiles; to force loading the profile from this directory prefix the name with 'distro:'</li> <li>instantiate a libtpms built-in profile; to force a built-in profile prefix the name with 'builtin:'</li>
</ul> <p>All profiles loaded from the above mentioned directories require that the file is available under the given name with '.json' appended.</p>
<p>Use the <i>--print-profiles</i> and <i>--tpm2</i> options to display all available profiles.</p> <dl> 
<dt><b>--profile-file &lt;file</b>&gt; (since v0.10)</dt> 
<dd>Configure a TPM 2 with a profile from a file.</dd> 
<dt><b>--profile-file-fd &lt;fd</b>&gt; (since v0.10)</dt> 
<dd>Configure a TPM 2 with a profile read from a file descriptor.</dd> 
<dt><b>--profile-remove-disabled check|fips-host</b> (since v0.10)</dt> 
<dd>When this option is passed then swtpm will remove algorithms from the given profile that OpenSSL cannot use when FIPS mode is enabled on the host. If the <i>check</i> parameter is given then algorithms are tested before they are removed while the <i>fips-host</i> parameter forces the removal of all potentially disabled algorithms without testing them. <p>This option only works if the 'custom' profile is referenced by passing <i>--profile '{&quot;Name&quot;:&quot;custom:test&quot;}'</i> for example.</p> <p>This option passes the <i>remove-disable</i> option parameter as part of the <i>--profile</i> option to swtpm. For further information see the man page for <i>swtpm</i>.</p> </dd> 
<dt><b>--print-profiles</b> (since v0.10)</dt> 
<dd>Print all profiles found in the local and disto profiles directories and display the built-in ones. All profiles stored in files must have the .json extension. The names in the displayed JSON will show the name under which these profiles can be loaded with the <i>--profile-name</i> option, i.e., they will show their filename without the .json extension. Therefore, a profile with filename myprofile.json will show the <i>Name</i> 'myprofile'. The author of the profile may want to set the <i>Name</i> in the profile's JSON to 'custom:myprofile'.</dd> 
<dt><b>--print-capabilities</b> (since v0.2)</dt> 
<dd>Print capabilities that were added to swtpm_setup after version 0.1. The output may contain the following:  <pre>    {
      &quot;type&quot;: &quot;swtpm_setup&quot;,
      &quot;features&quot;: [
        &quot;tpm-1.2&quot;,
        &quot;tpm-2.0&quot;,
        &quot;cmdarg-keyfile-fd&quot;,
        &quot;cmdarg-pwdfile-fd&quot;,
        &quot;tpm12-not-need-root&quot;,
        &quot;cmdarg-write-ek-cert-files&quot;,
        &quot;cmdarg-create-config-files&quot;,
        &quot;cmdarg-reconfigure-pcr-banks&quot;,
        &quot;tpm2-rsa-keysize-2048&quot;,
        &quot;tpm2-rsa-keysize-3072&quot;,
        &quot;cmdarg-profile&quot;,
        &quot;cmdarg-profile-remove-disabled&quot;
      ],
      &quot;version&quot;: &quot;0.7.0&quot;
    }
    </pre> <p>The version field is available since v0.7.</p> <p>The meaning of the feature verbs is as follows:</p> </dd>
</dl> <dl> 
<dt><b>cmdarg-key-fd</b> (since v0.2)</dt> 
<dd>The <i>--keyfile-fd</i> option is supported.</dd> 
<dt><b>cmdarg-pwd-fd</b> (since v0.2)</dt> 
<dd>The <i>--pwdfile-fd</i> option is supported.</dd> 
<dt><b>cmdarg-write-ek-cert-files</b> (since v0.7)</dt> 
<dd>The <i>--write-ek-cert-files</i> option is supported.</dd> 
<dt><b>cmdarg-create-config-files</b> (since v0.7)</dt> 
<dd>The <i>--create-config-files</i> option is supported.</dd> 
<dt><b>cmdarg-reconfigure-pcr-banks</b> (since v0.7)</dt> 
<dd>The <i>--reconfigure</i> option is supported and allows the reconfiguration of the active PCR banks.</dd> 
<dt><b>tpm2-rsa-keysize-2048, ...</b> (since v0.4)</dt> 
<dd>The shown RSA key sizes are supported for a TPM 2's EK key. If none of the tpm2-rsa-keysize verbs is shown then only RSA 2048 bit keys are supported.</dd> 
<dt><b>tpm12-not-need-root</b> (since v0.4)</dt> 
<dd>This option implies that any user can setup a TPM 1.2. Previously only root or the 'tss' user, depending on configuration and availability of this account, could do that.</dd> 
<dt><b>tpm-1.2</b> (since v0.7)</dt> 
<dd>TPM 1.2 setup is supported (libtpms is compiled with TPM 1.2 support).</dd> 
<dt><b>tpm-2.0</b> (since v0.7)</dt> 
<dd>TPM 2 setup is supported (libtpms is compiled with TPM 2 support).</dd> 
<dt><b>cmdarg-profile</b> (since v0.10)</dt> 
<dd>The <i>--profile</i>, <i>profile-file</i>, and <i>--profile-file-fd</i> options are supported.</dd> 
<dt><b>cmdarg-profile-remove-disabled</b> (since v0.10)</dt> 
<dd>The <i>--profile-remove-disabled</i> option is supported.</dd>
</dl> 
<dl> 
<dt><b>--write-ek-cert-files &lt;directory</b>&gt; (since v0.7)</dt> 
<dd>This option causes endorsement key (EK) files to be written into the provided directory. The files contain the DER-formatted EKs that were written into the NVRAM locations of the TPM 1.2 or TPM 2. The EK files have the filename pattern of ek-&lt;key type&gt;.crt. Example for filenames are ek-rsa2048.crt, ek-rsa3072.crt, and ek-secp384r1.crt. <p>The keys that are written for a TPM 2 may change over time as the default strength of the EK keys changes. This means that one should look for all files with the above filename pattern when looking for the EKs.</p> </dd> 
<dt><b>--create-config-files [[overwrite][,root][,skip-if-exist]]</b> (since v0.7)</dt> 
<dd>This option allows a user to create configuration files for swtpm_setup and swtpm-localca under the $XDG_CONFIG_HOME or $HOME/.config directories. <p>The configuration files will not be created if any one of them already exists and in this case the program will report the first file it finds and exit with an error code.</p> <p>The meaning of the options is as follows:</p> </dd>
</dl> <dl> 
<dt><b>overwrite</b></dt> 
<dd>Overwrite any existing configuration files.</dd> 
<dt><b>root</b></dt> 
<dd>Create the configuration files even under the root account. These configuration files may then shadow any other existing configuration files, such as /etc/swtpm-localca.conf for example.</dd> 
<dt><b>skip-if-exist</b></dt> 
<dd>Do nothing if any one of the configuration files that would be created already exists. The program will exit without error code.</dd>
</dl> <p>Note: The case when a user is part of the group that is allowed to access the default configuration files' paths is currently not handled. On many systems this may be the case when a user is part of the 'tss' group. In this case it is recommended that the user replace the swtpm-localca.conf created with this command with a symbolic link to /etc/swtpm-localca.conf.</p> <dl> 
<dt><b>--help, -h</b></dt> 
<dd>Display the help screen</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>To simulate manufacturing of a TPM, one would typically run the following command:</p>

<pre>  #&gt; sudo swtpm_setup --tpmstate /tmp/mytpm1/ \
      --create-ek-cert --create-platform-cert --lock-nvram
</pre>
<p>Note: since v0.4 TPM 1.2 setup does not require root rights anymore.</p>
<p>Any user can also simulate the manufacturing of a TPM using the swtpm_localca utility. The following example assumes that the user has set the environment variable XDG_CONFIG_HOME as follows (using bash for example):</p>

<pre>    export XDG_CONFIG_HOME=~/.config
</pre>
<p>Note: The XDG_CONFIG_HOME variable is part of the XDG Base Directory Specification.</p>
<p>The following configuration files need to be created:</p>
<p>~/.config/swtpm_setup.conf:</p>

<pre>    # Program invoked for creating certificates
    create_certs_tool= /usr/share/swtpm/swtpm-localca
    create_certs_tool_config = ${XDG_CONFIG_HOME}/swtpm-localca.conf
    create_certs_tool_options = ${XDG_CONFIG_HOME}/swtpm-localca.options
</pre>
<p>~/.config/swtpm-localca.conf:</p>

<pre>    statedir = ${XDG_CONFIG_HOME}/var/lib/swtpm-localca
    signingkey = ${XDG_CONFIG_HOME}/var/lib/swtpm-localca/signkey.pem
    issuercert = ${XDG_CONFIG_HOME}/var/lib/swtpm-localca/issuercert.pem
    certserial = ${XDG_CONFIG_HOME}/var/lib/swtpm-localca/certserial
</pre>
<p>~/.config/swtpm-localca.options:</p>

<pre>    --platform-manufacturer Fedora
    --platform-version 2.12
    --platform-model QEMU
</pre>
<p>Note: The tool swtpm-create-user-config-files can be used to create such files (with different content):</p>

<pre>  #&gt; /usr/share/swtpm/swtpm-create-user-config-files
  Writing /home/stefanb/.config/swtpm_setup.conf.
  Writing /home/stefanb/.config/swtpm-localca.conf.
  Writing /home/stefanb/.config/swtpm-localca.options.
</pre>
<p>The following commands now create a TPM 2 with an EK and platform certificate. The state of the TPM 2 will be stored in the directory ${XDG_CONFIG_HOME}/mytpm1.</p>

<pre>  #&gt; mkdir -p ${XDG_CONFIG_HOME}/mytpm1
  #&gt; swtpm_setup --tpm2 --tpmstate ${XDG_CONFIG_HOME}/mytpm1 \
      --create-ek-cert --create-platform-cert --lock-nvram
</pre> <h2>SEE ALSO</h2>
<p><b>swtpm_setup.conf</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Stefan Berger &lt;stefanb@linux.ibm.com&gt;</p>
