---

title: "vfychain(1)"
name: "vfychain"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfychain/"
description: "vfychain_ – vfychain [options] [revocation options] certfile [[options] certfile] ..."
---

<p>vfychain_ – vfychain [options] [revocation options] certfile [[options] certfile] ...</p> <h2>SYNOPSIS</h2>
<pre><code>vfychain</code></pre><h2>STATUS</h2>
<p>This documentation is still work in progress. Please contribute to the initial review in <b>Mozilla NSS bug 836477</b>[1]</p> <h2>DESCRIPTION</h2>
<p>The verification Tool, <b>vfychain</b>, verifies certificate chains. <b>modutil</b> can add and delete PKCS #11 modules, change passwords on security databases, set defaults, list module contents, enable or disable slots, enable or disable FIPS 140-2 compliance, and assign default providers for cryptographic operations. This tool can also create certificate, key, and module security database files.</p>
<p>The tasks associated with security module database management are part of a process that typically also involves managing key databases and certificate databases.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>the following certfile is base64 encoded</p>
<p><b>-b </b> <i>YYMMDDHHMMZ</i></p>
<p>Validate date (default: now)</p>
<p><b>-d </b> <i>directory</i></p>
<p>database directory</p>
<p><b>-f </b></p>
<p>Enable cert fetching from AIA URL</p>
<p><b>-o </b> <i>oid</i></p>
<p>Set policy OID for cert validation(Format OID.1.2.3)</p>
<p><b>-p </b></p>
<p>Use PKIX Library to validate certificate by calling:</p><p>* CERT_VerifyCertificate if specified once,</p>
<p>* CERT_PKIXVerifyCert if specified twice and more.</p> <p><b>-r </b></p>
<p>Following certfile is raw binary DER (default)</p>
<p><b>-t</b></p>
<p>Following cert is explicitly trusted (overrides db trust)</p>
<p><b>-u </b> <i>usage</i></p>
<p>0=SSL client, 1=SSL server, 2=SSL StepUp, 3=SSL CA, 4=Email signer, 5=Email recipient, 6=Object signer, 9=ProtectedObjectSigner, 10=OCSP responder, 11=Any CA</p>
<p><b>-T </b></p>
<p>Trust both explicit trust anchors (-t) and the database. (Without this option, the default is to only trust certificates marked -t, if there are any, or to trust the database if there are certificates marked -t.)</p>
<p><b>-v </b></p>
<p>Verbose mode. Prints root cert subject(double the argument for whole root cert info)</p>
<p><b>-w </b> <i>password</i></p>
<p>Database password</p>
<p><b>-W </b> <i>pwfile</i></p>
<p>Password file</p>

<p>Revocation options for PKIX API (invoked with -pp options) is a collection of the following flags: [-g type [-h flags] [-m type [-s flags]] ...] ...</p><p>Where:</p> <p><b>-g </b> <i>test-type</i></p>
<p>Sets status checking test type. Possible values are &quot;leaf&quot; or &quot;chain&quot;</p>
<p><b>-g </b> <i>test type</i></p>
<p>Sets status checking test type. Possible values are &quot;leaf&quot; or &quot;chain&quot;.</p>
<p><b>-h </b> <i>test flags</i></p>
<p>Sets revocation flags for the test type it follows. Possible flags: &quot;testLocalInfoFirst&quot; and &quot;requireFreshInfo&quot;.</p>
<p><b>-m </b> <i>method type</i></p>
<p>Sets method type for the test type it follows. Possible types are &quot;crl&quot; and &quot;ocsp&quot;.</p>
<p><b>-s </b> <i>method flags</i></p>
<p>Sets revocation flags for the method it follows. Possible types are &quot;doNotUse&quot;, &quot;forbidFetching&quot;, &quot;ignoreDefaultSrc&quot;, &quot;requireInfo&quot; and &quot;failIfNoInfo&quot;.</p> <h2>ADDITIONAL RESOURCES</h2>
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
