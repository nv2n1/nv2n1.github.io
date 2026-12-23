---

title: "derdump(1)"
name: "derdump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-derdump/"
description: "derdump_ – Dumps C-sequence strings from a DER encoded certificate file"
---

<p>derdump_ – Dumps C-sequence strings from a DER encoded certificate file</p> <h2>SYNOPSIS</h2>
<pre><code>derdump [-r]
    [-i input-file]
    [-o output-file]</code></pre><h2>STATUS</h2>
<p>This documentation is still work in progress. Please contribute to the initial review in <b>Mozilla NSS bug 836477</b>[1]</p> <h2>DESCRIPTION</h2>
<p><b>derdump </b>dumps C-sequence strings from a DER encode certificate file</p> <h2>OPTIONS</h2>
<p><b>-r </b></p>
<p>For formatted items, dump raw bytes as well</p>
<p><b>-i </b> <i>DER encoded file</i></p>
<p>Define an input file to use (default is stdin)</p>
<p><b>-o </b> <i>output file</i></p>
<p>Define an output file to use (default is stdout).</p> <h2>ADDITIONAL RESOURCES</h2>
<p>NSS is maintained in conjunction with PKI and security-related projects through Mozilla dn Fedora. The most closely-related project is Dogtag PKI, with a project wiki at <b>PKI Wiki</b>[2].</p>
<p>For information specifically about NSS, the NSS project wiki is located at <b>Mozilla NSS site</b>[3]. The NSS site relates directly to NSS code changes and releases.</p>
<p>Mailing lists: pki-devel@redhat.com and pki-users@redhat.com</p>
<p>IRC: Freenode at #dogtag-pki</p> <h2>AUTHORS</h2>
<p>The NSS tools were written and maintained by developers with Netscape, Red Hat, Sun, Oracle, Mozilla, and Google.</p>
<p>Authors: Gerhardus Geldenhuis &lt;gerhardus.geldenhuis@gmail.com&gt;. Elio Maldonado &lt;emaldona@redhat.com&gt;, Deon Lackey &lt;dlackey@redhat.com&gt;</p> <h2>LICENSE</h2>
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
