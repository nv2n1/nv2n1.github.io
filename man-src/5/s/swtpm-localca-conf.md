---
title: "swtpm-localca.conf(5)"
name: "swtpm-localca-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swtpm-localca-conf/"
description: "swtpm-localca.conf – Configuration file for swtpm_localca"
---

<p>swtpm-localca.conf – Configuration file for swtpm_localca</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/swtpm-localca.conf</i> contains configuration variables for the <i>swtpm_localca</i> program.</p>
<p>Entries may contain environment variables that will be resolved. All environment variables must be formatted like this: '${varname}'.</p>
<p>Users may write their own configuration into <i>${XDG_CONFIG_HOME}/swtpm-localca.conf</i> or if XDG_CONFIG_HOME is not set it may be in <i>${HOME}/.config/swtpm-localca.conf</i>.</p>
<p>The following configuration variables are supported:</p>
<dl> 
<dt><b>statedir</b></dt> 
<dd>The name of a directory where to store data into. A lock will be created in this directory.</dd> 
<dt><b>signinkey</b></dt> 
<dd>The file containing the key used for signing the certificates. Provide a key in PEM format or a pkcs11 URI.</dd> 
<dt><b>signingkey_password</b></dt> 
<dd>The password to use for the signing key.</dd> 
<dt><b>issuercert</b></dt> 
<dd>The file containing the certificate for this CA. Provide a certificate in PEM format.</dd> 
<dt><b>certserial</b></dt> 
<dd>The name of file containing the serial number for the next certificate. <p>The serial number must be a decimal number and must be representable with 20 bytes or less. Once 21 bytes are used a new random serial number with 20 decimal digits will be created.</p> </dd> 
<dt><b>TSS_TCSD_HOSTNAME</b></dt> 
<dd>This variable can be set to the host where <b>tcsd</b> is running on in case the signing key is a GnuTLS TPM 1.2 key. By default <i>localhost</i> will be used.</dd> 
<dt><b>TSS_TCSD_PORT</b></dt> 
<dd>This variable can be set to the port on which <b>tcsd</b> is listening for connections. By default port <i>30003</i> will be used.</dd> 
<dt><b>env:&lt;environment variable name</b>=&lt;value&gt;&gt;</dt> 
<dd>Environment variables, that are needed by pkcs11 modules, can be set using this format. An example for such an environment variable may look like this:  <pre>    env:MY_MODULE_PKCS11_CONFIG = /tmp/mymodule-pkcs11.conf
    </pre> <p>The line must not contain any trailing spaces.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>An example <i>swtpm-localca.conf</i> file may look as follows:</p>

<pre> statedir = /var/lib/swtpm_localca
 signingkey = /var/lib/swtpm_localca/signkey.pem
 issuercert = /var/lib/swtpm_localca/issuercert.pem
 certserial = /var/lib/swtpm_localca/certserial
</pre>
<p>With a PKCS11 URI it may look like this:</p>

<pre> statedir = /var/lib/swtpm-localca
 signingkey = pkcs11:model=SoftHSM%20v2;manufacturer=SoftHSM%20project;serial=891b99c169e41301;token=mylabel;id=%00;object=mykey;type=public
 issuercert = /var/lib/swtpm-localca/swtpm-localca-tpmca-cert.pem
 certserial = /var/lib/swtpm-localca/certserial
 SWTPM_PKCS11_PIN = 1234
</pre> <h2>SEE ALSO</h2>
<p><b>swtpm_localca</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Stefan Berger &lt;stefanb@linux.vnet.ibm.com&gt;</p>
