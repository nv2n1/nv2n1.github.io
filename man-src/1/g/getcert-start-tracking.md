---

title: "getcert-start-tracking(1)"
name: "getcert-start-tracking"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert-start-tracking/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert start-tracking [options]</code></pre><h2>DESCRIPTION</h2>
<p>Tells <i>certmonger</i> to monitor an already-issued certificate. Optionally, when the certificate nears expiration, use an existing key pair (or to generate one if one is not already found in the specified location), to generate a signing request using the key pair and to submit them for signing to a CA.</p>
 <h2>SPECIFYING EXISTING REQUESTS</h2>
<dl> 
<dt><b>-i</b> <i>NAME</i>, <b>--id</b>=<i>NAME</i></dt> 
<dd>Modify the request which has this nickname. If this option is not specified, and a tracking entry which matches the key and certificate storage options which are specified already exists, that entry will be modified. Otherwise, a new tracking entry will be added.  </dd>
</dl> <h2>KEY AND CERTIFICATE STORAGE OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>DIR</i>, --dbdir=<i>DIR</i></dt> 
<dd>Use an NSS database in the specified directory for reading this certificate and, if possible, the corresponding key.</dd> 
<dt><b>-n</b> <i>NAME</i>, --nickname=<i>NAME</i></dt> 
<dd>Use the certificate with this nickname, and if a private key with the same nickname or which corresponds to the certificate is available, to use it, too. Only valid with <b>-d</b>.</dd> 
<dt><b>-t</b> <i>TOKEN</i>, <b>--token</b>=<i>TOKEN</i></dt> 
<dd>If the NSS database has more than one token available, use the token with this name for accessing the certificate and key. This argument only rarely needs to be specified. Only valid with <b>-d</b>.</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--certfile</b>=<i>FILE</i></dt> 
<dd>Read the certificate from this file. For safety's sake, do not use the same file specified with the <b>-k</b> option.</dd> 
<dt><b>-k</b> <i>FILE</i>, <b>--keyfile</b>=<i>FILE</i></dt> 
<dd>Use the key stored in this file to generate a signing request for refreshing the certificate. If no such file is found when needed, generate a new key pair and store them in the file. Only valid with <b>-f</b>.  </dd>
</dl> <h2>KEY ENCRYPTION OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>FILE</i>, <b>--pinfile</b>=<i>FILE</i></dt> 
<dd>The private key files or databases are encrypted using the PIN stored in the named file as the passphrase.</dd> 
<dt><b>-P</b> <i>PIN</i>, <b>--pin</b>=<i>PIN</i></dt> 
<dd>The private key files or databases are encrypted using the specified PIN as the passphrase. Because command-line arguments to running processes are trivially discoverable, use of this option is not recommended except for testing.  </dd>
</dl> <h2>TRACKING OPTIONS</h2>
<dl> 
<dt><b>-I</b> <i>NAME</i>, <b>--new-id</b>=<i>NAME</i></dt> 
<dd>Assign the specified nickname to this task. If this option is not specified, a name will be assigned automatically.</dd> 
<dt><b>-r</b>, <b>--renew</b></dt> 
<dd>Attempt to obtain a new certificate from the CA when the expiration date of a certificate nears. This is the default setting.</dd> 
<dt><b>-R</b>, <b>--no-renew</b></dt> 
<dd>Don't attempt to obtain a new certificate from the CA when the expiration date of a certificate nears. If this option is specified, an expired certificate will simply stay expired.  </dd>
</dl> <h2>ENROLLMENT OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>NAME</i>, <b>--ca</b>=<i>NAME</i></dt> 
<dd>Enroll with the specified CA rather than a possible default. The name of the CA should correspond to one listed by <i>getcert list-cas</i>. Only useful in combination with <b>-r</b>.</dd> 
<dt><b>-T</b> <i>NAME</i>, <b>--profile</b>=<i>NAME</i></dt> 
<dd>Request a certificate using the named profile, template, or certtype, from the specified CA.</dd> 
<dt><b>--ms-template-spec</b> <i>SPEC</i></dt> 
<dd>Include a V2 Certificate Template extension in the signing request. This datum includes an Object Identifier, a major version number (positive integer) and an optional minor version number. The format is: <b>&lt;oid&gt;:&lt;majorVersion&gt;[:&lt;minorVersion&gt;]</b>.</dd> 
<dt><b>-X</b> <i>NAME</i>, <b>--issuer</b>=<i>NAME</i></dt> 
<dd>Request a certificate using the named issuer from the specified CA.  </dd>
</dl> <h2>SIGNING REQUEST OPTIONS</h2>
<p>If and when <i>certmonger</i> attempts to obtain a new certificate to replace the one being monitored, the values to be added to the signing request will be taken from the current certificate, unless preferred values are set using one or more of <b>-u </b><b>-K</b>, <b>-E</b>, and <b>-D</b>.</p>

<dl> 
<dt><b>-u</b> <i>keyUsage</i>, <b>--key-usage</b>=<i>keyUsage</i></dt> 
<dd>Add an extensionRequest for the specified keyUsage to the signing request. The keyUsage value is expected to be one of these names: <p>digitalSignature</p> <p>nonRepudiation</p> <p>keyEncipherment</p> <p>dataEncipherment</p> <p>keyAgreement</p> <p>keyCertSign</p> <p>cRLSign</p> <p>encipherOnly</p> <p>decipherOnly</p> </dd> 
<dt><b>-U</b> <i>EKU</i>, <b>--extended-key-usage</b>=<i>EKU</i></dt> 
<dd>Add an extensionRequest for the specified extendedKeyUsage to the signing request. The EKU value is expected to be an object identifier (OID).</dd> 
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
<dt><b>-L</b> <i>PASSWORD</i>, <b>--challenge-password</b>=<i>PASSWORD</i></dt> 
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
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait for the certificate to become valid or to be reissued and saved, or for the attempt to obtain a new one to fail.</dd> 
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
<dl> 
<dt><b>-s</b>, <b>--session</b></dt> 
<dd>Connect to certmonger on the session bus rather than the system bus.</dd> 
<dt><b>-S</b>, <b>--system</b></dt> 
<dd>Connect to certmonger on the system bus rather than the session bus. This is the default.</dd>
</dl> <h2>NOTES</h2>
<p>Locations specified for key and certificate storage need to be accessible to the <i>certmonger</i> daemon process. When run as a system daemon on a system which uses a mandatory access control mechanism such as SELinux, the system policy must ensure that the daemon is allowed to access the locations where certificates and keys that it will manage will be stored (these locations are typically labeled as <i>cert_t</i> or an equivalent). More SELinux-specific information can be found in the <i>selinux.txt</i> documentation file for this package.</p>
 <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
