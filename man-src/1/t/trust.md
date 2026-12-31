---

title: "trust(1)"
name: "trust"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trust/"
description: "trust – Tool for operating on the trust policy store"
---

<p>trust – Tool for operating on the trust policy store</p> <h2>SYNOPSIS</h2>
<p>trust list</p><p>trust extract --filter=&lt;what&gt; --format=&lt;type&gt; /path/to/destination</p><p>trust anchor /path/to/certificate.crt</p><p>trust dump</p><p>trust check-format /path/to/file.p11-kit...</p><h2>DESCRIPTION</h2>
<p><b>trust</b> is a command line tool to examine and modify the shared trust policy store.</p>
<p>See the various sub commands below. The following global options can be used:</p>
<p><b>-v, --verbose</b></p>
<p>Run in verbose mode with debug output.</p>
<p><b>-q, --quiet</b></p>
<p>Run in quiet mode without warning or failure messages.</p> <h2>LIST</h2>
<p>List trust policy store items.</p>
 <pre>$ trust list</pre> <p>List information about the various items in the trust policy store. Each item is listed with it's PKCS#11 URI and some descriptive information.</p>
<p>You can specify the following options to control what to list.</p>
<p><b>--filter=&lt;what&gt;</b></p>
<p>Specifies what certificates to extract. You can specify the following values:</p><p><b>ca-anchors</b></p>
<p>Certificate anchors</p>
<p><b>trust-policy</b></p>
<p>Anchors and blocklist (default)</p>
<p><b>blocklist</b></p>
<p>Distrusted certificates</p>
<p><b>certificates</b></p>
<p>All certificates</p>
<p><b>pkcs11:object=xx</b></p>
<p>A PKCS#11 URI to filter with</p>
<p>If an output format is chosen that cannot support type what has been specified by the filter, a message will be printed.</p>
<p>None of the available formats support storage of blocklist entries that do not contain a full certificate. Thus any certificates distrusted by their issuer and serial number alone, are not included in the extracted blocklist.</p> <p><b>--purpose=&lt;usage&gt;</b></p>
<p>Limit to certificates usable for the given purpose You can specify one of the following values:</p><p><b>server-auth</b></p>
<p>For authenticating servers</p>
<p><b>client-auth</b></p>
<p>For authenticating clients</p>
<p><b>email</b></p>
<p>For email protection</p>
<p><b>code-signing</b></p>
<p>For authenticated signed code</p>
<p><b>1.2.3.4.5...</b></p>
<p>An arbitrary purpose OID</p>
 <h2>ANCHOR</h2>
<p>Store or remove trust anchors.</p>
 <pre>$ trust anchor /path/to/certificate.crt
$ trust anchor --remove /path/to/certificate.crt
$ trust anchor --remove &quot;pkcs11:id=%AA%BB%CC%DD%EE;type=cert&quot;</pre> <p>Store or remove trust anchors in the trust policy store. These are usually root certificate authorities.</p>
<p>Specify either the <b>--store</b> or <b>--remove</b> operations. If no operation is specified then <b>--store</b> is assumed.</p>
<p>When storing, one or more certificate files are expected on the command line. These are stored as anchors, unless they are already present.</p>
<p>When removing an anchor, either specify certificate files or PKCS#11 URI's on the command line. Matching anchors will be removed.</p>
<p>It may be that this command needs to be run as root in order to modify the system trust policy store, if no user specific store is available.</p>
<p>You can specify the following options.</p>
<p><b>--remove</b></p>
<p>Remove one or more anchors from the trust policy store. Specify certificate files or PKCS#11 URI's on the command line.</p>
<p><b>--store</b></p>
<p>Store one or more anchors to the trust policy store. Specify certificate files on the command line.</p> <h2>EXTRACT</h2>
<p>Extract trust policy from the shared trust policy store.</p>
 <pre>$ trust extract --format=x509-directory --filter=ca-anchors /path/to/directory</pre> <p>You can specify the following options to control what to extract. The <b>--filter</b> and <b>--format</b> arguments should be specified. By default this command will not overwrite the destination file or directory.</p>
<p><b>--comment</b></p>
<p>Add identifying comments to PEM bundle output files before each certificate.</p>
<p><b>--filter=&lt;what&gt;</b></p>
<p>Specifies what certificates to extract. You can specify the following values:</p><p><b>ca-anchors</b></p>
<p>Certificate anchors (default)</p>
<p><b>trust-policy</b></p>
<p>Anchors and blocklist</p>
<p><b>blocklist</b></p>
<p>Distrusted certificates</p>
<p><b>certificates</b></p>
<p>All certificates</p>
<p><b>pkcs11:object=xx</b></p>
<p>A PKCS#11 URI</p>
<p>If an output format is chosen that cannot support type what has been specified by the filter, a message will be printed.</p>
<p>None of the available formats support storage of blocklist entries that do not contain a full certificate. Thus any certificates distrusted by their issuer and serial number alone, are not included in the extracted blocklist.</p> <p><b>--format=&lt;type&gt;</b></p>
<p>The format of the destination file or directory. You can specify one of the following values:</p><p><b>x509-file</b></p>
<p>DER X.509 certificate file</p>
<p><b>x509-directory</b></p>
<p>directory of X.509 certificates</p>
<p><b>pem-bundle</b></p>
<p>File containing one or more certificate PEM blocks</p>
<p><b>pem-directory</b></p>
<p>Directory of PEM files each containing one certificate</p>
<p><b>pem-directory-hash</b></p>
<p>Directory of PEM files each containing one certificate, with hash symlinks</p>
<p><b>openssl-bundle</b></p>
<p>OpenSSL specific PEM bundle of certificates</p>
<p><b>openssl-directory</b></p>
<p>Directory of OpenSSL specific PEM files</p>
<p><b>java-cacerts</b></p>
<p>Java keystore 'cacerts' certificate bundle</p>
 <p><b>--overwrite</b></p>
<p>Overwrite output file or directory.</p>
<p><b>--purpose=&lt;usage&gt;</b></p>
<p>Limit to certificates usable for the given purpose You can specify one of the following values:</p><p><b>server-auth</b></p>
<p>For authenticating servers</p>
<p><b>client-auth</b></p>
<p>For authenticating clients</p>
<p><b>email</b></p>
<p>For email protection</p>
<p><b>code-signing</b></p>
<p>For authenticated signed code</p>
<p><b>1.2.3.4.5...</b></p>
<p>An arbitrary purpose OID</p>
 <h2>EXTRACT COMPAT</h2>
<p>Extract compatibility trust certificate bundles.</p>
 <pre>$ trust extract-compat</pre> <p>OpenSSL, Java and some versions of GnuTLS cannot currently read trust information directly from the trust policy store. This command extracts trust information such as certificate anchors for use by these libraries.</p>
<p>What this command does, and where it extracts the files is distribution or site specific. Packagers or administrators are expected customize this command.</p> <h2>DUMP</h2>
<p>Dump PKCS#11 items in the various tokens.</p>
 <pre>$ trust dump</pre> <p>Dump information about the various PKCS#11 items in the tokens. Each item is dumped with it's PKCS#11 URI and information in the .p11-kit persistence format.</p>
<p>You can specify the following options to control what to dump.</p>
<p><b>--filter=&lt;what&gt;</b></p>
<p>Specifies what certificates to extract. You can specify the following values:</p><p><b>all</b></p>
<p>All objects. This is the default</p>
<p><b>pkcs11:object=xx</b></p>
<p>A PKCS#11 URI to filter with</p>
 <h2>CHECK FORMAT</h2>
<p>Check the format of .p11-kit files.</p>
 <pre>$ trust check-format /path/to/file.p11-kit...</pre> <p>Administrators sometimes need to write a custom .p11-kit file to amend the trust information. This is an error prone process as the file format is mainly for machine processing. Administrators can use this command to check whether a file has a correct .p11-kit format.</p>
<p>This command takes an arbitrary number of files as an input. Each file is then analysed and any mismatch with the .p11-kit format is reported on the standard error output. After the file is processed a check result is printed on the standard output.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://github.com/p11-glue/p11-kit/issues/</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-p11-kit/">p11-kit</a></b>(8)</p>
<p>An explanatory document about storing trust policy: <b>https://p11-glue.github.io/p11-glue/doc/storing-trust-policy/</b></p>
<p>Further details available in the p11-kit online documentation at <b>https://p11-glue.github.io/p11-glue/p11-kit/manual/</b>.</p>
