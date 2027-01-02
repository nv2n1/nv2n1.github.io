---
title: "pesign(1)"
name: "pesign"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pesign/"
description: "pesign – tool for signing UEFI applications"
---

<p><code>pesign</code> – tool for signing UEFI applications</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pesign</code></td> <td><code>-i</code> <var>file</var> [<code>-o</code> <var>file</var>] [<code>-f</code>] [<code>-n</code> <var>directory</var>] [<code>-t</code> <var>token</var>] [<code>-c</code> <var>nickname</var>] [<code>-u</code> <var>number</var>] [<code>-m</code> <var>file</var>] [<code>-e</code> <var>file</var>] [<code>-I</code> <var>file</var>] [<code>-E</code> <var>file</var>] [<code>-R</code> <var>file</var>] [<code>-K</code> <var>file</var>] [<code>-C</code> <var>file</var>] [<code>-a</code>] [<code>-l</code>] [<code>-S</code>] [<code>-v</code>] ⟨<code>-s</code> | <code>-D</code> [<code>-N</code>] | <code>-r</code> | <code>-h</code> [<code>-d</code> <var>digest</var>] [<code>-P</code> | <code>-p</code>]⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pesign</code> is a command line tool for manipulating signatures and cryptographic digests of UEFI applications.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code> <var>file</var> | <code>--in</code> <var>file</var></dt> 
<dd>Input PE <var>file</var> for signing</dd> 
<dt><code>-o</code> <var>file</var> | <code>--out</code> <var>file</var></dt> 
<dd>Output PE <var>file</var> for signing</dd> 
<dt><code>-f</code> | <code>--force</code></dt> 
<dd>Overwrite existing file specified with <code>--out</code></dd> 
<dt><code>-n</code> <var>directory</var> | <code>--certdir</code> <var>directory</var></dt> 
<dd>Use the NSS Database in <var>directory</var> (default: /etc/pki/pesign)</dd> 
<dt><code>-t</code> <var>token</var> | <code>--token</code> <var>token</var></dt> 
<dd>Use the NSS token named <var>token</var></dd> 
<dt><code>-c</code> <var>nickname</var> | <code>--certificate</code> <var>nickname</var></dt> 
<dd>Use the certificate called <var>nickname</var> in the NSS Database</dd> 
<dt><code>-u</code> <var>number</var> | <code>--signature-number</code> <var>number</var></dt> 
<dd>Signature number, indexed from 0, for use with <code>--remove-signature,</code> <code>--export-signature,</code> or <code>--show-signature</code> (default: <i>0</i>)</dd> 
<dt><code>-m</code> <var>file</var> | <code>--import-signature</code> <var>file</var></dt> 
<dd>Import <b>Authenticode</b> signature from <var>file</var></dd> 
<dt><code>-e</code> <var>file</var> | <code>--export-signature</code> <var>file</var></dt> 
<dd>Export <b>Authenticode</b> signature to <var>file</var></dd> 
<dt><code>-I</code> <var>file</var> | <code>--import-signed-attributes</code> <var>file</var></dt> 
<dd>Import <b>PKCS-7</b> <i>SignedAttributes</i> (with no signature) from <var>file</var></dd> 
<dt><code>-E</code> <var>file</var> | <code>--export-signed-attributes</code> <var>file</var></dt> 
<dd>Export <b>PKCS-7</b> <i>SignedAttributes</i> (with no signature) to <var>file</var></dd> 
<dt><code>-R</code> <var>file</var> | <code>--import-raw-signature</code> <var>file</var></dt> 
<dd>Import signature digest from <var>file</var></dd> 
<dt><code>-K</code> <var>file</var> | <code>--export-pubkey</code> <var>file</var></dt> 
<dd>Export public key from the NSS Database specified by <code>--token</code> and <code>--certificate</code> to <var>file</var></dd> 
<dt><code>-C</code> <var>file</var> | <code>--export-cert</code> <var>file</var></dt> 
<dd>Export certificate from the NSS Database specified by <code>--token</code> and <code>--certificate</code> to <var>file</var></dd> 
<dt><code>-a</code> | <code>--ascii-armor</code></dt> 
<dd>When exporting certificates, encode them in <i>ascii-armor</i></dd> 
<dt><code>-l</code> | <code>--list-signatures</code></dt> 
<dd>List signatures</dd> 
<dt><code>-S</code> | <code>--show-signature</code></dt> 
<dd>Show information about signatures</dd> 
<dt><code>-v</code> | <code>--verbose</code></dt> 
<dd>Be more verbose</dd> 
<dt><code>-s</code> | <code>--sign</code></dt> 
<dd>Create a new signature</dd> 
<dt><code>-D</code> | <code>--daemonize</code></dt> 
<dd>Run as a daemon</dd> 
<dt><code>-N</code> | <code>--nofork</code></dt> 
<dd>Do not fork when daemonizing (daemon runs in foreground)</dd> 
<dt><code>-r</code> | <code>--remove-signature</code></dt> 
<dd>Remove signature</dd> 
<dt><code>-h</code> | <code>--hash</code></dt> 
<dd>Display the <b>Authenticode</b> hash of the binary</dd> 
<dt><code>-d</code> <var>digest</var> | <code>--digest-type</code> <var>digest</var></dt> 
<dd>Use the cryptorgaphic <var>digest</var> with <code>--hash</code> (use <var>help</var> to list options) (default: <i>sha256</i>)</dd> 
<dt><code>-P</code> | <code>--padding</code> | <code>-p</code> | <code>--nopadding</code></dt> 
<dd>Do or do not pad the binary according to <b>PE 9.3</b> rules before signing or hashing (default: <code>--padding</code>) <p>Padding is recommended (and in many circumstances required) even for binaries which predate the current PE spec, and is enabled by default as of pesign 113.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Signing with the certificate and private key in individual files</h3>
<p>If you have a certificate file and private key file, the following steps may be used to sign a PE image:</p>
 <pre># Create a pkcs12 file from private key and certificate file.
host:~$ <b>openssl pkcs12 -export -out foo_key.p12 \</b>
<b>        -inkey signing_key.pem -in xyz_cert.x509.pem</b>

# Import pkcs12 file into pesign db
host:~$ <b>pk12util -i foo_key.p12 -d /etc/pki/pesign</b>

# Do the signing
host:~$ <b>pesign -c my-signing-cert -s \</b>
<b>        -i foo.unsigned.efi -o foo.signed.efi</b></pre> <p>Please note that this is just an example, and that recommended best practice is to always store private keys in a <i>FIPS 140-2</i> Hardware Security Module (HSM), level 2 or higher.</p> <h3>Signing using an HSM</h3>
<p>If you have a key pair in your HSM and your HSM vendor provides a PKCS-11 library, you can use it with NSS directly:</p>
 <pre># Add the HSM PKCS-11 library to the NSS database
host:~$ <b>modutil -dbdir /etc/pki/pesign -add vendor-engine \</b>
<b>        -libfile /usr/lib64/pkcs11/vendor-engine.so</b>
WARNING: Performing this operation while the browser is running
could cause corruption of your security databases. If the browser
is currently running, you should exit browser before continuing
this operation. Type
'q &lt;enter&gt;' to abort, or &lt;enter&gt; to continue: <b>&lt;type enter here&gt;</b>

Module &quot;vendor-engine&quot; added to database.

# List the added module
host:~$ <b>modutil -dbdir /etc/pki/pesign -list</b>
-----------------------------------------------------------
  1. NSS Internal PKCS #11 Module
	   uri: pkcs11:library-manufacturer=Mozilla%20Foundation;library-description=NSS%20Internal%20Crypto%20Services;library-version=3.52
	 slots: 2 slots attached
	status: loaded

	 slot: NSS Internal Cryptographic Services
	token: NSS Generic Crypto Services
	  uri: pkcs11:token=NSS%20Generic%20Crypto%20Services;manufacturer=Mozilla%20Foundation;serial=0000000000000000;model=NSS%203

	 slot: NSS User Private Key and Certificate Services
	token: NSS Certificate DB
	  uri: pkcs11:token=NSS%20Certificate%20DB;manufacturer=Mozilla%20Foundation;serial=0000000000000000;model=NSS%203

  2. opensc-pkcs11.so
	library name: /usr/lib64/pkcs11/opensc-pkcs11.so
	   uri: pkcs11:library-manufacturer=OpenSC%20Project;library-description=OpenSC%20smartcard%20framework;library-version=0.20
	 slots: 1 slot attached
	status: loaded

	 slot: Generic Smart Card Reader Interface [Smart Card Reader Interf...
	token: OpenSC Card (myorg-sb-signer)
	  uri: pkcs11:token=OpenSC%20Card%20(myorg-sb-signer);manufacturer=OpenSC%20Project;serial=56516a130f35;model=PKCS%2315
-----------------------------------------------------------

# List certs in tokens
host:~$ <b>certutil -d /etc/pki/pesign \</b>
<b>        -h &quot;OpenSC Card (myorg-sb-signer)&quot; -L</b>
Certificate Nickname                             Trust Attributes
                                                 SSL,S/MIME,JAR/XPI

Enter Password or Pin for &quot;OpenSC Card (myorg-sb-signer)&quot;: <b>&lt;type the PIN here&gt;</b>
OpenSC Card (myorg-sb-signer):/CN=My Org's SB Signer    u,u,u

# Sign with private key in HSM
host:~$ <b>pesign -t &quot;OpenSC Card (myorg-sb-signer)&quot; \</b>
<b>        -c &quot;OpenSC Card (myorg-sb-signer):/CN=My Org's SB Signer&quot; \</b>
<b>        -s -i foo.unsigned.efi -o foo.efi</b></pre> <h3>Signing using an HSM with an OpenSSL Engine</h3>
<p>If you have a key pair in your HSM but can't access it directly, but do have access to the openssl command line tool configured with your vendor's libraries, you can still use <code>pesign</code> to sign your PE binaries:</p>
 <pre># Import the public certificate into the NSS Database
host:~$ <b>certutil -d /etc/pki/pesign -A -n myorg-sb-signer \</b>
<b>        -t ,,u -i myorg-sb-signer.cer</b>

# Export the PKCS-7 SignedAttributes section pesign generates
host:~$ <b>pesign -i foo.unsigned.efi -E foo.sattrs.bin</b>

# Generate a signature using OpenSSL
host:~$ <b>openssl dgst -sha256 -sign $KEY \</b>
<b>        --keyform ENGINE --engine $ENGINEID \</b>
<b>        -out foo.sattrs.sig foo.sattrs.bin</b>

# Import the signature with the original SignedAttributes into
# the PE binary
host:~$ <b>pesign -c myorg-sb-signer \</b>
<b>        -R foo.sattrs.sig -I foo.sattrs.bin \</b>
<b>        -i foo.unsigned.efi -o foo.efi</b></pre> <h2><b>STANDARDS</b></h2>
<p><cite><b>B. Kaliski</b><b>,</b> <i><b>PKCS #7: Cryptographic Message Syntax v1.5</b></i><b>,</b> <i><b>Internet Engineering Task Force</b></i><b>,</b> <b>RFC 2315</b><b>,</b> <a href="https://tools.ietf.org/html/rfc2315 "><b>https://tools.ietf.org/html/rfc2315 </b></a><b>,</b> <b>March 1998</b><b>.</b></cite></p>
<p><cite><b>K. Moriarty</b><b>,</b> <b>M. Nyström</b><b>,</b> <b>S. Parkinson</b><b>,</b> <b>A. Rusch</b><b>,</b> <b>and</b> <b>M. Scott</b><b>,</b> <i><b>PKCS #12: Personal Information Exchange Syntax v1.1</b></i><b>,</b> <i><b>Internet Engineering Task Force</b></i><b>,</b> <b>RFC 7292</b><b>,</b> <a href="https://tools.ietf.org/html/rfc7292 "><b>https://tools.ietf.org/html/rfc7292 </b></a><b>,</b> <b>July 2014</b><b>.</b></cite></p>
<p><cite><b>PKCS11 Technical Committee</b><b>,</b> <i><b>PKCS#11: Cryptographic Token Interface Standard</b></i><b>,</b> <i><b>OASIS</b></i><b>,</b> <a href="https://www.cryptsoft.com/pkcs11doc/"><b>https://www.cryptsoft.com/pkcs11doc/</b></a><b>.</b></cite></p>
<p><cite><b>M. Nyström</b><b>,</b> <i><b>PKCS #15—A Cryptographic-Token Information Format Standard</b></i><b>,</b> <i><b>RSA Laboratories</b></i><b>,</b> <a href="https://www.usenix.org/legacy/events/smartcard99/full_papers/nystrom/nystrom.pdf "><b>https://www.usenix.org/legacy/events/smartcard99/full_papers/nystrom/nystrom.pdf </b></a><b>,</b> <b>1999</b><b>.</b></cite></p>
<p><cite><i><b>Portable Executable</b></i><b>,</b> <i><b>Microsoft</b></i><b>,</b> <a href="https://docs.microsoft.com/en-us/windows/win32/debug/pe-format "><b>https://docs.microsoft.com/en-us/windows/win32/debug/pe-format </b></a><b>,</b> <b>August 26, 2019</b><b>.</b></cite></p>
<p><cite><i><b>Windows Authenticode Portable Executable Signature Format</b></i><b>,</b> <i><b>Microsoft</b></i><b>,</b> <a href="https://web.archive.org/web/20130518222430/http://download.microsoft.com/download/9/c/5/9c5b2167-8017-4bae-9fde-d599bac8184a/Authenticode_PE.docx "><b>https://web.archive.org/web/20130518222430/http://download.microsoft.com/download/9/c/5/9c5b2167-8017-4bae-9fde-d599bac8184a/Authenticode_PE.docx </b></a><b>,</b> <b>March 21, 2008</b><b>.</b></cite></p>
<p><cite><i><b>Federal Information Processing Standard 140-2</b></i><b>,</b> <i><b>United States Department of Commerce</b></i><b>,</b> <b>FIPS 140-2</b><b>,</b> <a href="http://csrc.nist.gov/publications/PubsFIPS.html "><b>http://csrc.nist.gov/publications/PubsFIPS.html </b></a><b>,</b> <b>National Institute of Standards and Technology</b><b>.</b></cite></p> <h2><b>SEE ALSO</b></h2>
<p><b>certutil</b><b>(</b><b>1</b><b>)</b><b>,</b> <b>efikeygen</b><b>(</b><b>1</b><b>)</b><b>,</b> <b>modutil</b><b>(</b><b>1</b><b>)</b><b>,</b> <b>opensc-tool</b><b>(</b><b>1</b><b>)</b><b>,</b> <b>openssl</b><b>(</b><b>1ssl</b><b>)</b><b>,</b> <b>openssl-dgst</b><b>(</b><b>1ssl</b><b>)</b><b>,</b> <b>pesign-client</b><b>(</b><b>1</b><b>)</b><b>,</b> <b>pk12util</b><b>(</b><b>1</b><b>)</b><b>,</b> <b>pkcs15-init</b><b>(</b><b>1</b><b>)</b><b>,</b></p> <h2><b>AUTHORS</b></h2>
<p><b>Peter Jones</b> <br/> <b>Vikas Charak </b>(examples)</p>
