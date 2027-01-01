---
title: "rpmsign(1)"
name: "rpmsign"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmsign/"
description: "rpmsign – RPM Package Signing"
---

<p>rpmsign – RPM Package Signing</p> <h2>SYNOPSIS</h2>
<p>rpmsign {--addsign|--resign} [options] [sign-options] PACKAGE_FILE ...</p><p>rpmsign --delsign [options] PACKAGE_FILE ...</p><p>rpmsign --delfilesign [options] PACKAGE_FILE ...</p><h2>DESCRIPTION</h2>
<p><b>rpmsign</b> is used to manipulate digital OpenPGP signatures on <b>rpm</b> package files.</p>
<p>To create a signature rpmsign needs to verify the package's checksum. As a result V4 packages with MD5/SHA1 checksums cannot be signed in FIPS mode.</p> <h2>OPERATIONS</h2>
<p><b>--addsign</b></p>
<p>Generate and insert a new OpenPGP signature for each <i>PACKAGE_FILE</i> given unless a signature with identical parameters already exists, in which case no action is taken. Arbitrary number of V6 signatures can be added.</p>
<p><b>--resign</b></p>
<p>Generates and inserts a new OpenPGP signature for each <i>PACKAGE_FILE</i>, replacing any and all previous signatures.</p>
<p><b>--delsign</b></p>
<p>Delete all OpenPGP signatures from each package <i>PACKAGE_FILE</i> given.</p>
<p><b>--delfilesign</b></p>
<p>Delete all IMA and fsverity file signatures from each package <i>PACKAGE_FILE</i> given.</p> <h2>ARGUMENTS</h2>
<p><i>PACKAGE_FILE</i></p>
<p>An <b>rpm</b> package file.</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all <b>rpm</b> executables.</p> <h2>SIGN OPTIONS</h2>
<p><b>--certpath</b> <i>CERT</i></p>
<p>Used with <b>--signverity</b>, use file signing certificate <i>CERT</i>.</p>
<p><b>--fskpath</b> <i>KEY</i></p>
<p>Used with <b>--signfiles</b>, use file signing key <i>KEY</i>. This can be used with a PKCS #11 URI as long as OpenSSL has been configured to load the pkcs11 provider. For PKCS #11 keys, the IMA library cannot calculate the IMA key ID so you must provide it; this is done via the <b>%_file_signing_key_id</b> macro. Typically, the key ID is set to the Subject Key Identifier (SKID) of the associated X509 certificate.</p>
<p><b>--key-id</b> <i>KEYID</i></p>
<p>Use key <i>KEYID</i> for signing. Overrides <b>%_openpgp_sign_id</b> configuration.</p>
<p><b>--rpmv3</b></p>
<p>Request RPM V3 header+payload signature addition on V4 packages. These signatures are expensive and redundant baggage on packages where a separate payload digest exists (packages built with rpm &gt;= 4.14). Rpmsign will automatically detect the need for V3 signatures, but this option can be used to request their creation if the packages must be fully signature verifiable with rpm &lt; 4.14 or other interoperability reasons.</p><p>Has no effect when signing V6 packages.</p> <p><b>--rpmv4</b></p>
<p>Request RPM V4 header signature addition on V6 packages. Useful for making V6 packages signature verifiable with rpm 4.x versions.</p><p>V4 compatibility signatures are only ever added if the signing algorithm is one of those known to V4: RSA, EcDSA, EdDSA (and original DSA). Only one V4 signature can be present in a package, so this is added only on the first <b>--addsign</b> with a V4 compatible algorithm, and ignored otherwise.</p>
<p>Has no effect when signing V4 packages.</p> <p><b>--rpmv6</b></p>
<p>Request RPM V6 header signature addition on V4 packages.</p><p>This generally always succeeds as there can be arbitrary number of V6 signatures on a package. A V3/V4 compatibility signatures are added using the same logic as <b>--rpmv4</b> on a V6 package.</p>
<p>Has no effect when signing V6 packages.</p> <p><b>--signfiles</b></p>
<p>Sign package files. The file signing key (RSA private key) must be set before signing the package, it can be configured on the command line with <b>--fskpath</b> or the macro %_file_signing_key.</p>
<p><b>--signverity</b></p>
<p>Sign package files with fsverity signatures. The file signing key (RSA private key) and the signing certificate must be set before signing the package. The key can be configured on the command line with <b>--fskpath</b> or the macro %_file_signing_key, and the cert can be configured on the command line with <b>--certpath</b> or the macro %_file_signing_cert.</p>
<p><b>--verityalgo</b> <i>ALG</i></p>
<p>Used with <b>--signverity</b>, to specify the signing algorithm. sha256 and sha512 are supported, with sha256 being the default if this argument is not specified. This can also be specified with the macro <b>%_verity_algorithm</b>.</p> <h2>CONFIGURATION</h2>
<p>In order to sign packages, you need to create your own OpenPGP key pair (aka certificate) and configure <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) to use it. The following macros are available:</p>
<p><b>%_openpgp_sign_id</b></p>
<p>The fingerprint or keyid of the signing key to use. Typically this is the only configuration needed. If omitted, <b>--key-id</b> must be explicitly specified when signing.</p>
<p><b>%_openpgp_sign</b></p>
<p>The OpenPGP implementation to use for signing. Supported values are &quot;gpg&quot; for GnuPG (default and traditional) and &quot;sq&quot; for Sequoia PGP.</p>
<p>Implementation specific macros:</p>
<p><b>%_gpg_path</b></p>
<p>The location of your GnuPG keyring if not the default <b>$GNUPGHOME</b>.</p>
<p><b>%_gpg_name</b></p>
<p>Legacy macro for configuring user id with GnuPG. Use the implementation independent and non-ambiguous <b>%_openpgp_sign_id</b> instead.</p>
<p><b>%_sq_path</b></p>
<p>The location of your Sequoia configuration if not the default.</p> <h2>EXAMPLES</h2> <h3>Example 1. Basic setup</h3>
<p>Configure RPM to sign packages with Sequoia PGP and a specific key by adding the following contents to the user's <b>rpm-config</b>(5) file (typically <i>~/.config/rpm/macros</i>):</p>
 <pre>%_openpgp_sign sq
%_openpgp_sign_id 7B36C3EE0CCE86EDBC3EFF2685B274E29F798E08</pre> <h3>Example 2. Basic operations</h3>
<p><b>rpmsign --addsign hello-2.0-1.x64_rpm</b></p>
<p>Add a signature to <i>hello-2.0-1.x64_rpm</i> package.</p>
<p><b>rpmsign --resign --key-id 771b18d3d7baa28734333c424344591e1964c5fc hello-2.0-1.x64_rpm</b></p>
<p>Replace all signatures in <i>hello-2.0-1.x64_rpm</i> package by a signature using key <b>771b18d3d7baa28734333c424344591e1964c5fc</b>.</p>
<p><b>rpmsign --delsign --delfilesign hello-2.0-1.x64_rpm</b></p>
<p>Delete all signatures from <i>hello-2.0-1.x64_rpm</i> package.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-common</b>(8), <b><a href="/docs/linux/man/8-rpmkeys/">rpmkeys</a></b>(8), <b>rpmbuild</b>(1)</p>
<p><b>rpmsign --help</b> - as rpm supports customizing the options via popt aliases it's impossible to guarantee that what's described in the manual matches what's available.</p>
<p><b>http://www.rpm.org/</b></p>
