---

title: "getcert-request(1)"
name: "getcert-request"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert-request/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert request [options]</code></pre><h2>DESCRIPTION</h2>
<p>Tells <i>certmonger</i> to use an existing key pair (or to generate one if one is not already found in the specified location), to generate a signing request using the key pair, and to submit them for signing to a CA.</p>
 <h2>KEY AND CERTIFICATE STORAGE OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>DIR</i>, --dbdir=<i>DIR</i></dt> 
<dd>Use an NSS database in the specified directory for storing this certificate and key.</dd> 
<dt><b>-n</b> <i>NAME</i>, --nickname=<i>NAME</i></dt> 
<dd>Use the key with this nickname to generate the signing request. If no such key is found, generate one. Give the enrolled certificate this nickname, too. Only valid with <b>-d</b>.</dd> 
<dt><b>-t</b> <i>TOKEN</i>, <b>--token</b>=<i>TOKEN</i></dt> 
<dd>If the NSS database has more than one token available, use the token with this name for storing and accessing the certificate and key. This argument only rarely needs to be specified. Only valid with <b>-d</b>.</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--certfile</b>=<i>FILE</i></dt> 
<dd>Store the issued certificate in this file. For safety's sake, do not use the same file specified with the <b>-k</b> option.</dd> 
<dt><b>-k</b> <i>FILE</i>, <b>--keyfile</b>=<i>FILE</i></dt> 
<dd>Use the key stored in this file to generate the signing request. If no such file is found, generate a new key pair and store them in the file. Only valid with <b>-f</b>.  </dd>
</dl> <h2>KEY ENCRYPTION OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>FILE</i>, <b>--pinfile</b>=<i>FILE</i></dt> 
<dd>Encrypt private key files or databases using the PIN stored in the named file as the passphrase.</dd> 
<dt><b>-P</b> <i>PIN</i>, <b>--pin</b>=<i>PIN</i></dt> 
<dd>Encrypt private key files or databases using the specified PIN as the passphrase. Because command-line arguments to running processes are trivially discoverable, use of this option is not recommended except for testing.  </dd>
</dl> <h2>KEY GENERATION OPTIONS</h2>
<dl> 
<dt><b>-G</b> <i>TYPE</i>, <b>--key-type</b>=<i>TYPE</i></dt> 
<dd>In case a new key pair needs to be generated, this option specifies the type of the keys to be generated. If not specified, a reasonable default (currently <i>RSA</i>) will be used.</dd> 
<dt><b>-g</b> <i>BITS</i>, <b>--key-size</b>=<i>BITS</i></dt> 
<dd>In case a new key pair needs to be generated, this option specifies the size of the key. If not specified, a reasonable default (currently 2048 bits) will be used. See <b><a href="/docs/linux/man/5-certmonger-conf/">certmonger.conf</a></b>(5) for configuration of the default.  </dd>
</dl> <h2>TRACKING OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--renew</b></dt> 
<dd>Attempt to obtain a new certificate from the CA when the expiration date of a certificate nears. This is the default setting.</dd> 
<dt><b>-R</b>, <b>--no-renew</b></dt> 
<dd>Don't attempt to obtain a new certificate from the CA when the expiration date of a certificate nears. If this option is specified, an expired certificate will simply stay expired.</dd> 
<dt><b>-I</b> <i>NAME</i>, <b>--id</b>=<i>NAME</i></dt> 
<dd>Assign the specified nickname to this task. If this option is not specified, a name will be assigned automatically.  </dd>
</dl> <h2>ENROLLMENT OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>NAME</i>, <b>--ca</b>=<i>NAME</i></dt> 
<dd>Enroll with the specified CA rather than a possible default. The name of the CA should correspond to one listed by <i>getcert list-cas</i>.</dd> 
<dt><b>-T</b> <i>NAME</i>, <b>--profile</b>=<i>NAME</i></dt> 
<dd>Request a certificate using the named profile, template, or certtype, from the specified CA.</dd> 
<dt><b>--ms-template-spec</b> <i>SPEC</i></dt> 
<dd>Include a V2 Certificate Template extension in the signing request. This datum includes an Object Identifier, a major version number (positive integer) and an optional minor version number. The format is: <b>&lt;oid&gt;:&lt;majorVersion&gt;[:&lt;minorVersion&gt;]</b>.</dd> 
<dt><b>-X</b> <i>NAME</i>, <b>--issuer</b>=<i>NAME</i></dt> 
<dd>Request a certificate using the named issuer from the specified CA.  </dd>
</dl> <h2>SIGNING REQUEST OPTIONS</h2>
<p>If none of <b>-N</b>, <b>-U</b>, <b>-K</b>, <b>-E</b>, and <b>-D</b> are specified, a default group of settings will be used to request an SSL server certificate for the current host, with the <i>host</i> Kerberos service as an additional name.</p>
<p>The options <b>-K</b>, <b>-E</b>, <b>-D</b> and <b>-A</b> may be provided multiple times to set multiple subjectAltName of the same type.</p>

<dl> 
<dt><b>-N</b> <i>NAME</i>, , <b>--subject-name</b>=<i>NAME</i></dt> 
<dd>Set the subject name to include in the signing request. The default used is CN=<i>hostname</i>, where <i>hostname</i> is the local hostname.</dd> 
<dt><b>-u</b> <i>keyUsage</i>, <b>--key-usage</b>=<i>keyUsage</i></dt> 
<dd>Add an extensionRequest for the specified keyUsage to the signing request. The keyUsage value is expected to be one of these names: <p>digitalSignature</p> <p>nonRepudiation</p> <p>keyEncipherment</p> <p>dataEncipherment</p> <p>keyAgreement</p> <p>keyCertSign</p> <p>cRLSign</p> <p>encipherOnly</p> <p>decipherOnly</p> </dd> 
<dt><b>-U</b> <i>EKU</i>, <b>--extended-key-usage</b>=<i>EKU</i></dt> 
<dd>Add an extensionRequest for the specified extendedKeyUsage to the signing request. The EKU value is expected to be an object identifier (OID), but some specific names are also recognized. These are some names and their associated OID values: <p>id-kp-serverAuth 1.3.6.1.5.5.7.3.1</p> <p>id-kp-clientAuth 1.3.6.1.5.5.7.3.2</p> <p>id-kp-codeSigning 1.3.6.1.5.5.7.3.3</p> <p>id-kp-emailProtection 1.3.6.1.5.5.7.3.4</p> <p>id-kp-timeStamping 1.3.6.1.5.5.7.3.8</p> <p>id-kp-OCSPSigning 1.3.6.1.5.5.7.3.9</p> <p>id-pkinit-KPClientAuth 1.3.6.1.5.2.3.4</p> <p>id-pkinit-KPKdc 1.3.6.1.5.2.3.5</p> <p>id-ms-kp-sc-logon 1.3.6.1.4.1.311.20.2.2</p> </dd> 
<dt><b>-K</b> <i>NAME</i>, <b>--principal</b>=<i>NAME</i></dt> 
<dd>Add an extensionRequest for a subjectAltName, with the specified Kerberos principal name as its value, to the signing request.</dd> 
<dt><b>-E</b> <i>EMAIL</i>, <b>--email</b>=<i>EMAIL</i></dt> 
<dd>Add an extensionRequest for a subjectAltName, with the specified email address as its value, to the signing request.</dd> 
<dt><b>-D</b> <i>DNSNAME</i>, <b>--dns</b>=<i>DNSNAME</i></dt> 
<dd>Add an extensionRequest for a subjectAltName, with the specified DNS name as its value, to the signing request.</dd> 
<dt><b>-A</b> <i>ADDRESS</i>, <b>--ip-address</b>=<i>ADDRESS</i></dt> 
<dd>Add an extensionRequest for a subjectAltName, with the specified IP address as its value, to the signing request.</dd> 
<dt><b>-l</b> <i>FILE</i>, <b>--challenge-password-file</b>=<i>FILE</i></dt> 
<dd>Add an optional ChallengePassword value, read from the file, to the signing request. A ChallengePassword is often required when the CA is accessed using SCEP.</dd> 
<dt><b>-L</b> <i>PIN</i>, <b>--challenge-password</b>=<i>PIN</i></dt> 
<dd>Add the argument value to the signing request as a ChallengePassword attribute. A ChallengePassword is often required when the CA is accessed using SCEP.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-B</b> <i>COMMAND</i>, <b>--before-command</b>=<i>COMMAND</i></dt> 
<dd>When ever the certificate or the CA's certificates are saved to the specified locations, run the specified command as the client user before saving the certificates.</dd> 
<dt><b>-C</b> <i>COMMAND</i>, <b>--after-command</b>=<i>COMMAND</i></dt> 
<dd>When ever the certificate or the CA's certificates are saved to the specified locations, run the specified command as the client user after saving the certificates.</dd> 
<dt><b>-a</b> <i>DIR</i>, <b>--ca-dbdir</b>=<i>DIR</i></dt> 
<dd>When ever the certificate is saved to the specified location, if root certificates for the CA are available, save them to the specified NSS database.</dd> 
<dt><b>-F</b> <i>FILE</i>, <b>--ca-file</b>=<i>FILE</i></dt> 
<dd>When ever the certificate is saved to the specified location, if root certificates for the CA are available, and when the local copies of the CA's root certificates are updated, save them to the specified file.</dd> 
<dt><b>--for-ca</b></dt> 
<dd>Request a CA certificate.</dd> 
<dt><b>--not-for-ca</b></dt> 
<dd>Request a non-CA certificate (the default).</dd> 
<dt><b>--ca-path-length</b>=<i>LENGTH</i></dt> 
<dd>Path length for CA certificate. Only valid with --for-ca.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait for the certificate to be issued and saved, or for the attempt to obtain one to fail.</dd> 
<dt><b>--wait-timeout</b>=<i>TIMEOUT</i></dt> 
<dd>Maximum time to wait for the certificate to be issued.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose about errors. Normally, the details of an error received from the daemon will be suppressed if the client can make a diagnostic suggestion.</dd> 
<dt><b>-o</b> <i>OWNER</i>, <b>--key-owner</b>=<i>OWNER</i></dt> 
<dd>After generation set the owner on the private key file or database to OWNER.</dd> 
<dt><b>-m</b> <i>MODE</i>, <b>--key-perms</b>=<i>MODE</i></dt> 
<dd>After generation set the file permissions on the private key file or database to MODE.</dd> 
<dt><b>-O</b> <i>OWNER</i>, --cert-owner=<i>OWNER</i></dt> 
<dd>After generation set the owner on the certificate file or database to OWNER.</dd> 
<dt><b>-M</b> <i>MODE</i>, --cert-perms=<i>MODE</i></dt> 
<dd>After generation set the file permissions on the certificate file or database to MODE.</dd>
</dl> <h2>BUS OPTIONS</h2>
<p><b>-s</b>, <b>--session</b> Connect to certmonger on the session bus rather than the system bus.</p>
<dl> 
<dt><b>-S</b>, <b>--system</b></dt> 
<dd>Connect to certmonger on the system bus rather than the session bus. This is the default.</dd>
</dl> <h2>NOTES</h2>
<p>Locations specified for key and certificate storage need to be accessible to the <i>certmonger</i> daemon process. When run as a system daemon on a system which uses a mandatory access control mechanism such as SELinux, the system policy must ensure that the daemon is allowed to access the locations where certificates and keys that it will manage will be stored (these locations are typically labeled as <i>cert_t</i> or an equivalent). More SELinux-specific information can be found in the <i>selinux.txt</i> documentation file for this package.</p>
 <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
