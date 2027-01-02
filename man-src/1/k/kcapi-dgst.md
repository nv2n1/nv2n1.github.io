---
title: "kcapi-dgst(1)"
name: "kcapi-dgst"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcapi-dgst/"
description: "kcapi-dgst – Kernel Crypto API Message Digest Crypto Helper"
---

<p>kcapi-dgst – Kernel Crypto API Message Digest Crypto Helper</p> <h2>SYNOPSIS</h2>
<pre><code>kcapi-dgst [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kcapi-dgst</i> application provides tool to use the message digest as well as keyed message digest ciphers of the Linux kernel crypto API from the command line.</p>
<p>The input data can be provided either via STDIN or via a file that is referenced with a command line option. Similarly, the output data can either be sent to a file referenced with a command line option or to STDOUT.</p>
<p>The key used for the keyed message digest operation can either be provided via a file descriptor or via a password. When using a file descriptor, the provided data is taken directly as the keyed message digest key. When providing a password, the <i>kcapi-dgst</i> application derives a 256 bit key from the password using PBKDF2. PBKDF2 with HMAC-SHA256 as default transforms the password into a key. The PBKDF2 operation requires two additional input values: a salt and an iteration count. Both can be provided via the command line. If the iteration count is not specified, <i>kcapi-dgst</i> determines the iteration count internally by counting how many iterations are necessary to surpass 100ms operation time. The determined number is provided via STDERR and must be re-used when verifying the keyed message digest created from the data. If the salt is not provided via command line, <i>kcapi-dgst</i> generates a 256 bit salt and sends its hexadecimal representation to STDERR. This salt must be used during decryption to ensure the PBKDF2 operation generates the correct key.</p>
<p>The following options are supported when invoking <i>kcapi-dgst</i>:</p>
<dl> 
<dt><b>-c</b>, <b>--cipher </b><i>NAME</i></dt> 
<dd>The <i>NAME</i> argument specifies the digest cipher to be used. The allowed ciphers are defined by the Linux kernel. Currently registered ciphers can be reviewed at <i>/proc/crypto</i>. The content of this file, however, can change when new ciphers are registered. The <i>NAME</i> argument is given directly to the Linux kernel crypto API. The chosen cipher must be either of type <i>ahash</i> or of type <i>shash</i> as marked in <i>/proc/crypto</i>.</dd> 
<dt><b>-i</b>, <b>--infile </b><i>FILE</i></dt> 
<dd>Use the file referenced with <i>FILE</i> as the input data. If this option is not provided, <i>kcapi-dgst</i> expects the input data via STDIN.</dd> 
<dt><b>-o</b>, <b>--outfile </b><i>FILE</i></dt> 
<dd>Use the file referenced with <i>FILE</i> as the destination for the output of the cryptographic operation. If this option is not provided, <i>kcapi-dgst</i> will provide the output via STDOUT.</dd> 
<dt><b>--salt </b><i>SALT</i></dt> 
<dd>When performing the PBKDF2 operation to obtain the key for the keyed message digest from the password, the <i>SALT</i> value is used as one input parameter. To ensure the same key is generated from a given password, the same salt value must be used.</dd> 
<dt><b>-p</b>, <b>--passwd </b><i>PASSWORD</i></dt> 
<dd>The <i>PASSWORD</i> parameter provides the password from which the keyed message digest key is derived. <b>WARNING</b> The password provided with the command line can be seen from other applications or users when inspecting the <i>/proc</i> file system! Thus, a password SHOULD NOT be used via the command line and the <i>passwdfd</i> option should be used instead.</dd> 
<dt><b>--passwdfd </b><i>FD</i></dt> 
<dd>Instead of providing the password via command line, it can be injected into <i>kcapi-dgst</i> using a file descriptor. The file descriptor number the password will be send through can be provided with the <i>FD</i> option.</dd> 
<dt><b>--pbkdfiter </b><i>NUM</i></dt> 
<dd>Perform <i>NUM</i> iterations of the PBKDF2 operation to derive the keyed message digest key. If this option is not supplied, <i>kcapi-dgst</i> determines a number of iterations that is large enough to surpass 100ms operational time for the PBKDF2 function. The determined iteration number is logged and must be reused if the same keyed message digest key is to be generated from the same password.</dd> 
<dt><b>--pbkdfmac </b><i>MAC</i></dt> 
<dd>Use the keyed message digest referenced with <i>MAC</i> for the PBKDF2 operation. If this option is not supplied, the default of <i>hmac(sha256)</i> is used.</dd> 
<dt><b>--keyfd </b><i>FD</i></dt> 
<dd>To provide a keyed message digest key that is directly used for the message digest operation, the file descriptor referenced with <i>FD</i> must be used. Using a file descriptor is intentionally the only way to provide a key to <i>kcapi-dgst</i>.</dd> 
<dt><b>--hex</b></dt> 
<dd>The generated message digest is print out in hexadecimal notation instead of as binary string.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable a verbose operation of <i>kcapi-dgst</i>. Using this option multiple times increases the verbosity.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Prevent the generation of any log output. Note, some log output would be needed for proper operation like the display of the number of PBKDF2 iterations or the internally generated PBKDF2 salt. During quiet operation, none of this information is displayed. Note, both information can also be supplied via the command line so that <i>kcapi-dgst</i> does not need to generate this information.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help text.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the version number of the <i>kcapi-dgst</i> application.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kcapi-enc</b>(1) <b>kcapi-hasher</b>(1) <b>kcapi-rng</b>(1)</p>
