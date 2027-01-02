---
title: "swtpm_setup.conf(5)"
name: "swtpm_setup-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swtpm_setup-conf/"
description: "swtpm_setup.conf – Configuration file for swtpm_setup"
---

<p>swtpm_setup.conf – Configuration file for swtpm_setup</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/swtpm_setup.conf</i> contains configuration information for swtpm_setup. It must only contain one configuration keyword per line, followed by an equals sign (=) and then followed by appropriate configuration information. A comment at the end of the line may be introduced by a hash (#) sign.</p>
<p>Users may write their own configuration into <i>${XDG_CONFIG_HOME}/swtpm_setup.conf</i> or if XDG_CONFIG_HOME is not set it may be in <i>${HOME}/.config/swtpm_setup.conf</i>.</p>
<p>The following keywords are recognized:</p>
<dl> 
<dt><b>create_certs_tool</b></dt> 
<dd>This keyword is to be followed by the name of an executable or executable script used for creating various TPM certificates. The tool will be called with the following options</dd>
</dl> <dl> 
<dt><b>--type type</b></dt> 
<dd>This parameter indicates the type of certificate to create. The type parameter may be one of the following: <i>ek</i>, or <i>platform</i></dd> 
<dt><b>--dir dir</b></dt> 
<dd>This parameter indicates the directory into which the certificate is to be stored. It is expected that the EK certificate is stored in this directory under the name ek.cert and the platform certificate under the name platform.cert.</dd> 
<dt><b>--ek ek</b></dt> 
<dd>This parameter indicates the modulus of the public key of the endorsement key (EK). The public key is provided as a sequence of ASCII hex digits.</dd> 
<dt><b>--vmid ID</b></dt> 
<dd>This parameter indicates the ID of the VM for which to create the certificate.</dd> 
<dt><b>--logfile &lt;logfile</b>&gt;</dt> 
<dd>The log file to log output to; by default logging goes to stdout and stderr on the console.</dd> 
<dt><b>--configfile &lt;configuration file</b>&gt;</dt> 
<dd>The configuration file to use. This file typically contains configuration information for the invoked program. If omitted, the program must use its default configuration file.</dd> 
<dt><b>--optsfile &lt;options file</b>&gt;</dt> 
<dd>The options file to use. This file typically contains options that the invoked program uses. If omitted, the program must use its default options file.</dd> 
<dt><b>--tpm-spec-family &lt;family</b>&gt;, <b>--tpm-spec-level &lt;level</b>&gt;, <b>--tpm-spec-revision &lt;revision</b>&gt;</dt> 
<dd>These 3 options describe the TPM specification that was followed for the implementation of the TPM and will be part of the EK certificate.</dd> 
<dt><b>--tpm2</b></dt> 
<dd>This option is passed in case a TPM 2 compliant certificate needs to be created.</dd>
</dl> 
<dl> 
<dt><b>create_certs_tool_config</b></dt> 
<dd>This keyword is to be followed by the name of a configuration file that will be passed to the invoked program using the --configfile option described above. If omitted, the invoked program will use the default configuration file.</dd> 
<dt><b>create_certs_tool_options</b></dt> 
<dd>This keyword is to be followed by the name of an options file that will be passed to the invoked program using the --optsfile option described above. If omitted, the invoked program will use the default options file.</dd> 
<dt><b>active_pcr_banks</b> (since v0.7)</dt> 
<dd>This keyword is to be followed by a comma-separated list of names of PCR banks. The list must not contain any spaces. Valid PCR bank names are sha1, sha256, sha384, and sha512.</dd> 
<dt><b>rsa_keysize</b> (since v0.10)</dt> 
<dd>This keyword allows to specify the default RSA keysize to be used if it is not provided with a command line option to swtpm_setup. Any value that can be passed to swtpm_setup is also valid here, such as 2048, or 'max'. The supported key sizes depend on the version of libtpms.</dd> 
<dt><b>profile</b> (since v0.10)</dt> 
<dd>This keyword allows to specify either the name of a profile or a JSON map describing the profile, such as 'profile = {&quot;Name&quot;: &quot;default-v1&quot;}'. Please also refer to the description of the <i>--profile</i> option for swtpm_setup.</dd> 
<dt><b>profile_file</b> (since v0.10)</dt> 
<dd>This keyword allows to specify a default profile file.</dd> 
<dt><b>local_profiles_dir</b> (since v0.10)</dt> 
<dd>This keyword allows to set a profile directory that contains profiles written by users of the system.</dd> 
 

</dl> <h2>SEE ALSO</h2>
<p><b>swtpm_setup</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Stefan Berger &lt;stefanb@linux.vnet.ibm.com&gt;</p>
