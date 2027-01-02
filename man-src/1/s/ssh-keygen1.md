---
title: "ssh-keygen1(1)"
name: "ssh-keygen1"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-keygen1/"
description: "ssh-keygen – authentication key generation, management and conversion"
---

<p><code>ssh-keygen</code> – authentication key generation, management and conversion</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-keygen</code></td> <td>[<code>-q</code>] [<code>-b</code> <var>bits</var>] [<code>-t</code> <code>dsa</code> | <code>ecdsa</code> | <code>ed25519</code> | <code>rsa</code> | <code>rsa1</code>] [<code>-N</code> <var>new_passphrase</var>] [<code>-C</code> <var>comment</var>] [<code>-f</code> <var>output_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-p</code> [<code>-P</code> <var>old_passphrase</var>] [<code>-N</code> <var>new_passphrase</var>] [<code>-f</code> <var>keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-i</code> [<code>-m</code> <var>key_format</var>] [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-e</code> [<code>-m</code> <var>key_format</var>] [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-y</code> [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-c</code> [<code>-P</code> <var>passphrase</var>] [<code>-C</code> <var>comment</var>] [<code>-f</code> <var>keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-l</code> [<code>-v</code>] [<code>-E</code> <var>fingerprint_hash</var>] [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-B</code> [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-D</code> <var>pkcs11</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-F</code> <var>hostname</var> [<code>-f</code> <var>known_hosts_file</var>] [<code>-l</code>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-H</code> [<code>-f</code> <var>known_hosts_file</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-R</code> <var>hostname</var> [<code>-f</code> <var>known_hosts_file</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-r</code> <var>hostname</var> [<code>-f</code> <var>input_keyfile</var>] [<code>-g</code>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-G</code> <var>output_file</var> [<code>-v</code>] [<code>-b</code> <var>bits</var>] [<code>-M</code> <var>memory</var>] [<code>-S</code> <var>start_point</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-T</code> <var>output_file</var> <code>-f</code> <var>input_file</var> [<code>-v</code>] [<code>-a</code> <var>rounds</var>] [<code>-J</code> <var>num_lines</var>] [<code>-j</code> <var>start_line</var>] [<code>-K</code> <var>checkpt</var>] [<code>-W</code> <var>generator</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-s</code> <var>ca_key</var> <code>-I</code> <var>certificate_identity</var> [<code>-h</code>] [<code>-n</code> <var>principals</var>] [<code>-O</code> <var>option</var>] [<code>-V</code> <var>validity_interval</var>] [<code>-z</code> <var>serial_number</var>] <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-L</code> [<code>-f</code> <var>input_keyfile</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-A</code></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-k</code> <code>-f</code> <var>krl_file</var> [<code>-u</code>] [<code>-s</code> <var>ca_public</var>] [<code>-z</code> <var>version_number</var>] <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>ssh-keygen</code></td> <td><code>-Q</code> <code>-f</code> <var>krl_file</var> <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-keygen</code> generates, manages and converts authentication keys for <a href="/docs/linux/man/1-ssh/">ssh</a>(1). <code>ssh-keygen</code> can create keys for use by SSH protocol versions 1 and 2. Protocol 1 should not be used and is only offered to support legacy devices. It suffers from a number of cryptographic weaknesses and doesn't support many of the advanced features available for protocol 2.</p>
<p>The type of key to be generated is specified with the <code>-t</code> option. If invoked without any arguments, <code>ssh-keygen</code> will generate an RSA key for use in SSH protocol 2 connections.</p>
<p><code>ssh-keygen</code> is also used to generate groups for use in Diffie-Hellman group exchange (DH-GEX). See the MODULI GENERATION section for details.</p>
<p>Finally, <code>ssh-keygen</code> can be used to generate and update Key Revocation Lists, and to test whether given keys have been revoked by one. See the KEY REVOCATION LISTS section for details.</p>
<p>Normally each user wishing to use SSH with public key authentication runs this once to create the authentication key in ~/.ssh/identity, ~/.ssh/id_dsa, ~/.ssh/id_ecdsa, ~/.ssh/id_ed25519 or ~/.ssh/id_rsa. Additionally, the system administrator may use this to generate host keys.</p>
<p>Normally this program generates the key and asks for a file in which to store the private key. The public key is stored in a file with the same name but “.pub” appended. The program also asks for a passphrase. The passphrase may be empty to indicate no passphrase (host keys must have an empty passphrase), or it may be a string of arbitrary length. A passphrase is similar to a password, except it can be a phrase with a series of words, punctuation, numbers, whitespace, or any string of characters you want. Good passphrases are 10-30 characters long, are not simple sentences or otherwise easily guessable (English prose has only 1-2 bits of entropy per character, and provides very bad passphrases), and contain a mix of upper and lowercase letters, numbers, and non-alphanumeric characters. The passphrase can be changed later by using the <code>-p</code> option.</p>
<p>There is no way to recover a lost passphrase. If the passphrase is lost or forgotten, a new key must be generated and the corresponding public key copied to other machines.</p>
<p>For RSA1 keys and keys stored in the newer OpenSSH format, there is also a comment field in the key file that is only for convenience to the user to help identify the key. The comment can tell what the key is for, or whatever is useful. The comment is initialized to “user@host” when the key is created, but can be changed using the <code>-c</code> option.</p>
<p>After a key is generated, instructions below detail where the keys should be placed to be activated.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code></dt> 
<dd>For each of the key types (rsa1, rsa, dsa, ecdsa and ed25519) for which host keys do not exist, generate the host keys with the default key file path, an empty passphrase, default bits for the key type, and default comment. This is used by system administration scripts to generate new host keys.</dd> 
<dt><code>-a</code> <var>rounds</var></dt> 
<dd>When saving a new-format private key (i.e. an ed25519 key or any SSH protocol 2 key when the <code>-o</code> flag is set), this option specifies the number of KDF (key derivation function) rounds used. Higher numbers result in slower passphrase verification and increased resistance to brute-force password cracking (should the keys be stolen). <p>When screening DH-GEX candidates ( using the <code>-T</code> command). This option specifies the number of primality tests to perform.</p> </dd> 
<dt><code>-B</code></dt> 
<dd>Show the bubblebabble digest of specified private or public key file.</dd> 
<dt><code>-b</code> <var>bits</var></dt> 
<dd>Specifies the number of bits in the key to create. For RSA keys, the minimum size is 1024 bits and the default is 2048 bits. Generally, 2048 bits is considered sufficient. DSA keys must be exactly 1024 bits as specified by FIPS 186-2. For ECDSA keys, the <code>-b</code> flag determines the key length by selecting from one of three elliptic curve sizes: 256, 384 or 521 bits. Attempting to use bit lengths other than these three values for ECDSA keys will fail. Ed25519 keys have a fixed length and the <code>-b</code> flag will be ignored.</dd> 
<dt><code>-C</code> <var>comment</var></dt> 
<dd>Provides a new comment.</dd> 
<dt><code>-c</code></dt> 
<dd>Requests changing the comment in the private and public key files. This operation is only supported for RSA1 keys and keys stored in the newer OpenSSH format. The program will prompt for the file containing the private keys, for the passphrase if the key has one, and for the new comment.</dd> 
<dt><code>-D</code> <var>pkcs11</var></dt> 
<dd>Download the RSA public keys provided by the PKCS#11 shared library <var>pkcs11</var>. When used in combination with <code>-s</code>, this option indicates that a CA key resides in a PKCS#11 token (see the CERTIFICATES section for details).</dd> 
<dt><code>-E</code> <var>fingerprint_hash</var></dt> 
<dd>Specifies the hash algorithm used when displaying key fingerprints. Valid options are: “md5” and “sha256”. The default is “sha256”.</dd> 
<dt><code>-e</code></dt> 
<dd>This option will read a private or public OpenSSH key file and print to stdout the key in one of the formats specified by the <code>-m</code> option. The default export format is “RFC4716”. This option allows exporting OpenSSH keys for use by other programs, including several commercial SSH implementations.</dd> 
<dt><code>-F</code> <var>hostname</var></dt> 
<dd>Search for the specified <var>hostname</var> in a known_hosts file, listing any occurrences found. This option is useful to find hashed host names or addresses and may also be used in conjunction with the <code>-H</code> option to print found keys in a hashed format.</dd> 
<dt><code>-f</code> <var>filename</var></dt> 
<dd>Specifies the filename of the key file.</dd> 
<dt><code>-G</code> <var>output_file</var></dt> 
<dd>Generate candidate primes for DH-GEX. These primes must be screened for safety (using the <code>-T</code> option) before use.</dd> 
<dt><code>-g</code></dt> 
<dd>Use generic DNS format when printing fingerprint resource records using the <code>-r</code> command.</dd> 
<dt><code>-H</code></dt> 
<dd>Hash a known_hosts file. This replaces all hostnames and addresses with hashed representations within the specified file; the original content is moved to a file with a .old suffix. These hashes may be used normally by <code>ssh</code> and <code>sshd</code>, but they do not reveal identifying information should the file's contents be disclosed. This option will not modify existing hashed hostnames and is therefore safe to use on files that mix hashed and non-hashed names.</dd> 
<dt><code>-h</code></dt> 
<dd>When signing a key, create a host certificate instead of a user certificate. Please see the CERTIFICATES section for details.</dd> 
<dt><code>-I</code> <var>certificate_identity</var></dt> 
<dd>Specify the key identity when signing a public key. Please see the CERTIFICATES section for details.</dd> 
<dt><code>-i</code></dt> 
<dd>This option will read an unencrypted private (or public) key file in the format specified by the <code>-m</code> option and print an OpenSSH compatible private (or public) key to stdout. This option allows importing keys from other software, including several commercial SSH implementations. The default import format is “RFC4716”.</dd> 
<dt><code>-J</code> <var>num_lines</var></dt> 
<dd>Exit after screening the specified number of lines while performing DH candidate screening using the <code>-T</code> option.</dd> 
<dt><code>-j</code> <var>start_line</var></dt> 
<dd>Start screening at the specified line number while performing DH candidate screening using the <code>-T</code> option.</dd> 
<dt><code>-K</code> <var>checkpt</var></dt> 
<dd>Write the last line processed to the file <var>checkpt</var> while performing DH candidate screening using the <code>-T</code> option. This will be used to skip lines in the input file that have already been processed if the job is restarted.</dd> 
<dt><code>-k</code></dt> 
<dd>Generate a KRL file. In this mode, <code>ssh-keygen</code> will generate a KRL file at the location specified via the <code>-f</code> flag that revokes every key or certificate presented on the command line. Keys/certificates to be revoked may be specified by public key file or using the format described in the KEY REVOCATION LISTS section.</dd> 
<dt><code>-L</code></dt> 
<dd>Prints the contents of one or more certificates.</dd> 
<dt><code>-l</code></dt> 
<dd>Show fingerprint of specified public key file. Private RSA1 keys are also supported. For RSA and DSA keys <code>ssh-keygen</code> tries to find the matching public key file and prints its fingerprint. If combined with <code>-v</code>, a visual ASCII art representation of the key is supplied with the fingerprint.</dd> 
<dt><code>-M</code> <var>memory</var></dt> 
<dd>Specify the amount of memory to use (in megabytes) when generating candidate moduli for DH-GEX.</dd> 
<dt><code>-m</code> <var>key_format</var></dt> 
<dd>Specify a key format for the <code>-i</code> (import) or <code>-e</code> (export) conversion options. The supported key formats are: “RFC4716” (RFC 4716/SSH2 public or private key), “PKCS8” (PEM PKCS8 public key) or “PEM” (PEM public key). The default conversion format is “RFC4716”.</dd> 
<dt><code>-N</code> <var>new_passphrase</var></dt> 
<dd>Provides the new passphrase.</dd> 
<dt><code>-n</code> <var>principals</var></dt> 
<dd>Specify one or more principals (user or host names) to be included in a certificate when signing a key. Multiple principals may be specified, separated by commas. Please see the CERTIFICATES section for details.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>Specify a certificate option when signing a key. This option may be specified multiple times. Please see the CERTIFICATES section for details. The options that are valid for user certificates are: <dl> 
<dt><code>clear</code></dt> 
<dd>Clear all enabled permissions. This is useful for clearing the default set of permissions so permissions may be added individually.</dd> 
<dt><code>force-command</code>=<var>command</var></dt> 
<dd>Forces the execution of <var>command</var> instead of any shell or command specified by the user when the certificate is used for authentication.</dd> 
<dt><code>no-agent-forwarding</code></dt> 
<dd>Disable <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) forwarding (permitted by default).</dd> 
<dt><code>no-port-forwarding</code></dt> 
<dd>Disable port forwarding (permitted by default).</dd> 
<dt><code>no-pty</code></dt> 
<dd>Disable PTY allocation (permitted by default).</dd> 
<dt><code>no-user-rc</code></dt> 
<dd>Disable execution of ~/.ssh/rc by <a href="/docs/linux/man/8-sshd/">sshd</a>(8) (permitted by default).</dd> 
<dt><code>no-x11-forwarding</code></dt> 
<dd>Disable X11 forwarding (permitted by default).</dd> 
<dt><code>permit-agent-forwarding</code></dt> 
<dd>Allows <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) forwarding.</dd> 
<dt><code>permit-port-forwarding</code></dt> 
<dd>Allows port forwarding.</dd> 
<dt><code>permit-pty</code></dt> 
<dd>Allows PTY allocation.</dd> 
<dt><code>permit-user-rc</code></dt> 
<dd>Allows execution of ~/.ssh/rc by <a href="/docs/linux/man/8-sshd/">sshd</a>(8).</dd> 
<dt><code>permit-x11-forwarding</code></dt> 
<dd>Allows X11 forwarding.</dd> 
<dt><code>source-address</code>=<var>address_list</var></dt> 
<dd>Restrict the source addresses from which the certificate is considered valid. The <var>address_list</var> is a comma-separated list of one or more address/netmask pairs in CIDR format.</dd> </dl> <p>At present, no options are valid for host keys.</p> </dd> 
<dt><code>-o</code></dt> 
<dd>Causes <code>ssh-keygen</code> to save private keys using the new OpenSSH format rather than the more compatible PEM format. The new format has increased resistance to brute-force password cracking but is not supported by versions of OpenSSH prior to 6.5. Ed25519 keys always use the new private key format.</dd> 
<dt><code>-P</code> <var>passphrase</var></dt> 
<dd>Provides the (old) passphrase.</dd> 
<dt><code>-p</code></dt> 
<dd>Requests changing the passphrase of a private key file instead of creating a new private key. The program will prompt for the file containing the private key, for the old passphrase, and twice for the new passphrase.</dd> 
<dt><code>-Q</code></dt> 
<dd>Test whether keys have been revoked in a KRL.</dd> 
<dt><code>-q</code></dt> 
<dd>Silence <code>ssh-keygen</code>.</dd> 
<dt><code>-R</code> <var>hostname</var></dt> 
<dd>Removes all keys belonging to <var>hostname</var> from a known_hosts file. This option is useful to delete hashed hosts (see the <code>-H</code> option above).</dd> 
<dt><code>-r</code> <var>hostname</var></dt> 
<dd>Print the SSHFP fingerprint resource record named <var>hostname</var> for the specified public key file.</dd> 
<dt><code>-S</code> <var>start</var></dt> 
<dd>Specify start point (in hex) when generating candidate moduli for DH-GEX.</dd> 
<dt><code>-s</code> <var>ca_key</var></dt> 
<dd>Certify (sign) a public key using the specified CA key. Please see the CERTIFICATES section for details. <p>When generating a KRL, <code>-s</code> specifies a path to a CA public key file used to revoke certificates directly by key ID or serial number. See the KEY REVOCATION LISTS section for details.</p> </dd> 
<dt><code>-T</code> <var>output_file</var></dt> 
<dd>Test DH group exchange candidate primes (generated using the <code>-G</code> option) for safety.</dd> 
<dt><code>-t</code> <code>dsa</code> | <code>ecdsa</code> | <code>ed25519</code> | <code>rsa</code> | <code>rsa1</code></dt> 
<dd>Specifies the type of key to create. The possible values are “rsa1” for protocol version 1 and “dsa”, “ecdsa”, “ed25519”, or “rsa” for protocol version 2.</dd> 
<dt><code>-u</code></dt> 
<dd>Update a KRL. When specified with <code>-k</code>, keys listed via the command line are added to the existing KRL rather than a new KRL being created.</dd> 
<dt><code>-V</code> <var>validity_interval</var></dt> 
<dd>Specify a validity interval when signing a certificate. A validity interval may consist of a single time, indicating that the certificate is valid beginning now and expiring at that time, or may consist of two times separated by a colon to indicate an explicit time interval. The start time may be specified as a date in YYYYMMDD format, a time in YYYYMMDDHHMMSS format or a relative time (to the current time) consisting of a minus sign followed by a relative time in the format described in the TIME FORMATS section of <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5). The end time may be specified as a YYYYMMDD date, a YYYYMMDDHHMMSS time or a relative time starting with a plus character. <p>For example: “+52w1d” (valid from now to 52 weeks and one day from now), “-4w:+4w” (valid from four weeks ago to four weeks from now), “20100101123000:20110101123000” (valid from 12:30 PM, January 1st, 2010 to 12:30 PM, January 1st, 2011), “-1d:20110101” (valid from yesterday to midnight, January 1st, 2011).</p> </dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Causes <code>ssh-keygen</code> to print debugging messages about its progress. This is helpful for debugging moduli generation. Multiple <code>-v</code> options increase the verbosity. The maximum is 3.</dd> 
<dt><code>-W</code> <var>generator</var></dt> 
<dd>Specify desired generator when testing candidate moduli for DH-GEX.</dd> 
<dt><code>-y</code></dt> 
<dd>This option will read a private OpenSSH format file and print an OpenSSH public key to stdout.</dd> 
<dt><code>-z</code> <var>serial_number</var></dt> 
<dd>Specifies a serial number to be embedded in the certificate to distinguish this certificate from others from the same CA. The default serial number is zero. <p>When generating a KRL, the <code>-z</code> flag is used to specify a KRL version number.</p> </dd>
</dl> <h2>MODULI GENERATION</h2>
<p><code>ssh-keygen</code> may be used to generate groups for the Diffie-Hellman Group Exchange (DH-GEX) protocol. Generating these groups is a two-step process: first, candidate primes are generated using a fast, but memory intensive process. These candidate primes are then tested for suitability (a CPU-intensive process).</p>
<p>Generation of primes is performed using the <code>-G</code> option. The desired length of the primes may be specified by the <code>-b</code> option. For example:</p>

<p><code># ssh-keygen -G moduli-2048.candidates -b 2048</code></p>
<p>By default, the search for primes begins at a random point in the desired length range. This may be overridden using the <code>-S</code> option, which specifies a different start point (in hex).</p>
<p>Once a set of candidates have been generated, they must be screened for suitability. This may be performed using the <code>-T</code> option. In this mode <code>ssh-keygen</code> will read candidates from standard input (or a file specified using the <code>-f</code> option). For example:</p>

<p><code># ssh-keygen -T moduli-2048 -f moduli-2048.candidates</code></p>
<p>By default, each candidate will be subjected to 100 primality tests. This may be overridden using the <code>-a</code> option. The DH generator value will be chosen automatically for the prime under consideration. If a specific generator is desired, it may be requested using the <code>-W</code> option. Valid generator values are 2, 3, and 5.</p>
<p>Screened DH groups may be installed in /etc/ssh/moduli. It is important that this file contains moduli of a range of bit lengths and that both ends of a connection share common moduli.</p> <h2>CERTIFICATES</h2>
<p><code>ssh-keygen</code> supports signing of keys to produce certificates that may be used for user or host authentication. Certificates consist of a public key, some identity information, zero or more principal (user or host) names and a set of options that are signed by a Certification Authority (CA) key. Clients or servers may then trust only the CA key and verify its signature on a certificate rather than trusting many user/host keys. Note that OpenSSH certificates are a different, and much simpler, format to the X.509 certificates used in ssl(8).</p>
<p><code>ssh-keygen</code> supports two types of certificates: user and host. User certificates authenticate users to servers, whereas host certificates authenticate server hosts to users. To generate a user certificate:</p>

<p><code>$ ssh-keygen -s /path/to/ca_key -I key_id /path/to/user_key.pub</code></p>
<p>The resultant certificate will be placed in /path/to/user_key-cert.pub. A host certificate requires the <code>-h</code> option:</p>

<p><code>$ ssh-keygen -s /path/to/ca_key -I key_id -h /path/to/host_key.pub</code></p>
<p>The host certificate will be output to /path/to/host_key-cert.pub.</p>
<p>It is possible to sign using a CA key stored in a PKCS#11 token by providing the token library using <code>-D</code> and identifying the CA key by providing its public half as an argument to <code>-s</code>:</p>

<p><code>$ ssh-keygen -s ca_key.pub -D libpkcs11.so -I key_id user_key.pub</code></p>
<p>In all cases, <var>key_id</var> is a &quot;key identifier&quot; that is logged by the server when the certificate is used for authentication.</p>
<p>Certificates may be limited to be valid for a set of principal (user/host) names. By default, generated certificates are valid for all users or hosts. To generate a certificate for a specified set of principals:</p>

<p><code>$ ssh-keygen -s ca_key -I key_id -n user1,user2 user_key.pub</code></p>
<p><code>$ ssh-keygen -s ca_key -I key_id -h -n host.domain host_key.pub</code></p>
<p>Additional limitations on the validity and use of user certificates may be specified through certificate options. A certificate option may disable features of the SSH session, may be valid only when presented from particular source addresses or may force the use of a specific command. For a list of valid certificate options, see the documentation for the <code>-O</code> option above.</p>
<p>Finally, certificates may be defined with a validity lifetime. The <code>-V</code> option allows specification of certificate start and end times. A certificate that is presented at a time outside this range will not be considered valid. By default, certificates are valid from UNIX Epoch to the distant future.</p>
<p>For certificates to be used for user or host authentication, the CA public key must be trusted by <a href="/docs/linux/man/8-sshd/">sshd</a>(8) or <a href="/docs/linux/man/1-ssh/">ssh</a>(1). Please refer to those manual pages for details.</p> <h2>KEY REVOCATION LISTS</h2>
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
<dd>Revokes the specified key by its SHA1 hash.</dd>
</dl>
<p>KRLs may be updated using the <code>-u</code> flag in addition to <code>-k</code>. When this option is specified, keys listed via the command line are merged into the KRL, adding to those already there.</p>
<p>It is also possible, given a KRL, to test whether it revokes a particular key (or keys). The <code>-Q</code> flag will query an existing KRL, testing each key specified on the command line. If any key listed on the command line has been revoked (or an error encountered) then <code>ssh-keygen</code> will exit with a non-zero exit status. A zero exit status will only be returned if no key was revoked.</p> <h2>FILES</h2>
<dl> 
<dt>~/.ssh/identity</dt> 
<dd>Contains the protocol version 1 RSA authentication identity of the user. This file should not be readable by anyone but the user. It is possible to specify a passphrase when generating the key; that passphrase will be used to encrypt the private part of this file using 3DES. This file is not automatically accessed by <code>ssh-keygen</code> but it is offered as the default file for the private key. <a href="/docs/linux/man/1-ssh/">ssh</a>(1) will read this file when a login attempt is made.  </dd> 
<dt>~/.ssh/identity.pub</dt> 
<dd>Contains the protocol version 1 RSA public key for authentication. The contents of this file should be added to ~/.ssh/authorized_keys on all machines where the user wishes to log in using RSA authentication. There is no need to keep the contents of this file secret.  </dd> 
<dt>~/.ssh/id_dsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ecdsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_rsa</dt> 
<dd>Contains the protocol version 2 DSA, ECDSA, Ed25519 or RSA authentication identity of the user. This file should not be readable by anyone but the user. It is possible to specify a passphrase when generating the key; that passphrase will be used to encrypt the private part of this file using 128-bit AES. This file is not automatically accessed by <code>ssh-keygen</code> but it is offered as the default file for the private key. <a href="/docs/linux/man/1-ssh/">ssh</a>(1) will read this file when a login attempt is made.  </dd> 
<dt>~/.ssh/id_dsa.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ecdsa.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_rsa.pub</dt> 
<dd>Contains the protocol version 2 DSA, ECDSA, Ed25519 or RSA public key for authentication. The contents of this file should be added to ~/.ssh/authorized_keys on all machines where the user wishes to log in using public key authentication. There is no need to keep the contents of this file secret.  </dd> 
<dt>/etc/ssh/moduli</dt> 
<dd>Contains Diffie-Hellman groups used for DH-GEX. The file format is described in <a href="/docs/linux/man/5-moduli/">moduli</a>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/5-moduli/">moduli</a>(5), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p>
<p><cite>The Secure Shell (SSH) Public Key File Format, RFC 4716, 2006.</cite></p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0.</p>
