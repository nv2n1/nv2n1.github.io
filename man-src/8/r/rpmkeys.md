---
title: "rpmkeys(8)"
name: "rpmkeys"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpmkeys/"
description: "rpmkeys – RPM Keyring"
---

<p>rpmkeys – RPM Keyring</p> <h2>SYNOPSIS</h2>
<p>rpmkeys {-K|--checksig} [options] PACKAGE_FILE ...</p><p>rpmkeys {-d|--delete|-e|--erase} [options] FINGERPRINT ...</p><p>rpmkeys {-x|--export} [options] [FINGERPRINT ...]</p><p>rpmkeys {-i|--import} [options] PUBKEY ...</p><p>rpmkeys {-l|--list} [options] [FINGERPRINT ...]</p><p>rpmkeys --rebuild [options] [rebuild-options]</p><h2>DESCRIPTION</h2>
<p><b>rpmkeys</b> is used for manipulating the <b>rpm</b> keyring and verifying package digital signatures with the contained keys.</p>
<p>For all available operations, see <b>OPERATIONS</b>.</p> <h2>OPERATIONS</h2>
<p><b>-K</b>, <b>--checksig</b></p>
<p>Verify the digests and signatures contained in <i>PACKAGE_FILE</i> to ensure the integrity and origin of the package. See <b>VERIFICATION</b> <b>POLICY</b> for details of operation.</p>
<p><b>-d</b>, <b>--delete</b>, <b>-e</b>, <b>--erase</b></p>
<p>Erase the key(s) designated by <i>FINGERPRINT</i>. The <b>--delete</b> and <b>-d</b> options are deprecated.</p>
<p><b>-x</b>, <b>--export</b></p>
<p>Output the key(s) designated by <i>FINGERPRINT</i> using an ASCII-armor encoding. If <i>FINGERPRINT</i> is not specified, output all keys.</p>
<p><b>--import</b></p>
<p>Import ASCII-armored public keys. Digital signatures cannot be verified without the corresponding public key (aka certificate).</p>
<p><b>-l</b>, <b>--list</b></p>
<p>List currently imported public key(s) (aka certificates) by their fingerprint and user ID. If no fingerprints are specified, list all keys.</p>
<p><b>--rebuild</b></p>
<p>Recreate the public key storage. Update to the latest format and drop unreadable keys.</p> <h2>ARGUMENTS</h2>
<p><i>FINGERPRINT</i></p>
<p>The handle used for all operations on the keys.</p><p><i>PACKAGE_FILE</i></p><p>An <b>rpm</b> package file or a manifest.</p><p><i>PUBKEY</i></p><p>An ASCII-armored OpenPGP public key (aka certificate).</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all <b>rpm</b> executables.</p> <h2>REBUILD OPTIONS</h2>
<p><b>--from</b> &lt;<b>fs</b>|<b>openpgp</b>|<b>rpmdb</b>&gt;</p>
<p>Use the keys from the specified backend to rebuild the currently configured keystore backend. This can be used to convert from one key storage to another.</p> <h2>VERIFICATION POLICY</h2>
<p>To deal with three generations of package formats and as many decades of cryptographic algorithms and differing system policies, the RPM package verification is a complicated system with many moving parts.</p>
<p>RPM packages contain multiple individual <i>verifiables</i> that cover different parts of the package: header, payload or both. There are two <i>classes</i> of verifiables: digests and signatures. Each verifiable may use a different cryptographic <i>algorithm</i>. A class-level verification result (pass or fail) is computed based on the results from its individual verifiables. When a class or verifiable passes, it is also said to <i>verify</i>.</p>
<p>For a class to verify, both the header and payload must be covered by a passing verifiable. Non-trusted signatures (such as expired, or ones using legacy algorithms) are ignored on the individual level, so they only cause a class-level failure if no passing signature is present.</p>
<p>An outright failure of an individual verifiable typically fails the whole class as well, but some verifiables have <i>alternatives</i> where either of the verifiables passing is sufficient and nullifies the other one failing.</p>
<p>The final verification result is computed based on the class results, and the package verification mode set with the <b>%_pkgverify_level</b> macro (see <b>rpm-config</b>(5) for details).</p>
<p>Which of the individual verifiables are used depends on the system cryptography libraries and their policies, RPM configuration and the package format version.</p> <h2>OUTPUT</h2>
<p><b>--checksig</b></p> <pre>&lt;_PACKAGE_FILE_&gt;: [&lt;digests|DIGESTS&gt;] [&lt;signatures|SIGNATURES&gt;] &lt;OK|NOT OK&gt;</pre> 
<p>The output is on the level of digest and signature class, which often includes results from multiple individual verifiables. Classes that verify are printed in lowercase, failing classes in UPPERCASE. The final package level conclusion per current <b>VERIFICATION POLICY</b> is printed out as <b>OK</b> or <b>NOT OK</b>.</p>
<p><b>--list</b></p> <pre>&lt;fingerprint&gt; &lt;name&gt; &lt;userid&gt; public key</pre> <h2>TROUBLESHOOTING</h2>
<p>Use <b>--checksig --verbose</b> to troubleshoot verification on per-veriable level.</p>
<p>See <b>VERIFICATION POLICY</b> for background on interpreting the output. The per-class results and the final conclusion are not printed at all in this mode. One should not attempt to calculate the final result from this output.</p>
 <pre>&lt;_PACKAGE_FILE_&gt;:
    &lt;range&gt; &lt;description&gt; [ALT] &lt;class&gt;: &lt;result&gt;
    ...</pre> 
<p>The output is on the level of individual verifiables.</p><p>Range describes the area which the verifiable covers. Possible values are:</p>
<ul> <li><b>Header</b>: The main header of the package</li> <li><b>Payload</b>: The payload of the package</li> <li><b>Legacy</b>: The main header and the payload of the package</li>
</ul>
<p>Description includes general information about this verifiable. For digests, this is just the hash algorithm name, such as <b>SHA256</b>. Signatures are prefixed with <b>OpenPGP</b>. For discovered signatures, the rest of the description is one of the following, depending on whether the public key is available or not:</p>
 <pre>&lt;version&gt; &lt;sign_algo&gt;/&lt;hash_algo&gt;, key fingerprint &lt;fprint&gt;
&lt;version&gt; &lt;sign_algo&gt;/&lt;hash_algo&gt;, key ID &lt;id&gt;</pre> <p>Note that the version is OpenPGP version, not to be confused with similar looking RPM signature versions. For non-present signatures such details are not available, but for RPM V3 and V4 signatures the &quot;algorithm family&quot; (<b>RSA</b> or <b>DSA</b>) is emitted. RPM V6 signatures may use arbitrary OpenPGP algorithms.</p>
<p><b>ALT</b> indicates the verifiable is an optional alternative to another verifiable.</p>
<p>Class is one of <b>digest</b> or <b>signature</b>.</p>
<p>Result is one of the following:</p>
<ul> <li><b>OK</b>: Verification passed.</li> <li><b>NOKEY</b>: The public key is not available (signatures only).</li> <li><b>NOTTRUSTED</b>: Verifiable is not trusted, eg. expired key or a legacy algorithm (signatures only). Does not necessarily indicate class failure if there are other usable signatures present.</li> <li><b>NOTFOUND</b>: Verifiable was not found. Only emitted on class-level failure, and indicates which individual verifiables RPM looked for.</li> <li><b>BAD</b>: Verification failed.</li>
</ul> <h2>CONFIGURATION</h2>
<p>There are several configurables affecting the behavior of this verification, see <b>rpm-config</b>(5) for details:</p>
<ul> <li><b>%_keyring</b></li> <li><b>%_keyringpath</b></li> <li><b>%_pkgverify_flags</b></li> <li><b>%_pkgverify_level</b></li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, <b>0</b> is returned. In particular, for verification it means all arguments were verified successfully as per current <b>VERIFICATION POLICY</b>.</p>
<p>A non-zero code indicates the number of failures encountered, but this is capped to <b>254</b> to avoid overflowing the return. <b>255</b> is returned on output error, this special code is used by <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1) to stop processing immediately.</p> <h2>EXAMPLES</h2>
<p><b>rpmkeys --export 771b18d3d7baa28734333c424344591e1964c5fc | sq inspect</b></p>
<p>Export key 771b18d3d7baa28734333c424344591e1964c5fc for inspecting with sequoia-sq.</p>
<p><b>rpmkeys --erase 771b18d3d7baa28734333c424344591e1964c5fc</b></p>
<p>Erase key 771b18d3d7baa28734333c424344591e1964c5fc from the keyring.</p>
<p><b>rpmkeys -K hello-2.0-1.x86_64.rpm</b></p>
<p>Verify hello-2.0-1.x86_64.rpm package file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-common</b>(8), <b>rpm-config</b>(5), <b>rpmsign</b>(1)</p>
<p><b>rpmkeys --help</b> - as <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) supports customizing the options via popt aliases it's impossible to guarantee that what's described in the manual matches what's available.</p>
<p><b>http://www.rpm.org/</b></p>
