---

title: "ssh-add(1)"
name: "ssh-add"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-add/"
description: "ssh-add – adds private key identities to the OpenSSH authentication agent"
---

<p><code>ssh-add</code> – adds private key identities to the OpenSSH authentication agent</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-add</code></td> <td>[<code>-CcDdKkLlNqvXx</code>] [<code>-E</code> <var>fingerprint_hash</var>] [<code>-H</code> <var>hostkey_file</var>] [<code>-h</code> <var>destination_constraint</var>] [<code>-S</code> <var>provider</var>] [<code>-t</code> <var>life</var>] [<var>file ...</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-add</code></td> <td><code>-s</code> <var>pkcs11</var> [<code>-Cv</code>] [<var>certificate ...</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-add</code></td> <td><code>-e</code> <var>pkcs11</var></td> </tr>
</table><table> <tr> <td><code>ssh-add</code></td> <td><code>-T</code> <var>pubkey ...</var></td> </tr>
</table><table> <tr> <td><code>ssh-add</code></td> <td><code>-Q</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-add</code> adds private key identities to the authentication agent, <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1). When run without arguments, it adds the files ~/.ssh/id_rsa, ~/.ssh/id_ecdsa, ~/.ssh/id_ecdsa_sk, ~/.ssh/id_ed25519, ~/.ssh/id_ed25519_sk and ~/.ssh/id_mldsa44_ed25519. After loading a private key, <code>ssh-add</code> will try to load corresponding certificate information from the filename obtained by appending -cert.pub to the name of the private key file. Alternative file names can be given on the command line.</p>
<p>If any file requires a passphrase, <code>ssh-add</code> asks for the passphrase from the user. The passphrase is read from the user's tty. <code>ssh-add</code> retries the last passphrase if multiple identity files are given.</p>
<p>The authentication agent must be running and the <code>SSH_AUTH_SOCK</code> environment variable must contain the name of its socket for <code>ssh-add</code> to work.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-C</code></dt> 
<dd>When loading keys into or deleting keys from the agent, process certificates only and skip plain keys.</dd> 
<dt><code>-c</code></dt> 
<dd>Indicates that added identities should be subject to confirmation before being used for authentication. Confirmation is performed by <a href="/docs/linux/man/1-ssh-askpass/">ssh-askpass</a>(1). Successful confirmation is signaled by a zero exit status from <a href="/docs/linux/man/1-ssh-askpass/">ssh-askpass</a>(1), rather than text entered into the requester.</dd> 
<dt><code>-D</code></dt> 
<dd>Deletes all identities from the agent.</dd> 
<dt><code>-d</code></dt> 
<dd>Instead of adding identities, removes identities from the agent. If <code>ssh-add</code> has been run without arguments, the keys for the default identities and their corresponding certificates will be removed. Otherwise, the argument list will be interpreted as a list of paths to public key files to specify keys and certificates to be removed from the agent. If no public key is found at a given path, <code>ssh-add</code> will append .pub and retry. If the argument list consists of “-” then <code>ssh-add</code> will read public keys to be removed from standard input.</dd> 
<dt><code>-E</code> <var>fingerprint_hash</var></dt> 
<dd>Specifies the hash algorithm used when displaying key fingerprints. Valid options are: “md5” and “sha256”. The default is “sha256”.</dd> 
<dt><code>-e</code> <var>pkcs11</var></dt> 
<dd>Remove keys provided by the PKCS#11 shared library <var>pkcs11</var>.</dd> 
<dt><code>-H</code> <var>hostkey_file</var></dt> 
<dd>Specifies a known hosts file to look up hostkeys when using destination-constrained keys via the <code>-h</code> flag. This option may be specified multiple times to allow multiple files to be searched. If no files are specified, <code>ssh-add</code> will use the default <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) known hosts files: ~/.ssh/known_hosts, ~/.ssh/known_hosts2, /etc/ssh/ssh_known_hosts, and /etc/ssh/ssh_known_hosts2.</dd> 
<dt><code>-h</code> <var>destination_constraint</var></dt> 
<dd>When adding keys, constrain them to be usable only through specific hosts or to specific destinations. <p>Destination constraints of the form ‘[user@]dest-hostname’ permit use of the key only from the origin host (the one running <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1)) to the listed destination host, with optional user name.</p> <p>Constraints of the form ‘src-hostname&gt;[user@]dst-hostname’ allow a key available on a forwarded <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) to be used through a particular host (as specified by ‘src-hostname’) to authenticate to a further host, specified by ‘dst-hostname’.</p> <p>Multiple destination constraints may be added when loading keys. When attempting authentication with a key that has destination constraints, the whole connection path, including <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) forwarding, is tested against those constraints and each hop must be permitted for the attempt to succeed. For example, if key is forwarded to a remote host, ‘host-b’, and is attempting authentication to another host, ‘host-c’, then the operation will be successful only if ‘host-b’ was permitted from the origin host and the subsequent ‘host-b&gt;host-c’ hop is also permitted by destination constraints.</p> <p>Hosts are identified by their host keys, and are looked up from known hosts files by <code>ssh-add</code>. Wildcards patterns may be used for hostnames and certificate host keys are supported. By default, keys added by <code>ssh-add</code> are not destination constrained.</p> <p>Destination constraints were added in OpenSSH release 8.9. Support in both the remote SSH client and server is required when using destination-constrained keys over a forwarded <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) channel.</p> <p>It is also important to note that destination constraints can only be enforced by <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) when a key is used, or when it is forwarded by a <b>cooperating</b> <a href="/docs/linux/man/1-ssh/">ssh</a>(1). Specifically, it does not prevent an attacker with access to a remote <code>SSH_AUTH_SOCK</code> from forwarding it again and using it on a different host (but only to a permitted destination).</p> </dd> 
<dt><code>-K</code></dt> 
<dd>Load resident keys from a FIDO authenticator.</dd> 
<dt><code>-k</code></dt> 
<dd>When loading keys into or deleting keys from the agent, process plain private keys only and skip certificates.</dd> 
<dt><code>-L</code></dt> 
<dd>Lists public key parameters of all identities currently represented by the agent.</dd> 
<dt><code>-l</code></dt> 
<dd>Lists fingerprints of all identities currently represented by the agent.</dd> 
<dt><code>-N</code></dt> 
<dd>When adding certificates, by default <code>ssh-add</code> will request that the agent automatically delete the certificate shortly after the certificate's expiry date. This flag suppresses this behaviour and does not specify a lifetime for certificates added to an agent.</dd> 
<dt><code>-Q</code></dt> 
<dd>Query the agent for the list of protocol extensions it supports. Note: not all agents support this query.</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet after a successful operation.</dd> 
<dt><code>-S</code> <var>provider</var></dt> 
<dd>Specifies a path to a library that will be used when adding FIDO authenticator-hosted keys, overriding the default of using the internal USB HID support.</dd> 
<dt><code>-s</code> <var>pkcs11</var></dt> 
<dd>Add keys provided by the PKCS#11 shared library <var>pkcs11</var>. Certificate files may optionally be listed as command-line arguments. If these are present, then they will be loaded into the agent using any corresponding private keys loaded from the PKCS#11 token.</dd> 
<dt><code>-T</code> <var>pubkey ...</var></dt> 
<dd>Tests whether the private keys that correspond to the specified <var>pubkey</var> files are usable by performing sign and verify operations on each.</dd> 
<dt><code>-t</code> <var>life</var></dt> 
<dd>Set a maximum lifetime when adding identities to an agent. The lifetime may be specified in seconds or in a time format specified in <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5).</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Causes <code>ssh-add</code> to print debugging messages about its progress. This is helpful in debugging problems. Multiple <code>-v</code> options increase the verbosity. The maximum is 3.</dd> 
<dt><code>-X</code></dt> 
<dd>Unlock the agent.</dd> 
<dt><code>-x</code></dt> 
<dd>Lock the agent with a password.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DISPLAY</code>, <code>SSH_ASKPASS and SSH_ASKPASS_REQUIRE</code></dt> 
<dd>If <code>ssh-add</code> needs a passphrase, it will read the passphrase from the current terminal if it was run from a terminal. If <code>ssh-add</code> does not have a terminal associated with it but <code>DISPLAY</code> and <code>SSH_ASKPASS</code> are set, it will execute the program specified by <code>SSH_ASKPASS</code> (by default “ssh-askpass”) and open an X11 window to read the passphrase. This is particularly useful when calling <code>ssh-add</code> from a .xsession or related script. <p><code>SSH_ASKPASS_REQUIRE</code> allows further control over the use of an askpass program. If this variable is set to “never” then <code>ssh-add</code> will never attempt to use one. If it is set to “prefer”, then <code>ssh-add</code> will prefer to use the askpass program instead of the TTY when requesting passwords. Finally, if the variable is set to “force”, then the askpass program will be used for all passphrase input regardless of whether <code>DISPLAY</code> is set.</p> </dd> 
<dt><code>SSH_AUTH_SOCK</code></dt> 
<dd>Identifies the path of a UNIX-domain socket used to communicate with the agent.</dd> 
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
<dd>Contains the ECDSA, authenticator-hosted ECDSA, Ed25519, authenticator-hosted Ed25519, MLDSA44-ED25519 or RSA authentication identity of the user.</dd>
</dl>
<p>Identity files should not be readable by anyone but the user. Note that <code>ssh-add</code> ignores identity files if they are accessible by others.</p> <h2>EXIT STATUS</h2>
<p>Exit status is 0 on success, 1 if the specified command fails, and 2 if <code>ssh-add</code> is unable to contact the authentication agent.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-askpass/">ssh-askpass</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0.</p>
