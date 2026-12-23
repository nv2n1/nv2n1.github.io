---

title: "cmsutil(1)"
name: "cmsutil"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmsutil/"
description: "cmsutil – Performs basic cryptograpic operations, such as encryption and decryption, on Cryptographic Message Syntax (CMS) messages."
---

<p>cmsutil – Performs basic cryptograpic operations, such as encryption and decryption, on Cryptographic Message Syntax (CMS) messages.</p> <h2>SYNOPSIS</h2>
<pre><code>cmsutil [options] [[arguments]]</code></pre><h2>STATUS</h2>
<p>This documentation is still work in progress. Please contribute to the initial review in <b>Mozilla NSS bug 836477</b>[1]</p> <h2>DESCRIPTION</h2>
<p>The <b>cmsutil</b> command-line uses the S/MIME Toolkit to perform basic operations, such as encryption and decryption, on Cryptographic Message Syntax (CMS) messages.</p>
<p>To run cmsutil, type the command cmsutil option [arguments] where option and arguments are combinations of the options and arguments listed in the following section. Each command takes one option. Each option may take zero or more arguments. To see a usage string, issue the command without options.</p> <h2>OPTIONS AND ARGUMENTS</h2>
<p><b>Options</b></p>
<p>Options specify an action. Option arguments modify an action. The options and arguments for the cmsutil command are defined as follows:</p>
<p>-C</p>
<p>Encrypt a message.</p>
<p>-D</p>
<p>Decode a message.</p>
<p>-E</p>
<p>Envelope a message.</p>
<p>-O</p>
<p>Create a certificates-only message.</p>
<p>-S</p>
<p>Sign a message.</p>
<p><b>Arguments</b></p>
<p>Option arguments modify an action.</p>
<p>-b</p>
<p>Decode a batch of files named in infile.</p>
<p>-c content</p>
<p>Use this detached content (decode only).</p>
<p>-d dbdir</p>
<p>Specify the key/certificate database directory (default is &quot;.&quot;)</p>
<p>-e envfile</p>
<p>Specify a file containing an enveloped message for a set of recipients to which you would like to send an encrypted message. If this is the first encrypted message for that set of recipients, a new enveloped message will be created that you can then use for future messages (encrypt only).</p>
<p>-f pwfile</p>
<p>Use password file to set password on all PKCS#11 tokens.</p>
<p>-G</p>
<p>Include a signing time attribute (sign only).</p>
<p>-H hash</p>
<p>Use specified hash algorithm (default:SHA1).</p>
<p>-h num</p>
<p>Generate email headers with info about CMS message (decode only).</p>
<p>-i infile</p>
<p>Use infile as a source of data (default is stdin).</p>
<p>-k</p>
<p>Keep decoded encryption certs in permanent cert db.</p>
<p>-N nickname</p>
<p>Specify nickname of certificate to sign with (sign only).</p>
<p>-n</p>
<p>Suppress output of contents (decode only).</p>
<p>-o outfile</p>
<p>Use outfile as a destination of data (default is stdout).</p>
<p>-P</p>
<p>Include an S/MIME capabilities attribute.</p>
<p>-p password</p>
<p>Use password as key database password.</p>
<p>-r recipient1,recipient2, ...</p>
<p>Specify list of recipients (email addresses) for an encrypted or enveloped message. For certificates-only message, list of certificates to send.</p>
<p>-T</p>
<p>Suppress content in CMS message (sign only).</p>
<p>-u certusage</p>
<p>Set type of cert usage (default is certUsageEmailSigner).</p>
<p>-v</p>
<p>Print debugging information.</p>
<p>-Y ekprefnick</p>
<p>Specify an encryption key preference by nickname.</p> <h2>USAGE</h2>
<p>Encrypt Example</p>
 <pre>cmsutil -C [-i infile] [-o outfile] [-d dbdir] [-p password] -r &quot;recipient1,recipient2, . . .&quot; -e envfile
      </pre> <p>Decode Example</p>
 <pre>cmsutil -D [-i infile] [-o outfile] [-d dbdir] [-p password] [-c content] [-n] [-h num]
      </pre> <p>Envelope Example</p>
 <pre>cmsutil -E [-i infile] [-o outfile] [-d dbdir] [-p password] -r &quot;recipient1,recipient2, ...&quot;
      </pre> <p>Certificate-only Example</p>
 <pre>cmsutil -O [-i infile] [-o outfile] [-d dbdir] [-p password] -r &quot;cert1,cert2, . . .&quot;
      </pre> <p>Sign Message Example</p>
 <pre>cmsutil -S [-i infile] [-o outfile] [-d dbdir] [-p password] -N nickname[-TGP] [-Y ekprefnick]
      </pre> <h2>SEE ALSO</h2>
<p>certutil(1)</p> <h2>ADDITIONAL RESOURCES</h2>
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
