---
title: "seccure-signcrypt(1)"
name: "seccure-signcrypt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seccure-signcrypt/"
description: "seccure – SECCURE Elliptic Curve Crypto Utility for Reliable Encryption"
---

<p>seccure – SECCURE Elliptic Curve Crypto Utility for Reliable Encryption</p> <h2>SYNOPSIS</h2>
<p>seccure-key [-c curve] [-F pwfile] [-d] [-v] [-q]</p><p>seccure-encrypt [-m maclen] [-c curve] [-i infile] [-o outfile] [-v] [-q] key</p><p>seccure-decrypt [-m maclen] [-c curve] [-i infile] [-o outfile] [-F pwfile] [-d] [-v] [-q]</p><p>seccure-sign [-f] [-b] [-a] [-c curve] [-s sigfile] [-i infile] [-o outfile] [-F pwfile] [-d] [-v] [-q]</p><p>seccure-verify [-f] [-b] [-a] [-c curve] [-s sigfile] [-i infile] [-o outfile] [-v] [-q] key [sig]</p><p>seccure-signcrypt [-c sig_curve [-c enc_curve]] [-i infile] [-o outfile] [-F pwfile] [-d] [-v] [-q] key</p><p>seccure-veridec [-c enc_curve [-c sig_curve]] [-i infile] [-o outfile] [-F pwfile] [-d] [-v] [-q] key</p><p>seccure-dh [-c curve] [-v] [-q]</p><h2>DESCRIPTION</h2>
<p>The <b>seccure</b> toolset implements a selection of asymmetric algorithms based on elliptic curve cryptography (ECC). In particular it offers public key encryption / decryption, signature generation / verification and basic key establishment.</p>
<p>ECC schemes offer a much better key size to security ratio than classical cryptosystems (RSA, DSA). Keys are short enough to make direct specification of keys on the command line possible (sometimes this is more convenient than the management of PGP-like key rings). <b>seccure</b> builds on this feature and therefore is the tool of choice whenever lightweight but nevertheless strong asymmetric cryptography -- independent of key servers, revocation certificates, the Web of Trust or even configuration files -- is required.</p> <h2>COMMANDS</h2>
<p><b>seccure-key</b>: Prompt for a passphrase and calculate the corresponding public key.</p>
<p><b>seccure-encrypt</b>: Encrypt a message with public key <i>key</i>.</p>
<p><b>seccure-decrypt</b>: Prompt for a passphrase and decrypt a <b>seccure-encrypt</b>ed message.</p>
<p><b>seccure-sign</b>: Prompt for a passphrase and digitally sign a message.</p>
<p><b>seccure-verify</b>: Verify signature <i>sig</i> with public key <i>key</i>.</p>
<p><b>seccure-signcrypt</b>: Sign a message first, encrypt it subsequently (in <b>-b -a</b> and <b>-m 0</b> mode, respectively). This is basically a shortcut for two separate <b>seccure</b> invocations.</p>
<p><b>seccure-veridec</b>: Counterpart to signcryption.</p>
<p><b>seccure-dh</b>: Perform a Diffie-Hellman key exchange.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>curve</i><b></b></dt> 
<dd>Use elliptic curve <i>curve</i>. Available are: <i>secp112r1</i>, <i>secp128r1</i>, <i>secp160r1</i>, <i>secp192r1/nistp192</i>, <i>secp224r1/nistp224</i>, <i>secp256r1/nistp256</i>, <i>secp384r1/nistp384</i>, <i>secp521r1/nistp521</i>, <i>brainpoolp160r1</i>, <i>brainpoolp192r1</i>, <i>brainpoolp224r1</i>, <i>brainpoolp256r1</i>, <i>brainpoolp320r1</i>, <i>brainpoolp384r1</i>, and <i>brainpoolp512r1</i>. The curve name may be abbreviated by any non-ambiguous substring (for instance it is suggested to specify <i>p224</i> for the <i>secp224r1/nistp224</i> curve). The default curve is <i>p160</i>, which provides reasonable security for everyday use. (See also <b>HOW TO CHOOSE THE CURVE</b>.) <p>Note: If a public key is given on the command line, for all SECP and NIST curves <b>seccure</b> can determine the corresponding curve on its own. It is then unnecessary to specify the curve explicitly. Brainpool curves cannot be recognized automatically.</p> </dd> 
<dt><b>-F </b><i>pwfile</i><b></b></dt> 
<dd>Don't prompt for a passphrase; instead, take the first text line of <i>pwfile</i>.</dd> 
<dt><b>-m </b><i>maclen</i><b></b></dt> 
<dd>Set the MAC length to <i>maclen</i> bits. Only multiples of 8 in the range from 0 to 256 are allowed. The default MAC length is 80 bits, which provides a reasonable level of integrity protection for everyday use.</dd> 
<dt><b>-i </b><i>infile</i><b></b></dt> 
<dd>Read from <i>infile</i> instead of STDIN.</dd> 
<dt><b>-o </b><i>outfile</i><b></b></dt> 
<dd>Write to <i>outfile</i> instead of STDOUT.</dd> 
<dt><b>-s </b><i>sigfile</i><b></b></dt> 
<dd>For <b>seccure-sign</b>: Write signature to <i>sigfile</i> instead of STDERR. <p>For <b>seccure-verify</b>: Read signature from <i>sigfile</i> instead of using <i>sig</i>.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Filter mode: Copy all data read from STDIN verbatim to STDOUT (eventually attaching or detaching a signature in <b>-a</b> mode).</dd> 
<dt><b>-b</b></dt> 
<dd>Binary mode: Read/write signatures as binary strings. This leads to very compact signatures.</dd> 
<dt><b>-a</b></dt> 
<dd>Append mode: <p>For <b>seccure-sign</b>: Append signature to the end of the document. This enforces <b>-f</b> mode.</p> <p>For <b>seccure-verify</b>: Detach signature from the end of the document.</p> </dd> 
<dt><b>-d</b></dt> 
<dd>Double prompt mode: When reading a passphrase from the console: prompt twice and assure the phrases are the same.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode: Print some extra information.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode: Disable all unnecessary output.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>All commands in the <b>seccure</b> software suite exit with a status of zero if the desired operation could be completed successfully. Any error leads to a nonzero exit code.</p> <h2>EXAMPLE</h2>
<p>Given the passphrase 'seccure is secure', run</p>
<p><b>seccure-key</b></p>
<p>to determine the corresponding public key (which is '2@DupCaCKykHBe-QHpAP%d%B[' on curve <i>p160</i>).</p>
<p>To encrypt the file 'document.msg' with that key run</p>
<p><b>seccure-encrypt -i document.msg -o document.enc '2@DupCaCKykHBe-QHpAP%d%B['</b></p>
<p>The message can be recovered with</p>
<p><b>seccure-decrypt -i document.enc</b></p>
<p>To sign the file run</p>
<p><b>seccure-sign -i document.msg -s document.sig</b></p>
<p>and enter the passphrase. The signature is stored in 'document.sig' and can be verified with</p>
<p><b>seccure-verify -i document.msg -s document.sig '2@DupCaCKykHBe-QHpAP%d%B['</b></p> <h2>KEY ESTABLISHMENT</h2>
<p><b>seccure-dh</b> performs an interactive Diffie-Hellman key exchange. Two instances have to be run in parallel; the token generated by the first instance is the input for the second one and vice versa. The output consists of two shared keys: it is guaranteed that no attacker can ever find out (more precisely, distinguished from random) the established key as soon as the two parties can confirm that both have the same verification key. The authentic comparision of the verification keys can, for example, be realized via signed messages or via telephone (using 'voice authentication').</p> <h2>HOW TO CHOOSE THE CURVE</h2>
<p>The number in the name of a curve measures its security level. Rule of thumb: the workload to 'break' a k-bit curve is 2^(k/2) approximately (example: it takes about 2^112 steps to break <i>secp224r1</i>). If the 80 bit security of the default curve doesn't seem sufficient, choosing a stronger curve (<i>p192</i> and upwards) may, of course, be considered. But the suggestion remains: <i>p160</i> offers reasonable security for everyday use. <b>Warning:</b> the curves <i>p112</i> and <i>p128</i> do not satisfy demands for long-time security.</p> <h2>ALGORITHMS</h2>
<p><b>seccure</b> uses derivated versions of ECIES (Elliptic Curve Integrated Encryption Scheme), ECDSA (Elliptic Curve Digital Signature Algorithm) and ECDH (Elliptic Curve Diffie-Hellman) as encryption, signature and key establishment scheme, respectively. For the symmetric parts (bulk encryption, hashing, key derivation, HMAC calculation) <b>seccure</b> builds on AES256 (in CTR mode), SHA256 and SHA512. To my best knowledge no part of <b>seccure</b> is covered by patents. See the file PATENTS for an explicit patent statement.</p> <h2>AUTHOR</h2>
<p>This software (v0.5) was written by B. Poettering (seccure AT point-at-infinity.org) in 2006-2014. It is released under the terms of the GNU Lesser General Public License (LGPLv3). Find the latest version of <b>seccure</b> on the project's homepage: <b>http://point-at-infinity.org/seccure/</b>.</p>
