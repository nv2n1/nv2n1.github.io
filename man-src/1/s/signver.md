---

title: "signver(1)"
name: "signver"
section: "1"
letter: "s"
url: "/docs/linux/man/1-signver/"
description: "signver – Verify a detached PKCS#7 signature for a file."
---

<p>signver – Verify a detached PKCS#7 signature for a file.</p> <h2>SYNOPSIS</h2>
<pre><code>signtool -A | -V -d directory [-a]
    [-i input_file] [-o output_file]
    [-s signature_file] [-v]</code></pre><h2>STATUS</h2>
<p>This documentation is still work in progress. Please contribute to the initial review in <b>Mozilla NSS bug 836477</b>[1]</p> <h2>DESCRIPTION</h2>
<p>The Signature Verification Tool, <b>signver</b>, is a simple command-line utility that unpacks a base-64-encoded PKCS#7 signed object and verifies the digital signature using standard cryptographic techniques. The Signature Verification Tool can also display the contents of the signed object.</p> <h2>OPTIONS</h2>
<p>-A</p>
<p>Displays all of the information in the PKCS#7 signature.</p>
<p>-V</p>
<p>Verifies the digital signature.</p>
<p>-d <i>directory</i></p>
<p>Specify the database directory which contains the certificates and keys.</p><p><b>signver</b> supports two types of databases: the legacy security databases (cert8.db, key3.db, and secmod.db) and new SQLite databases (cert9.db, key4.db, and pkcs11.txt). If the prefix <b>dbm:</b> is not used, then the tool assumes that the given databases are in the SQLite format.</p> <p>-a</p>
<p>Sets that the given signature file is in ASCII format.</p>
<p>-i <i>input_file</i></p>
<p>Gives the input file for the object with signed data.</p>
<p>-o <i>output_file</i></p>
<p>Gives the output file to which to write the results.</p>
<p>-s <i>signature_file</i></p>
<p>Gives the input file for the digital signature.</p>
<p>-v</p>
<p>Enables verbose output.</p> <h2>EXTENDED EXAMPLES</h2> <h3>Verifying a Signature</h3>
<p>The <b>-V</b> option verifies that the signature in a given signature file is valid when used to sign the given object (from the input file).</p>
 <pre>signver -V -s <i>signature_file</i> -i <i>signed_file</i> -d /home/my/sharednssdb
signatureValid=yes</pre> <h3>Printing Signature Data</h3>
<p>The <b>-A</b> option prints all of the information contained in a signature file. Using the <b>-o</b> option prints the signature file information to the given output file rather than stdout.</p>
 <pre>signver -A -s <i>signature_file</i> -o <i>output_file</i></pre> <h2>NSS DATABASE TYPES</h2>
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
 <pre># signver -A -s <i>signature</i> -d dbm:/home/my/sharednssdb</pre> <p>To set the legacy database type as the default type for the tools, set the <b>NSS_DEFAULT_DB_TYPE</b> environment variable to <b>dbm</b>:</p>
 <pre>export NSS_DEFAULT_DB_TYPE=&quot;dbm&quot;</pre> <p>This line can be added to the ~/.bashrc file to make the change permanent for the user.</p>

<p>•https://wiki.mozilla.org/NSS_Shared_DB_Howto</p>
<p>For an engineering draft on the changes in the shared NSS databases, see the NSS project wiki:</p>

<p>•https://wiki.mozilla.org/NSS_Shared_DB</p> <h2>SEE ALSO</h2>
<p>signtool (1)</p>
<p>The NSS wiki has information on the new database design and how to configure applications to use it.</p>

<p>•Setting up the shared NSS database</p><p>https://wiki.mozilla.org/NSS_Shared_DB_Howto</p> 
<p>•Engineering and technical information about the shared NSS database</p><p>https://wiki.mozilla.org/NSS_Shared_DB</p> <h2>ADDITIONAL RESOURCES</h2>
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
