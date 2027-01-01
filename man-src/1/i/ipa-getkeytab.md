---

title: "ipa-getkeytab(1)"
name: "ipa-getkeytab"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipa-getkeytab/"
description: "ipa-getkeytab – Get a keytab for a Kerberos principal"
---

<p>ipa-getkeytab – Get a keytab for a Kerberos principal</p> <h2>SYNOPSIS</h2>
<pre><code>ipa-getkeytab -p principal-name -k keytab-file [ -e encryption-types ] [ -s ipaserver ] [ -q ] [ -D|--binddn BINDDN ] [ -w|--bindpw ] [ -W ] [ -P|--password PASSWORD ] [ --cacert CACERT ] [ -H|--ldapuri URI ] [ -Y|--mech GSSAPI|EXTERNAL ] [ -r ]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves a Kerberos <i>keytab</i>.</p>
<p>Kerberos keytabs are used for services (like sshd) to perform Kerberos authentication. A keytab is a file with one or more secrets (or keys) for a Kerberos principal.</p>
<p>A Kerberos service principal is a Kerberos identity that can be used for authentication. Service principals contain the name of the service, the hostname of the server, and the realm name. For example, the following is an example principal for an ldap server:</p>
<p> <br/> ldap/foo.example.com@EXAMPLE.COM</p>
<p>When using ipa-getkeytab the realm name is already provided, so the principal name is just the service name and hostname (ldap/foo.example.com from the example above).</p>
<p>ipa-getkeytab is used during IPA client enrollment to retrieve a host service principal and store it in /etc/krb5.keytab. It is possible to retrieve the keytab without Kerberos credentials if the host was pre-created with a one-time password. The keytab can be retrieved by binding as the host and authenticating with this one-time password. The <b>-D|--binddn</b> <b>-w|--bindpw</b> options are used for this authentication. <b>-W</b> can be used instead of <b>-w|--bindpw</b> to interactively prompt for the bind password.</p>
<p><b>WARNING:</b> retrieving the keytab resets the secret for the Kerberos principal. This renders all other keytabs for that principal invalid. When multiple hosts or services need to share the same key (for instance in high availability or load balancing clusters), the <b>-r</b> option must be used to retrieve the existing key instead of generating a new one (please refer to the EXAMPLES section).</p>
<p>Note that the user or host calling <b>ipa-getkeytab</b> needs to be allowed to generate the key with <b>ipa host-allow-create-keytab</b> or <b>ipa service-allow-create-keytab</b>, and the user or host calling <b>ipa-getkeytab -r</b> needs to be allowed to retrieve the keytab for the host or service with <b>ipa host-allow-retrieve-keytab</b> or <b>ipa service-allow-retrieve-keytab</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p principal-name</b></dt> 
<dd>The non-realm part of the full principal name.</dd> 
<dt><b>-k keytab-file</b></dt> 
<dd>The keytab file where to append the new key (will be created if it does not exist).</dd> 
<dt><b>-e encryption-types</b></dt> 
<dd>The list of encryption types to use to generate keys. ipa-getkeytab will use local client defaults if not provided. Valid values depend on the Kerberos library version and configuration. Common values are: aes256-cts aes128-cts aes256-sha2 aes128-sha2 camellia256-cts-cmac camellia128-cts-cmac arcfour-hmac</dd> 
<dt><b>-s ipaserver</b></dt> 
<dd>The IPA server to retrieve the keytab from (FQDN). If this option is not provided the server name is read from the IPA configuration file (/etc/ipa/default.conf). Cannot be used together with <b>-H</b>. If the value is _srv_ then DNS discovery will be used to determine a server. If this discovery fails then it will fall back to using the configuration file.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Only errors are displayed.</dd> 
<dt><b>--permitted-enctypes</b></dt> 
<dd>This options returns a description of the permitted encryption types, like this: Supported encryption types: AES-256 CTS mode with 96-bit SHA-1 HMAC AES-128 CTS mode with 96-bit SHA-1 HMAC AES-128 CTS mode with 128-bit SHA-256 HMAC AES-256 CTS mode with 192-bit SHA-384 HMAC ArcFour with HMAC/md5</dd> 
<dt><b>-P, --password</b></dt> 
<dd>Use this password for the key instead of one randomly generated. The length of the password is limited by 1024 characters. Note that MIT Kerberos also limits passwords entered through kpasswd and kadmin commands to the same length.</dd> 
<dt><b>-D, --binddn</b></dt> 
<dd>The LDAP DN to bind as when retrieving a keytab without Kerberos credentials. Generally used with the <b>-w</b> or <b>-W</b> options.</dd> 
<dt><b>-w, --bindpw</b></dt> 
<dd>The LDAP password to use when not binding with Kerberos. <b>-D</b> and <b>-w</b> can not be used together with <b>-Y</b>.</dd> 
<dt><b>-W</b></dt> 
<dd>Interactive prompt for the bind password. <b>-D</b> and <b>-W</b> can not be used together with <b>-Y</b></dd> 
<dt><b>--cacert</b></dt> 
<dd>The path to the IPA CA certificate used to validate LDAPS/STARTTLS connections. Defaults to /etc/ipa/ca.crt</dd> 
<dt><b>-H, --ldapuri</b></dt> 
<dd>LDAP URI. If ldap:// is specified, STARTTLS is initiated by default. Can not be used with <b>-s</b>.</dd> 
<dt><b>-Y, --mech</b></dt> 
<dd>SASL mechanism to use if <b>-D</b> and <b>-w</b> are not specified. Use either GSSAPI or EXTERNAL.</dd> 
<dt><b>-r</b></dt> 
<dd>Retrieve mode. Retrieve an existing key from the server instead of generating a new one. This is incompatible with the --password option, and will work only against a IPA server more recent than version 3.3. The user requesting the keytab must have access to the keys for this operation to succeed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Add and retrieve a keytab for the NFS service principal on the host foo.example.com and save it in the file /tmp/nfs.keytab and retrieve just the aes256-sha2 key.</p>

<pre>   # ipa-getkeytab -p nfs/foo.example.com -k /tmp/nfs.keytab -e aes-sha2</pre>
<p>Add and retrieve a keytab for the ldap service principal on the host foo.example.com and save it in the file /tmp/ldap.keytab.</p>

<pre>   # ipa-getkeytab -s ipaserver.example.com -p ldap/foo.example.com -k /tmp/ldap.keytab</pre>
<p>Retrieve a keytab using LDAP credentials (this will typically be done by <b><a href="/docs/linux/man/1-ipa-join/">ipa-join</a>(1)</b> when enrolling a client using the <b><a href="/docs/linux/man/1-ipa-client-install/">ipa-client-install</a>(1)</b> command:</p>

<pre>   # ipa-getkeytab -s ipaserver.example.com -p host/foo.example.com -k /etc/krb5.keytab -D fqdn=foo.example.com,cn=computers,cn=accounts,dc=example,dc=com -w password</pre>
<p>Add and retrieve a keytab for a clustered HTTP service deployed on client1.example.com and client2.example.com (already enrolled), using the client-frontend.example.com host name:</p>

<pre>   # ipa host-add client-frontend.example.com --ip-address 10.1.2.3
   # ipa service-add HTTP/client-frontend.example.com
   # ipa service-allow-retrieve-keytab HTTP/client-frontend.example.com --hosts={client1.example.com,client2.example.com}
   # ipa server-allow-create-keytab HTTP/client-frontend.example.com --hosts=client1.example.com</pre>
<p> <br/> On client1, generate and retrieve a new keytab for client-frontend.example.com:</p>
<pre>   # kinit -k
   # ipa-getkeytab -p HTTP/client-frontend.example.com -k /tmp/http.keytab
</pre><p><br/> On client2, retrieve the existing keytab for client-frontend.example.com:</p><pre>   # kinit -k
   # ipa-getkeytab -r -p HTTP/client-frontend.example.com -k /tmp/http.keytab</pre>
 <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
<p>0 Success</p>
<p>1 Kerberos context initialization failed</p>
<p>2 Incorrect usage</p>
<p>3 Out of memory</p>
<p>4 Invalid service principal name</p>
<p>5 No Kerberos credentials cache</p>
<p>6 No Kerberos principal and no bind DN and password</p>
<p>7 Failed to open keytab</p>
<p>8 Failed to create key material</p>
<p>9 Setting keytab failed</p>
<p>10 Bind password required when using a bind DN</p>
<p>11 Failed to add key to keytab</p>
<p>12 Failed to close keytab</p>
