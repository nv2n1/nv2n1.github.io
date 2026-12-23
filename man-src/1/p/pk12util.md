---

title: "pk12util(1)"
name: "pk12util"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pk12util/"
description: "pk12util – Export and import keys and certificate to or from a PKCS #12 file and the NSS database"
---

<p>pk12util – Export and import keys and certificate to or from a PKCS #12 file and the NSS database</p> <h2>SYNOPSIS</h2>
<pre><code>pk12util
    [-i p12File|-l p12File|-o p12File]
    [-c keyCipher] [-C certCipher] [-d directory]
    [-h tokenname] [-m | --key-len keyLength]
    [-M hashAlg] [-n certname] [-P dbprefix] [-r] [-v]
    [--cert-key-len certKeyLength]
    [-k slotPasswordFile|-K slotPassword]
    [-w p12filePasswordFile|-W p12filePassword]</code></pre><h2>STATUS</h2>
<p>This documentation is still work in progress. Please contribute to the initial review in <b>Mozilla NSS bug 836477</b>[1]</p> <h2>DESCRIPTION</h2>
<p>The PKCS #12 utility, <b>pk12util</b>, enables sharing certificates among any server that supports PKCS #12. The tool can import certificates and keys from PKCS #12 files into security databases, export certificates, and list certificates and keys.</p> <h2>OPTIONS AND ARGUMENTS</h2>
<p><b>Options</b></p>
<p>-i p12file</p>
<p>Import keys and certificates from a PKCS #12 file into a security database.</p>
<p>-l p12file</p>
<p>List the keys and certificates in PKCS #12 file.</p>
<p>-o p12file</p>
<p>Export keys and certificates from the security database to a PKCS #12 file.</p>
<p><b>Arguments</b></p>
<p>-c keyCipher</p>
<p>Specify the key encryption algorithm.</p>
<p>-C certCipher</p>
<p>Specify the certiticate encryption algorithm.</p>
<p>-d directory</p>
<p>Specify the database directory into which to import to or export from certificates and keys.</p><p><b>pk12util</b> supports two types of databases: the legacy security databases (cert8.db, key3.db, and secmod.db) and new SQLite databases (cert9.db, key4.db, and pkcs11.txt). If the prefix <b>dbm:</b> is not used, then the tool assumes that the given databases are in the SQLite format.</p> <p>-h tokenname</p>
<p>Specify the name of the token to import into or export from.</p>
<p>-k slotPasswordFile</p>
<p>Specify the text file containing the slot's password.</p>
<p>-K slotPassword</p>
<p>Specify the slot's password.</p>
<p>-m | --key-len keyLength</p>
<p>Specify the desired length of the symmetric key to be used to encrypt the private key.</p>
<p>-M hashAlg</p>
<p>Specify the hash algorithm used in the pkcs #12 mac. This algorithm also specifies the HMAC used in the prf when using pkcs #5 v2.</p>
<p>--cert-key-len certKeyLength</p>
<p>Specify the desired length of the symmetric key to be used to encrypt the certificates and other meta-data.</p>
<p>-n certname</p>
<p>Specify the nickname of the cert and private key to export.</p><p>The nickname can also be a PKCS #11 URI. For example, if you have a certificate named &quot;my-server-cert&quot; on the internal certificate store, it can be unambiguously specified as &quot;pkcs11:token=NSS%20Certificate%20DB;object=my-server-cert&quot;. For details about the format, see RFC 7512.</p> <p>-P prefix</p>
<p>Specify the prefix used on the certificate and key databases. This option is provided as a special case. Changing the names of the certificate and key databases is not recommended.</p>
<p>-r</p>
<p>Dumps all of the data in raw (binary) form. This must be saved as a DER file. The default is to return information in a pretty-print ASCII format, which displays the information about the certificates and public keys in the p12 file.</p>
<p>-v</p>
<p>Enable debug logging when importing.</p>
<p>-w p12filePasswordFile</p>
<p>Specify the text file containing the pkcs #12 file password.</p>
<p>-W p12filePassword</p>
<p>Specify the pkcs #12 file password.</p> <h2>RETURN CODES</h2>
<p>•0 - No error</p>

<p>•1 - User Cancelled</p>

<p>•2 - Usage error</p>

<p>•6 - NLS init error</p>

<p>•8 - Certificate DB open error</p>

<p>•9 - Key DB open error</p>

<p>•10 - File initialization error</p>

<p>•11 - Unicode conversion error</p>

<p>•12 - Temporary file creation error</p>

<p>•13 - PKCS11 get slot error</p>

<p>•14 - PKCS12 decoder start error</p>

<p>•15 - error read from import file</p>

<p>•16 - pkcs12 decode error</p>

<p>•17 - pkcs12 decoder verify error</p>

<p>•18 - pkcs12 decoder validate bags error</p>

<p>•19 - pkcs12 decoder import bags error</p>

<p>•20 - key db conversion version 3 to version 2 error</p>

<p>•21 - cert db conversion version 7 to version 5 error</p>

<p>•22 - cert and key dbs patch error</p>

<p>•23 - get default cert db error</p>

<p>•24 - find cert by nickname error</p>

<p>•25 - create export context error</p>

<p>•26 - PKCS12 add password itegrity error</p>

<p>•27 - cert and key Safes creation error</p>

<p>•28 - PKCS12 add cert and key error</p>

<p>•29 - PKCS12 encode error</p> <h2>EXAMPLES</h2>
<p><b>Importing Keys and Certificates</b></p>
<p>The most basic usage of <b>pk12util</b> for importing a certificate or key is the PKCS #12 input file (<b>-i</b>) and some way to specify the security database being accessed (either <b>-d</b> for a directory or <b>-h</b> for a token).</p>
<p>pk12util -i p12File [-h tokenname] [-v] [-d directory] [-P dbprefix] [-k slotPasswordFile|-K slotPassword] [-w p12filePasswordFile|-W p12filePassword]</p>
<p>For example:</p>

 <pre># pk12util -i /tmp/cert-files/users.p12 -d /home/my/sharednssdb
Enter a password which will be used to encrypt your keys.
The password should be at least 8 characters long,
and should contain at least one non-alphabetic character.
Enter new password: 
Re-enter password: 
Enter password for PKCS12 file: 
pk12util: PKCS12 IMPORT SUCCESSFUL</pre> <p><b>Exporting Keys and Certificates</b></p>
<p>Using the <b>pk12util</b> command to export certificates and keys requires both the name of the certificate to extract from the database (<b>-n</b>) and the PKCS #12-formatted output file to write to. There are optional parameters that can be used to encrypt the file to protect the certificate material.</p>
<p>pk12util -o p12File -n certname [-c keyCipher] [-C certCipher] [-m|--key_len keyLen] [-n|--cert_key_len certKeyLen] [-d directory] [-P dbprefix] [-k slotPasswordFile|-K slotPassword] [-w p12filePasswordFile|-W p12filePassword]</p>
<p>For example:</p>
 <pre># pk12util -o certs.p12 -n Server-Cert -d /home/my/sharednssdb
Enter password for PKCS12 file: 
Re-enter password: </pre> <p><b>Listing Keys and Certificates</b></p>
<p>The information in a .p12 file are not human-readable. The certificates and keys in the file can be printed (listed) in a human-readable pretty-print format that shows information for every certificate and any public keys in the .p12 file.</p>
<p>pk12util -l p12File [-h tokenname] [-r] [-d directory] [-P dbprefix] [-k slotPasswordFile|-K slotPassword] [-w p12filePasswordFile|-W p12filePassword]</p>
<p>For example, this prints the default ASCII output:</p>
 <pre># pk12util -l certs.p12
Enter password for PKCS12 file: 
Key(shrouded):
    Friendly Name: Thawte Freemail Member's Thawte Consulting (Pty) Ltd. ID
    Encryption algorithm: PKCS #12 V2 PBE With SHA-1 And 3KEY Triple DES-CBC
        Parameters:
            Salt:
                45:2e:6a:a0:03:4d:7b:a1:63:3c:15:ea:67:37:62:1f
            Iteration Count: 1 (0x1)
Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number: 13 (0xd)
        Signature Algorithm: PKCS #1 SHA-1 With RSA Encryption
        Issuer: &quot;E=personal-freemail@thawte.com,CN=Thawte Personal Freemail C
            A,OU=Certification Services Division,O=Thawte Consulting,L=Cape T
            own,ST=Western Cape,C=ZA&quot;
    </pre> <p>Alternatively, the <b>-r</b> prints the certificates and then exports them into separate DER binary files. This allows the certificates to be fed to another application that supports .p12 files. Each certificate is written to a sequentially-number file, beginning with file0001.der and continuing through file000N.der, incrementing the number for every certificate:</p>
 <pre>pk12util -l test.p12 -r
Enter password for PKCS12 file: 
Key(shrouded):
    Friendly Name: Thawte Freemail Member's Thawte Consulting (Pty) Ltd. ID
    Encryption algorithm: PKCS #12 V2 PBE With SHA-1 And 3KEY Triple DES-CBC
        Parameters:
            Salt:
                45:2e:6a:a0:03:4d:7b:a1:63:3c:15:ea:67:37:62:1f
            Iteration Count: 1 (0x1)
Certificate    Friendly Name: Thawte Personal Freemail Issuing CA - Thawte Consulting
Certificate    Friendly Name: Thawte Freemail Member's Thawte Consulting (Pty) Ltd. ID
    </pre> <h2>PASSWORD ENCRYPTION</h2>
<p>PKCS #12 provides for not only the protection of the private keys but also the certificate and meta-data associated with the keys. Password-based encryption is used to protect private keys on export to a PKCS #12 file and, optionally, the associated certificates. If no algorithm is specified, the tool defaults to using PKCS #12 SHA-1 and 3-key triple DES for private key encryption. When not in FIPS mode, PKCS #12 SHA-1 and 40-bit RC4 is used for certificate encryption. When in FIPS mode, there is no certificate encryption. If certificate encryption is not wanted, specify <b>&quot;NONE&quot;</b> as the argument of the <b>-C</b> option.</p>
<p>The private key is always protected with strong encryption by default.</p>
<p>Several types of ciphers are supported.</p>
<p>PKCS #5 password-based encryption</p> 
<p>•PBES2 with AES-CBC-Pad as underlying encryption scheme (<b>&quot;AES-128-CBC&quot;</b>, <b>&quot;AES-192-CBC&quot;</b>, and <b>&quot;AES-256-CBC&quot;</b>)</p> <p>PKCS #12 password-based encryption</p> 
<p>•SHA-1 and 128-bit RC4 (<b>&quot;PKCS #12 V2 PBE With SHA-1 And 128 Bit RC4&quot;</b> or <b>&quot;RC4&quot;</b>)</p>

<p>•SHA-1 and 40-bit RC4 (<b>&quot;PKCS #12 V2 PBE With SHA-1 And 40 Bit RC4&quot;</b>) (used by default for certificate encryption in non-FIPS mode)</p>

<p>•SHA-1 and 3-key triple-DES (<b>&quot;PKCS #12 V2 PBE With SHA-1 And 3KEY Triple DES-CBC&quot;</b> or <b>&quot;DES-EDE3-CBC&quot;</b>)</p>

<p>•SHA-1 and 128-bit RC2 (<b>&quot;PKCS #12 V2 PBE With SHA-1 And 128 Bit RC2 CBC&quot;</b> or <b>&quot;RC2-CBC&quot;</b>)</p>

<p>•SHA-1 and 40-bit RC2 (<b>&quot;PKCS #12 V2 PBE With SHA-1 And 40 Bit RC2 CBC&quot;</b>)</p> <p>With PKCS #12, the crypto provider may be the soft token module or an external hardware module. If the cryptographic module does not support the requested algorithm, then the next best fit will be selected (usually the default). If no suitable replacement for the desired algorithm can be found, the tool returns the error <i>no security module can perform the requested operation</i>.</p> <h2>NSS DATABASE TYPES</h2>
<p>NSS originally used BerkeleyDB databases to store security information. The last versions of these <i>legacy</i> databases are:</p>

<p>•cert8.db for certificates</p>

<p>•key3.db for keys</p>

<p>•secmod.db for PKCS #11 module information</p>
<p>BerkeleyDB has performance limitations, though, which prevent it from being easily used by multiple applications simultaneously. NSS has some flexibility that allows applications to use their own, independent database engine while keeping a shared database and working around the access issues. Still, NSS requires more flexibility to provide a truly shared security database.</p>
<p>In 2009, NSS introduced a new set of databases that are SQLite databases rather than BerkleyDB. These new databases provide more accessibility and performance:</p>

<p>•cert9.db for certificates</p>

<p>•key4.db for keys</p>

<p>•pkcs11.txt, which is listing of all of the PKCS #11 modules contained in a new subdirectory in the security databases directory</p>
<p>Because the SQLite databases are designed to be shared, these are the <i>shared</i> database type. The shared database type is preferred; the legacy format is included for backward compatibility.</p>
<p>By default, the tools (<b>certutil</b>, <b>pk12util</b>, <b>modutil</b>) assume that the given security databases use the SQLite type Using the legacy databases must be manually specified by using the <b>dbm:</b> prefix with the given security directory. For example:</p>
 <pre># pk12util -i /tmp/cert-files/users.p12 -d dbm:/home/my/sharednssdb</pre> <p>To set the legacy database type as the default type for the tools, set the <b>NSS_DEFAULT_DB_TYPE</b> environment variable to <b>dbm</b>:</p>
 <pre>export NSS_DEFAULT_DB_TYPE=&quot;dbm&quot;</pre> <p>This line can be set added to the ~/.bashrc file to make the change permanent.</p>

<p>•https://wiki.mozilla.org/NSS_Shared_DB_Howto</p>
<p>For an engineering draft on the changes in the shared NSS databases, see the NSS project wiki:</p>

<p>•https://wiki.mozilla.org/NSS_Shared_DB</p> <h2>COMPATIBILITY NOTES</h2>
<p>The exporting behavior of <b>pk12util</b> has changed over time, while importing files exported with older versions of NSS is still supported.</p>
<p>Until the 3.30 release, <b>pk12util</b> used the UTF-16 encoding for the PKCS #5 password-based encryption schemes, while the recommendation is to encode passwords in UTF-8 if the used encryption scheme is defined outside of the PKCS #12 standard.</p>
<p>Until the 3.31 release, even when <b>&quot;AES-128-CBC&quot;</b> or <b>&quot;AES-192-CBC&quot;</b> is given from the command line, <b>pk12util</b> always used 256-bit AES as the underlying encryption scheme.</p>
<p>For historical reasons, <b>pk12util</b> accepts password-based encryption schemes not listed in this document. However, those schemes are not officially supported and may have issues in interoperability with other tools.</p> <h2>SEE ALSO</h2>
<p>certutil (1)</p>
<p>modutil (1)</p>
<p>The NSS wiki has information on the new database design and how to configure applications to use it.</p>

<p>•https://wiki.mozilla.org/NSS_Shared_DB_Howto</p>

<p>•https://wiki.mozilla.org/NSS_Shared_DB</p> <h2>ADDITIONAL RESOURCES</h2>
<p>For information about NSS and other tools related to NSS (like JSS), check out the NSS project wiki at <b>http://www.mozilla.org/projects/security/pki/nss/</b>. The NSS site relates directly to NSS code changes and releases.</p>
<p>Mailing lists: https://lists.mozilla.org/listinfo/dev-tech-crypto</p>
<p>IRC: Freenode at #dogtag-pki</p> <h2>AUTHORS</h2>
<p>The NSS tools were written and maintained by developers with Netscape, Red Hat, Sun, Oracle, Mozilla, and Google.</p>
<p>Authors: Elio Maldonado &lt;emaldona@redhat.com&gt;, Deon Lackey &lt;dlackey@redhat.com&gt;.</p> <h2>LICENSE</h2>
<p>Licensed under the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Mozilla NSS bug 836477</dd>
</dl>
<p>https://bugzilla.mozilla.org/show_bug.cgi?id=836477</p>
