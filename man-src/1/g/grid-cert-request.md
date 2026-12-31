---

title: "grid-cert-request(1)"
name: "grid-cert-request"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grid-cert-request/"
description: "grid-cert-request – Generate a X.509 certificate request and corresponding private key"
---

<p>grid-cert-request – Generate a X.509 certificate request and corresponding private key</p> <h2>SYNOPSIS</h2>
<p>grid-cert-request -help | -h | -? | -usage | -version | -versions</p><p>grid-cert-request [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-cert-request</b> program generates an X.509 Certificate Request and corresponding private key for the specified name, host, or service. It is intended to be used with a CA implemented using the <b>globus_simple_ca</b> package.</p>
<p>The default behavior of <b>grid-cert-request</b> is to generate a certificate request and private key for the user running the command. The subject name is derived from the gecos information in the local system’s password database, unless the <i>-commonname</i>, <i>-cn</i>, or <i>-host</i> command-line options are used.</p>
<p>By default, <b>grid-cert-request</b> writes user certificate requests and keys to the $HOME/.globus directory, and host and service certificate requests and keys to /etc/grid-security. This can be overridden by using the <i>-dir</i> command-line option.</p> <h2>OPTIONS</h2>
<p>The full set of command-line options to <b>grid-cert-request</b> are:</p>
<p><b>-help, -h, -?, -usage</b></p>
<p>Display the command-line options to <b>grid-cert-request</b> and exit.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-cert-request</b> command. The second form includes more details.</p>
<p><b>-cn </b><b></b><i>NAME</i><b>, -commonname </b><b></b><i>NAME</i></p>
<p>Create a certificate request with the common name component of the subject set to <i>NAME</i>. This is used to create user identity certificates.</p>
<p><b>-dir </b><b></b><i>DIRECTORY</i></p>
<p>Write the certificate request and key to files in the directory specified by <i>DIRECTORY</i>.</p>
<p><b>-prefix </b><b></b><i>PREFIX</i></p>
<p>Use the string <i>PREFIX</i> as the base name of the certificate, certificate_request, and key files instead of the default. For a user certificate request, this would mean creating files $HOME/.globus/'PREFIX’cert_request.pem, $HOME/.globus/'PREFIX’cert.pem, and $HOME/.globus/'PREFIX’key.pem.</p>
<p><b>-ca </b><b></b><i>CA-HASH</i></p>
<p>Use the certificate request configuration for the CA with the name hash <i>CA-HASH</i> instead of the default CA chosen by running <b>grid-default-ca</b>.</p>
<p><b>-verbose</b></p>
<p>Keep the output from the OpenSSL certificate request command visible after it completes, instead of clearing the screen.</p>
<p><b>-interactive, -int</b></p>
<p>Prompt for each component of the subject name of the request, instead of generating the common name from other command-line options. Note that CAs may not sign certificates for subject names that don’t match their signing policies.</p>
<p><b>-force</b></p>
<p>Overwrite any existing certificate request and private key with a new one.</p>
<p><b>-nopw, -nodes, -nopassphrase</b></p>
<p>Create an unencrypted private key for the certificate instead of prompting for a passphrase. This is the default behavior for host or service certificates, but not recommended for user certificates.</p>
<p><b>-host </b><b></b><i>FQDN</i></p>
<p>Create a certificate request for use on a particular host. This option also causes the private key associated with the certificate request to be unencrypted. The <i>FQDN</i> argument to this option should be the fully qualified domain name of the host that will use this certificate. The subject name of the certificate will be derived from the <i>FQDN</i> and the service option if specified by the <i>-service</i> command-line option. If the host for the certificate has multiple names, then use either the <i>-dns</i> or <i>-ip</i> command-line options to add alternate names or addresses to the certificates.</p>
<p><b>-service </b><b></b><i>SERVICE</i></p>
<p>Create a certificate request for a particular service on a host. The subject name of the certificate will be derived from the <i>FQDN</i> passed as the argument to the <i>-host</i> command-line option and the <i>SERVICE</i> string.</p>
<p><b>-dns </b><b></b><i>FQDN,...</i></p>
<p>Create a certificate request containing a subjectAltName extension containing one or more host names. This is used when a certificate may be used by multiple virtual servers or if a host has different names when contacted within or outside a private network. Multiple DNS names can be included in the extension by separating then with a comma.</p>
<p><b>-ip </b><b></b><i>IP-ADDRESS,...</i></p>
<p>Create a certificate request containing a subjectAltName extension containing the IP addresses named by the <i>IP-ADDRESS</i> strings. This is used when a certificate may be used by services listening on multiple networks. Multiple IP addresses can be included in the extension by separating then with a comma.</p> <h2>EXAMPLES</h2>
<p>Create a user certificate request: % <b>grid-cert-request</b> A certificate request and private key is being created. You will be asked to enter a PEM pass phrase. This pass phrase is akin to your account password, and is used to protect your key file. If you forget your pass phrase, you will need to obtain a new certificate. A private key and a certificate request has been generated with the subject:</p>
 <pre>/O=org/OU=example/OU=grid/CN=Joe User</pre>  <pre>If the CN=Joe User is not appropriate, rerun this
script with the -force -cn &quot;Common Name&quot; options.</pre>  <pre>Your private key is stored in /home/juser/.globus/userkey.pem
Your request is stored in /home/juser/.globus/usercert_request.pem</pre>  <pre>Please e-mail the request to the Example CA ca@grid.example.org
You may use a command similar to the following:</pre>  <pre>cat /home/juser/.globus/usercert_request.pem | mail ca@grid.example.org</pre>  <pre>Only use the above if this machine can send AND receive e-mail. if not, please
mail using some other method.</pre>  <pre>    Your certificate will be mailed to you within two working days.
If you receive no response, contact Example CA at ca@grid.example.org</pre> <p>Create a host certificate for a host with two names.</p>
 <pre>% *grid-cert-request -host grid.example.org -dns grid.example.org,grid-internal.example.org*
A private host key and a certificate request has been generated
with the subject:</pre>  <pre>/O=org/OU=example/OU=grid/CN=host/grid.example.org</pre>  <pre>----------------------------------------------------------</pre>  <pre>The private key is stored in /etc/grid-security/hostkey.pem
The request is stored in /etc/grid-security/hostcert_request.pem</pre>  <pre>Please e-mail the request to the Example CA ca@grid.example.org
You may use a command similar to the following:</pre>  <pre>cat /etc/grid-security/hostcert_request.pem | mail ca@grid.example.org</pre>  <pre>Only use the above if this machine can send AND receive e-mail. if not, please
mail using some other method.</pre>  <pre>Your certificate will be mailed to you within two working days.
If you receive no response, contact Example CA at
ca@grid.example.org</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-cert-request</b>:</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to the directory containing SSL configuration files for generating certificate requests.</p>
<p><b>GRID_SECURITY_DIR</b></p>
<p>Path to the directory containing SSL configuration files for generating certificate requests. This value is used if X509_CERT_DIR is not set.</p>
<p><b>GLOBUS_LOCATION</b></p>
<p>Path to the directory containing the Grid Community Toolkit. This is searched if neither the X509_CERT_DIR nor the GRID_SECURITY_DIR environment variables are set.</p> <h2>FILES</h2>
<p><b>$HOME/.globus/usercert_request.pem</b></p>
<p>Default path to write a user certificate request.</p>
<p><b>$HOME/.globus/usercert.pem</b></p>
<p>Default path to write a user certificate.</p>
<p><b>$HOME/.globus/userkey.pem</b></p>
<p>Default path to write a user private key.</p>
<p><b>/etc/grid-security/hostcert_request.pem</b></p>
<p>Default path to write a host certificate request.</p>
<p><b>/etc/grid-security/hostcert.pem</b></p>
<p>Default path to write a host certificate.</p>
<p><b>/etc/grid-security/hostkey.pem</b></p>
<p>Default path to write a host private key.</p>
<p><b></b><i>TRUSTED-CERT-DIR</i><b>/globus-user-ssl.conf, </b><b></b><i>TRUSTED-CERT-DIR</i><b>/globus-user-ssl.conf.</b><b></b><i>CA-HASH</i></p>
<p>SSL configuration file for requesting a user certificate. The first form is the default location, the second form is used when the <i>-ca</i> command-line option is specified.</p>
<p><b></b><i>TRUSTED-CERT-DIR</i><b>/globus-host-ssl.conf, </b><b></b><i>TRUSTED-CERT-DIR</i><b>/globus-host-ssl.conf.</b><b></b><i>CA-HASH</i></p>
<p>SSL configuration file for requesting a host or service certificate. The first form is the default location, the second form is used when the <i>-ca</i> command-line option is specified.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
