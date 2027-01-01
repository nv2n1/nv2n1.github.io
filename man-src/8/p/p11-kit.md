---
title: "p11-kit(8)"
name: "p11-kit"
section: "8"
letter: "p"
url: "/docs/linux/man/8-p11-kit/"
description: "p11-kit – Tool for operating on configured PKCS#11 modules"
---

<p>p11-kit – Tool for operating on configured PKCS#11 modules</p> <h2>SYNOPSIS</h2>
<p>p11-kit list-modules</p><p>p11-kit list-tokens ...</p><p>p11-kit list-objects ...</p><p>p11-kit import-object ...</p><p>p11-kit export-object ...</p><p>p11-kit delete-object ...</p><p>p11-kit generate-keypair ...</p><p>p11-kit list-profiles ...</p><p>p11-kit add-profile ...</p><p>p11-kit delete-profile ...</p><p>p11-kit list-mechanisms ...</p><p>p11-kit print-config</p><p>p11-kit extract ...</p><p>p11-kit server ...</p><h2>DESCRIPTION</h2>
<p><b>p11-kit</b> is a command line tool that can be used to perform operations on PKCS#11 modules configured on the system.</p>
<p>See the various sub commands below. The following global options can be used:</p>
<p><b>-v, --verbose</b></p>
<p>Run in verbose mode with debug output.</p>
<p><b>-q, --quiet</b></p>
<p>Run in quiet mode without warning or failure messages.</p> <h2>LIST MODULES</h2>
<p>List system configured PKCS#11 modules.</p>
 <pre>$ p11-kit list-modules</pre> <p>The modules, information about them and the tokens present in the PKCS#11 modules will be displayed.</p> <h2>LIST TOKENS</h2>
<p>List all tokens available in system configured PKCS#11 modules.</p>
 <pre>$ p11-kit list-tokens pkcs11:token</pre> <p>This retrieves all tokens and displays some of their common attributes.</p>
<p>This subcommand takes the following options:</p>
<p><b>--only-uris</b></p>
<p>Print only the matching token URIs.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>LIST OBJECTS</h2>
<p>List objects matching given PKCS#11 URI.</p>
 <pre>$ p11-kit list-objects pkcs11:object_on_token</pre> <p>This retrieves all objects that match given PKCS#11 URI and displays some of their common attributes. Storage objects also have their PKCS#11 URI displayed.</p>
<p>This subcommand takes the following options:</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>IMPORT OBJECT</h2>
<p>Import object into PKCS#11 token.</p>
 <pre>$ p11-kit import-object --file=file.pem [--label=label] [--id=object_id] pkcs11:token</pre> <p>Takes either an X.509 certificate or a public key in the form of a PEM file and imports it into the first token matched by given PKCS#11 URI.</p>
<p>The following options are required:</p>
<p><b>--file=&lt;file.pem&gt;</b></p>
<p>File containing either an X.509 certificate or a public key in PEM format.</p>
<p>This subcommand also accepts the following options:</p>
<p><b>--label=&lt;label&gt;</b></p>
<p>Assigns label to the imported object.</p>
<p><b>--id=&lt;object_id&gt;</b></p>
<p>Assigns ID to the imported object. The ID should be specified in hexadecimal format without '0x' prefix.</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>EXPORT OBJECT</h2>
<p>Export object matching PKCS#11 URI.</p>
 <pre>$ p11-kit export-object pkcs11:object_on_token</pre> <p>Displays PEM formatted contents of the first object matched by given PKCS#11 URI. The matched object has to either be an X.509 certificate or a public key.</p>
<p>This subcommand takes the following options:</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>DELETE OBJECT</h2>
<p>Delete object matching PKCS#11 URI.</p>
 <pre>$ p11-kit delete-object pkcs11:object_on_token</pre> <p>Destroys the first object matched by given PKCS#11 URI.</p>
<p>This subcommand takes the following options:</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>GENERATE KEY-PAIR</h2>
<p>Generate key-pair on a PKCS#11 token.</p>
 <pre>$ p11-kit generate-keypair --type=algorithm {--bits=n|--curve=name} [--label=label] [--id=object_id] pkcs11:token</pre> <p>Generate private-public key-pair of given type on the first token matched by given PKCS#11 URI. This command should be used together with --type option and one of --bits or --curve options.</p>
<p>The following options are required:</p>
<p><b>--type=&lt;algorithm&gt;</b></p>
<p>Specify the type of keys to generate. Supported values are rsa, ecdsa and eddsa.</p>
<p><b>--bits=&lt;n&gt;</b></p>
<p>Specify the number of bits for the key-pair generation. Cannot be used together with --curve option.</p>
<p><b>--curve=&lt;name&gt;</b></p>
<p>Specify an elliptic curve for the key-pair generation. Supported values are secp256r1, secp384r1, secp521r1, ed25519 and ed448. Cannot be used together with --bits option.</p>
<p>This subcommand also accepts the following options:</p>
<p><b>--label=&lt;label&gt;</b></p>
<p>Assigns label to the generated key-pair objects.</p>
<p><b>--id=&lt;object_id&gt;</b></p>
<p>Assigns ID to the generated key-pair objects. The ID should be specified in hexadecimal format without '0x' prefix.</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>LIST PROFILES</h2>
<p>List PKCS#11 profiles supported by the token.</p>
 <pre>$ p11-kit list-profiles pkcs11:token</pre> <p>Displays profile IDs of the first token matched by given PKCS#11 URI in human-readable form.</p>
<p>This subcommand takes the following options:</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>ADD PROFILE</h2>
<p>Add PKCS#11 profile to a token.</p>
 <pre>$ p11-kit add-profile --profile=profile pkcs11:token</pre> <p>Creates new profile object with given profile ID on the first token matched by given PKCS#11 URI. This command fails if the profile ID already exists on the token.</p>
<p>The following options are required:</p>
<p><b>--profile=&lt;profile&gt;</b></p>
<p>Profile ID to add. Value can either be numerical or textual.</p>
<p>This subcommand also accepts the following options:</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>DELETE PROFILE</h2>
<p>Delete PKCS#11 profile from a token.</p>
 <pre>$ p11-kit delete-profile --profile=profile pkcs11:token</pre> <p>Destroys all profile objects with given profile ID from the first token matched by given PKCS#11 URI.</p>
<p>The following options are required:</p>
<p><b>--profile=&lt;profile&gt;</b></p>
<p>Profile ID to delete. Value can either be numerical or textual.</p>
<p>This subcommand also accepts the following options:</p>
<p><b>--login</b></p>
<p>Authenticate to the token before enumerating objects. The PIN value is read from either the pin-value attribute in the URI or from the terminal.</p>
<p><b>--provider=&lt;module_path&gt;</b></p>
<p>Load only the given PKCS#11 module instead of enumerating modules installed on the system. If <i>module_path</i> is a relative path, the module is loaded from the default module path. This path can be determined by running:</p> <pre>$ <b>pkg-config p11-kit-1 --variable p11_module_path</b>
/usr/lib64/pkcs11</pre> <h2>LIST MECHANISMS</h2>
<p>List PKCS#11 mechanisms supported by the token.</p>
 <pre>$ p11-kit list-mechanisms pkcs11:token</pre> <p>This lists all available mechanimsms for a PKCS#11 token</p> <h2>PRINT CONFIG</h2>
<p>Print merged configuration.</p>
 <pre>$ p11-kit print-config</pre> <p>P11-kit provides 3 levels of configuration: system wide, per-module, and per-user. At run-time all 3 levels are merged into a single configuration. This command displays the merged configuration.</p> <h2>EXTRACT</h2>
<p>Extract certificates from configured PKCS#11 modules.</p>
<p>This operation has been moved to a separate command <b>trust extract</b>. See</p>
<p><b><a href="/docs/linux/man/1-trust/">trust</a></b>(1)</p><p>for more information</p><h2>SERVER</h2>
<p>Run a server process that exposes PKCS#11 module remotely.</p>
 <pre>$ p11-kit server pkcs11:token1 pkcs11:token2 ...
$ p11-kit server --provider /path/to/pkcs11-module.so pkcs11:token1 pkcs11:token2 ...</pre> <p>This launches a server that exposes the given PKCS#11 tokens on a local socket. The tokens must belong to the same module. To access the socket, use p11-kit-client.so module. The server address and PID are printed as a shell-script snippet which sets the appropriate environment variable: P11_KIT_SERVER_ADDRESS and P11_KIT_SERVER_PID.</p> <h2>EXTRACT TRUST</h2>
<p>Extract standard trust information files.</p>
<p>This operation has been moved to a separate command <b>trust extract-compat</b>. See <b><a href="/docs/linux/man/1-trust/">trust</a></b>(1) for more information</p> <h2>REMOTE</h2>
<p>Run a PKCS#11 module remotely.</p>
 <pre>$ p11-kit remote /path/to/pkcs11-module.so
$ p11-kit remote pkcs11:token1 pkcs11:token2 ...</pre> <p>This is not meant to be run directly from a terminal. But rather in a <b>remote</b> option in a <b><a href="/docs/linux/man/5-pkcs11-conf/">pkcs11.conf</a></b>(5) file.</p>
<p>This exposes the given PKCS#11 module or tokens over standard input and output. Those two forms, whether to expose a module or tokens, are mutually exclusive and if the second form is used, the tokens must belong to the same module.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://github.com/p11-glue/p11-kit/issues/</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pkcs11-conf/">pkcs11.conf</a></b>(5)</p>
<p>Further details available in the p11-kit online documentation at <b>https://p11-glue.github.io/p11-glue/p11-kit/manual/</b>.</p>
