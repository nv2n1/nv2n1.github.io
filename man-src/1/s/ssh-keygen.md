---

title: "ssh-keygen(1)"
name: "ssh-keygen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-keygen/"
description: "ssh-keygen – OpenSSH authentication key utility"
---

<p><code>ssh-keygen</code> – OpenSSH authentication key utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-keygen</code></td> <td>[<code>-q</code>] [<code>-a</code> <var>rounds</var>] [<code>-b</code> <var>bits</var>] [<code>-C</code> <var>comment</var>] [<code>-f</code> <var>output_keyfile</var>] [<code>-m</code> <var>format</var>] [<code>-N</code> <var>new_passphrase</var>] [<code>-O</code> <var>option</var>] [<code>-t</code> <code>ecdsa</code> | <code>ecdsa-sk</code> | <code>ed25519</code> | <code>ed25519-sk</code> | <code>mldsa44-ed25519</code> | <code>rsa</code>] [<code>-w</code> <var>provider</var>] [<code>-Z</code> <var>cipher</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-p</code> [<code>-a</code> <var>rounds</var>] [<code>-f</code> <var>keyfile</var>] [<code>-m</code> <var>format</var>] [<code>-N</code> <var>new_passphrase</var>] [<code>-P</code> <var>old_passphrase</var>] [<code>-Z</code> <var>cipher</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-i</code> [<code>-f</code> <var>input_keyfile</var>] [<code>-m</code> <var>key_format</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-e</code> [<code>-f</code> <var>input_keyfile</var>] [<code>-m</code> <var>key_format</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-y</code> [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-c</code> [<code>-a</code> <var>rounds</var>] [<code>-C</code> <var>comment</var>] [<code>-f</code> <var>keyfile</var>] [<code>-P</code> <var>passphrase</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-l</code> [<code>-v</code>] [<code>-E</code> <var>fingerprint_hash</var>] [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-B</code> [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-D</code> <var>pkcs11</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-F</code> <var>hostname</var> [<code>-lv</code>] [<code>-f</code> <var>known_hosts_file</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-H</code> [<code>-f</code> <var>known_hosts_file</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-K</code> [<code>-a</code> <var>rounds</var>] [<code>-w</code> <var>provider</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-R</code> <var>hostname</var> [<code>-f</code> <var>known_hosts_file</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-r</code> <var>hostname</var> [<code>-g</code>] [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-M</code> <code>generate</code> [<code>-O</code> <var>option</var>] <var>output_file</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-M</code> <code>screen</code> [<code>-f</code> <var>input_file</var>] [<code>-O</code> <var>option</var>] <var>output_file</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-I</code> <var>certificate_identity</var> <code>-s</code> <var>ca_key</var> [<code>-hU</code>] [<code>-D</code> <var>pkcs11_provider</var>] [<code>-n</code> <var>principals</var>] [<code>-O</code> <var>option</var>] [<code>-V</code> <var>validity_interval</var>] [<code>-z</code> <var>serial_number</var>] <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-L</code> [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-A</code> [<code>-a</code> <var>rounds</var>] [<code>-f</code> <var>prefix_path</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-k</code> <code>-f</code> <var>krl_file</var> [<code>-u</code>] [<code>-s</code> <var>ca_public</var>] [<code>-z</code> <var>version_number</var>] <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-Q</code> [<code>-l</code>] <code>-f</code> <var>krl_file</var> <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-Y</code> <code>find-principals</code> [<code>-O</code> <var>option</var>] <code>-s</code> <var>signature_file</var> <code>-f</code> <var>allowed_signers_file</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-Y</code> <code>match-principals</code> <code>-I</code> <var>signer_identity</var> <code>-f</code> <var>allowed_signers_file</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-Y</code> <code>check-novalidate</code> [<code>-O</code> <var>option</var>] <code>-n</code> <var>namespace</var> <code>-s</code> <var>signature_file</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-Y</code> <code>sign</code> [<code>-O</code> <var>option</var>] <code>-f</code> <var>key_file</var> <code>-n</code> <var>namespace</var> <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-Y</code> <code>verify</code> [<code>-O</code> <var>option</var>] <code>-f</code> <var>allowed_signers_file</var> <code>-I</code> <var>signer_identity</var> <code>-n</code> <var>namespace</var> <code>-s</code> <var>signature_file</var> [<code>-r</code> <var>revocation_file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-keygen</code> generates, manages and converts authentication keys for <a href="/docs/linux/man/1-ssh/">ssh</a>(1). <code>ssh-keygen</code> can create keys for use by SSH protocol version 2.</p>
<p>The type of key to be generated is specified with the <code>-t</code> option. If invoked without any arguments, <code>ssh-keygen</code> will generate an Ed25519 key.</p>
<p><code>ssh-keygen</code> is also used to generate groups for use in Diffie-Hellman group exchange (DH-GEX). See the MODULI GENERATION section for details.</p>
<p>Finally, <code>ssh-keygen</code> can be used to generate and update Key Revocation Lists, and to test whether given keys have been revoked by one. See the KEY REVOCATION LISTS section for details.</p>
<p>Normally each user wishing to use SSH with public key authentication runs this once to create the authentication key in ~/.ssh/id_ecdsa, ~/.ssh/id_ecdsa_sk, ~/.ssh/id_ed25519, ~/.ssh/id_ed25519_sk, ~/.ssh/id_mldsa44_ed25519 or ~/.ssh/id_rsa. Additionally, the system administrator may use this to generate host keys.</p>
<p>Normally this program generates the key and asks for a file in which to store the private key. The public key is stored in a file with the same name but “.pub” appended. The program also asks for a passphrase. The passphrase may be empty to indicate no passphrase (host keys must have an empty passphrase), or it may be a string of arbitrary length. A passphrase is similar to a password, except it can be a phrase with a series of words, punctuation, numbers, whitespace, or any string of characters you want. Good passphrases are 10-30 characters long, are not simple sentences or otherwise easily guessable (English prose has only 1-2 bits of entropy per character, and provides very bad passphrases), and contain a mix of upper and lowercase letters, numbers, and non-alphanumeric characters. The passphrase can be changed later by using the <code>-p</code> option.</p>
<p>There is no way to recover a lost passphrase. If the passphrase is lost or forgotten, a new key must be generated and the corresponding public key copied to other machines.</p>
<p><code>ssh-keygen</code> will by default write keys in an OpenSSH-specific format. This format is preferred as it offers better protection for keys at rest as well as allowing storage of key comments within the private key file itself. The key comment may be useful to help identify the key. The comment is initialized to “user@host” when the key is created, but can be changed using the <code>-c</code> option.</p>
<p>It is still possible for <code>ssh-keygen</code> to write the previously-used PEM format private keys using the <code>-m</code> flag. This may be used when generating new keys, and existing new-format keys may be converted using this option in conjunction with the <code>-p</code> (change passphrase) flag.</p>
<p>After a key is generated, <code>ssh-keygen</code> will ask where the keys should be placed to be activated.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code></dt> 
<dd>Generate host keys of all default key types (rsa, ecdsa, mldsa44-ed25519 and ed25519) if they do not already exist. The host keys are generated with the default key file path, an empty passphrase, default bits for the key type, and default comment. If <code>-f</code> has also been specified, its argument is used as a prefix to the default path for the resulting host key files. This is used by system administration scripts to generate new host keys.</dd> 
<dt><code>-a</code> <var>rounds</var></dt> 
<dd>When saving a private key, this option specifies the number of KDF (key derivation function, currently bcrypt_pbkdf(3)) rounds used. Higher numbers result in slower passphrase verification and increased resistance to brute-force password cracking (should the keys be stolen). The default is 16 rounds.</dd> 
<dt><code>-B</code></dt> 
<dd>Show the bubblebabble digest of specified private or public key file.</dd> 
<dt><code>-b</code> <var>bits</var></dt> 
<dd>Specifies the number of bits in the key to create. For RSA keys, the minimum size is 1024 bits and the default is 3072 bits. Generally, 3072 bits is considered sufficient. For ECDSA keys, the <code>-b</code> flag determines the key length by selecting from one of three elliptic curve sizes: 256, 384 or 521 bits. Attempting to use bit lengths other than these three values for ECDSA keys will fail. ECDSA-SK, Ed25519 and Ed25519-SK keys have a fixed length and the <code>-b</code> flag will be ignored.</dd> 
<dt><code>-C</code> <var>comment</var></dt> 
<dd>Provides a new comment.</dd> 
<dt><code>-c</code></dt> 
<dd>Requests changing the comment in the private and public key files. The program will prompt for the file containing the private keys, for the passphrase if the key has one, and for the new comment.</dd> 
<dt><code>-D</code> <var>pkcs11</var></dt> 
<dd>Download the public keys provided by the PKCS#11 shared library <var>pkcs11</var>. When used in combination with <code>-s</code>, this option indicates that a CA key resides in a PKCS#11 token (see the CERTIFICATES section for details).</dd> 
<dt><code>-E</code> <var>fingerprint_hash</var></dt> 
<dd>Specifies the hash algorithm used when displaying key fingerprints. Valid options are: “md5” and “sha256”. The default is “sha256”.</dd> 
<dt><code>-e</code></dt> 
<dd>This option will read a private or public OpenSSH key file and print to stdout a public key in one of the formats specified by the <code>-m</code> option. The default export format is “RFC4716”. This option allows exporting OpenSSH keys for use by other programs, including several commercial SSH implementations.</dd> 
<dt><code>-F</code> <var>hostname</var> | <var>[hostname]:port</var></dt> 
<dd>Search for the specified <var>hostname</var> (with optional port number) in a known_hosts file, listing any occurrences found. This option is useful to find hashed host names or addresses and may also be used in conjunction with the <code>-H</code> option to print found keys in a hashed format.</dd> 
<dt><code>-f</code> <var>filename</var></dt> 
<dd>Specifies the filename of the key file.</dd> 
<dt><code>-g</code></dt> 
<dd>Use generic DNS format when printing fingerprint resource records using the <code>-r</code> command.</dd> 
<dt><code>-H</code></dt> 
<dd>Hash a known_hosts file. This replaces all hostnames and addresses with hashed representations within the specified file; the original content is moved to a file with a .old suffix. These hashes may be used normally by <code>ssh</code> and <code>sshd</code>, but they do not reveal identifying information should the file's contents be disclosed. This option will not modify existing hashed hostnames and is therefore safe to use on files that mix hashed and non-hashed names.</dd> 
<dt><code>-h</code></dt> 
<dd>When signing a key, create a host certificate instead of a user certificate. See the CERTIFICATES section for details.</dd> 
<dt><code>-I</code> <var>certificate_identity</var></dt> 
<dd>Specify the key identity when signing a public key. See the CERTIFICATES section for details.</dd> 
<dt><code>-i</code></dt> 
<dd>This option will read an unencrypted private (or public) key file in the format specified by the <code>-m</code> option and print an OpenSSH compatible private (or public) key to stdout. This option allows importing keys from other software, including several commercial SSH implementations. The default import format is “RFC4716”.</dd> 
<dt><code>-K</code></dt> 
<dd>Download resident keys from a FIDO authenticator. Public and private key files will be written to the current directory for each downloaded key. If multiple FIDO authenticators are attached, keys will be downloaded from the first touched authenticator. See the FIDO AUTHENTICATOR section for more information.</dd> 
<dt><code>-k</code></dt> 
<dd>Generate a KRL file. In this mode, <code>ssh-keygen</code> will generate a KRL file at the location specified via the <code>-f</code> flag that revokes every key or certificate presented on the command line. Keys/certificates to be revoked may be specified by public key file or using the format described in the KEY REVOCATION LISTS section.</dd> 
<dt><code>-L</code></dt> 
<dd>Prints the contents of one or more certificates.</dd> 
<dt><code>-l</code></dt> 
<dd>Show fingerprint of specified public key file. <code>ssh-keygen</code> will try to find the matching public key file and prints its fingerprint. If combined with <code>-v</code>, a visual ASCII art representation of the key is supplied with the fingerprint.</dd> 
<dt><code>-M</code> <code>generate</code></dt> 
<dd>Generate candidate Diffie-Hellman Group Exchange (DH-GEX) parameters for eventual use by the ‘diffie-hellman-group-exchange-*’ key exchange methods. The numbers generated by this operation must be further screened before use. See the MODULI GENERATION section for more information.</dd> 
<dt><code>-M</code> <code>screen</code></dt> 
<dd>Screen candidate parameters for Diffie-Hellman Group Exchange. This will accept a list of candidate numbers and test that they are safe (Sophie Germain) primes with acceptable group generators. The results of this operation may be added to the /etc/ssh/moduli file. See the MODULI GENERATION section for more information.</dd> 
<dt><code>-m</code> <var>key_format</var></dt> 
<dd>Specify a key format for key generation, the <code>-i</code> (import), <code>-e</code> (export) conversion options, and the <code>-p</code> change passphrase operation. The latter may be used to convert between OpenSSH private key and PEM private key formats. The supported key formats are: “RFC4716” (RFC 4716/SSH2 public or private key), “PKCS8” (PKCS8 public or private key) or “PEM” (PEM public key). By default OpenSSH will write newly-generated private keys in its own format, but when converting public keys for export the default format is “RFC4716”. Setting a format of “PEM” when generating or updating a supported private key type will cause the key to be stored in the legacy PEM private key format.</dd> 
<dt><code>-N</code> <var>new_passphrase</var></dt> 
<dd>Provides the new passphrase.</dd> 
<dt><code>-n</code> <var>principals</var></dt> 
<dd>Specify one or more principals (user or host names) to be included in a certificate when signing a key. Multiple principals may be specified, separated by commas. See the CERTIFICATES section for details.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>Specify a key/value option. These are specific to the operation that <code>ssh-keygen</code> has been requested to perform. <p>When signing certificates, one of the options listed in the CERTIFICATES section may be specified here.</p> <p>When performing moduli generation or screening, one of the options listed in the MODULI GENERATION section may be specified.</p> <p>When generating FIDO authenticator-backed keys, the options listed in the FIDO AUTHENTICATOR section may be specified.</p> <p>When changing the passphrase for an existing key, the options listed in the documentation for the <code>-p</code> flag may be used.</p> <p>When performing signature-related options using the <code>-Y</code> flag, the following options are accepted:</p> <dl> 
<dt><code>hashalg</code>=<var>algorithm</var></dt> 
<dd>Selects the hash algorithm to use for hashing the message to be signed. Valid algorithms are “sha256” and “sha512.” The default is “sha512.”</dd> 
<dt><code>print-pubkey</code></dt> 
<dd>Print the full public key to standard output after signature verification.</dd> 
<dt><code>verify-time</code>=<var>timestamp</var></dt> 
<dd>Specifies a time to use when validating signatures instead of the current time. The time may be specified as a date or time in the YYYYMMDD[Z] or in YYYYMMDDHHMM[SS][Z] formats. Dates and times will be interpreted in the current system time zone unless suffixed with a Z character, which causes them to be interpreted in the UTC time zone.</dd> </dl> <p>When generating SSHFP DNS records from public keys using the <code>-r</code> flag, the following options are accepted:</p> <dl> 
<dt><code>hashalg</code>=<var>algorithm</var></dt> 
<dd>Selects a hash algorithm to use when printing SSHFP records using the <code>-D</code> flag. Valid algorithms are “sha1” and “sha256”. The default is to print both.</dd> </dl> <p>The <code>-O</code> option may be specified multiple times.</p> </dd> 
<dt><code>-P</code> <var>passphrase</var></dt> 
<dd>Provides the (old) passphrase.</dd> 
<dt><code>-p</code></dt> 
<dd>Requests changing the passphrase of a private key file instead of creating a new private key. The program will prompt for the file containing the private key, for the old passphrase, and twice for the new passphrase. <p>Updating the passphrase will cause encrypted keys to be reencrypted, allowing the cipher and/or number of KDF rounds (the <code>-Z</code> and <code>-a</code> options respectively) to be changed.</p> <p>This option may also be used to set or clear FIDO related options via the <code>-O</code> flag. The following FIDO options may be modified:</p>  <dl> 
<dt><code>touch-required</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>no-touch-required</code></dt> 
<dd>Add or remove the requirement that signatures made using this key include demonstration of user presence (e.g. by having the user touch the authenticator).  </dd> 
<dt><code>verify-required</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>no-verify-required</code></dt> 
<dd>Add or remove the requirement for signatures made using this key to first verify the user identity, e.g. by PIN or on-token biometrics.</dd> </dl> </dd> 
<dt><code>-Q</code></dt> 
<dd>Test whether keys have been revoked in a KRL. If the <code>-l</code> option is also specified then the contents of the KRL will be printed.</dd> 
<dt><code>-q</code></dt> 
<dd>Silence <code>ssh-keygen</code>.</dd> 
<dt><code>-R</code> <var>hostname</var> | <var>[hostname]:port</var></dt> 
<dd>Removes all keys belonging to the specified <var>hostname</var> (with optional port number) from a known_hosts file. This option is useful to delete hashed hosts (see the <code>-H</code> option above).</dd> 
<dt><code>-r</code> <var>hostname</var></dt> 
<dd>Print the SSHFP fingerprint resource record named <var>hostname</var> for the specified public key file.</dd> 
<dt><code>-s</code> <var>ca_key</var></dt> 
<dd>Certify (sign) a public key using the specified CA key. See the CERTIFICATES section for details. <p>When generating a KRL, <code>-s</code> specifies a path to a CA public key file used to revoke certificates directly by key ID or serial number. See the KEY REVOCATION LISTS section for details.</p> </dd> 
<dt><code>-t</code> <code>ecdsa</code> | <code>ecdsa-sk</code> | <code>ed25519</code> | <code>ed25519-sk</code> | <code>mldsa44-ed25519</code> | <code>rsa</code></dt> 
<dd>Specifies the type of key to create. The possible values are “ecdsa”, “ecdsa-sk”, “ed25519 (the default),” “ed25519-sk”, “mldsa44-ed25519” or “rsa”. <p>This flag may also be used to specify the desired signature type when signing certificates using an RSA CA key. The available RSA signature variants are “ssh-rsa” (SHA1 signatures, not recommended), “rsa-sha2-256”, and “rsa-sha2-512” (the default for RSA keys).</p> </dd> 
<dt><code>-U</code></dt> 
<dd>When used in combination with <code>-s</code> or <code>-Y</code> <code>sign</code>, this option indicates that a CA key resides in an <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1). See the CERTIFICATES section for more information.</dd> 
<dt><code>-u</code></dt> 
<dd>Update a KRL. When specified with <code>-k</code>, keys listed via the command line are added to the existing KRL rather than a new KRL being created.</dd> 
<dt><code>-V</code> <var>validity_interval</var></dt> 
<dd>Specify a validity interval when signing a certificate. A validity interval may consist of a single time, indicating that the certificate is valid beginning now and expiring at that time, or may consist of two times separated by a colon to indicate an explicit time interval. <p>The start time may be specified as:</p> <ul> <li>The string “always” to indicate the certificate has no specified start time.</li> <li>A date or time in the system time zone formatted as YYYYMMDD or YYYYMMDDHHMM[SS].</li> <li>A date or time in the UTC time zone as YYYYMMDDZ or YYYYMMDDHHMM[SS]Z.</li> <li>A relative time before the current system time consisting of a minus sign followed by an interval in the format described in the TIME FORMATS section of <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5).</li> <li>A raw seconds since epoch (Jan 1 1970 00:00:00 UTC) as a hexadecimal number beginning with “0x”.</li> </ul> <p>The end time may be specified similarly to the start time:</p> <ul> <li>The string “forever” to indicate the certificate has no specified end time.</li> <li>A date or time in the system time zone formatted as YYYYMMDD or YYYYMMDDHHMM[SS].</li> <li>A date or time in the UTC time zone as YYYYMMDDZ or YYYYMMDDHHMM[SS]Z.</li> <li>A relative time after the current system time consisting of a plus sign followed by an interval in the format described in the TIME FORMATS section of <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5).</li> <li>A raw seconds since epoch (Jan 1 1970 00:00:00 UTC) as a hexadecimal number beginning with “0x”.</li> </ul> <p>For example:</p> <dl> 
<dt>+52w1d</dt> 
<dd>Valid from now to 52 weeks and one day from now.</dd> 
<dt>-4w:+4w</dt> 
<dd>Valid from four weeks ago to four weeks from now.</dd> 
<dt>20100101123000:20110101123000</dt> 
<dd>Valid from 12:30 PM, January 1st, 2010 to 12:30 PM, January 1st, 2011.</dd> 
<dt>20100101123000Z:20110101123000Z</dt> 
<dd>Similar, but interpreted in the UTC time zone rather than the system time zone.</dd> 
<dt>-1d:20110101</dt> 
<dd>Valid from yesterday to midnight, January 1st, 2011.</dd> 
<dt>0x1:0x2000000000</dt> 
<dd>Valid from roughly early 1970 to May 2033.</dd> 
<dt>-1m:forever</dt> 
<dd>Valid from one minute ago and never expiring.</dd> </dl> </dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Causes <code>ssh-keygen</code> to print debugging messages about its progress. This is helpful for debugging moduli generation. Multiple <code>-v</code> options increase the verbosity. The maximum is 3.</dd> 
<dt><code>-w</code> <var>provider</var></dt> 
<dd>Specifies a path to a library that will be used when creating FIDO authenticator-hosted keys, overriding the default of using the internal USB HID support.</dd> 
<dt><code>-Y</code> <code>find-principals</code></dt> 
<dd>Find the principal(s) associated with the public key of a signature, provided using the <code>-s</code> flag in an authorized signers file provided using the <code>-f</code> flag. The format of the allowed signers file is documented in the ALLOWED SIGNERS section below. If one or more matching principals are found, they are returned on standard output.</dd> 
<dt><code>-Y</code> <code>match-principals</code></dt> 
<dd>Find principal matching the principal name provided using the <code>-I</code> flag in the authorized signers file specified using the <code>-f</code> flag. If one or more matching principals are found, they are returned on standard output.</dd> 
<dt><code>-Y</code> <code>check-novalidate</code></dt> 
<dd>Checks that a signature generated using <code>ssh-keygen</code> <code>-Y</code> <code>sign</code> has a valid structure. This does not validate if a signature comes from an authorized signer. When testing a signature, <code>ssh-keygen</code> accepts a message on standard input and a signature namespace using <code>-n</code>. A file containing the corresponding signature must also be supplied using the <code>-s</code> flag. Successful testing of the signature is signalled by <code>ssh-keygen</code> returning a zero exit status.</dd> 
<dt><code>-Y</code> <code>sign</code></dt> 
<dd>Cryptographically sign a file or some data using an SSH key. When signing, <code>ssh-keygen</code> accepts zero or more files to sign on the command-line - if no files are specified then <code>ssh-keygen</code> will sign data presented on standard input. Signatures are written to the path of the input file with “.sig” appended, or to standard output if the message to be signed was read from standard input. <p>The key used for signing is specified using the <code>-f</code> option and may refer to either a private key, or a public key with the private half available via <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1). An additional signature namespace, used to prevent signature confusion across different domains of use (e.g. file signing vs email signing) must be provided via the <code>-n</code> flag. Namespaces are arbitrary strings, and may include: “file” for file signing, “email” for email signing. For custom uses, it is recommended to use names following a NAMESPACE@YOUR.DOMAIN pattern to generate unambiguous namespaces.</p> </dd> 
<dt><code>-Y</code> <code>verify</code></dt> 
<dd>Request to verify a signature generated using <code>ssh-keygen</code> <code>-Y</code> <code>sign</code> as described above. When verifying a signature, <code>ssh-keygen</code> accepts a message on standard input and a signature namespace using <code>-n</code>. A file containing the corresponding signature must also be supplied using the <code>-s</code> flag, along with the identity of the signer using <code>-I</code> and a list of allowed signers via the <code>-f</code> flag. The format of the allowed signers file is documented in the ALLOWED SIGNERS section below. A file containing revoked keys can be passed using the <code>-r</code> flag. The revocation file may be a KRL or a one-per-line list of public keys. Successful verification by an authorized signer is signalled by <code>ssh-keygen</code> returning a zero exit status.</dd> 
<dt><code>-y</code></dt> 
<dd>This option will read a private OpenSSH format file and print an OpenSSH public key to stdout.</dd> 
<dt><code>-Z</code> <var>cipher</var></dt> 
<dd>Specifies the cipher to use for encryption when writing an OpenSSH-format private key file. The list of available ciphers may be obtained using &quot;ssh -Q cipher&quot;. The default is “aes256-ctr”.</dd> 
<dt><code>-z</code> <var>serial_number</var></dt> 
<dd>Specifies a serial number to be embedded in the certificate to distinguish this certificate from others from the same CA. If the <var>serial_number</var> is prefixed with a ‘+’ character, then the serial number will be incremented for each certificate signed on a single command-line. The default serial number is zero. <p>When generating a KRL, the <code>-z</code> flag is used to specify a KRL version number.</p> </dd>
</dl> <h2>MODULI GENERATION</h2>
<p><code>ssh-keygen</code> may be used to generate groups for the Diffie-Hellman Group Exchange (DH-GEX) protocol. Generating these groups is a two-step process: first, candidate primes are generated using a fast, but memory intensive process. These candidate primes are then tested for suitability (a CPU-intensive process).</p>
<p>Generation of primes is performed using the <code>-M</code> <code>generate</code> option. The desired length of the primes may be specified by the <code>-O</code> <code>bits</code> option. For example:</p>

<p><code># ssh-keygen -M generate -O bits=2048 moduli-2048.candidates</code></p>
<p>By default, the search for primes begins at a random point in the desired length range. This may be overridden using the <code>-O</code> <code>start</code> option, which specifies a different start point (in hex).</p>
<p>Once a set of candidates have been generated, they must be screened for suitability. This may be performed using the <code>-M</code> <code>screen</code> option. In this mode <code>ssh-keygen</code> will read candidates from standard input (or a file specified using the <code>-f</code> option). For example:</p>

<p><code># ssh-keygen -M screen -f moduli-2048.candidates moduli-2048</code></p>
<p>By default, each candidate will be subjected to 100 primality tests. This may be overridden using the <code>-O</code> <code>prime-tests</code> option. The DH generator value will be chosen automatically for the prime under consideration. If a specific generator is desired, it may be requested using the <code>-O</code> <code>generator</code> option. Valid generator values are 2, 3, and 5.</p>
<p>Screened DH groups may be installed in /etc/ssh/moduli. It is important that this file contains moduli of a range of bit lengths.</p>
<p>A number of options are available for moduli generation and screening via the <code>-O</code> flag:</p>
<dl> 
<dt><code>lines</code>=<var>number</var></dt> 
<dd>Exit after screening the specified number of lines while performing DH candidate screening.</dd> 
<dt><code>start-line</code>=<var>line-number</var></dt> 
<dd>Start screening at the specified line number while performing DH candidate screening.</dd> 
<dt><code>checkpoint</code>=<var>filename</var></dt> 
<dd>Write the last line processed to the specified file while performing DH candidate screening. This will be used to skip lines in the input file that have already been processed if the job is restarted.</dd> 
<dt><code>start</code>=<var>hex-value</var></dt> 
<dd>Specify start point (in hex) when generating candidate moduli for DH-GEX.</dd> 
<dt><code>generator</code>=<var>value</var></dt> 
<dd>Specify desired generator (in decimal) when testing candidate moduli for DH-GEX.</dd>
</dl> <h2>CERTIFICATES</h2>
<p><code>ssh-keygen</code> supports signing of keys to produce certificates that may be used for user or host authentication. Certificates consist of a public key, some identity information, zero or more principal (user or host) names and a set of options that are signed by a Certification Authority (CA) key. Clients or servers may then trust only the CA key and verify its signature on a certificate rather than trusting many user/host keys. Note that OpenSSH certificates are a different, and much simpler, format to the X.509 certificates used in ssl(8).</p>
<p><code>ssh-keygen</code> supports two types of certificates: user and host. User certificates authenticate users to servers, whereas host certificates authenticate server hosts to users. To generate a user certificate:</p>

<p><code>$ ssh-keygen -s /path/to/ca_key -I id -n user \</code></p>
<p><code>      /path/to/user_key.pub</code></p>
<p>The resultant certificate will be placed in /path/to/user_key-cert.pub. The argument to <code>-I</code> is a key identifier that will be used in logs and may be used to revoke keys. The argument to <code>-n</code> is one or more (comma-separated) principals, typically usernames, that the certificate represents. A host certificate requires the <code>-h</code> option:</p>

<p><code>$ ssh-keygen -s /path/to/ca_key -I id -h -n foo.example.org \</code></p>
<p><code>      /path/to/host_key.pub</code></p>
<p>For host certificates, the principals specified using the <code>-n</code> argument are hostnames and may contain wildcard characters.</p>
<p>The host certificate will be output to /path/to/host_key-cert.pub.</p>
<p>It is possible to sign using a CA key stored in a PKCS#11 token by providing the token library using <code>-D</code> and identifying the CA key by providing its public half as an argument to <code>-s</code>:</p>

<p><code>$ ssh-keygen -s ca_key.pub -D libpkcs11.so -I id -n user \</code></p>
<p><code>      user_key.pub</code></p>
<p>Similarly, it is possible for the CA key to be hosted in an <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1). This is indicated by the <code>-U</code> flag and, again, the CA key must be identified by its public half.</p>

<p><code>$ ssh-keygen -Us ca_key.pub -I id -n user user_key.pub</code></p>
<p>In all cases, <var>key_id</var> is a &quot;key identifier&quot; that is logged by the server when the certificate is used for authentication.</p>
<p>Certificates are limited to be valid for a set of principal (user/host) names. To generate a certificate for a specified set of principals:</p>

<p><code>$ ssh-keygen -s ca_key -I id -n user1,user2 user_key.pub</code></p>
<p><code>$ ssh-keygen -s ca_key -I id -h -n host.domain host_key.pub</code></p>
<p>Additional limitations on the validity and use of user certificates may be specified through certificate options. A certificate option may disable features of the SSH session, may be valid only when presented from particular source addresses or may force the use of a specific command.</p>
<p>The options that are valid for user certificates are:</p>

<dl> 
<dt><code>clear</code></dt> 
<dd>Clear all enabled permissions. This is useful for clearing the default set of permissions so permissions may be added individually.  </dd> 
<dt><code>critical</code>:<var>name</var>[=<var>contents</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>extension</code>:<var>name</var>[=<var>contents</var>]</dt> 
<dd>Includes an arbitrary certificate critical option or extension. The specified <var>name</var> should include a domain suffix, e.g. “name@example.com”. If <var>contents</var> is specified then it is included as the contents of the extension/option encoded as a string, otherwise the extension/option is created with no contents (usually indicating a flag). Extensions may be ignored by a client or server that does not recognise them, whereas unknown critical options will cause the certificate to be refused.  </dd> 
<dt><code>force-command</code>=<var>command</var></dt> 
<dd>Forces the execution of <var>command</var> instead of any shell or command specified by the user when the certificate is used for authentication.  </dd> 
<dt><code>no-agent-forwarding</code></dt> 
<dd>Disable <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) forwarding (permitted by default).  </dd> 
<dt><code>no-port-forwarding</code></dt> 
<dd>Disable port forwarding (permitted by default).  </dd> 
<dt><code>no-pty</code></dt> 
<dd>Disable PTY allocation (permitted by default).  </dd> 
<dt><code>no-user-rc</code></dt> 
<dd>Disable execution of ~/.ssh/rc by <a href="/docs/linux/man/8-sshd/">sshd</a>(8) (permitted by default).  </dd> 
<dt><code>no-x11-forwarding</code></dt> 
<dd>Disable X11 forwarding (permitted by default).  </dd> 
<dt><code>permit-agent-forwarding</code></dt> 
<dd>Allows <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) forwarding.  </dd> 
<dt><code>permit-port-forwarding</code></dt> 
<dd>Allows port forwarding.  </dd> 
<dt><code>permit-pty</code></dt> 
<dd>Allows PTY allocation.  </dd> 
<dt><code>permit-user-rc</code></dt> 
<dd>Allows execution of ~/.ssh/rc by <a href="/docs/linux/man/8-sshd/">sshd</a>(8).  </dd> 
<dt><code>permit-X11-forwarding</code></dt> 
<dd>Allows X11 forwarding.  </dd> 
<dt><code>no-touch-required</code></dt> 
<dd>Do not require signatures made using this key include demonstration of user presence (e.g. by having the user touch the authenticator). This option only makes sense for the FIDO authenticator algorithms <code>ecdsa-sk</code> and <code>ed25519-sk</code>.  </dd> 
<dt><code>source-address</code>=<var>address_list</var></dt> 
<dd>Restrict the source addresses from which the certificate is considered valid. The <var>address_list</var> is a comma-separated list of one or more address/netmask pairs in CIDR format.  </dd> 
<dt><code>verify-required</code></dt> 
<dd>Require signatures made using this key indicate that the user was first verified, e.g. by PIN or on-token biometrics. This option only makes sense for the FIDO authenticator algorithms <code>ecdsa-sk</code> and <code>ed25519-sk</code>.</dd>
</dl>
<p>At present, no standard options are valid for host keys.</p>
<p>Finally, certificates may be defined with a validity lifetime. The <code>-V</code> option allows specification of certificate start and end times. A certificate that is presented at a time outside this range will not be considered valid. By default, certificates are valid from the UNIX Epoch to the distant future.</p>
<p>For certificates to be used for user or host authentication, the CA public key must be trusted by <a href="/docs/linux/man/8-sshd/">sshd</a>(8) or <a href="/docs/linux/man/1-ssh/">ssh</a>(1). Refer to those manual pages for details.</p> <h2>FIDO AUTHENTICATOR</h2>
<p><code>ssh-keygen</code> is able to generate FIDO authenticator-backed keys, after which they may be used much like any other key type supported by OpenSSH, so long as the hardware authenticator is attached when the keys are used. FIDO authenticators generally require the user to explicitly authorise operations by touching or tapping them. FIDO keys consist of two parts: a key handle part stored in the private key file on disk, and a per-device private key that is unique to each FIDO authenticator and that cannot be exported from the authenticator hardware. These are combined by the hardware at authentication time to derive the real key that is used to sign authentication challenges. Supported key types are <code>ecdsa-sk</code> and <code>ed25519-sk</code>.</p>
<p>The options that are valid for FIDO keys are:</p>
<dl> 
<dt><code>application</code></dt> 
<dd>Override the default FIDO application/origin string of “ssh:”. This may be useful when generating host or domain-specific resident keys. The specified application string must begin with “ssh:”.</dd> 
<dt><code>challenge</code>=<var>path</var></dt> 
<dd>Specifies a path to a challenge string that will be passed to the FIDO authenticator during key generation. The challenge string may be used as part of an out-of-band protocol for key enrollment (a random challenge is used by default).</dd> 
<dt><code>device</code></dt> 
<dd>Explicitly specify a fido(4) device to use, rather than letting the authenticator middleware select one.</dd> 
<dt><code>no-touch-required</code></dt> 
<dd>Indicate that the generated private key should not require touch events (user presence) when making signatures. Note that <a href="/docs/linux/man/8-sshd/">sshd</a>(8) will refuse such signatures by default, unless overridden via an authorized_keys option.</dd> 
<dt><code>resident</code></dt> 
<dd>Indicate that the key handle should be stored on the FIDO authenticator itself. This makes it easier to use the authenticator on multiple computers. Resident keys may be supported on FIDO2 authenticators and typically require that a PIN be set on the authenticator prior to generation. Resident keys may be loaded off the authenticator using <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1). Storing both parts of a key on a FIDO authenticator increases the likelihood of an attacker being able to use a stolen authenticator device.</dd> 
<dt><code>user</code></dt> 
<dd>A username to be associated with a resident key, overriding the empty default username. Specifying a username may be useful when generating multiple resident keys for the same application name.</dd> 
<dt><code>verify-required</code></dt> 
<dd>Indicate that this private key should require user verification for each signature. Not all FIDO authenticators support this option. Currently PIN authentication is the only supported verification method, but other methods may be supported in the future.</dd> 
<dt><code>write-attestation</code>=<var>path</var></dt> 
<dd>May be used at key generation time to record the attestation data returned from FIDO authenticators during key generation. This information is potentially sensitive. By default, this information is discarded.</dd>
</dl> <h2>KEY REVOCATION LISTS</h2>
<p><code>ssh-keygen</code> is able to manage OpenSSH format Key Revocation Lists (KRLs). These binary files specify keys or certificates to be revoked using a compact format, taking as little as one bit per certificate if they are being revoked by serial number.</p>
<p>KRLs may be generated using the <code>-k</code> flag. This option reads one or more files from the command line and generates a new KRL. The files may either contain a KRL specification (see below) or public keys, listed one per line. Plain public keys are revoked by listing their hash or contents in the KRL and certificates revoked by serial number or key ID (if the serial is zero or not available).</p>
<p>Revoking keys using a KRL specification offers explicit control over the types of record used to revoke keys and may be used to directly revoke certificates by serial number or key ID without having the complete original certificate on hand. A KRL specification consists of lines containing one of the following directives followed by a colon and some directive-specific information.</p>
<dl> 
<dt><code>serial</code>: <var>serial_number</var>[-<var>serial_number</var>]</dt> 
<dd>Revokes a certificate with the specified serial number. Serial numbers are 64-bit values, not including zero and may be expressed in decimal, hex or octal. If two serial numbers are specified separated by a hyphen, then the range of serial numbers including and between each is revoked. The CA key must have been specified on the <code>ssh-keygen</code> command line using the <code>-s</code> option.</dd> 
<dt><code>id</code>: <var>key_id</var></dt> 
<dd>Revokes a certificate with the specified key ID string. The CA key must have been specified on the <code>ssh-keygen</code> command line using the <code>-s</code> option.</dd> 
<dt><code>key</code>: <var>public_key</var></dt> 
<dd>Revokes the specified key. If a certificate is listed, then it is revoked as a plain public key.</dd> 
<dt><code>sha1</code>: <var>public_key</var></dt> 
<dd>Revokes the specified key by including its SHA1 hash in the KRL.</dd> 
<dt><code>sha256</code>: <var>public_key</var></dt> 
<dd>Revokes the specified key by including its SHA256 hash in the KRL. KRLs that revoke keys by SHA256 hash are not supported by OpenSSH versions prior to 7.9.</dd> 
<dt><code>hash</code>: <var>fingerprint</var></dt> 
<dd>Revokes a key using a fingerprint hash, as obtained from an <a href="/docs/linux/man/8-sshd/">sshd</a>(8) authentication log message or the <code>ssh-keygen</code> <code>-l</code> flag. Only SHA256 fingerprints are supported here and resultant KRLs are not supported by OpenSSH versions prior to 7.9.</dd>
</dl>
<p>KRLs may be updated using the <code>-u</code> flag in addition to <code>-k</code>. When this option is specified, keys listed via the command line are merged into the KRL, adding to those already there.</p>
<p>It is also possible, given a KRL, to test whether it revokes a particular key (or keys). The <code>-Q</code> flag will query an existing KRL, testing each key specified on the command line. If any key listed on the command line has been revoked (or an error encountered) then <code>ssh-keygen</code> will exit with a non-zero exit status. A zero exit status will only be returned if no key was revoked.</p> <h2>ALLOWED SIGNERS</h2>
<p>When verifying signatures, <code>ssh-keygen</code> uses a simple list of identities and keys to determine whether a signature comes from an authorized source. This &quot;allowed signers&quot; file uses a format patterned after the AUTHORIZED_KEYS FILE FORMAT described in <a href="/docs/linux/man/8-sshd/">sshd</a>(8). Each line of the file contains the following space-separated fields: principals, options, keytype, base64-encoded key. Empty lines and lines starting with a ‘<code>#</code>’ are ignored as comments.</p>
<p>The principals field is a pattern-list (see PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)) consisting of one or more comma-separated USER@DOMAIN identity patterns that are accepted for signing. When verifying, the identity presented via the <code>-I</code> option must match a principals pattern in order for the corresponding key to be considered acceptable for verification.</p>
<p>The options (if present) consist of comma-separated option specifications. No spaces are permitted, except within double quotes. The following option specifications are supported (note that option keywords are case-insensitive):</p>
<dl> 
<dt><code>cert-authority</code></dt> 
<dd>Indicates that this key is accepted as a certificate authority (CA) and that certificates signed by this CA may be accepted for verification.</dd> 
<dt><code>namespaces</code>=namespace-list</dt> 
<dd>Specifies a pattern-list of namespaces that are accepted for this key. If this option is present, the signature namespace embedded in the signature object and presented on the verification command-line must match the specified list before the key will be considered acceptable.</dd> 
<dt><code>valid-after</code>=timestamp</dt> 
<dd>Indicates that the key is valid for use at or after the specified timestamp, which may be a date or time in the YYYYMMDD[Z] or YYYYMMDDHHMM[SS][Z] formats. Dates and times will be interpreted in the current system time zone unless suffixed with a Z character, which causes them to be interpreted in the UTC time zone.</dd> 
<dt><code>valid-before</code>=timestamp</dt> 
<dd>Indicates that the key is valid for use at or before the specified timestamp.</dd>
</dl>
<p>When verifying signatures made by certificates, the expected principal name must match both the principals pattern in the allowed signers file and the principals embedded in the certificate itself.</p>
<p>An example allowed signers file:</p> <pre># Comments allowed at start of line
user1@example.com,user2@example.com ssh-rsa AAAAX1...
# A certificate authority, trusted for all principals in a domain.
*@example.com cert-authority ssh-ed25519 AAAB4...
# A key that is accepted only for file signing.
user2@example.com namespaces=&quot;file&quot; ssh-ed25519 AAA41...</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>SSH_SK_PROVIDER</code></dt> 
<dd>Specifies a path to a library that will be used when loading any FIDO authenticator-hosted keys, overriding the default of using the built-in USB HID support.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.ssh/id_ecdsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ecdsa_sk</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519_sk</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_mldsa44_ed25519</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_rsa</dt> 
<dd>Contains the ECDSA, authenticator-hosted ECDSA, Ed25519, authenticator-hosted Ed25519 or RSA authentication identity of the user. This file should not be readable by anyone but the user. It is possible to specify a passphrase when generating the key; that passphrase will be used to encrypt the private part of this file using 128-bit AES. This file is not automatically accessed by <code>ssh-keygen</code> but it is offered as the default file for the private key. <a href="/docs/linux/man/1-ssh/">ssh</a>(1) will read this file when a login attempt is made.  </dd> 
<dt>~/.ssh/id_ecdsa.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ecdsa_sk.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519_sk.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_mldsa44_ed25519.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_rsa.pub</dt> 
<dd>Contains the ECDSA, authenticator-hosted ECDSA, Ed25519, authenticator-hosted Ed25519 or RSA public key for authentication. The contents of this file should be added to ~/.ssh/authorized_keys on all machines where the user wishes to log in using public key authentication. There is no need to keep the contents of this file secret.  </dd> 
<dt>/etc/ssh/moduli</dt> 
<dd>Contains Diffie-Hellman groups used for DH-GEX. The file format is described in <a href="/docs/linux/man/5-moduli/">moduli</a>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/5-moduli/">moduli</a>(5), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p>
<p><cite>The Secure Shell (SSH) Public Key File Format, RFC 4716, 2006.</cite></p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0.</p>
