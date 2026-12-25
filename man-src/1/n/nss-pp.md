---
title: "nss-pp(1)"
name: "nss-pp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nss-pp/"
description: "pp – Prints certificates, keys, crls, and pkcs7 files"
---

<p>pp – Prints certificates, keys, crls, and pkcs7 files</p> <h2>SYNOPSIS</h2>
<pre><code>pp -t type [-a] [-i input] [-o output] [-u] [-w]</code></pre><h2>STATUS</h2>
<p>This documentation is still work in progress. Please contribute to the initial review in <b>Mozilla NSS bug 836477</b>[1]</p> <h2>DESCRIPTION</h2>
<p><b>pp </b>pretty-prints private and public key, certificate, certificate-request, pkcs7, pkcs12 or crl files</p> <h2>OPTIONS</h2>
<p><b>-t </b> <i>type</i></p>
<p>specify the input, one of {private-key | public-key | certificate | certificate-request | pkcs7 | pkcs12 | crl | name}</p> <p><b>-a </b></p>
<p>Input is in ascii encoded form (RFC1113)</p>
<p><b>-i </b> <i>inputfile</i></p>
<p>Define an input file to use (default is stdin)</p>
<p><b>-o </b> <i>outputfile</i></p>
<p>Define an output file to use (default is stdout)</p>
<p><b>-u </b></p>
<p>Use UTF-8 (default is to show non-ascii as .)</p>
<p><b>-w </b></p>
<p>Don't wrap long output lines</p> <h2>ADDITIONAL RESOURCES</h2>
<p>NSS is maintained in conjunction with PKI and security-related projects through Mozilla and Fedora. The most closely-related project is Dogtag PKI, with a project wiki at <b>PKI Wiki</b>[2].</p>
<p>For information specifically about NSS, the NSS project wiki is located at <b>Mozilla NSS site</b>[3]. The NSS site relates directly to NSS code changes and releases.</p>
<p>Mailing lists: pki-devel@redhat.com and pki-users@redhat.com</p>
<p>IRC: Freenode at #dogtag-pki</p> <h2>AUTHORS</h2>
<p>The NSS tools were written and maintained by developers with Netscape, Red Hat, Sun, Oracle, Mozilla, and Google.</p>
<p>Authors: Elio Maldonado &lt;emaldona@redhat.com&gt;, Deon Lackey &lt;dlackey@redhat.com&gt;.</p> <h2>LICENSE</h2>
<p>Licensed under the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Mozilla NSS bug 836477</dd>
</dl>
<p>https://bugzilla.mozilla.org/show_bug.cgi?id=836477</p>
<dl> 
<dt> 2.</dt> 
<dd>PKI Wiki</dd>
</dl>
<p>http://pki.fedoraproject.org/wiki/</p>
<dl> 
<dt> 3.</dt> 
<dd>Mozilla NSS site</dd>
</dl>
<p>http://www.mozilla.org/projects/security/pki/nss/</p>
