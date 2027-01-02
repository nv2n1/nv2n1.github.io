---
title: "swtpm_localca(8)"
name: "swtpm_localca"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swtpm_localca/"
description: "swtpm_localca – Local CA to create EK and platform certs for swtpm"
---

<p>swtpm_localca – Local CA to create EK and platform certs for swtpm</p> <h2>SYNOPSIS</h2>
<pre><code>swtpm_localca [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>swtpm_localca</b> is a tool to create TPM Endorsement Key (EK) and platform certificates on the host. It uses the <i>swtpm_cert</i> program to create the certificates.</p>
<p>The program will typically be invoked by the <i>swtpm_setup</i> program that uses the <i>/etc/swtpm_setup.conf</i> configuration file where a variable needs to be set that points to this program. It implements command line options that the <i>swtpm_setup</i> program uses to provide the necessary parameters to it.</p>
<p><b>swtpm_localca</b> will automatically try to create the signing key and certificate if the configuration points to a missing signing key. Since this certificate must be signed by a CA, a root certificate authority will also be created and will sign this certificate. The root CA's private key and certificate will be located in the same directory as the signing key and have the names swtpm-localca-rootca-privkey.pem and swtpm-localca-rootca-cert.pem respectively. The environment variable SWTPM_ROOTCA_PASSWORD can be set for the password of the root CA's private key.</p>
<p>The following options are supported:</p>
<dl> 
<dt><b>--type type</b></dt> 
<dd>This parameter indicates the type of certificate to create. The type parameter may be one of the following: <i>ek</i>, or <i>platform</i></dd> 
<dt><b>--dir dir</b></dt> 
<dd>This parameter indicates the directory into which the certificate is to be stored. The EK certificate is stored in this directory under the name ek.cert and the platform certificate under the name platform.cert.</dd> 
<dt><b>--ek ek</b> or <b>--key key</b></dt> 
<dd>This parameter indicates the modulus of the public key of the endorsement key (EK). The public key is provided as a sequence of ASCII hex digits. <p>The --key option is an alias for --ek and should be used if key parameters for another key than an endorsement key are passed.</p> <p>In case ECC (elliptic curve cryptography) keys are used, the parameter must have the format --ek x=&lt;hex digits&gt;,y=&lt;hex digits&gt;,id=&lt;curve id&gt;. The id=&lt;curve id&gt; part is optional and only necessary for ECC curves other than secp256r1.</p> </dd> 
<dt><b>--vmid ID</b></dt> 
<dd>This parameter indicates the ID of the VM for which to create the certificate.</dd> 
<dt><b>--logfile &lt;logfile</b>&gt;</dt> 
<dd>The log file to log output to; by default logging goes to stdout and stderr on the console.</dd> 
<dt><b>--configfile &lt;configuration file</b>&gt;</dt> 
<dd>The configuration file to use. If omitted, the default configuration file <i>/etc/swtpm-localca.conf</i> will be used.</dd> 
<dt><b>--optsfile &lt;options file</b>&gt;</dt> 
<dd>The options file to use. If omitted, the default options file <i>/etc/swtpm-localca.options</i> will be used.</dd> 
<dt><b>--tpm-spec-family</b>, <b>--tpm-spec-revision</b>, <b>--tpm-spec-level</b></dt> 
<dd>TPM specification parameters that describe the specification that was followed for the TPM implementation. The parameters will be passed to swtpm_cert for the creation of the EK certificate.</dd> 
<dt><b>--tpm2</b></dt> 
<dd>Create TPM 2 compliant certificates.</dd> 
<dt><b>--allow-signing</b></dt> 
<dd>Create an EK that can also be used for signing. Without this option, the EK can only be used for key encipherment. This option requires --tpm2.</dd> 
<dt><b>--decryption</b></dt> 
<dd>If --allow-signing is passed and the EK should also be usable for key encipherment, this option must be passed. Otherwise key encipherment is the default. This option requires --tpm2.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>swtpm-localca.conf</b>, <b>swtpm-localca.options</b>, <b>swtpm_setup</b>, <b>swtpm_setup.conf</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Stefan Berger &lt;stefanb@linux.vnet.ibm.com&gt;</p>
