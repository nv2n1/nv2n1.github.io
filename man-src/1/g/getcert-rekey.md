---
title: "getcert-rekey(1)"
name: "getcert-rekey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert-rekey/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert rekey [options]</code></pre><h2>DESCRIPTION</h2>
<p>Tells <i>certmonger</i> to generate a new key pair, generate a signing request for the public key, and submit the signing request to a CA for signing, in order to replace both a certificate and its private key.</p>
 <h2>SPECIFYING REQUESTS BY NICKNAME</h2>
<dl> 
<dt><b>-i</b> <i>NAME</i>, <b>--id</b>=<i>NAME</i></dt> 
<dd>The new key pair will be generated and the new certificate will be obtained for the tracking request which has this nickname. If this option is not specified, and a tracking entry which matches the key and certificate storage options which are specified already exists, that entry will be used. If not specified, the location of the certificate should be specified with either a combination of the <b>-d</b> and <b>-n</b> options, or with the <b>-f</b> option.  </dd>
</dl> <h2>SPECIFYING REQUESTS BY CERTIFICATE LOCATION</h2>
<dl> 
<dt><b>-d</b> <i>DIR</i>, <b>--dbdir</b>=<i>DIR</i></dt> 
<dd>The certificate is in the NSS database in the specified directory.</dd> 
<dt><b>-n</b> <i>NAME</i>, <b>--nickname</b>=<i>NAME</i></dt> 
<dd>The certificate in the NSS database named with <b>-d</b> has the specified nickname. Only valid with <b>-d</b>.</dd> 
<dt><b>-t</b> <i>TOKEN</i>, <b>--token</b>=<i>TOKEN</i></dt> 
<dd>If the NSS database has more than one token available, the certificate is stored in this token. This argument only rarely needs to be specified. Only valid with <b>-d</b>.</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--certfile</b>=<i>FILE</i></dt> 
<dd>The certificate is stored in the named file.  </dd>
</dl> <h2>KEY GENERATION OPTIONS</h2>
<dl> 
<dt><b>-G</b> <i>TYPE</i>, <b>--key-type</b>=<i>TYPE</i></dt> 
<dd>In case a new key pair needs to be generated, this option specifies the type of the keys to be generated. If not specified, the current key type will be used.</dd> 
<dt><b>-g</b> <i>BITS</i>, <b>--key-size</b>=<i>BITS</i></dt> 
<dd>This option specifies the size of the new key to be generated. If not specified, a key of the same size as the existing key will be generated.  </dd>
</dl> <h2>ENROLLMENT OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>NAME</i>, <b>--ca</b>=<i>NAME</i></dt> 
<dd>Submit the new signing request to the specified CA rather than the one which was previously associated with this certificate. The name of the CA should correspond to one listed by <i>getcert list-cas</i>.</dd> 
<dt><b>-T</b> <i>NAME, </i><b>--profile</b>=<i>NAME</i></dt> 
<dd>Request a certificate using the named profile, template, or certtype, from the specified CA.</dd> 
<dt><b>--ms-template-spec</b> <i>SPEC</i></dt> 
<dd>Include a V2 Certificate Template extension in the signing request. This datum includes an Object Identifier, a major version number (positive integer) and an optional minor version number. The format is: <b>&lt;oid&gt;:&lt;majorVersion&gt;[:&lt;minorVersion&gt;]</b>.</dd> 
<dt><b>-X</b> <i>NAME</i>, <b>--issuer</b>=<i>NAME</i></dt> 
<dd>Request a certificate using the named issuer from the specified CA.</dd> 
<dt><b>-I</b> <i>NAME</i>, <b>--new-id</b>=<i>NAME</i></dt> 
<dd>Assign the specified nickname to this task, replacing the previous nickname.  </dd>
</dl> <h2>SIGNING REQUEST OPTIONS</h2>
<dl> 
<dt><b>-N</b> <i>NAME</i>, <b>--subject-name</b>=<i>NAME</i></dt> 
<dd>Change the subject name to include in the signing request.</dd> 
<dt><b>-u</b> <i>keyUsage</i>, <b>--key-usage</b>=<i>keyUsage</i></dt> 
<dd>Add an extensionRequest for the specified keyUsage to the signing request. The keyUsage value is expected to be one of these names: <p>digitalSignature</p> <p>nonRepudiation</p> <p>keyEncipherment</p> <p>dataEncipherment</p> <p>keyAgreement</p> <p>keyCertSign</p> <p>cRLSign</p> <p>encipherOnly</p> <p>decipherOnly</p> </dd> 
<dt><b>-U</b> <i>EKU</i>, <b>--extended-key-usage</b>=<i>EKU</i></dt> 
<dd>Change the extendedKeyUsage value specified in an extendedKeyUsage extension part of the extensionRequest attribute in the signing request. The EKU value is expected to be an object identifier (OID).</dd> 
<dt><b>-K</b> <i>NAME</i><b>, </b><b>--ca</b>=<i>NAME</i></dt> 
<dd>Change the Kerberos principal name specified as part of a subjectAltName extension part of the extensionRequest attribute in the signing request.</dd> 
<dt><b>-E</b> <i>EMAIL</i>, <b>--email</b>=<i>EMAIL</i></dt> 
<dd>Change the email address specified as part of a subjectAltName extension part of the extensionRequest attribute in the signing request.</dd> 
<dt><b>-D</b> <i>DNSNAME</i>, <b>--dns</b>=<i>DNSNAME</i></dt> 
<dd>Change the DNS name specified as part of a subjectAltName extension part of the extensionRequest attribute in the signing request.</dd> 
<dt><b>-A</b> <i>ADDRESS</i>, <b>--ip-address</b>=<i>ADDRESS</i></dt> 
<dd>Change the IP address specified as part of a subjectAltName extension part of the extensionRequest attribute in the signing request.</dd> 
<dt><b>-l</b> <i>FILE</i>, <b>--challenge-password-file</b>=<i>NAME</i></dt> 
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
<dd>Wait for the new certificate to be issued and saved, or for the attempt to obtain one using the new key to fail.</dd> 
<dt><b>--wait-timeout</b>=<i>TIMEOUT</i></dt> 
<dd>Maximum time to wait for the certificate to be issued.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Be verbose about errors. Normally, the details of an error received from the daemon will be suppressed if the client can make a diagnostic suggestion.  </dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
