---
title: "efikeygen(1)"
name: "efikeygen"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efikeygen/"
description: "efikeygen – tool for generating keys for PE image signing for UEFI Secure Boot"
---

<p><code>efikeygen</code> – tool for generating keys for PE image signing for UEFI Secure Boot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>efikeygen</code></td> <td>⟨<code>-C</code> | <code>-k</code> | <code>-m</code>⟩ ⟨<code>-S</code> | <code>--signer</code> <var>nickname</var>⟩ <code>-n</code> <var>nickname</var> <code>-c</code> <var>common_name</var> [<code>-u</code> <var>url</var>] [<code>-s</code> <var>serial</var>] [<code>-d</code> <var>directory</var>] [<code>-t</code> <var>token</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>efikeygen</code> is a command line tool for generating keys and certificates to be used with pesign. These are standard X.509 certificates, and can potentially be generated with any certificate creation tool. <code>efikeygen</code> generates certificates with sensible options set for a key to be used for PE image signing for UEFI Secure Boot.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><code>-C</code> | <code>--ca</code></dt> 
<dd>Create a CA certificate</dd> 
<dt><code>-k</code> | <code>--kernel</code></dt> 
<dd>Create a kernel signing certificate <p>Not to be used for CA certificates</p> </dd> 
<dt><code>-m</code> | <code>--module</code></dt> 
<dd>Create a module signing certificate <p>Not to be used for CA certificates</p> </dd> 
<dt><code>-S</code> | <code>--self-sign</code></dt> 
<dd>Create a self-signed certificate</dd> 
<dt><code>--signer</code> <var>nickname</var></dt> 
<dd>Use the NSS certificate referred to by <var>nickname</var> as the issuing certificate</dd> 
<dt><code>-n</code> <var>nickname</var> | <code>-nickname</code> <var>nickname</var></dt> 
<dd>Set the new certificate nickname in the NSS database to <var>nickname</var></dd> 
<dt><code>-c</code> <var>common_name</var> | <code>--common-name</code> <var>common_name</var></dt> 
<dd>The X.509 Common Name for the generated certificate. This should be in rfc2253 syntax, i.e.: &quot;CN=John Doe,OU=editing,O=New York Times,L=New York,ST=NY,C=US&quot;</dd> 
<dt><code>-u</code> <var>url</var> | <code>--url</code> <var>url</var></dt> 
<dd>URL for information regarding this certificate and objects signed with it.</dd> 
<dt><code>-s</code> <var>serial</var> | <code>--serial</code> <var>serial</var></dt> 
<dd>Serial number for use with this key. A certificate is identified by its signer and its serial number, so it's best not to ever re-use this value with the same signer. By default, this value will be generated at random. It is not recommended to use this option to override that.</dd> 
<dt><code>-d</code> <var>directory</var> | <code>--dbdir</code> <var>directory</var></dt> 
<dd>The directory for the NSS key database (default: /etc/pki/pesign)</dd> 
<dt><code>-t</code> <var>token</var> | <code>--token</code> <var>token</var></dt> 
<dd>The NSS token name to use (default: pkcs11:token=NSS%20Certificate%20DB)</dd>
</dl> <h2>EXAMPLES</h2> <h3>YubiKey</h3>
<p>Here's how you create both a CA certificate and keypair and a kernel signing certificate and keypair, and import them into yubikey PIV devices:</p>
<p>Generate some keys:</p>
 <pre># Create a new CA key
host:~$ <b>efikeygen -C -n my-ca -S \</b>
<b>        -c &quot;CN=CA Person,OU=My Org's CA,O=My Org&quot; \</b>
<b>        -u https://myorg.example.com/ca/</b>

# Create a kernel signing key
host:~$ <b>efikeygen -n my-signer --signer my-ca -k \</b>
<b>        -c &quot;CN=Secure Boot Signer,OU=My Org's CA,O=My Org&quot; \</b>
<b>        -u https://myorg.example.com/ca/</b></pre> <p>Save the CA to a yubikey:</p>
 <pre># Save it in a PKCS-12 bundle
host:~$ <b>pk12util -d /etc/pki/pesign -o myca.pk12 -n my-ca</b>
Enter password for PKCS12 file: <b>&lt;type a password here&gt;</b>
Re-enter password: <b>&lt;type it again here&gt;</b>
pk12util: PKCS12 EXPORT SUCCESSFUL

# Import the key into the yubikey
host:~$ <b>yubico-piv-tool -s 9c -a import-key -K PKCS12 \</b>
<b>        -c -i myca.pk12</b>
Enter PEM pass phrase: <b>&lt;type the same password here&gt;</b>
Successfully imported a new private key.

# Import the certificate into the yubikey
host:~$ <b>yubico-piv-tool -s 9c -a import-certificate \</b>
<b>        -K PKCS12 -i myca.pk12</b>
Enter PEM pass phrase: <b>&lt;type the same password here&gt;</b>
Successfully imported a new certificate.

# Remove the CA cert from the NSS database
host:~$ <b>certutil -d /etc/pki/pesign -D -n my-ca</b></pre> <p>Now switch yubikeys and import the kernel signer onto another one</p>
 <pre># Save it in a PKCS-12 bundle
host:~$ <b>pk12util -d /etc/pki/pesign -o mysigner.pk12 -n my-signer</b>
Enter password for PKCS12 file: <b>&lt;type a password here&gt;</b>
Re-enter password: <b>&lt;type it again here&gt;</b>
pk12util: PKCS12 EXPORT SUCCESSFUL

# Import the key into the yubikey
host:~$ <b>yubico-piv-tool -s 9c -a import-key -K PKCS12 \</b>
<b>        -i mysigner.pk12</b>
Enter PEM pass phrase: <b>&lt;type the same password here&gt;</b>
Successfully imported a new private key.

# Import the certificate into the yubikey
host:~$ <b>yubico-piv-tool -s 9c -a import-certificate \</b>
<b>        -K PKCS12 -i mysigner.pk12</b>
Enter PEM pass phrase: <b>&lt;type it again here&gt;</b>
Successfully imported a new certificate.

# Remove the kernel signer from the NSS database
host:~$ <b>certutil -d /etc/pki/pesign -D -n my-signer</b></pre> <p>Once you have done this, you are prepared to sign binaries:</p>
 <pre># On each of these prompts, you have to enter the PIN for
# the Yubikey.  This and the strange choice of names are
# because PKCS-11 is horrible.  I'm sorry.
host:~$ <b>pesign -s -t 'Secure Boot Signer' \</b>
<b>        -c &quot;Certificate for Digital Signature&quot; \</b>
<b>        -i shimx64.efi -o shimx64.signed.efi</b>
Enter Password or Pin for &quot;Secure Boot Signer&quot;: <b>&lt;type the PIN here&gt;</b>
Enter passphrase for private key: <b>&lt;type it again here&gt;</b>
Enter passphrase for private key: <b>&lt;type it again here&gt;</b></pre> <p>Now verify that it worked:</p>
 <pre>host:~$ <b>pesign -i shimx64.signed.efi -l</b>
---------------------------------------------
certificate address is 0x7fbbae061468
Content was not encrypted.
Content is detached; signature cannot be verified.
The signer's common name is Secure Boot Signer
No signer email address.
Signing time: Wed May 15, 2019
There were certs or crls included.
---------------------------------------------</pre> <p>Yay!</p> <h3>OpenSC (smart card)</h3>
<p>Here's how you create both a CA certificate and keypair and a kernel signing certificate and keypair, and import them into CardOS Smart Card devices supported by OpenSC:</p>
<p>Optionally, format the card and initialize its PKCS15 data:</p>
 <pre># Format the card
host:~$ <b>cardos-tool -f</b>
Using reader with a card: Generic Smart Card Reader Interface [Smart Card Reader Interface] (20070818000000000) 00 00
card in administrative state, ok

# Initialize the card's PKCS15 data, set the Security Officer PIN and unlock
# code.
host:~$ <b>pkcs15-init -CT --so-pin $SOPIN --so-puk $SOPUK</b>
Using reader with a card: Generic Smart Card Reader Interface [Smart Card Reader Interface] (20070818000000000) 00 00

# Initialize the user PIN and unlock code, and label the token
host:~$ <b>pkcs15-init -P -a 1 --pin $PIN --puk $PUK \</b>
<b>        --so-pin $SOPIN --so-puk $SOPUK \</b>
<b>        --label &quot;myorg-sb-ca&quot;</b>
Using reader with a card: Generic Smart Card Reader Interface [Smart Card Reader Interface] (20070818000000000) 00 00</pre> <p>Generate keys and certificates:</p>
 <pre># Create a new CA key and certificate
host:~$ <b>efikeygen -C -n my-ca -S \</b>
<b>        -c &quot;CN=My Org's Secure Boot CA,OU=My Org's CA,O=My Org&quot; \</b>
<b>        -u https://myorg.example.com/ca/</b>

# Create a kernel signing key and cert
host:~$ <b>efikeygen -n my-signer --signer my-ca -k \</b>
<b>        -c &quot;CN=My Org's SB Signer,OU=My Org's CA,O=My Org&quot;\</b>
<b>        -u https://myorg.example.com/ca/</b></pre> <p>Get them onto the Smart Card</p>
 <pre># Save the CA key and certificate in a PKCS-12 bundle
host:~$ <b>pk12util -d /etc/pki/pesign -o my-ca.p12 -n my-ca</b><b></b>
<b>Enter password for PKCS12 file: </b><b>&lt;enter a password here&gt;</b>
Re-enter password: <b>&lt;type it again here&gt;</b>
pk12util: PKCS12 EXPORT SUCCESSFUL

# Import the PKCS-12 bundle onto the card
host:~$ <b>pkcs15-init --store-private-key my-ca.p12 \</b>
<b>        --format pkcs12 --auth-id 01 \</b>
<b>        --pin $PIN --so-pin $SOPIN --so-puk $SOPUK</b>
Using reader with a card: Generic Smart Card Reader Interface [Smart Card Reader Interface] (20070818000000000) 00 00
Importing 1 certificates:
   0: /CN=My Org's Secure Boot CA

# List the contents:
host:~$ <b>pkcs11-tool --module opensc-pkcs11.so -l --pin $PIN -O</b>
Using slot 1 with a present token (0x1)
Private Key Object; RSA
  label:      Private Key
  ID:         de61fac87e0315352e7b9a487377ace2f6354d9b
  Usage:      sign
Certificate Object, type = X.509 cert
  label:      /CN=My Org's Secure Boot CA
  ID:         de61fac87e0315352e7b9a487377ace2f6354d9b
Public Key Object; RSA 2048 bits
  label:      /CN=My Org's Secure Boot CA
  ID:         de61fac87e0315352e7b9a487377ace2f6354d9b
  Usage:      encrypt, verify

# Check and make sure nss can see the card
host:~$ <b>modutil -dbdir /etc/pki/pesign/ -list</b>
Listing of PKCS #11 Modules
-----------------------------------------------------------
  1. NSS Internal PKCS #11 Module
     slots: 2 slots attached
    status: loaded

     slot: NSS Internal Cryptographic Services
    token: NSS Generic Crypto Services

     slot: NSS User Private Key and Certificate Services
    token: NSS Certificate DB

  2. opensc-pkcs11
    library name: /usr/lib64/pkcs11/opensc-pkcs11.so
     slots: 2 slots attached
    status: loaded

     slot: Virtual hotplug slot
    token:

     slot: Generic Smart Card Reader Interface [Smart Card Read...
    token: OpenSC Card (myorg-sb-ca)
-----------------------------------------------------------

# Check and make sure NSS can see the certificate:
host:~$ <b>certutil -d /etc/pki/pesign -L \</b>
<b>        -h &quot;OpenSC Card (myorg-sb-ca)&quot;</b>
Certificate Nickname                             Trust Attributes
                                                 SSL,S/MIME,JAR/XPI

Enter Password or Pin for &quot;OpenSC Card (myorg-sb-ca)&quot;: <b>&lt;type the PIN here&gt;</b>
OpenSC Card (myorg-sb-ca):/CN=My Org's Secure Boot CA    u,u,u

# Remove the CA from the NSS database
host:~$ <b>certutil -d /etc/pki/pesign -D -n my-ca</b></pre> <p>Remember to switch cards and do the same thing with the signer, just as in the YubiKey example, then sign a binary with the signing key on a Smart Card and verify that it worked:</p>
 <pre># Sign the binary.  On each of these prompts, you have to enter
# the PIN for the Smart Card.  This and the strange choice of
# names are because PKCS-11 is horrible.  I'm sorry.
host:~$ <b>pesign -s -t &quot;OpenSC Card(myorg-sb-signer)&quot; \</b>
<b>        -c &quot;OpenSC Card (myorg-sb-signer):/CN=My Org's SB Signer&quot;\</b>
<b>        -i shimx64.efi -o shimx64.signed.efi</b>
Enter Password or Pin for &quot;My Org's SB Signer&quot;: <b>&lt;type the PIN here&gt;</b>
Enter passphrase for private key: <b>&lt;type the PIN here&gt;</b>
Enter passphrase for private key: <b>&lt;type the PIN here&gt;</b>

# Verify that it worked:
host:~$ <b>pesign -i shimx64.signed.efi -l</b>
---------------------------------------------
certificate address is 0x7fbbae061468
Content was not encrypted.
Content is detached; signature cannot be verified.
The signer's common name is My Org's SB Signer
No signer email address.
Signing time: Wed Jun 2, 2020
There were certs or crls included.
---------------------------------------------</pre> <p>Yay!</p> <h2>STANDARDS</h2>
<p><cite>B. Kaliski, <i>PKCS #7: Cryptographic Message Syntax v1.5</i>, <i>Internet Engineering Task Force</i>, RFC 2315, <a href="https://tools.ietf.org/html/rfc2315 ">https://tools.ietf.org/html/rfc2315 </a>, March 1998.</cite></p>
<p><cite>K. Moriarty, M. Nyström, S. Parkinson, A. Rusch, and M. Scott, <i>PKCS #12: Personal Information Exchange Syntax v1.1</i>, <i>Internet Engineering Task Force</i>, RFC 7292, <a href="https://tools.ietf.org/html/rfc7292 ">https://tools.ietf.org/html/rfc7292 </a>, July 2014.</cite></p>
<p><cite>PKCS11 Technical Committee, <i>PKCS#11: Cryptographic Token Interface Standard</i>, <i>OASIS</i>, <a href="https://www.cryptsoft.com/pkcs11doc/">https://www.cryptsoft.com/pkcs11doc/</a>.</cite></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-certutil/">certutil</a>(1), <a href="/docs/linux/man/1-modutil/">modutil</a>(1), <a href="/docs/linux/man/1-opensc-tool/">opensc-tool</a>(1), pesign(1), <a href="/docs/linux/man/1-pk12util/">pk12util</a>(1), <a href="/docs/linux/man/1-pkcs15-init/">pkcs15-init</a>(1), <a href="/docs/linux/man/1-yubico-piv-tool/">yubico-piv-tool</a>(1),</p> <h2>AUTHORS</h2>
<p>Peter Jones</p>
