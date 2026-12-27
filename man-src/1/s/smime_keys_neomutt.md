---
title: "smime_keys_neomutt(1)"
name: "smime_keys_neomutt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smime_keys_neomutt/"
description: "smime_keys – Utility to add S/MIME certificate to the internal database used by neomutt"
---

<p>smime_keys – Utility to add S/MIME certificate to the internal database used by neomutt</p> <h2>SYNTAX</h2>
<p><b>smime_keys</b> &lt;operation&gt; [file(s) | keyID [file(s)]]</p> <h2>DESCRIPTION</h2>
<p>The purpose of this tool is to manipulate the internal database of S/MIME certificates used by neomutt to sign mail messages which will be sent or to verify mail messages received and signed with S/MIME.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>init</b></dt> 
<dd>no files needed, inits directory structure.</dd> 
<dt><b>refresh</b></dt> 
<dd>no files needed. refreshes index files, including trust flag/expiration.</dd> 
<dt><b>list</b></dt> 
<dd>lists the certificates stored in database.</dd> 
<dt><b>label</b></dt> 
<dd>keyID required. changes/removes/adds label.</dd> 
<dt><b>remove</b></dt> 
<dd>keyID required.</dd> 
<dt><b>verify</b></dt> 
<dd>1=keyID and optionally 2=CRL. Verifies the certificate chain, and optionally whether this certificate is included in supplied CRL (PEM format). Note: to verify all certificates at the same time, replace keyID with &quot;all&quot;.</dd> 
<dt><b>add_cert</b></dt> 
<dd>certificate required.</dd> 
<dt><b>add_chain</b></dt> 
<dd>three files reqd: 1=Key, 2=certificate plus 3=intermediate certificate(s).</dd> 
<dt><b>add_p12</b></dt> 
<dd>one file reqd. Adds keypair to database. file is PKCS12 (e.g. export from netscape).</dd> 
<dt><b>add_pem</b></dt> 
<dd>one file reqd. Adds keypair to database. (file was converted from e.g. PKCS12).</dd> 
<dt><b>add_root</b></dt> 
<dd>one file reqd. Adds PEM root certificate to the location specified within muttrc (smime_verify_* command).</dd>
</dl> <h2>NO WARRANTIES</h2>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>NeoMutt Home Page: https://neomutt.org/</p>
