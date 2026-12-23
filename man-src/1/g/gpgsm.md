---

title: "gpgsm(1)"
name: "gpgsm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgsm/"
description: "gpgsm – CMS encryption and signing tool"
---

<p><b>gpgsm</b> - CMS encryption and signing tool</p> <h2>SYNOPSIS</h2>
<pre><code>gpgsm [--homedir dir] [--options
    file] [options] command [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgsm</b> is a tool similar to <b>gpg</b> to provide digital encryption and signing services on X.509 certificates and the CMS protocol. It is mainly used as a backend for S/MIME mail processing. <b>gpgsm</b> includes a full featured certificate management and complies with all rules defined for the German Sphinx project.</p>

 <h2>COMMANDS</h2>
<p>Commands are not distinguished from options except for the fact that only one command is allowed.</p>

 <h3>Commands not specific to the function</h3>
<p> </p>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and licensing information. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--help, -h</b></dt> 
<dd>Print a usage message summarizing the most useful command-line options. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--warranty</b></dt> 
<dd>Print warranty information. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--dump-options</b></dt> 
<dd>Print a list of all available options and commands. Note that you cannot abbreviate this command.</dd>
</dl>

 <h3>Commands to select the type of operation</h3>
<p> </p>

<dl> 
<dt><b>--encrypt</b></dt> 
<dd>Perform an encryption. The keys the data is encrypted to must be set using the option <b>--recipient</b>.  </dd> 
<dt><b>--decrypt</b></dt> 
<dd>Perform a decryption; the type of input is automatically determined. It may either be in binary form or PEM encoded; automatic determination of base-64 encoding is not done.  </dd> 
<dt><b>--sign</b></dt> 
<dd>Create a digital signature. The key used is either the fist one found in the keybox or those set with the <b>--local-user</b> option.  </dd> 
<dt><b>--verify</b></dt> 
<dd>Check a signature file for validity. Depending on the arguments a detached signature may also be checked.  </dd> 
<dt><b>--server</b></dt> 
<dd>Run in server mode and wait for commands on the <b>stdin</b>.  </dd> 
<dt><b>--call-dirmngr <i>command</i> [<i>args</i>]</b></dt> 
<dd>Behave as a Dirmngr client issuing the request <i>command</i> with the optional list of <i>args</i>. The output of the Dirmngr is printed stdout. Please note that file names given as arguments should have an absolute file name (i.e. commencing with <b>/</b>) because they are passed verbatim to the Dirmngr and the working directory of the Dirmngr might not be the same as the one of this client. Currently it is not possible to pass data via stdin to the Dirmngr. <i>command</i> should not contain spaces. <p>This is command is required for certain maintaining tasks of the dirmngr where a dirmngr must be able to call back to <b>gpgsm</b>. See the Dirmngr manual for details.</p>  </dd> 
<dt><b>--call-protect-tool <i>arguments</i></b></dt> 
<dd>Certain maintenance operations are done by an external program call <b>gpg-protect-tool</b>; this is usually not installed in a directory listed in the PATH variable. This command provides a simple wrapper to access this tool. <i>arguments</i> are passed verbatim to this command; use ‘--help’ to get a list of supported operations.   </dd>
</dl>

 <h3>How to manage the certificates and keys</h3>
<p> </p>

<dl> 
<dt><b>--generate-key</b></dt> 
 
<dt><b>--gen-key</b></dt> 
<dd>This command allows the creation of a certificate signing request or a self-signed certificate. It is commonly used along with the <b>--output</b> option to save the created CSR or certificate into a file. If used with the <b>--batch</b> a parameter file is used to create the CSR or certificate and it is further possible to create non-self-signed certificates.  </dd> 
<dt><b>--list-keys</b></dt> 
 
<dt><b>-k</b></dt> 
<dd>List all available certificates stored in the local key database. Note that the displayed data might be reformatted for better human readability and illegal characters are replaced by safe substitutes.  </dd> 
<dt><b>--list-secret-keys</b></dt> 
 
<dt><b>-K</b></dt> 
<dd>List all available certificates for which a corresponding a secret key is available.  </dd> 
<dt><b>--list-external-keys <i>pattern</i></b></dt> 
<dd>List certificates matching <i>pattern</i> using an external server. This utilizes the <b>dirmngr</b> service.  </dd> 
<dt><b>--list-chain</b></dt> 
<dd>Same as <b>--list-keys</b> but also prints all keys making up the chain.   </dd> 
<dt><b>--dump-cert</b></dt> 
 
<dt><b>--dump-keys</b></dt> 
<dd>List all available certificates stored in the local key database using a format useful mainly for debugging.  </dd> 
<dt><b>--dump-chain</b></dt> 
<dd>Same as <b>--dump-keys</b> but also prints all keys making up the chain.  </dd> 
<dt><b>--dump-secret-keys</b></dt> 
<dd>List all available certificates for which a corresponding a secret key is available using a format useful mainly for debugging.  </dd> 
<dt><b>--dump-external-keys <i>pattern</i></b></dt> 
<dd>List certificates matching <i>pattern</i> using an external server. This utilizes the <b>dirmngr</b> service. It uses a format useful mainly for debugging.  </dd> 
<dt><b>--show-certs [<i>files</i>]</b></dt> 
<dd>This command takes certificate files as input and prints information about them in the same format as <b>--dump-cert</b> does. Each file may either contain a single binary certificate or several PEM encoded certificates. If no files are given, the input is taken from stdin. <p>Please note that the listing format may be changed in future releases and that the option <b>--with-colons</b> has currently no effect.</p>   </dd> 
<dt><b>--keydb-clear-some-cert-flags</b></dt> 
<dd>This is a debugging aid to reset certain flags in the key database which are used to cache certain certificate statuses. It is especially useful if a bad CRL or a weird running OCSP responder did accidentally revoke certificate. There is no security issue with this command because <b>gpgsm</b> always make sure that the validity of a certificate is checked right before it is used.  </dd> 
<dt><b>--delete-keys <i>pattern</i></b></dt> 
<dd>Delete the keys matching <i>pattern</i>. Note that there is no command to delete the secret part of the key directly. In case you need to do this, you should run the command <b>gpgsm --dump-secret-keys KEYID</b> before you delete the key, copy the string of hex-digits in the ``keygrip'' line and delete the file consisting of these hex-digits and the suffix <b>.key</b> from the ‘<i>private-keys-v1.d</i>’ directory below our GnuPG home directory (usually ‘<i>~/.gnupg</i>’).  </dd> 
<dt><b>--export [<i>pattern</i>]</b></dt> 
<dd>Export all certificates stored in the Keybox or those specified by the optional <i>pattern</i>. Those pattern consist of a list of user ids (see: [how-to-specify-a-user-id]). When used along with the <b>--armor</b> option a few informational lines are prepended before each block. There is one limitation: As there is no commonly agreed upon way to pack more than one certificate into an ASN.1 structure, the binary export (i.e. without using <b>armor</b>) works only for the export of one certificate. Thus it is required to specify a <i>pattern</i> which yields exactly one certificate. Ephemeral certificate are only exported if all <i>pattern</i> are given as fingerprints or keygrips.  </dd> 
<dt><b>--export-secret-key-p12 <i>key-id</i></b></dt> 
<dd>Export the private key and the certificate identified by <i>key-id</i> using the PKCS#12 format. When used with the <b>--armor</b> option a few informational lines are prepended to the output. Note, that the PKCS#12 format is not very secure and proper transport security should be used to convey the exported key. (See: [option --p12-charset].)  </dd> 
<dt><b>--export-secret-key-p8 <i>key-id</i></b></dt> 
 
<dt><b>--export-secret-key-raw <i>key-id</i></b></dt> 
<dd>Export the private key of the certificate identified by <i>key-id</i> with any encryption stripped. The <b>...-raw</b> command exports in PKCS#1 format; the <b>...-p8</b> command exports in PKCS#8 format. When used with the <b>--armor</b> option a few informational lines are prepended to the output. These commands are useful to prepare a key for use on a TLS server.  </dd> 
<dt><b>--import [<i>files</i>]</b></dt> 
<dd>Import the certificates from the PEM or binary encoded files as well as from signed-only messages. This command may also be used to import a secret key from a PKCS#12 file.  </dd> 
<dt><b>--learn-card</b></dt> 
<dd>Read information about the private keys from the smartcard and import the certificates from there. This command utilizes the <b>gpg-agent</b> and in turn the <b>scdaemon</b>.  </dd> 
<dt><b>--change-passphrase <i>user_id</i></b></dt> 
 
<dt><b>--passwd <i>user_id</i></b></dt> 
<dd>Change the passphrase of the private key belonging to the certificate specified as <i>user_id</i>. Note, that changing the passphrase/PIN of a smartcard is not yet supported.  </dd>
</dl>

 <h2>OPTIONS</h2>
<p><b>GPGSM</b> features a bunch of options to control the exact behaviour and to change the default configuration.</p>

 <h3>How to change the configuration</h3>
<p> </p>
<p>These options are used to change the configuration and are usually found in the option file.</p>

<dl> 
<dt><b>--options <i>file</i></b></dt> 
<dd>Reads configuration from <i>file</i> instead of from the default per-user configuration file. The default configuration file is named ‘<i>gpgsm.conf</i>’ and expected in the ‘<i>.gnupg</i>’ directory directly below the home directory of the user.  </dd> 
<dt><b>--homedir <i>dir</i></b></dt> 
<dd>Set the name of the home directory to <i>dir</i>. If this option is not used, the home directory defaults to ‘<i>~/.gnupg</i>’. It is only recognized when given on the command line. It also overrides any home directory stated through the environment variable ‘<i>GNUPGHOME</i>’ or (on Windows systems) by means of the Registry entry <i>HKCU\Software\GNU\GnuPG:HomeDir</i>. <p>On Windows systems it is possible to install GnuPG as a portable application. In this case only this command line option is considered, all other ways to set a home directory are ignored.</p>   </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Outputs additional information while running. You can increase the verbosity by giving several verbose commands to <b>gpgsm</b>, such as ‘-vv’.  </dd> 
<dt><b>--keyserver <i>string</i></b></dt> 
<dd>This is a deprecated option. It was used to add an LDAP server to use for X.509 certificate and CRL lookup. The alias <b>--ldapserver</b> existed from version 2.2.28 to 2.2.33 and 2.3.2 to 2.3.4 but is now entirely ignored. <p>LDAP servers must be given in the configuration for <b>dirmngr</b>.</p>  </dd> 
<dt><b>--policy-file <i>filename</i></b></dt> 
<dd>Change the default name of the policy file to <i>filename</i>. The default name is ‘<i>policies.txt</i>’.  </dd> 
<dt><b>--agent-program <i>file</i></b></dt> 
<dd>Specify an agent program to be used for secret key operations. The default value is determined by running the command <b>gpgconf</b>. Note that the pipe symbol (<b>|</b>) is used for a regression test suite hack and may thus not be used in the file name.  </dd> 
<dt><b>--dirmngr-program <i>file</i></b></dt> 
<dd>Specify a dirmngr program to be used for CRL checks. The default value is ‘<i>/usr/bin/dirmngr</i>’.  </dd> 
<dt><b>--prefer-system-dirmngr</b></dt> 
<dd>This option is obsolete and ignored.  </dd> 
<dt><b>--disable-dirmngr</b></dt> 
<dd>Entirely disable the use of the Dirmngr.  </dd> 
<dt><b>--no-autostart</b></dt> 
<dd>Do not start the gpg-agent or the dirmngr if it has not yet been started and its service is required. This option is mostly useful on machines where the connection to gpg-agent has been redirected to another machines. If dirmngr is required on the remote machine, it may be started manually using <b>gpgconf --launch dirmngr</b>.  </dd> 
<dt><b>--no-secmem-warning</b></dt> 
<dd>Do not print a warning when the so called &quot;secure memory&quot; cannot be used.  </dd> 
<dt><b>--log-file <i>file</i></b></dt> 
<dd>When running in server mode, append all logging output to <i>file</i>. Use ‘<i>socket://</i>’ to log to socket.  </dd> 
<dt><b>--log-time</b></dt> 
<dd>Prefix all log output with a timestamp even if no log file is used.  </dd>
</dl>

 <h3>Certificate related options</h3>
<p> </p>

<dl> 
<dt><b>--enable-policy-checks</b></dt> 
 
<dt><b>--disable-policy-checks</b></dt> 
<dd>By default policy checks are enabled. These options may be used to change it.  </dd> 
<dt><b>--enable-crl-checks</b></dt> 
 
<dt><b>--disable-crl-checks</b></dt> 
<dd>By default the CRL checks are enabled and the DirMngr is used to check for revoked certificates. The disable option is most useful with an off-line network connection to suppress this check and also to avoid that new certificates introduce a web bug by including a certificate specific CRL DP. The disable option also disables an issuer certificate lookup via the authorityInfoAccess property of the certificate; the <b>--enable-issuer-key-retrieve</b> can be used to make use of that property anyway.  </dd> 
<dt><b>--enable-trusted-cert-crl-check</b></dt> 
 
<dt><b>--disable-trusted-cert-crl-check</b></dt> 
<dd>By default the CRL for trusted root certificates are checked like for any other certificates. This allows a CA to revoke its own certificates voluntary without the need of putting all ever issued certificates into a CRL. The disable option may be used to switch this extra check off. Due to the caching done by the Dirmngr, there will not be any noticeable performance gain. Note, that this also disables possible OCSP checks for trusted root certificates. A more specific way of disabling this check is by adding the ``relax'' keyword to the root CA line of the ‘<i>trustlist.txt</i>’   </dd> 
<dt><b>--force-crl-refresh</b></dt> 
<dd>Tell the dirmngr to reload the CRL for each request. For better performance, the dirmngr will actually optimize this by suppressing the loading for short time intervals (e.g. 30 minutes). This option is useful to make sure that a fresh CRL is available for certificates hold in the keybox. The suggested way of doing this is by using it along with the option <b>--with-validation</b> for a key listing command. This option should not be used in a configuration file.  </dd> 
<dt><b>--enable-issuer-based-crl-check</b></dt> 
<dd>Run a CRL check even for certificates which do not have any CRL distribution point. This requires that a suitable LDAP server has been configured in Dirmngr and that the CRL can be found using the issuer. This option reverts to what GnuPG did up to version 2.2.20. This option is in general not useful.  </dd> 
<dt><b>--enable-ocsp</b></dt> 
 
<dt><b>--disable-ocsp</b></dt> 
<dd>By default OCSP checks are disabled. The enable option may be used to enable OCSP checks via Dirmngr. If CRL checks are also enabled, CRLs will be used as a fallback if for some reason an OCSP request will not succeed. Note, that you have to allow OCSP requests in Dirmngr's configuration too (option <b>--allow-ocsp</b>) and configure Dirmngr properly. If you do not do so you will get the error code ‘Not supported’.  </dd> 
<dt><b>--auto-issuer-key-retrieve</b></dt> 
<dd>If a required certificate is missing while validating the chain of certificates, try to load that certificate from an external location. This usually means that Dirmngr is employed to search for the certificate. Note that this option makes a &quot;web bug&quot; like behavior possible. LDAP server operators can see which keys you request, so by sending you a message signed by a brand new key (which you naturally will not have on your local keybox), the operator can tell both your IP address and the time when you verified the signature. Note that if CRL checking is not disabled issuer certificates are retrieved in any case using the caIssuers authorityInfoAccess method.    </dd> 
<dt><b>--validation-model <i>name</i></b></dt> 
<dd>This option changes the default validation model. The only possible values are &quot;shell&quot; (which is the default), &quot;chain&quot; which forces the use of the chain model and &quot;steed&quot; for a new simplified model. The chain model is also used if an option in the ‘<i>trustlist.txt</i>’ or an attribute of the certificate requests it. However the standard model (shell) is in that case always tried first.  </dd> 
<dt><b>--ignore-cert-extension <i>oid</i></b></dt> 
<dd>Add <i>oid</i> to the list of ignored certificate extensions. The <i>oid</i> is expected to be in dotted decimal form, like <b>2.5.29.3</b>. This option may be used more than once. Critical flagged certificate extensions matching one of the OIDs in the list are treated as if they are actually handled and thus the certificate will not be rejected due to an unknown critical extension. Use this option with care because extensions are usually flagged as critical for a reason.  </dd>
</dl>

 <h3>Input and Output</h3>
<p> </p>

<dl> 
<dt><b>--armor</b></dt> 
 
<dt><b>-a</b></dt> 
<dd>Create PEM encoded output. Default is binary output.  </dd> 
<dt><b>--base64</b></dt> 
<dd>Create Base-64 encoded output; i.e. PEM without the header lines.  </dd> 
<dt><b>--assume-armor</b></dt> 
<dd>Assume the input data is PEM encoded. Default is to autodetect the encoding but this is may fail.  </dd> 
<dt><b>--assume-base64</b></dt> 
<dd>Assume the input data is plain base-64 encoded.  </dd> 
<dt><b>--assume-binary</b></dt> 
<dd>Assume the input data is binary encoded.  </dd> 
<dt><b>--input-size-hint <i>n</i></b></dt> 
<dd>This option can be used to tell GPGSM the size of the input data in bytes. <i>n</i> must be a positive base-10 number. It is used by the <b>--status-fd</b> line ``PROGRESS'' to provide a value for ``total'' if that is not available by other means.   </dd> 
<dt><b>--p12-charset <i>name</i></b></dt> 
<dd><b>gpgsm</b> uses the UTF-8 encoding when encoding passphrases for PKCS#12 files. This option may be used to force the passphrase to be encoded in the specified encoding <i>name</i>. This is useful if the application used to import the key uses a different encoding and thus will not be able to import a file generated by <b>gpgsm</b>. Commonly used values for <i>name</i> are <b>Latin1</b> and <b>CP850</b>. Note that <b>gpgsm</b> itself automagically imports any file with a passphrase encoded to the most commonly used encodings.   </dd> 
<dt><b>--default-key <i>user_id</i></b></dt> 
<dd>Use <i>user_id</i> as the standard key for signing. This key is used if no other key has been defined as a signing key. Note, that the first <b>--local-users</b> option also sets this key if it has not yet been set; however <b>--default-key</b> always overrides this.   </dd> 
<dt><b>--local-user <i>user_id</i></b></dt> 
 
<dt><b>-u <i>user_id</i></b></dt> 
<dd>Set the user(s) to be used for signing. The default is the first secret key found in the database.   </dd> 
<dt><b>--recipient <i>name</i></b></dt> 
 
<dt><b>-r</b></dt> 
<dd>Encrypt to the user id <i>name</i>. There are several ways a user id may be given (see: [how-to-specify-a-user-id]).   </dd> 
<dt><b>--output <i>file</i></b></dt> 
 
<dt><b>-o <i>file</i></b></dt> 
<dd>Write output to <i>file</i>. The default is to write it to stdout.    </dd> 
<dt><b>--with-key-data</b></dt> 
<dd>Displays extra information with the <b>--list-keys</b> commands. Especially a line tagged <b>grp</b> is printed which tells you the keygrip of a key. This string is for example used as the file name of the secret key. Implies <b>--with-colons</b>.   </dd> 
<dt><b>--with-validation</b></dt> 
<dd>When doing a key listing, do a full validation check for each key and print the result. This is usually a slow operation because it requires a CRL lookup and other operations. <p>When used along with <b>--import</b>, a validation of the certificate to import is done and only imported if it succeeds the test. Note that this does not affect an already available certificate in the DB. This option is therefore useful to simply verify a certificate.</p>   </dd> 
<dt><b>--with-md5-fingerprint</b></dt> 
<dd>For standard key listings, also print the MD5 fingerprint of the certificate.  </dd> 
<dt><b>--with-keygrip</b></dt> 
<dd>Include the keygrip in standard key listings. Note that the keygrip is always listed in <b>--with-colons</b> mode.  </dd> 
<dt><b>--with-secret</b></dt> 
<dd>Include info about the presence of a secret key in public key listings done with <b>--with-colons</b>.  </dd> 
<dt><b>--no-pretty-dn</b></dt> 
<dd>By default gpgsm prints distinguished names (DNs) like the Issuer or Subject in a more readable format (e.g. using a well defined order of the parts). However, this format can't be used as input strings. This option reverts printing to standard RFC-2253 format and thus avoids the need to use --dump-cert or --with-colons to get the ``real'' name.  </dd>
</dl>

 <h3>How to change how the CMS is created</h3>
<p> </p>

<dl> 
<dt><b>--include-certs <i>n</i></b></dt> 
<dd>Using <i>n</i> of -2 includes all certificate except for the root cert, -1 includes all certs, 0 does not include any certs, 1 includes only the signers cert and all other positive values include up to <i>n</i> certificates starting with the signer cert. The default is -2.  </dd> 
<dt><b>--cipher-algo <i>oid</i></b></dt> 
<dd>Use the cipher algorithm with the ASN.1 object identifier <i>oid</i> for encryption. For convenience the strings <b>3DES</b>, <b>AES</b> and <b>AES256</b> may be used instead of their OIDs. The default is <b>AES</b> (2.16.840.1.101.3.4.1.2).  </dd> 
<dt><b>--digest-algo <b>name</b></b></dt> 
<dd>Use <b>name</b> as the message digest algorithm. Usually this algorithm is deduced from the respective signing certificate. This option forces the use of the given algorithm and may lead to severe interoperability problems.  </dd>
</dl>

 <h3>Doing things one usually do not want to do</h3>
<p> </p>

<dl> 
<dt><b>--chuid <i>uid</i></b></dt> 
<dd>Change the current user to <i>uid</i> which may either be a number or a name. This can be used from the root account to run gpgsm for another user. If <i>uid</i> is not the current UID a standard PATH is set and the envvar GNUPGHOME is unset. To override the latter the option <b>--homedir</b> can be used. This option has only an effect when used on the command line. This option has currently no effect at all on Windows.   </dd> 
<dt><b>--extra-digest-algo <i>name</i></b></dt> 
<dd>Sometimes signatures are broken in that they announce a different digest algorithm than actually used. <b>gpgsm</b> uses a one-pass data processing model and thus needs to rely on the announced digest algorithms to properly hash the data. As a workaround this option may be used to tell <b>gpgsm</b> to also hash the data using the algorithm <i>name</i>; this slows processing down a little bit but allows verification of such broken signatures. If <b>gpgsm</b> prints an error like ``digest algo 8 has not been enabled'' you may want to try this option, with ‘SHA256’ for <i>name</i>.  </dd> 
<dt><b>--compliance <i>string</i></b></dt> 
<dd>Set the compliance mode. Valid values are shown when using &quot;help&quot; for <i>string</i>.  </dd> 
<dt><b>--min-rsa-length <i>n</i></b></dt> 
<dd>This option adjusts the compliance mode &quot;de-vs&quot; for stricter key size requirements. For example, a value of 3000 turns rsa2048 and dsa2048 keys into non-VS-NfD compliant keys.  </dd> 
<dt><b>--require-compliance</b></dt> 
<dd>To check that data has been encrypted according to the rules of the current compliance mode, a gpgsm user needs to evaluate the status lines. This is allows frontends to handle compliance check in a more flexible way. However, for scripted use the required evaluation of the status-line requires quite some effort; this option can be used instead to make sure that the gpgsm process exits with a failure if the compliance rules are not fulfilled. Note that this option has currently an effect only in &quot;de-vs&quot; mode.  </dd> 
<dt><b>--assert-signer <i>fpr_or_file</i></b></dt> 
<dd>This option checks whether at least one valid signature on a file has been made with the specified key. The key is either specified as a fingerprint or a file listing fingerprints. The fingerprint must be given or listed in compact format (no colons or spaces in between). As of now only SHA-1 fingerprints are allowed. This option can be given multiple times and each fingerprint is checked against the signing key as well as the corresponding primary key. If <i>fpr_or_file</i> specifies a file, empty lines are ignored as well as all lines starting with a hash sign. With this option gpgsm is guaranteed to return with an exit code of 0 if and only if a signature has been encountered, is valid, and the key matches one of the fingerprints given by this option.  </dd> 
<dt><b>--always-trust</b></dt> 
<dd>Force encryption to the specified certificates without any validation of the certificate chain. The only requirement is that the certificate is capable of encryption. Note that this option is ineffective if <b>--require-compliance</b> is used.  </dd> 
<dt><b>--ignore-cert-with-oid <i>oid</i></b></dt> 
<dd>Add <i>oid</i> to the list of OIDs to be checked while reading certificates from smartcards. The <i>oid</i> is expected to be in dotted decimal form, like <b>2.5.29.3</b>. This option may be used more than once. As of now certificates with an extended key usage matching one of those OIDs are ignored during a <b>--learn-card</b> operation and not imported. This option can help to keep the local key database clear of unneeded certificates stored on smartcards.  </dd> 
<dt><b>--faked-system-time <i>epoch</i></b></dt> 
<dd>This option is only useful for testing; it sets the system time back or forth to <i>epoch</i> which is the number of seconds elapsed since the year 1970. Alternatively <i>epoch</i> may be given as a full ISO time string (e.g. &quot;20070924T154812&quot;).  </dd> 
<dt><b>--with-ephemeral-keys</b></dt> 
<dd>Include ephemeral flagged keys in the output of key listings. Note that they are included anyway if the key specification for a listing is given as fingerprint or keygrip.  </dd> 
<dt><b>--compatibility-flags <i>flags</i></b></dt> 
<dd>Set compatibility flags to work around problems due to non-compliant certificates or data. The <i>flags</i> are given as a comma separated list of flag names and are OR-ed together. The special flag &quot;none&quot; clears the list and allows one to start over with an empty list. To get a list of available flags the sole word &quot;help&quot; can be used.  </dd> 
<dt><b>--debug-level <i>level</i></b></dt> 
<dd>Select the debug level for investigating problems. <i>level</i> may be a numeric value or by a keyword:  </dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No debugging at all. A value of less than 1 may be used instead of the keyword.</dd> 
<dt><b>basic</b></dt> 
<dd>Some basic debug messages. A value between 1 and 2 may be used instead of the keyword.</dd> 
<dt><b>advanced</b></dt> 
<dd>More verbose debug messages. A value between 3 and 5 may be used instead of the keyword.</dd> 
<dt><b>expert</b></dt> 
<dd>Even more detailed messages. A value between 6 and 8 may be used instead of the keyword.</dd> 
<dt><b>guru</b></dt> 
<dd>All of the debug messages you can get. A value greater than 8 may be used instead of the keyword. The creation of hash tracing files is only enabled if the keyword is used.</dd>
</dl> <p>How these messages are mapped to the actual debugging flags is not specified and may change with newer releases of this program. They are however carefully selected to best aid in debugging.</p>

<dl> 
<dt><b>--debug <i>flags</i></b></dt> 
<dd>Set debug flags. All flags are or-ed and <i>flags</i> may be given in C syntax (e.g. 0x0042) or as a comma separated list of flag names. To get a list of all supported flags the single word &quot;help&quot; can be used. This option is only useful for debugging and the behavior may change at any time without notice. <p>Note, that all flags set using this option may get overridden by <b>--debug-level</b>.</p>  </dd> 
<dt><b>--debug-all</b></dt> 
<dd>Same as <b>--debug=0xffffffff</b>  </dd> 
<dt><b>--debug-allow-core-dump</b></dt> 
<dd>Usually <b>gpgsm</b> tries to avoid dumping core by well written code and by disabling core dumps for security reasons. However, bugs are pretty durable beasts and to squash them it is sometimes useful to have a core dump. This option enables core dumps unless the Bad Thing happened before the option parsing.  </dd> 
<dt><b>--debug-no-chain-validation</b></dt> 
<dd>This is actually not a debugging option but only useful as such. It lets <b>gpgsm</b> bypass all certificate chain validation checks.  </dd> 
<dt><b>--debug-ignore-expiration</b></dt> 
<dd>This is actually not a debugging option but only useful as such. It lets <b>gpgsm</b> ignore all notAfter dates, this is used by the regression tests.  </dd> 
<dt><b>--passphrase-fd <b>n</b></b></dt> 
<dd>Read the passphrase from file descriptor <b>n</b>. Only the first line will be read from file descriptor <b>n</b>. If you use 0 for <b>n</b>, the passphrase will be read from STDIN. This can only be used if only one passphrase is supplied. <p>Note that this passphrase is only used if the option <b>--batch</b> has also been given.</p>  </dd> 
<dt><b>--pinentry-mode <b>mode</b></b></dt> 
<dd>Set the pinentry mode to <b>mode</b>. Allowed values for <b>mode</b> are:</dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Use the default of the agent, which is <b>ask</b>.</dd> 
<dt><b>ask</b></dt> 
<dd>Force the use of the Pinentry.</dd> 
<dt><b>cancel</b></dt> 
<dd>Emulate use of Pinentry's cancel button.</dd> 
<dt><b>error</b></dt> 
<dd>Return a Pinentry error (``No Pinentry'').</dd> 
<dt><b>loopback</b></dt> 
<dd>Redirect Pinentry queries to the caller. Note that in contrast to Pinentry the user is not prompted again if he enters a bad password.</dd>
</dl> 
<dl> 
<dt><b>--request-origin <i>origin</i></b></dt> 
<dd>Tell gpgsm to assume that the operation ultimately originated at <i>origin</i>. Depending on the origin certain restrictions are applied and the Pinentry may include an extra note on the origin. Supported values for <i>origin</i> are: <b>local</b> which is the default, <b>remote</b> to indicate a remote origin or <b>browser</b> for an operation requested by a web browser.  </dd> 
<dt><b>--no-common-certs-import</b></dt> 
<dd>Suppress the import of common certificates on keybox creation.  </dd>
</dl>
<p>All the long options may also be given in the configuration file after stripping off the two leading dashes.</p>

 <h2>HOW TO SPECIFY A USER ID</h2>
<p>There are different ways to specify a user ID to GnuPG. Some of them are only valid for <b>gpg</b> others are only good for <b>gpgsm</b>. Here is the entire list of ways to specify a key:</p>

<dl> 
<dt><b>By key Id.</b></dt> 
<dd>This format is deduced from the length of the string and its content or <b>0x</b> prefix. The key Id of an X.509 certificate are the low 64 bits of its SHA-1 fingerprint. The use of key Ids is just a shortcut, for all automated processing the fingerprint should be used. <p>When using <b>gpg</b> an exclamation mark (!) may be appended to force using the specified primary or secondary key and not to try and calculate which primary or secondary key to use.</p> <p>The last four lines of the example give the key ID in their long form as internally used by the OpenPGP protocol. You can see the long key ID using the option <b>--with-colons</b>.</p>  </dd>
</dl> <pre>234567C4
0F34E556E
01347A56A
0xAB123456
234AABBCC34567C4
0F323456784E56EAB
01AB3FED1347A5612
0x234AABBCC34567C4</pre> 

<dl> 
<dt><b>By fingerprint.</b></dt> 
<dd>This format is deduced from the length of the string and its content or the <b>0x</b> prefix. Note, that only the 20 byte version fingerprint is available with <b>gpgsm</b> (i.e. the SHA-1 hash of the certificate). <p>When using <b>gpg</b> an exclamation mark (!) may be appended to force using the specified primary or secondary key and not to try and calculate which primary or secondary key to use.</p> <p>The best way to specify a key Id is by using the fingerprint. This avoids any ambiguities in case that there are duplicated key IDs.</p>  </dd>
</dl> <pre>1234343434343434C434343434343434
123434343434343C3434343434343734349A3434
0E12343434343434343434EAB3484343434343434
0xE12343434343434343434EAB3484343434343434</pre> 
<p><b>gpgsm</b> also accepts colons between each pair of hexadecimal digits because this is the de-facto standard on how to present X.509 fingerprints. <b>gpg</b> also allows the use of the space separated SHA-1 fingerprint as printed by the key listing commands.</p>

<dl> 
<dt><b>By exact match on OpenPGP user ID.</b></dt> 
<dd>This is denoted by a leading equal sign. It does not make sense for X.509 certificates.  </dd>
</dl> <pre>=Heinrich Heine &lt;heinrichh@uni-duesseldorf.de&gt;</pre> 
<dl> 
<dt><b>By exact match on an email address.</b></dt> 
<dd>This is indicated by enclosing the email address in the usual way with left and right angles.  </dd>
</dl> <pre>&lt;heinrichh@uni-duesseldorf.de&gt;</pre> 

<dl> 
<dt><b>By partial match on an email address.</b></dt> 
<dd>This is indicated by prefixing the search string with an <b>@</b>. This uses a substring search but considers only the mail address (i.e. inside the angle brackets).  </dd>
</dl> <pre>@heinrichh</pre> 
<dl> 
<dt><b>By exact match on the subject's DN.</b></dt> 
<dd>This is indicated by a leading slash, directly followed by the RFC-2253 encoded DN of the subject. Note that you can't use the string printed by <b>gpgsm --list-keys</b> because that one has been reordered and modified for better readability; use <b>--with-colons</b> to print the raw (but standard escaped) RFC-2253 string.  </dd>
</dl> <pre>/CN=Heinrich Heine,O=Poets,L=Paris,C=FR</pre> 
<dl> 
<dt><b>By exact match on the issuer's DN.</b></dt> 
<dd>This is indicated by a leading hash mark, directly followed by a slash and then directly followed by the RFC-2253 encoded DN of the issuer. This should return the Root cert of the issuer. See note above.  </dd>
</dl> <pre>#/CN=Root Cert,O=Poets,L=Paris,C=FR</pre> 

<dl> 
<dt><b>By exact match on serial number and issuer's DN.</b></dt> 
<dd>This is indicated by a hash mark, followed by the hexadecimal representation of the serial number, then followed by a slash and the RFC-2253 encoded DN of the issuer. See note above.  </dd>
</dl> <pre>#4F03/CN=Root Cert,O=Poets,L=Paris,C=FR</pre> 
<dl> 
<dt><b>By keygrip.</b></dt> 
<dd>This is indicated by an ampersand followed by the 40 hex digits of a keygrip. <b>gpgsm</b> prints the keygrip when using the command <b>--dump-cert</b>.  </dd>
</dl> <pre>&amp;D75F22C3F86E355877348498CDC92BD21010A480</pre> 

<dl> 
<dt><b>By substring match.</b></dt> 
<dd>This is the default mode but applications may want to explicitly indicate this by putting the asterisk in front. Match is not case sensitive.  </dd>
</dl> <pre>Heine
*Heine</pre> 
<dl> 
<dt><b>. and + prefixes</b></dt> 
<dd>These prefixes are reserved for looking up mails anchored at the end and for a word search mode. They are not yet implemented and using them is undefined.  <p>Please note that we have reused the hash mark identifier which was used in old GnuPG versions to indicate the so called local-id. It is not anymore used and there should be no conflict when used with X.509 stuff.</p> <p>Using the RFC-2253 format of DNs has the drawback that it is not possible to map them back to the original encoding, however we don't have to do this because our key database stores this encoding as meta data.</p>   </dd>
</dl> <h2>EXAMPLES</h2> <pre>$ gpgsm -er goo@bar.net &lt;plaintext &gt;ciphertext</pre> 

 <h2>FILES</h2>
<p>There are a few configuration files to control certain aspects of <b>gpgsm</b>'s operation. Unless noted, they are expected in the current home directory (see: [option --homedir]).</p>

<dl> 
<dt><b>gpgsm.conf</b></dt> 
<dd>This is the standard configuration file read by <b>gpgsm</b> on startup. It may contain any valid long option; the leading two dashes may not be entered and the option may not be abbreviated. This default name may be changed on the command line (see: [gpgsm-option --options]). You should backup this file.  </dd> 
<dt><b>common.conf</b></dt> 
<dd>This is an optional configuration file read by <b>gpgsm</b> on startup. It may contain options pertaining to all components of GnuPG. Its current main use is for the &quot;use-keyboxd&quot; option.  </dd> 
<dt><b>policies.txt</b></dt> 
<dd>This is a list of allowed CA policies. This file should list the object identifiers of the policies line by line. Empty lines and lines starting with a hash mark are ignored. Policies missing in this file and not marked as critical in the certificate will print only a warning; certificates with policies marked as critical and not listed in this file will fail the signature verification. You should backup this file. <p>For example, to allow only the policy 2.289.9.9, the file should look like this:</p>  </dd>
</dl> <pre># Allowed policies
2.289.9.9</pre> 
<dl> 
<dt><b>qualified.txt</b></dt> 
<dd>This is the legacy method to mark root certificates as usable for qualified certificates. Qualified certificates are capable of creating legally binding signatures in the same way as handwritten signatures. The modern method to mark such root certificates is to use the &quot;qual&quot; flag in the system trustlist.txt; see the gpg-agent man page for details. <p>Comments int his file start with a hash mark and empty lines are ignored. Lines do have a length limit but this is not a serious limitation as the format of the entries is fixed and checked by <b>gpgsm</b>: A non-comment line starts with optional whitespace, followed by exactly 40 hex characters, white space and a lowercased 2 letter country code. Additional data delimited with by a white space is current ignored but might late be used for other purposes.</p> <p>Note that even if a certificate is listed in this file, this does not mean that the certificate is trusted; in general the certificates listed in this file need to be listed also in ‘<i>trustlist.txt</i>’. This is a global file an installed in the sysconf directory (e.g. ‘<i>/etc/gnupg/qualified.txt</i>’).</p> <p>Every time <b>gpgsm</b> uses a certificate for signing or verification this file will be consulted to check whether the certificate under question has ultimately been issued by one of these CAs. If this is the case the user will be informed that the verified signature represents a legally binding (``qualified'') signature. When creating a signature using such a certificate an extra prompt will be issued to let the user confirm that such a legally binding signature shall really be created.</p> <p>Because this software has not yet been approved for use with such certificates, appropriate notices will be shown to indicate this fact.</p>  </dd> 
<dt><b>help.txt</b></dt> 
<dd>This is plain text file with a few help entries used with <b>pinentry</b> as well as a large list of help items for <b>gpg</b> and <b>gpgsm</b>. The standard file has English help texts; to install localized versions use filenames like ‘<i>help.LL.txt</i>’ with LL denoting the locale. GnuPG comes with a set of predefined help files in the data directory (e.g. ‘<i>/usr/share/gnupg/gnupg/help.de.txt</i>’) and allows overriding of any help item by help files stored in the system configuration directory (e.g. ‘<i>/etc/gnupg/help.de.txt</i>’). For a reference of the help file's syntax, please see the installed ‘<i>help.txt</i>’ file.   </dd> 
<dt><b>com-certs.pem</b></dt> 
<dd>This file is a collection of common certificates used to populated a newly created ‘<i>pubring.kbx</i>’. An administrator may replace this file with a custom one. The format is a concatenation of PEM encoded X.509 certificates. This global file is installed in the data directory (e.g. ‘<i>/usr/share/gnupg/com-certs.pem</i>’).  </dd>
</dl><p><br/>
Note that on larger installations, it is useful to put predefined files into the directory ‘<i>/etc/skel/.gnupg/</i>’ so that newly created users start up with a working configuration. For existing users a small helper script is provided to create these files (see: [addgnupghome]).</p><p>For internal purposes <b>gpgsm</b> creates and maintains a few other files; they all live in the current home directory (see: [option --homedir]). Only <b>gpgsm</b> may modify these files.</p>

<dl> 
<dt><b>pubring.kbx</b></dt> 
<dd>This a database file storing the certificates as well as meta information. For debugging purposes the tool <b>kbxutil</b> may be used to show the internal structure of this file. You should backup this file.  </dd> 
<dt><b>random_seed</b></dt> 
<dd>This content of this file is used to maintain the internal state of the random number generator across invocations. The same file is used by other programs of this software too.  </dd> 
<dt><b>S.gpg-agent</b></dt> 
<dd>If this file exists <b>gpgsm</b> will first try to connect to this socket for accessing <b>gpg-agent</b> before starting a new <b>gpg-agent</b> instance. Under Windows this socket (which in reality be a plain file describing a regular TCP listening port) is the standard way of connecting the <b>gpg-agent</b>.  </dd>
</dl>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
