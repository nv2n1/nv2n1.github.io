---
title: "gpg1(1)"
name: "gpg1"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg1/"
description: "gpg – OpenPGP encryption and signing tool"
---

<p><b>gpg</b> - OpenPGP encryption and signing tool</p> <h2>SYNOPSIS</h2>
<pre><code>gpg [--homedir dir] [--options file] [options] command [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpg</b> is the OpenPGP only version of the GNU Privacy Guard (GnuPG). It is a tool to provide digital encryption and signing services using the OpenPGP standard. <b>gpg</b> features complete key management and all bells and whistles you can expect from a decent OpenPGP implementation.</p>
<p>This is the standalone version of <b>gpg</b>. For desktop use you should consider using <b>gpg2</b> from the GnuPG-2 package <br/> ([On some platforms gpg2 is installed under the name <b>gpg</b>]).</p>

 <h2>RETURN VALUE</h2>
<p>The program returns 0 if everything was fine, 1 if at least a signature was bad, and other error codes for fatal errors.</p>
 <h2>WARNINGS</h2>
<p>Use a *good* password for your user account and a *good* passphrase to protect your secret key. This passphrase is the weakest part of the whole system. Programs to do dictionary attacks on your secret keyring are very easy to write and so you should protect your &quot;~/.gnupg/&quot; directory very well.</p>
<p>Keep in mind that, if this program is used over a network (telnet), it is *very* easy to spy out your passphrase!</p>
<p>If you are going to verify detached signatures, make sure that the program knows about it; either give both filenames on the command line or use '-' to specify STDIN.</p>
 <h2>INTEROPERABILITY</h2>
<p>GnuPG tries to be a very flexible implementation of the OpenPGP standard. In particular, GnuPG implements many of the optional parts of the standard, such as the SHA-512 hash, and the ZLIB and BZIP2 compression algorithms. It is important to be aware that not all OpenPGP programs implement these optional algorithms and that by forcing their use via the <b>--cipher-algo</b>, <b>--digest-algo</b>, <b>--cert-digest-algo</b>, or <b>--compress-algo</b> options in GnuPG, it is possible to create a perfectly valid OpenPGP message, but one that cannot be read by the intended recipient.</p>
<p>There are dozens of variations of OpenPGP programs available, and each supports a slightly different subset of these optional algorithms. For example, until recently, no (unhacked) version of PGP supported the BLOWFISH cipher algorithm. A message using BLOWFISH simply could not be read by a PGP user. By default, GnuPG uses the standard OpenPGP preferences system that will always do the right thing and create messages that are usable by all recipients, regardless of which OpenPGP program they use. Only override this safe default if you really know what you are doing.</p>
<p>If you absolutely must override the safe default, or if the preferences on a given key are invalid for some reason, you are far better off using the <b>--pgp6</b>, <b>--pgp7</b>, or <b>--pgp8</b> options. These options are safe as they do not force any particular algorithms in violation of OpenPGP, but rather reduce the available algorithms to a &quot;PGP-safe&quot; list.</p>
 <h2>COMMANDS</h2>
<p>Commands are not distinguished from options except for the fact that only one command is allowed.</p>
<p><b>gpg</b> may be run with no commands, in which case it will perform a reasonable action depending on the type of file it is given as input (an encrypted message is decrypted, a signature is verified, a file containing keys is listed).</p>
<p>Please remember that option as well as command parsing stops as soon as a non-option is encountered, you can explicitly stop parsing by using the special option <b>--</b>.</p>

 <h3>Commands not specific to the function</h3>
<p> </p>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and licensing information. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
<dd>Print a usage message summarizing the most useful command line options. Note that you cannot abbreviate this command.  </dd> 
<dt><b>--warranty</b></dt> 
<dd>Print warranty information.  </dd> 
<dt><b>--dump-options</b></dt> 
<dd>Print a list of all available options and commands. Note that you cannot abbreviate this command.</dd>
</dl>

 <h3>Commands to select the type of operation</h3>
<p> </p>

<dl> 
<dt><b>--sign</b></dt> 
 
<dt><b>-s</b></dt> 
<dd>Make a signature. This command may be combined with <b>--encrypt</b> (for a signed and encrypted message), <b>--symmetric</b> (for a signed and symmetrically encrypted message), or <b>--encrypt</b> and <b>--symmetric</b> together (for a signed message that may be decrypted via a secret key or a passphrase). The key to be used for signing is chosen by default or can be set with the <b>--local-user</b> and <b>--default-key</b> options.  </dd> 
<dt><b>--clearsign</b></dt> 
<dd>Make a clear text signature. The content in a clear text signature is readable without any special software. OpenPGP software is only needed to verify the signature. Clear text signatures may modify end-of-line whitespace for platform independence and are not intended to be reversible. The key to be used for signing is chosen by default or can be set with the <b>--local-user</b> and <b>--default-key</b> options.   </dd> 
<dt><b>--detach-sign</b></dt> 
 
<dt><b>-b</b></dt> 
<dd>Make a detached signature.  </dd> 
<dt><b>--encrypt</b></dt> 
 
<dt><b>-e</b></dt> 
<dd>Encrypt data. This option may be combined with <b>--sign</b> (for a signed and encrypted message), <b>--symmetric</b> (for a message that may be decrypted via a secret key or a passphrase), or <b>--sign</b> and <b>--symmetric</b> together (for a signed message that may be decrypted via a secret key or a passphrase).  </dd> 
<dt><b>--symmetric</b></dt> 
 
<dt><b>-c</b></dt> 
<dd>Encrypt with a symmetric cipher using a passphrase. The default symmetric cipher used is AES128, but may be chosen with the <b>--cipher-algo</b> option. This option may be combined with <b>--sign</b> (for a signed and symmetrically encrypted message), <b>--encrypt</b> (for a message that may be decrypted via a secret key or a passphrase), or <b>--sign</b> and <b>--encrypt</b> together (for a signed message that may be decrypted via a secret key or a passphrase).  </dd> 
<dt><b>--store</b></dt> 
<dd>Store only (make a simple RFC1991 literal data packet).  </dd> 
<dt><b>--decrypt</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>Decrypt the file given on the command line (or STDIN if no file is specified) and write it to STDOUT (or the file specified with <b>--output</b>). If the decrypted file is signed, the signature is also verified. This command differs from the default operation, as it never writes to the filename which is included in the file and it rejects files which don't begin with an encrypted message.  </dd> 
<dt><b>--verify</b></dt> 
<dd>Assume that the first argument is a signed file and verify it without generating any output. With no arguments, the signature packet is read from STDIN. If only a one argument is given, it is expected to be a complete signature. <p>With more than 1 argument, the first should be a detached signature and the remaining files make up the the signed data. To read the signed data from STDIN, use '-' as the second filename. For security reasons a detached signature cannot read the signed material from STDIN without denoting it in the above way.</p> <p>Note: If the option <b>--batch</b> is not used, <b>gpg</b> may assume that a single argument is a file with a detached signature and it will try to find a matching data file by stripping certain suffixes. Using this historical feature to verify a detached signature is strongly discouraged; always specify the data file too.</p> <p>Note: When verifying a cleartext signature, <b>gpg</b> verifies only what makes up the cleartext signed data and not any extra data outside of the cleartext signature or header lines following directly the dash marker line. The option <b>--output</b> may be used to write out the actual signed data; but there are other pitfalls with this format as well. It is suggested to avoid cleartext signatures in favor of detached signatures.</p>   </dd> 
<dt><b>--multifile</b></dt> 
<dd>This modifies certain other commands to accept multiple files for processing on the command line or read from STDIN with each filename on a separate line. This allows for many files to be processed at once. <b>--multifile</b> may currently be used along with <b>--verify</b>, <b>--encrypt</b>, and <b>--decrypt</b>. Note that <b>--multifile --verify</b> may not be used with detached signatures.  </dd> 
<dt><b>--verify-files</b></dt> 
<dd>Identical to <b>--multifile --verify</b>.  </dd> 
<dt><b>--encrypt-files</b></dt> 
<dd>Identical to <b>--multifile --encrypt</b>.  </dd> 
<dt><b>--decrypt-files</b></dt> 
<dd>Identical to <b>--multifile --decrypt</b>.  </dd> 
<dt><b>--list-keys</b></dt> 
 
<dt><b>-k</b></dt> 
 
<dt><b>--list-public-keys</b></dt> 
<dd>List all keys from the public keyrings, or just the keys given on the command line. <p><b>-k</b> is slightly different from <b>--list-keys</b> in that it allows only for one argument and takes the second argument as the keyring to search. This is for command line compatibility with PGP 2 and has been removed in <b>gpg2</b>.</p> <p>Avoid using the output of this command in scripts or other programs as it is likely to change as GnuPG changes. See <b>--with-colons</b> for a machine-parseable key listing command that is appropriate for use in scripts and other programs.</p>  </dd> 
<dt><b>--list-secret-keys</b></dt> 
 
<dt><b>-K</b></dt> 
<dd>List all keys from the secret keyrings, or just the ones given on the command line. A <b>#</b> after the letters <b>sec</b> means that the secret key is not usable (for example, if it was created via <b>--export-secret-subkeys</b>).  </dd> 
<dt><b>--list-sigs</b></dt> 
<dd>Same as <b>--list-keys</b>, but the signatures are listed too. <p>For each signature listed, there are several flags in between the &quot;sig&quot; tag and keyid. These flags give additional information about each signature. From left to right, they are the numbers 1-3 for certificate check level (see <b>--ask-cert-level</b>), &quot;L&quot; for a local or non-exportable signature (see <b>--lsign-key</b>), &quot;R&quot; for a nonRevocable signature (see the <b>--edit-key</b> command &quot;nrsign&quot;), &quot;P&quot; for a signature that contains a policy URL (see <b>--cert-policy-url</b>), &quot;N&quot; for a signature that contains a notation (see <b>--cert-notation</b>), &quot;X&quot; for an eXpired signature (see <b>--ask-cert-expire</b>), and the numbers 1-9 or &quot;T&quot; for 10 and above to indicate trust signature levels (see the <b>--edit-key</b> command &quot;tsign&quot;).</p>  </dd> 
<dt><b>--check-sigs</b></dt> 
<dd>Same as <b>--list-sigs</b>, but the signatures are verified. Note that for performance reasons the revocation status of a signing key is not shown. <p>The status of the verification is indicated by a flag directly following the &quot;sig&quot; tag (and thus before the flags described above for <b>--list-sigs</b>). A &quot;!&quot; indicates that the signature has been successfully verified, a &quot;-&quot; denotes a bad signature and a &quot;%&quot; is used if an error occurred while checking the signature (e.g. a non supported algorithm).</p>   </dd> 
<dt><b>--fingerprint</b></dt> 
<dd>List all keys (or the specified ones) along with their fingerprints. This is the same output as <b>--list-keys</b> but with the additional output of a line with the fingerprint. May also be combined with <b>--list-sigs</b> or <b>--check-sigs</b>. If this command is given twice, the fingerprints of all secondary keys are listed too.  </dd> 
<dt><b>--list-packets</b></dt> 
<dd>List only the sequence of packets. This is mainly useful for debugging.   </dd> 
<dt><b>--card-edit</b></dt> 
<dd>Present a menu to work with a smartcard. The subcommand &quot;help&quot; provides an overview on available commands. For a detailed description, please see the Card HOWTO at https://gnupg.org/documentation/howtos.html#GnuPG-cardHOWTO .  </dd> 
<dt><b>--card-status</b></dt> 
<dd>Show the content of the smart card.  </dd> 
<dt><b>--change-pin</b></dt> 
<dd>Present a menu to allow changing the PIN of a smartcard. This functionality is also available as the subcommand &quot;passwd&quot; with the <b>--card-edit</b> command.  </dd> 
<dt><b>--delete-key <b>name</b></b></dt> 
<dd>Remove key from the public keyring. In batch mode either <b>--yes</b> is required or the key must be specified by fingerprint. This is a safeguard against accidental deletion of multiple keys.  </dd> 
<dt><b>--delete-secret-key <b>name</b></b></dt> 
<dd>Remove key from the secret keyring. In batch mode the key must be specified by fingerprint.  </dd> 
<dt><b>--delete-secret-and-public-key <b>name</b></b></dt> 
<dd>Same as <b>--delete-key</b>, but if a secret key exists, it will be removed first. In batch mode the key must be specified by fingerprint.  </dd> 
<dt><b>--export</b></dt> 
<dd>Either export all keys from all keyrings (default keyrings and those registered via option <b>--keyring</b>), or if at least one name is given, those of the given name. The exported keys are written to STDOUT or to the file given with option <b>--output</b>. Use together with <b>--armor</b> to mail those keys.  </dd> 
<dt><b>--send-keys <b>key IDs</b></b></dt> 
<dd>Similar to <b>--export</b> but sends the keys to a keyserver. Fingerprints may be used instead of key IDs. Option <b>--keyserver</b> must be used to give the name of this keyserver. Don't send your complete keyring to a keyserver --- select only those keys which are new or changed by you. If no key IDs are given, <b>gpg</b> does nothing.  </dd> 
<dt><b>--export-secret-keys</b></dt> 
 
<dt><b>--export-secret-subkeys</b></dt> 
<dd>Same as <b>--export</b>, but exports the secret keys instead. The exported keys are written to STDOUT or to the file given with option <b>--output</b>. This command is often used along with the option <b>--armor</b> to allow easy printing of the key for paper backup; however the external tool <b>paperkey</b> does a better job for creating backups on paper. Note that exporting a secret key can be a security risk if the exported keys are send over an insecure channel. <p>The second form of the command has the special property to render the secret part of the primary key useless; this is a GNU extension to OpenPGP and other implementations can not be expected to successfully import such a key. Its intended use is to generated a full key with an additional signing subkey on a dedicated machine and then using this command to export the key without the primary key to the main machine.</p> <p>See the option <b>--simple-sk-checksum</b> if you want to import an exported secret key into ancient OpenPGP implementations.</p>  </dd> 
<dt><b>--import</b></dt> 
 
<dt><b>--fast-import</b></dt> 
<dd>Import/merge keys. This adds the given keys to the keyring. The fast version is currently just a synonym. <p>There are a few other options which control how this command works. Most notable here is the <b>--import-options merge-only</b> option which does not insert new keys but does only the merging of new signatures, user-IDs and subkeys.</p>  </dd> 
<dt><b>--recv-keys <b>key IDs</b></b></dt> 
<dd>Import the keys with the given key IDs from a keyserver. Option <b>--keyserver</b> must be used to give the name of this keyserver.  </dd> 
<dt><b>--refresh-keys</b></dt> 
<dd>Request updates from a keyserver for keys that already exist on the local keyring. This is useful for updating a key with the latest signatures, user IDs, etc. Calling this with no arguments will refresh the entire keyring. Option <b>--keyserver</b> must be used to give the name of the keyserver for all keys that do not have preferred keyservers set (see <b>--keyserver-options honor-keyserver-url</b>).  </dd> 
<dt><b>--search-keys <b>names</b></b></dt> 
<dd>Search the keyserver for the given names. Multiple names given here will be joined together to create the search string for the keyserver. Option <b>--keyserver</b> must be used to give the name of this keyserver. Keyservers that support different search methods allow using the syntax specified in &quot;How to specify a user ID&quot; below. Note that different keyserver types support different search methods. Currently only LDAP supports them all.  </dd> 
<dt><b>--fetch-keys <b>URIs</b></b></dt> 
<dd>Retrieve keys located at the specified URIs. Note that different installations of GnuPG may support different protocols (HTTP, FTP, LDAP, etc.)  </dd> 
<dt><b>--update-trustdb</b></dt> 
<dd>Do trust database maintenance. This command iterates over all keys and builds the Web of Trust. This is an interactive command because it may have to ask for the &quot;ownertrust&quot; values for keys. The user has to give an estimation of how far she trusts the owner of the displayed key to correctly certify (sign) other keys. GnuPG only asks for the ownertrust value if it has not yet been assigned to a key. Using the <b>--edit-key</b> menu, the assigned value can be changed at any time.  </dd> 
<dt><b>--check-trustdb</b></dt> 
<dd>Do trust database maintenance without user interaction. From time to time the trust database must be updated so that expired keys or signatures and the resulting changes in the Web of Trust can be tracked. Normally, GnuPG will calculate when this is required and do it automatically unless <b>--no-auto-check-trustdb</b> is set. This command can be used to force a trust database check at any time. The processing is identical to that of <b>--update-trustdb</b> but it skips keys with a not yet defined &quot;ownertrust&quot;. <p>For use with cron jobs, this command can be used together with <b>--batch</b> in which case the trust database check is done only if a check is needed. To force a run even in batch mode add the option <b>--yes</b>.</p>   </dd> 
<dt><b>--export-ownertrust</b></dt> 
<dd>Send the ownertrust values to STDOUT. This is useful for backup purposes as these values are the only ones which can't be re-created from a corrupted trustdb. Example:</dd>
</dl> <pre>  gpg --export-ownertrust &gt; otrust.txt</pre> 

<dl> 
<dt><b>--import-ownertrust</b></dt> 
<dd>Update the trustdb with the ownertrust values stored in <b>files</b> (or STDIN if not given); existing values will be overwritten. In case of a severely damaged trustdb and if you have a recent backup of the ownertrust values (e.g. in the file ‘<i>otrust.txt</i>’, you may re-create the trustdb using these commands:</dd>
</dl> <pre>  cd ~/.gnupg
  rm trustdb.gpg
  gpg --import-ownertrust &lt; otrust.txt</pre> 

<dl> 
<dt><b>--rebuild-keydb-caches</b></dt> 
<dd>When updating from version 1.0.6 to 1.0.7 this command should be used to create signature caches in the keyring. It might be handy in other situations too.  </dd> 
<dt><b>--print-md <b>algo</b></b></dt> 
 
<dt><b>--print-mds</b></dt> 
<dd>Print message digest of algorithm ALGO for all given files or STDIN. With the second form (or a deprecated &quot;*&quot; as algo) digests for all available algorithms are printed.  </dd> 
<dt><b>--gen-random <b>0|1|2</b> <b>count</b></b></dt> 
<dd>Emit <i>count</i> random bytes of the given quality level 0, 1 or 2. If <i>count</i> is not given or zero, an endless sequence of random bytes will be emitted. If used with <b>--armor</b> the output will be base64 encoded. PLEASE, don't use this command unless you know what you are doing; it may remove precious entropy from the system!  </dd> 
<dt><b>--gen-prime <b>mode</b> <b>bits</b></b></dt> 
<dd>Use the source, Luke :-). The output format is still subject to change.   </dd> 
<dt><b>--enarmor</b></dt> 
 
<dt><b>--dearmor</b></dt> 
<dd>Pack or unpack an arbitrary input into/from an OpenPGP ASCII armor. This is a GnuPG extension to OpenPGP and in general not very useful.  </dd>
</dl>

 <h3>How to manage your keys</h3>
<p> </p>
<p>This section explains the main commands for key management</p>

<dl> 
<dt><b>--gen-key</b></dt> 
<dd>Generate a new key pair using the current default parameters. This is the standard command to create a new key. <p>There is also a feature which allows you to create keys in batch mode. See the the manual section ``Unattended key generation'' on how to use this.</p>  </dd> 
<dt><b>--gen-revoke <b>name</b></b></dt> 
<dd>Generate a revocation certificate for the complete key. To revoke a subkey or a signature, use the <b>--edit</b> command.  </dd> 
<dt><b>--desig-revoke <b>name</b></b></dt> 
<dd>Generate a designated revocation certificate for a key. This allows a user (with the permission of the keyholder) to revoke someone else's key.   </dd> 
<dt><b>--edit-key</b></dt> 
<dd>Present a menu which enables you to do most of the key management related tasks. It expects the specification of a key on the command line.  </dd>
</dl> 
<dl> 
<dt><b>uid <b>n</b></b></dt> 
<dd>Toggle selection of user ID or photographic user ID with index <b>n</b>. Use <b>*</b> to select all and <b>0</b> to deselect all.  </dd> 
<dt><b>key <b>n</b></b></dt> 
<dd>Toggle selection of subkey with index <b>n</b>. Use <b>*</b> to select all and <b>0</b> to deselect all.  </dd> 
<dt><b>sign</b></dt> 
<dd>Make a signature on key of user <b>name</b> If the key is not yet signed by the default user (or the users given with -u), the program displays the information of the key again, together with its fingerprint and asks whether it should be signed. This question is repeated for all users specified with -u.  </dd> 
<dt><b>lsign</b></dt> 
<dd>Same as &quot;sign&quot; but the signature is marked as non-exportable and will therefore never be used by others. This may be used to make keys valid only in the local environment.  </dd> 
<dt><b>nrsign</b></dt> 
<dd>Same as &quot;sign&quot; but the signature is marked as non-revocable and can therefore never be revoked.  </dd> 
<dt><b>tsign</b></dt> 
<dd>Make a trust signature. This is a signature that combines the notions of certification (like a regular signature), and trust (like the &quot;trust&quot; command). It is generally only useful in distinct communities or groups.</dd>
</dl> 
<p>Note that &quot;l&quot; (for local / non-exportable), &quot;nr&quot; (for non-revocable, and &quot;t&quot; (for trust) may be freely mixed and prefixed to &quot;sign&quot; to create a signature of any type desired.</p>
 
<dl> 
<dt><b>delsig</b></dt> 
<dd>Delete a signature. Note that it is not possible to retract a signature, once it has been send to the public (i.e. to a keyserver). In that case you better use <b>revsig</b>.  </dd> 
<dt><b>revsig</b></dt> 
<dd>Revoke a signature. For every signature which has been generated by one of the secret keys, GnuPG asks whether a revocation certificate should be generated.  </dd> 
<dt><b>check</b></dt> 
<dd>Check the signatures on all selected user IDs.  </dd> 
<dt><b>adduid</b></dt> 
<dd>Create an additional user ID.  </dd> 
<dt><b>addphoto</b></dt> 
<dd>Create a photographic user ID. This will prompt for a JPEG file that will be embedded into the user ID. Note that a very large JPEG will make for a very large key. Also note that some programs will display your JPEG unchanged (GnuPG), and some programs will scale it to fit in a dialog box (PGP).  </dd> 
<dt><b>showphoto</b></dt> 
<dd>Display the selected photographic user ID.  </dd> 
<dt><b>deluid</b></dt> 
<dd>Delete a user ID or photographic user ID. Note that it is not possible to retract a user id, once it has been send to the public (i.e. to a keyserver). In that case you better use <b>revuid</b>.  </dd> 
<dt><b>revuid</b></dt> 
<dd>Revoke a user ID or photographic user ID.  </dd> 
<dt><b>primary</b></dt> 
<dd>Flag the current user id as the primary one, removes the primary user id flag from all other user ids and sets the timestamp of all affected self-signatures one second ahead. Note that setting a photo user ID as primary makes it primary over other photo user IDs, and setting a regular user ID as primary makes it primary over other regular user IDs.  </dd> 
<dt><b>keyserver</b></dt> 
<dd>Set a preferred keyserver for the specified user ID(s). This allows other users to know where you prefer they get your key from. See <b>--keyserver-options honor-keyserver-url</b> for more on how this works. Setting a value of &quot;none&quot; removes an existing preferred keyserver.  </dd> 
<dt><b>notation</b></dt> 
<dd>Set a name=value notation for the specified user ID(s). See <b>--cert-notation</b> for more on how this works. Setting a value of &quot;none&quot; removes all notations, setting a notation prefixed with a minus sign (-) removes that notation, and setting a notation name (without the =value) prefixed with a minus sign removes all notations with that name.  </dd> 
<dt><b>pref</b></dt> 
<dd>List preferences from the selected user ID. This shows the actual preferences, without including any implied preferences.  </dd> 
<dt><b>showpref</b></dt> 
<dd>More verbose preferences listing for the selected user ID. This shows the preferences in effect by including the implied preferences of 3DES (cipher), SHA-1 (digest), and Uncompressed (compression) if they are not already included in the preference list. In addition, the preferred keyserver and signature notations (if any) are shown.  </dd> 
<dt><b>setpref <b>string</b></b></dt> 
<dd>Set the list of user ID preferences to <b>string</b> for all (or just the selected) user IDs. Calling setpref with no arguments sets the preference list to the default (either built-in or set via <b>--default-preference-list</b>), and calling setpref with &quot;none&quot; as the argument sets an empty preference list. Use <b>gpg</b> <b>--version</b> to get a list of available algorithms. Note that while you can change the preferences on an attribute user ID (aka &quot;photo ID&quot;), GnuPG does not select keys via attribute user IDs so these preferences will not be used by GnuPG. <p>When setting preferences, you should list the algorithms in the order which you'd like to see them used by someone else when encrypting a message to your key. If you don't include 3DES, it will be automatically added at the end. Note that there are many factors that go into choosing an algorithm (for example, your key may not be the only recipient), and so the remote OpenPGP application being used to send to you may or may not follow your exact chosen order for a given message. It will, however, only choose an algorithm that is present on the preference list of every recipient key. See also the INTEROPERABILITY WITH OTHER OPENPGP PROGRAMS section below.</p>  </dd> 
<dt><b>addkey</b></dt> 
<dd>Add a subkey to this key.  </dd> 
<dt><b>addcardkey</b></dt> 
<dd>Generate a subkey on a card and add it to this key.  </dd> 
<dt><b>keytocard</b></dt> 
<dd>Transfer the selected secret subkey (or the primary key if no subkey has been selected) to a smartcard. The secret key in the keyring will be replaced by a stub if the key could be stored successfully on the card and you use the save command later. Only certain key types may be transferred to the card. A sub menu allows you to select on what card to store the key. Note that it is not possible to get that key back from the card - if the card gets broken your secret key will be lost unless you have a backup somewhere.  </dd> 
<dt><b>bkuptocard <b>file</b></b></dt> 
<dd>Restore the given file to a card. This command may be used to restore a backup key (as generated during card initialization) to a new card. In almost all cases this will be the encryption key. You should use this command only with the corresponding public key and make sure that the file given as argument is indeed the backup to restore. You should then select 2 to restore as encryption key. You will first be asked to enter the passphrase of the backup key and then for the Admin PIN of the card.  </dd> 
<dt><b>delkey</b></dt> 
<dd>Remove a subkey (secondart key). Note that it is not possible to retract a subkey, once it has been send to the public (i.e. to a keyserver). In that case you better use <b>revkey</b>.  </dd> 
<dt><b>revkey</b></dt> 
<dd>Revoke a subkey.  </dd> 
<dt><b>expire</b></dt> 
<dd>Change the key or subkey expiration time. If a subkey is selected, the expiration time of this subkey will be changed. With no selection, the key expiration of the primary key is changed.  </dd> 
<dt><b>trust</b></dt> 
<dd>Change the owner trust value for the key. This updates the trust-db immediately and no save is required.  </dd> 
<dt><b>disable</b></dt> 
 
<dt><b>enable</b></dt> 
<dd>Disable or enable an entire key. A disabled key can not normally be used for encryption.  </dd> 
<dt><b>addrevoker</b></dt> 
<dd>Add a designated revoker to the key. This takes one optional argument: &quot;sensitive&quot;. If a designated revoker is marked as sensitive, it will not be exported by default (see export-options).  </dd> 
<dt><b>passwd</b></dt> 
<dd>Change the passphrase of the secret key.  </dd> 
<dt><b>toggle</b></dt> 
<dd>Toggle between public and secret key listing.  </dd> 
<dt><b>clean</b></dt> 
<dd>Compact (by removing all signatures except the selfsig) any user ID that is no longer usable (e.g. revoked, or expired). Then, remove any signatures that are not usable by the trust calculations. Specifically, this removes any signature that does not validate, any signature that is superseded by a later signature, revoked signatures, and signatures issued by keys that are not present on the keyring.  </dd> 
<dt><b>minimize</b></dt> 
<dd>Make the key as small as possible. This removes all signatures from each user ID except for the most recent self-signature.  </dd> 
<dt><b>cross-certify</b></dt> 
<dd>Add cross-certification signatures to signing subkeys that may not currently have them. Cross-certification signatures protect against a subtle attack against signing subkeys. See <b>--require-cross-certification</b>. All new keys generated have this signature by default, so this option is only useful to bring older keys up to date.  </dd> 
<dt><b>save</b></dt> 
<dd>Save all changes to the key rings and quit.  </dd> 
<dt><b>quit</b></dt> 
<dd>Quit the program without updating the key rings.</dd>
</dl> 
<p>The listing shows you the key with its secondary keys and all user ids. The primary user id is indicated by a dot, and selected keys or user ids are indicated by an asterisk. The trust value is displayed with the primary key: the first is the assigned owner trust and the second is the calculated trust value. Letters are used for the values:</p>
 
<dl> 
<dt><b>-</b></dt> 
<dd>No ownertrust assigned / not yet calculated.  </dd> 
<dt><b>e</b></dt> 
<dd>Trust calculation has failed; probably due to an expired key.  </dd> 
<dt><b>q</b></dt> 
<dd>Not enough information for calculation.  </dd> 
<dt><b>n</b></dt> 
<dd>Never trust this key.  </dd> 
<dt><b>m</b></dt> 
<dd>Marginally trusted.  </dd> 
<dt><b>f</b></dt> 
<dd>Fully trusted.  </dd> 
<dt><b>u</b></dt> 
<dd>Ultimately trusted.  </dd>
</dl> 
<dl> 
<dt><b>--sign-key <b>name</b></b></dt> 
<dd>Signs a public key with your secret key. This is a shortcut version of the subcommand &quot;sign&quot; from <b>--edit</b>.  </dd> 
<dt><b>--lsign-key <b>name</b></b></dt> 
<dd>Signs a public key with your secret key but marks it as non-exportable. This is a shortcut version of the subcommand &quot;lsign&quot; from <b>--edit-key</b>.  </dd>
</dl>

 <h2>OPTIONS</h2>
<p><b>gpg</b> features a bunch of options to control the exact behaviour and to change the default configuration.</p>

<p>Long options can be put in an options file (default &quot;~/.gnupg/gpg.conf&quot;). Short option names will not work - for example, &quot;armor&quot; is a valid option for the options file, while &quot;a&quot; is not. Do not write the 2 dashes, but simply the name of the option and any required arguments. Lines with a hash ('#') as the first non-white-space character are ignored. Commands may be put in this file too, but that is not generally useful as the command will execute automatically with every execution of gpg.</p>
<p>Please remember that option parsing stops as soon as a non-option is encountered, you can explicitly stop parsing by using the special option <b>--</b>.</p>

 <h3>How to change the configuration</h3>
<p> </p>
<p>These options are used to change the configuration and are usually found in the option file.</p>

<dl> 
<dt><b>--default-key <i>name</i></b></dt> 
<dd>Use <i>name</i> as the default key to sign with. If this option is not used, the default key is the first key found in the secret keyring. Note that <b>-u</b> or <b>--local-user</b> overrides this option.  </dd> 
<dt><b>--default-recipient <i>name</i></b></dt> 
<dd>Use <i>name</i> as default recipient if option <b>--recipient</b> is not used and don't ask if this is a valid one. <i>name</i> must be non-empty.  </dd> 
<dt><b>--default-recipient-self</b></dt> 
<dd>Use the default key as default recipient if option <b>--recipient</b> is not used and don't ask if this is a valid one. The default key is the first one from the secret keyring or the one set with <b>--default-key</b>.  </dd> 
<dt><b>--no-default-recipient</b></dt> 
<dd>Reset <b>--default-recipient</b> and <b>--default-recipient-self</b>.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Give more information during processing. If used twice, the input data is listed in detail.  </dd> 
<dt><b>--no-verbose</b></dt> 
<dd>Reset verbose level to 0.  </dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Try to be as quiet as possible.  </dd> 
<dt><b>--batch</b></dt> 
 
<dt><b>--no-batch</b></dt> 
<dd>Use batch mode. Never ask, do not allow interactive commands. <b>--no-batch</b> disables this option. This option is commonly used for unattended operations. <p>WARNING: Unattended operation bears a higher risk of being exposed to security attacks. In particular any unattended use of GnuPG which involves the use of secret keys should take care not to provide an decryption oracle. There are several standard pre-cautions against being used as an oracle. For example never return detailed error messages or any diagnostics printed by your software to the remote site. Consult with an expert in case of doubt.</p> <p>Note that even with a filename given on the command line, gpg might still need to read from STDIN (in particular if gpg figures that the input is a detached signature and no data file has been specified). Thus if you do not want to feed data via STDIN, you should connect STDIN to ‘<i>/dev/null</i>’.</p>   </dd> 
<dt><b>--no-tty</b></dt> 
<dd>Make sure that the TTY (terminal) is never used for any output. This option is needed in some cases because GnuPG sometimes prints warnings to the TTY even if <b>--batch</b> is used.  </dd> 
<dt><b>--yes</b></dt> 
<dd>Assume &quot;yes&quot; on most questions.  </dd> 
<dt><b>--no</b></dt> 
<dd>Assume &quot;no&quot; on most questions.   </dd> 
<dt><b>--list-options <b>parameters</b></b></dt> 
<dd>This is a space or comma delimited string that gives options used when listing keys and signatures (that is, <b>--list-keys</b>, <b>--list-sigs</b>, <b>--list-public-keys</b>, <b>--list-secret-keys</b>, and the <b>--edit-key</b> functions). Options can be prepended with a <b>no-</b> (after the two dashes) to give the opposite meaning. The options are:  </dd>
</dl> 
<dl> 
<dt><b>show-photos</b></dt> 
<dd>Causes <b>--list-keys</b>, <b>--list-sigs</b>, <b>--list-public-keys</b>, and <b>--list-secret-keys</b> to display any photo IDs attached to the key. Defaults to no. See also <b>--photo-viewer</b>. Does not work with <b>--with-colons</b>: see <b>--attribute-fd</b> for the appropriate way to get photo data for scripts and other frontends.  </dd> 
<dt><b>show-usage</b></dt> 
<dd>Show usage information for keys and subkeys in the standard key listing. This is a list of letters indicating the allowed usage for a key (<b>E</b>=encryption, <b>S</b>=signing, <b>C</b>=certification, <b>A</b>=authentication). Defaults to no.  </dd> 
<dt><b>show-policy-urls</b></dt> 
<dd>Show policy URLs in the <b>--list-sigs</b> or <b>--check-sigs</b> listings. Defaults to no.  </dd> 
<dt><b>show-notations</b></dt> 
 
<dt><b>show-std-notations</b></dt> 
 
<dt><b>show-user-notations</b></dt> 
<dd>Show all, IETF standard, or user-defined signature notations in the <b>--list-sigs</b> or <b>--check-sigs</b> listings. Defaults to no.  </dd> 
<dt><b>show-keyserver-urls</b></dt> 
<dd>Show any preferred keyserver URL in the <b>--list-sigs</b> or <b>--check-sigs</b> listings. Defaults to no.  </dd> 
<dt><b>show-uid-validity</b></dt> 
<dd>Display the calculated validity of user IDs during key listings. Defaults to no.  </dd> 
<dt><b>show-unusable-uids</b></dt> 
<dd>Show revoked and expired user IDs in key listings. Defaults to no.  </dd> 
<dt><b>show-unusable-subkeys</b></dt> 
<dd>Show revoked and expired subkeys in key listings. Defaults to no.  </dd> 
<dt><b>show-keyring</b></dt> 
<dd>Display the keyring name at the head of key listings to show which keyring a given key resides on. Defaults to no.  </dd> 
<dt><b>show-sig-expire</b></dt> 
<dd>Show signature expiration dates (if any) during <b>--list-sigs</b> or <b>--check-sigs</b> listings. Defaults to no.  </dd> 
<dt><b>show-sig-subpackets</b></dt> 
<dd>Include signature subpackets in the key listing. This option can take an optional argument list of the subpackets to list. If no argument is passed, list all subpackets. Defaults to no. This option is only meaningful when using <b>--with-colons</b> along with <b>--list-sigs</b> or <b>--check-sigs</b>.  </dd>
</dl> 
<dl> 
<dt><b>--verify-options <b>parameters</b></b></dt> 
<dd>This is a space or comma delimited string that gives options used when verifying signatures. Options can be prepended with a `no-' to give the opposite meaning. The options are:  </dd>
</dl> 
<dl> 
<dt><b>show-photos</b></dt> 
<dd>Display any photo IDs present on the key that issued the signature. Defaults to no. See also <b>--photo-viewer</b>.  </dd> 
<dt><b>show-policy-urls</b></dt> 
<dd>Show policy URLs in the signature being verified. Defaults to no.  </dd> 
<dt><b>show-notations</b></dt> 
 
<dt><b>show-std-notations</b></dt> 
 
<dt><b>show-user-notations</b></dt> 
<dd>Show all, IETF standard, or user-defined signature notations in the signature being verified. Defaults to IETF standard.  </dd> 
<dt><b>show-keyserver-urls</b></dt> 
<dd>Show any preferred keyserver URL in the signature being verified. Defaults to no.  </dd> 
<dt><b>show-uid-validity</b></dt> 
<dd>Display the calculated validity of the user IDs on the key that issued the signature. Defaults to no.  </dd> 
<dt><b>show-unusable-uids</b></dt> 
<dd>Show revoked and expired user IDs during signature verification. Defaults to no.  </dd> 
<dt><b>show-primary-uid-only</b></dt> 
<dd>Show only the primary user ID during signature verification. That is all the AKA lines as well as photo Ids are not shown with the signature verification status.  </dd> 
<dt><b>pka-lookups</b></dt> 
<dd>Enable PKA lookups to verify sender addresses. Note that PKA is based on DNS, and so enabling this option may disclose information on when and what signatures are verified or to whom data is encrypted. This is similar to the &quot;web bug&quot; described for the auto-key-retrieve feature.  </dd> 
<dt><b>pka-trust-increase</b></dt> 
<dd>Raise the trust in a signature to full if the signature passes PKA validation. This option is only meaningful if pka-lookups is set.</dd>
</dl> 
<dl> 
<dt><b>--enable-large-rsa</b></dt> 
 
<dt><b>--disable-large-rsa</b></dt> 
<dd>With --gen-key and --batch, enable the creation of larger RSA secret keys than is generally recommended (up to 8192 bits). These large keys are more expensive to use, and their signatures and certifications are also larger.  </dd> 
<dt><b>--enable-dsa2</b></dt> 
 
<dt><b>--disable-dsa2</b></dt> 
<dd>Enable hash truncation for all DSA keys even for old DSA Keys up to 1024 bit. This is also the default with <b>--openpgp</b>. Note that older versions of GnuPG also required this flag to allow the generation of DSA larger than 1024 bit.  </dd> 
<dt><b>--photo-viewer <b>string</b></b></dt> 
<dd>This is the command line that should be run to view a photo ID. &quot;%i&quot; will be expanded to a filename containing the photo. &quot;%I&quot; does the same, except the file will not be deleted once the viewer exits. Other flags are &quot;%k&quot; for the key ID, &quot;%K&quot; for the long key ID, &quot;%f&quot; for the key fingerprint, &quot;%t&quot; for the extension of the image type (e.g. &quot;jpg&quot;), &quot;%T&quot; for the MIME type of the image (e.g. &quot;image/jpeg&quot;), &quot;%v&quot; for the single-character calculated validity of the image being viewed (e.g. &quot;f&quot;), &quot;%V&quot; for the calculated validity as a string (e.g. &quot;full&quot;), &quot;%U&quot; for a base32 encoded hash of the user ID, and &quot;%%&quot; for an actual percent sign. If neither %i or %I are present, then the photo will be supplied to the viewer on standard input. <p>The default viewer is &quot;xloadimage -fork -quiet -title 'KeyID 0x%k' STDIN&quot;. Note that if your image viewer program is not secure, then executing it from GnuPG does not make it secure.</p>  </dd> 
<dt><b>--exec-path <b>string</b></b></dt> 
<dd>Sets a list of directories to search for photo viewers and keyserver helpers. If not provided, keyserver helpers use the compiled-in default directory, and photo viewers use the $PATH environment variable. Note, that on W32 system this value is ignored when searching for keyserver helpers.  </dd> 
<dt><b>--keyring <b>file</b></b></dt> 
<dd>Add <b>file</b> to the current list of keyrings. If <b>file</b> begins with a tilde and a slash, these are replaced by the $HOME directory. If the filename does not contain a slash, it is assumed to be in the GnuPG home directory (&quot;~/.gnupg&quot; if <b>--homedir</b> or $GNUPGHOME is not used). <p>Note that this adds a keyring to the current list. If the intent is to use the specified keyring alone, use <b>--keyring</b> along with <b>--no-default-keyring</b>.</p>  </dd> 
<dt><b>--secret-keyring <b>file</b></b></dt> 
<dd>Same as <b>--keyring</b> but for the secret keyrings.  </dd> 
<dt><b>--primary-keyring <b>file</b></b></dt> 
<dd>Designate <b>file</b> as the primary public keyring. This means that newly imported keys (via <b>--import</b> or keyserver <b>--recv-from</b>) will go to this keyring.  </dd> 
<dt><b>--trustdb-name <b>file</b></b></dt> 
<dd>Use <b>file</b> instead of the default trustdb. If <b>file</b> begins with a tilde and a slash, these are replaced by the $HOME directory. If the filename does not contain a slash, it is assumed to be in the GnuPG home directory (‘<i>~/.gnupg</i>’ if <b>--homedir</b> or $GNUPGHOME is not used).   </dd> 
<dt><b>--homedir <i>dir</i></b></dt> 
<dd>Set the name of the home directory to <i>dir</i>. If this option is not used, the home directory defaults to ‘<i>~/.gnupg</i>’. It is only recognized when given on the command line. It also overrides any home directory stated through the environment variable ‘<i>GNUPGHOME</i>’ or (on Windows systems) by means of the Registry entry <i>HKCU\Software\GNU\GnuPG:HomeDir</i>. <p>On Windows systems it is possible to install GnuPG as a portable application. In this case only this command line option is considered, all other ways to set a home directory are ignored.</p> <p>To install GnuPG as a portable application under Windows, create an empty file name ‘<i>gpgconf.ctl</i>’ in the same directory as the tool ‘<i>gpgconf.exe</i>’. The root of the installation is than that directory; or, if ‘<i>gpgconf.exe</i>’ has been installed directly below a directory named ‘<i>bin</i>’, its parent directory. You also need to make sure that the following directories exist and are writable: ‘<i>ROOT/home</i>’ for the GnuPG home and ‘<i>ROOT/var/cache/gnupg</i>’ for internal cache files.</p>   </dd> 
<dt><b>--pcsc-driver <b>file</b></b></dt> 
<dd>Use <b>file</b> to access the smartcard reader. The current default is `libpcsclite.so.1' for GLIBC based systems, `/System/Library/Frameworks/PCSC.framework/PCSC' for MAC OS X, `winscard.dll' for Windows and `libpcsclite.so' for other systems.  </dd> 
<dt><b>--disable-ccid</b></dt> 
<dd>Disable the integrated support for CCID compliant readers. This allows falling back to one of the other drivers even if the internal CCID driver can handle the reader. Note, that CCID support is only available if libusb was available at build time.  </dd> 
<dt><b>--reader-port <b>number_or_string</b></b></dt> 
<dd>This option may be used to specify the port of the card terminal. A value of 0 refers to the first serial device; add 32768 to access USB devices. The default is 32768 (first USB device). PC/SC or CCID readers might need a string here; run the program in verbose mode to get a list of available readers. The default is then the first reader found.  </dd> 
<dt><b>--display-charset <b>name</b></b></dt> 
<dd>Set the name of the native character set. This is used to convert some informational strings like user IDs to the proper UTF-8 encoding. Note that this has nothing to do with the character set of data to be encrypted or signed; GnuPG does not recode user-supplied data. If this option is not used, the default character set is determined from the current locale. A verbosity level of 3 shows the chosen set. Valid values for <b>name</b> are:  </dd>
</dl> 
<dl> 
<dt><b>iso-8859-1</b></dt> 
<dd>This is the Latin 1 set.  </dd> 
<dt><b>iso-8859-2</b></dt> 
<dd>The Latin 2 set.  </dd> 
<dt><b>iso-8859-15</b></dt> 
<dd>This is currently an alias for the Latin 1 set.  </dd> 
<dt><b>koi8-r</b></dt> 
<dd>The usual Russian set (rfc1489).  </dd> 
<dt><b>utf-8</b></dt> 
<dd>Bypass all translations and assume that the OS uses native UTF-8 encoding.</dd>
</dl> 
<dl> 
<dt><b>--utf8-strings</b></dt> 
 
<dt><b>--no-utf8-strings</b></dt> 
<dd>Assume that command line arguments are given as UTF8 strings. The default (<b>--no-utf8-strings</b>) is to assume that arguments are encoded in the character set as specified by <b>--display-charset</b>. These options affect all following arguments. Both options may be used multiple times.   </dd> 
<dt><b>--options <b>file</b></b></dt> 
<dd>Read options from <b>file</b> and do not try to read them from the default options file in the homedir (see <b>--homedir</b>). This option is ignored if used in an options file.  </dd> 
<dt><b>--no-options</b></dt> 
<dd>Shortcut for <b>--options /dev/null</b>. This option is detected before an attempt to open an option file. Using this option will also prevent the creation of a ‘<i>~/.gnupg</i>’ homedir.  </dd> 
<dt><b>-z <b>n</b></b></dt> 
 
<dt><b>--compress-level <b>n</b></b></dt> 
 
<dt><b>--bzip2-compress-level <b>n</b></b></dt> 
<dd>Set compression level to <b>n</b> for the ZIP and ZLIB compression algorithms. The default is to use the default compression level of zlib (normally 6). <b>--bzip2-compress-level</b> sets the compression level for the BZIP2 compression algorithm (defaulting to 6 as well). This is a different option from <b>--compress-level</b> since BZIP2 uses a significant amount of memory for each additional compression level. <b>-z</b> sets both. A value of 0 for <b>n</b> disables compression.  </dd> 
<dt><b>--bzip2-decompress-lowmem</b></dt> 
<dd>Use a different decompression method for BZIP2 compressed files. This alternate method uses a bit more than half the memory, but also runs at half the speed. This is useful under extreme low memory circumstances when the file was originally compressed at a high <b>--bzip2-compress-level</b>.   </dd> 
<dt><b>--mangle-dos-filenames</b></dt> 
 
<dt><b>--no-mangle-dos-filenames</b></dt> 
<dd>Older version of Windows cannot handle filenames with more than one dot. <b>--mangle-dos-filenames</b> causes GnuPG to replace (rather than add to) the extension of an output filename to avoid this problem. This option is off by default and has no effect on non-Windows platforms.  </dd> 
<dt><b>--ask-cert-level</b></dt> 
 
<dt><b>--no-ask-cert-level</b></dt> 
<dd>When making a key signature, prompt for a certification level. If this option is not specified, the certification level used is set via <b>--default-cert-level</b>. See <b>--default-cert-level</b> for information on the specific levels and how they are used. <b>--no-ask-cert-level</b> disables this option. This option defaults to no.  </dd> 
<dt><b>--default-cert-level <b>n</b></b></dt> 
<dd>The default to use for the check level when signing a key. <p>0 means you make no particular claim as to how carefully you verified the key.</p> <p>1 means you believe the key is owned by the person who claims to own it but you could not, or did not verify the key at all. This is useful for a &quot;persona&quot; verification, where you sign the key of a pseudonymous user.</p> <p>2 means you did casual verification of the key. For example, this could mean that you verified the key fingerprint and checked the user ID on the key against a photo ID.</p> <p>3 means you did extensive verification of the key. For example, this could mean that you verified the key fingerprint with the owner of the key in person, and that you checked, by means of a hard to forge document with a photo ID (such as a passport) that the name of the key owner matches the name in the user ID on the key, and finally that you verified (by exchange of email) that the email address on the key belongs to the key owner.</p> <p>Note that the examples given above for levels 2 and 3 are just that: examples. In the end, it is up to you to decide just what &quot;casual&quot; and &quot;extensive&quot; mean to you.</p> <p>This option defaults to 0 (no particular claim).</p>  </dd> 
<dt><b>--min-cert-level</b></dt> 
<dd>When building the trust database, treat any signatures with a certification level below this as invalid. Defaults to 2, which disregards level 1 signatures. Note that level 0 &quot;no particular claim&quot; signatures are always accepted.  </dd> 
<dt><b>--trusted-key <b>long key ID</b></b></dt> 
<dd>Assume that the specified key (which must be given as a full 8 byte key ID) is as trustworthy as one of your own secret keys. This option is useful if you don't want to keep your secret keys (or one of them) online but still want to be able to check the validity of a given recipient's or signator's key.  </dd> 
<dt><b>--trust-model <b>pgp|classic|direct|always|auto</b></b></dt> 
<dd>Set what trust model GnuPG should follow. The models are:  </dd>
</dl> 
<dl> 
<dt><b>pgp</b></dt> 
<dd>This is the Web of Trust combined with trust signatures as used in PGP 5.x and later. This is the default trust model when creating a new trust database.  </dd> 
<dt><b>classic</b></dt> 
<dd>This is the standard Web of Trust as introduced by PGP 2.  </dd> 
<dt><b>direct</b></dt> 
<dd>Key validity is set directly by the user and not calculated via the Web of Trust.  </dd> 
<dt><b>always</b></dt> 
<dd>Skip key validation and assume that used keys are always fully valid. You generally won't use this unless you are using some external validation scheme. This option also suppresses the &quot;[uncertain]&quot; tag printed with signature checks when there is no evidence that the user ID is bound to the key. Note that this trust model still does not allow the use of expired, revoked, or disabled keys.  </dd> 
<dt><b>auto</b></dt> 
<dd>Select the trust model depending on whatever the internal trust database says. This is the default model if such a database already exists.</dd>
</dl> 
<dl> 
<dt><b>--auto-key-locate <b>parameters</b></b></dt> 
 
<dt><b>--no-auto-key-locate</b></dt> 
<dd>GnuPG can automatically locate and retrieve keys as needed using this option. This happens when encrypting to an email address (in the &quot;user@example.com&quot; form), and there are no user@example.com keys on the local keyring. This option takes any number of the following mechanisms, in the order they are to be tried:  </dd>
</dl> 
<dl> 
<dt><b>cert</b></dt> 
<dd>Locate a key using DNS CERT, as specified in rfc4398.  </dd> 
<dt><b>pka</b></dt> 
<dd>Locate a key using DNS PKA.  </dd> 
<dt><b>ldap</b></dt> 
<dd>Using DNS Service Discovery, check the domain in question for any LDAP keyservers to use. If this fails, attempt to locate the key using the PGP Universal method of checking 'ldap://keys.(thedomain)'.  </dd> 
<dt><b>keyserver</b></dt> 
<dd>Locate a key using whatever keyserver is defined using the <b>--keyserver</b> option.  </dd> 
<dt><b>keyserver-URL</b></dt> 
<dd>In addition, a keyserver URL as used in the <b>--keyserver</b> option may be used here to query that particular keyserver.  </dd> 
<dt><b>local</b></dt> 
<dd>Locate the key using the local keyrings. This mechanism allows the user to select the order a local key lookup is done. Thus using '--auto-key-locate local' is identical to <b>--no-auto-key-locate</b>.  </dd> 
<dt><b>nodefault</b></dt> 
<dd>This flag disables the standard local key lookup, done before any of the mechanisms defined by the <b>--auto-key-locate</b> are tried. The position of this mechanism in the list does not matter. It is not required if <b>local</b> is also used.  </dd> 
<dt><b>clear</b></dt> 
<dd>Clear all defined mechanisms. This is useful to override mechanisms given in a config file.  </dd>
</dl> 
<dl> 
<dt><b>--keyid-format <b>short|0xshort|long|0xlong</b></b></dt> 
<dd>Select how to display key IDs. &quot;short&quot; is the traditional 8-character key ID. &quot;long&quot; is the more accurate (but less convenient) 16-character key ID. Add an &quot;0x&quot; to either to include an &quot;0x&quot; at the beginning of the key ID, as in 0x99242560. Note that this option is ignored if the option --with-colons is used.  </dd> 
<dt><b>--keyserver <b>name</b></b></dt> 
<dd>Use <b>name</b> as your keyserver. This is the server that <b>--recv-keys</b>, <b>--send-keys</b>, and <b>--search-keys</b> will communicate with to receive keys from, send keys to, and search for keys on. The format of the <b>name</b> is a URI: `scheme:[//]keyservername[:port]' The scheme is the type of keyserver: &quot;hkp&quot; for the HTTP (or compatible) keyservers, &quot;ldap&quot; for the LDAP keyservers, or &quot;mailto&quot; for the Graff email keyserver. Note that your particular installation of GnuPG may have other keyserver types available as well. Keyserver schemes are case-insensitive. After the keyserver name, optional keyserver configuration options may be provided. These are the same as the global <b>--keyserver-options</b> from below, but apply only to this particular keyserver. <p>Most keyservers synchronize with each other, so there is generally no need to send keys to more than one server. The keyserver <b>hkp://keys.gnupg.net</b> uses round robin DNS to give a different keyserver each time you use it.</p>  </dd> 
<dt><b>--keyserver-options <b>name=value1 </b></b></dt> 
<dd>This is a space or comma delimited string that gives options for the keyserver. Options can be prefixed with a `no-' to give the opposite meaning. Valid import-options or export-options may be used here as well to apply to importing (<b>--recv-key</b>) or exporting (<b>--send-key</b>) a key from a keyserver. While not all options are available for all keyserver types, some common options are:  </dd>
</dl> 
<dl> 
<dt><b>include-revoked</b></dt> 
<dd>When searching for a key with <b>--search-keys</b>, include keys that are marked on the keyserver as revoked. Note that not all keyservers differentiate between revoked and unrevoked keys, and for such keyservers this option is meaningless. Note also that most keyservers do not have cryptographic verification of key revocations, and so turning this option off may result in skipping keys that are incorrectly marked as revoked.  </dd> 
<dt><b>include-disabled</b></dt> 
<dd>When searching for a key with <b>--search-keys</b>, include keys that are marked on the keyserver as disabled. Note that this option is not used with HKP keyservers.  </dd> 
<dt><b>auto-key-retrieve</b></dt> 
<dd>This option enables the automatic retrieving of keys from a keyserver when verifying signatures made by keys that are not on the local keyring. <p>Note that this option makes a &quot;web bug&quot; like behavior possible. Keyserver operators can see which keys you request, so by sending you a message signed by a brand new key (which you naturally will not have on your local keyring), the operator can tell both your IP address and the time when you verified the signature.</p>  </dd> 
<dt><b>honor-keyserver-url</b></dt> 
<dd>When using <b>--refresh-keys</b>, if the key in question has a preferred keyserver URL, then use that preferred keyserver to refresh the key from. In addition, if auto-key-retrieve is set, and the signature being verified has a preferred keyserver URL, then use that preferred keyserver to fetch the key from. Defaults to yes.  </dd> 
<dt><b>honor-pka-record</b></dt> 
<dd>If auto-key-retrieve is set, and the signature being verified has a PKA record, then use the PKA information to fetch the key. Defaults to yes.  </dd> 
<dt><b>include-subkeys</b></dt> 
<dd>When receiving a key, include subkeys as potential targets. Note that this option is not used with HKP keyservers, as they do not support retrieving keys by subkey id.  </dd> 
<dt><b>use-temp-files</b></dt> 
<dd>On most Unix-like platforms, GnuPG communicates with the keyserver helper program via pipes, which is the most efficient method. This option forces GnuPG to use temporary files to communicate. On some platforms (such as Win32 and RISC OS), this option is always enabled.  </dd> 
<dt><b>keep-temp-files</b></dt> 
<dd>If using `use-temp-files', do not delete the temp files after using them. This option is useful to learn the keyserver communication protocol by reading the temporary files.  </dd> 
<dt><b>verbose</b></dt> 
<dd>Tell the keyserver helper program to be more verbose. This option can be repeated multiple times to increase the verbosity level.  </dd> 
<dt><b>timeout</b></dt> 
<dd>Tell the keyserver helper program how long (in seconds) to try and perform a keyserver action before giving up. Note that performing multiple actions at the same time uses this timeout value per action. For example, when retrieving multiple keys via <b>--recv-keys</b>, the timeout applies separately to each key retrieval, and not to the <b>--recv-keys</b> command as a whole. Defaults to 30 seconds.  </dd> 
<dt><b>http-proxy=<b>value</b></b></dt> 
<dd>Set the proxy to use for HTTP and HKP keyservers. This overrides the &quot;http_proxy&quot; environment variable, if any.   </dd> 
<dt><b>max-cert-size</b></dt> 
<dd>When retrieving a key via DNS CERT, only accept keys up to this size. Defaults to 16384 bytes.  </dd> 
<dt><b>debug</b></dt> 
<dd>Turn on debug output in the keyserver helper program. Note that the details of debug output depends on which keyserver helper program is being used, and in turn, on any libraries that the keyserver helper program uses internally (libcurl, openldap, etc).  </dd> 
<dt><b>check-cert</b></dt> 
<dd>Enable certificate checking if the keyserver presents one (for hkps or ldaps). Defaults to on.  </dd> 
<dt><b>ca-cert-file</b></dt> 
<dd>Provide a certificate store to override the system default. Only necessary if check-cert is enabled, and the keyserver is using a certificate that is not present in a system default certificate list. <p>Note that depending on the SSL library that the keyserver helper is built with, this may actually be a directory or a file.</p>  </dd>
</dl> 
<dl> 
<dt><b>--completes-needed <b>n</b></b></dt> 
<dd>Number of completely trusted users to introduce a new key signer (defaults to 1).  </dd> 
<dt><b>--marginals-needed <b>n</b></b></dt> 
<dd>Number of marginally trusted users to introduce a new key signer (defaults to 3)  </dd> 
<dt><b>--max-cert-depth <b>n</b></b></dt> 
<dd>Maximum depth of a certification chain (default is 5).  </dd> 
<dt><b>--simple-sk-checksum</b></dt> 
<dd>Secret keys are integrity protected by using a SHA-1 checksum. This method is part of the upcoming enhanced OpenPGP specification but GnuPG already uses it as a countermeasure against certain attacks. Old applications don't understand this new format, so this option may be used to switch back to the old behaviour. Using this option bears a security risk. Note that using this option only takes effect when the secret key is encrypted - the simplest way to make this happen is to change the passphrase on the key (even changing it to the same value is acceptable).  </dd> 
<dt><b>--no-sig-cache</b></dt> 
<dd>Do not cache the verification status of key signatures. Caching gives a much better performance in key listings. However, if you suspect that your public keyring is not save against write modifications, you can use this option to disable the caching. It probably does not make sense to disable it because all kind of damage can be done if someone else has write access to your public keyring.  </dd> 
<dt><b>--no-sig-create-check</b></dt> 
<dd>This options is obsolete. It has no function.  </dd> 
<dt><b>--auto-check-trustdb</b></dt> 
 
<dt><b>--no-auto-check-trustdb</b></dt> 
<dd>If GnuPG feels that its information about the Web of Trust has to be updated, it automatically runs the <b>--check-trustdb</b> command internally. This may be a time consuming process. <b>--no-auto-check-trustdb</b> disables this option.  </dd> 
<dt><b>--use-agent</b></dt> 
 
<dt><b>--no-use-agent</b></dt> 
<dd>Try to use the GnuPG-Agent. With this option, GnuPG first tries to connect to the agent before it asks for a passphrase. <b>--no-use-agent</b> disables this option. Note, that the tool <b>gpg-preset-passphrase</b>, which comes with GnuPG-2, cannot be used to preset a passphrase for this version of GnuPG.  </dd> 
<dt><b>--gpg-agent-info</b></dt> 
<dd>Override the value of the environment variable 'GPG_AGENT_INFO'. This is only used when <b>--use-agent</b> has been given. Given that this option is not anymore used by <b>gpg2</b>, it should be avoided if possible.   </dd> 
<dt><b>--lock-once</b></dt> 
<dd>Lock the databases the first time a lock is requested and do not release the lock until the process terminates.  </dd> 
<dt><b>--lock-multiple</b></dt> 
<dd>Release the locks every time a lock is no longer needed. Use this to override a previous <b>--lock-once</b> from a config file.  </dd> 
<dt><b>--lock-never</b></dt> 
<dd>Disable locking entirely. This option should be used only in very special environments, where it can be assured that only one process is accessing those files. A bootable floppy with a stand-alone encryption system will probably use this. Improper usage of this option may lead to data and key corruption.  </dd> 
<dt><b>--exit-on-status-write-error</b></dt> 
<dd>This option will cause write errors on the status FD to immediately terminate the process. That should in fact be the default but it never worked this way and thus we need an option to enable this, so that the change won't break applications which close their end of a status fd connected pipe too early. Using this option along with <b>--enable-progress-filter</b> may be used to cleanly cancel long running gpg operations.  </dd> 
<dt><b>--limit-card-insert-tries <b>n</b></b></dt> 
<dd>With <b>n</b> greater than 0 the number of prompts asking to insert a smartcard gets limited to N-1. Thus with a value of 1 gpg won't at all ask to insert a card if none has been inserted at startup. This option is useful in the configuration file in case an application does not know about the smartcard support and waits ad infinitum for an inserted card.  </dd> 
<dt><b>--no-random-seed-file</b></dt> 
<dd>GnuPG uses a file to store its internal random pool over invocations. This makes random generation faster; however sometimes write operations are not desired. This option can be used to achieve that with the cost of slower random generation.  </dd> 
<dt><b>--no-greeting</b></dt> 
<dd>Suppress the initial copyright message.  </dd> 
<dt><b>--no-secmem-warning</b></dt> 
<dd>Suppress the warning about &quot;using insecure memory&quot;.  </dd> 
<dt><b>--no-permission-warning</b></dt> 
<dd>Suppress the warning about unsafe file and home directory (<b>--homedir</b>) permissions. Note that the permission checks that GnuPG performs are not intended to be authoritative, but rather they simply warn about certain common permission problems. Do not assume that the lack of a warning means that your system is secure. <p>Note that the warning for unsafe <b>--homedir</b> permissions cannot be suppressed in the gpg.conf file, as this would allow an attacker to place an unsafe gpg.conf file in place, and use this file to suppress warnings about itself. The <b>--homedir</b> permissions warning may only be suppressed on the command line.</p>  </dd> 
<dt><b>--no-mdc-warning</b></dt> 
<dd>Suppress the warning about missing MDC integrity protection.  </dd> 
<dt><b>--require-secmem</b></dt> 
 
<dt><b>--no-require-secmem</b></dt> 
<dd>Refuse to run if GnuPG cannot get secure memory. Defaults to no (i.e. run, but give a warning).   </dd> 
<dt><b>--require-cross-certification</b></dt> 
 
<dt><b>--no-require-cross-certification</b></dt> 
<dd>When verifying a signature made from a subkey, ensure that the cross certification &quot;back signature&quot; on the subkey is present and valid. This protects against a subtle attack against subkeys that can sign. Defaults to <b>--require-cross-certification</b> for <b>gpg</b>.  </dd> 
<dt><b>--expert</b></dt> 
 
<dt><b>--no-expert</b></dt> 
<dd>Allow the user to do certain nonsensical or &quot;silly&quot; things like signing an expired or revoked key, or certain potentially incompatible things like generating unusual key types. This also disables certain warning messages about potentially incompatible actions. As the name implies, this option is for experts only. If you don't fully understand the implications of what it allows you to do, leave this off. <b>--no-expert</b> disables this option.  </dd>
</dl>

 <h3>Key related options</h3>
<p> </p>

<dl> 
<dt><b>--recipient <i>name</i></b></dt> 
 
<dt><b>-r</b></dt> 
<dd>Encrypt for user id <i>name</i>. If this option or <b>--hidden-recipient</b> is not specified, GnuPG asks for the user-id unless <b>--default-recipient</b> is given.  </dd> 
<dt><b>--hidden-recipient <i>name</i></b></dt> 
 
<dt><b>-R</b></dt> 
<dd>Encrypt for user ID <i>name</i>, but hide the key ID of this user's key. This option helps to hide the receiver of the message and is a limited countermeasure against traffic analysis. If this option or <b>--recipient</b> is not specified, GnuPG asks for the user ID unless <b>--default-recipient</b> is given.  </dd> 
<dt><b>--encrypt-to <b>name</b></b></dt> 
<dd>Same as <b>--recipient</b> but this one is intended for use in the options file and may be used with your own user-id as an &quot;encrypt-to-self&quot;. These keys are only used when there are other recipients given either by use of <b>--recipient</b> or by the asked user id. No trust checking is performed for these user ids and even disabled keys can be used.  </dd> 
<dt><b>--hidden-encrypt-to <b>name</b></b></dt> 
<dd>Same as <b>--hidden-recipient</b> but this one is intended for use in the options file and may be used with your own user-id as a hidden &quot;encrypt-to-self&quot;. These keys are only used when there are other recipients given either by use of <b>--recipient</b> or by the asked user id. No trust checking is performed for these user ids and even disabled keys can be used.  </dd> 
<dt><b>--no-encrypt-to</b></dt> 
<dd>Disable the use of all <b>--encrypt-to</b> and <b>--hidden-encrypt-to</b> keys.  </dd> 
<dt><b>--group <b>name=value1 </b></b></dt> 
<dd>Sets up a named group, which is similar to aliases in email programs. Any time the group name is a recipient (<b>-r</b> or <b>--recipient</b>), it will be expanded to the values specified. Multiple groups with the same name are automatically merged into a single group. <p>The values are <b>key IDs</b> or fingerprints, but any key description is accepted. Note that a value with spaces in it will be treated as two different values. Note also there is only one level of expansion --- you cannot make an group that points to another group. When used from the command line, it may be necessary to quote the argument to this option to prevent the shell from treating it as multiple arguments.</p>  </dd> 
<dt><b>--ungroup <b>name</b></b></dt> 
<dd>Remove a given entry from the <b>--group</b> list.  </dd> 
<dt><b>--no-groups</b></dt> 
<dd>Remove all entries from the <b>--group</b> list.  </dd> 
<dt><b>--local-user <i>name</i></b></dt> 
 
<dt><b>-u</b></dt> 
<dd>Use <i>name</i> as the key to sign with. Note that this option overrides <b>--default-key</b>.  </dd> 
<dt><b>--try-all-secrets</b></dt> 
<dd>Don't look at the key ID as stored in the message but try all secret keys in turn to find the right decryption key. This option forces the behaviour as used by anonymous recipients (created by using <b>--throw-keyids</b> or <b>--hidden-recipient</b>) and might come handy in case where an encrypted message contains a bogus key ID.   </dd>
</dl>

 <h3>Input and Output</h3>
<p> </p>

<dl> 
<dt><b>--armor</b></dt> 
 
<dt><b>-a</b></dt> 
<dd>Create ASCII armored output. The default is to create the binary OpenPGP format.  </dd> 
<dt><b>--no-armor</b></dt> 
<dd>Assume the input data is not in ASCII armored format.  </dd> 
<dt><b>--output <i>file</i></b></dt> 
 
<dt><b>-o <i>file</i></b></dt> 
<dd>Write output to <i>file</i>.  </dd> 
<dt><b>--max-output <b>n</b></b></dt> 
<dd>This option sets a limit on the number of bytes that will be generated when processing a file. Since OpenPGP supports various levels of compression, it is possible that the plaintext of a given message may be significantly larger than the original OpenPGP message. While GnuPG works properly with such messages, there is often a desire to set a maximum file size that will be generated before processing is forced to stop by the OS limits. Defaults to 0, which means &quot;no limit&quot;.  </dd> 
<dt><b>--import-options <b>parameters</b></b></dt> 
<dd>This is a space or comma delimited string that gives options for importing keys. Options can be prepended with a `no-' to give the opposite meaning. The options are:  </dd>
</dl> 
<dl> 
<dt><b>import-local-sigs</b></dt> 
<dd>Allow importing key signatures marked as &quot;local&quot;. This is not generally useful unless a shared keyring scheme is being used. Defaults to no.  </dd> 
<dt><b>keep-ownertrust</b></dt> 
<dd>Normally possible still existing ownertrust values of a key are cleared if a key is imported. This is in general desirable so that a formerly deleted key does not automatically gain an ownertrust values merely due to import. On the other hand it is sometimes necessary to re-import a trusted set of keys again but keeping already assigned ownertrust values. This can be achieved by using this option.  </dd> 
<dt><b>repair-pks-subkey-bug</b></dt> 
<dd>During import, attempt to repair the damage caused by the PKS keyserver bug (pre version 0.9.6) that mangles keys with multiple subkeys. Note that this cannot completely repair the damaged key as some crucial data is removed by the keyserver, but it does at least give you back one subkey. Defaults to no for regular <b>--import</b> and to yes for keyserver <b>--recv-keys</b>.  </dd> 
<dt><b>merge-only</b></dt> 
<dd>During import, allow key updates to existing keys, but do not allow any new keys to be imported. Defaults to no.  </dd> 
<dt><b>import-clean</b></dt> 
<dd>After import, compact (remove all signatures except the self-signature) any user IDs from the new key that are not usable. Then, remove any signatures from the new key that are not usable. This includes signatures that were issued by keys that are not present on the keyring. This option is the same as running the <b>--edit-key</b> command &quot;clean&quot; after import. Defaults to no.  </dd> 
<dt><b>import-minimal</b></dt> 
<dd>Import the smallest key possible. This removes all signatures except the most recent self-signature on each user ID. This option is the same as running the <b>--edit-key</b> command &quot;minimize&quot; after import. Defaults to no.</dd>
</dl> 
<dl> 
<dt><b>--export-options <b>parameters</b></b></dt> 
<dd>This is a space or comma delimited string that gives options for exporting keys. Options can be prepended with a `no-' to give the opposite meaning. The options are:  </dd>
</dl> 
<dl> 
<dt><b>export-local-sigs</b></dt> 
<dd>Allow exporting key signatures marked as &quot;local&quot;. This is not generally useful unless a shared keyring scheme is being used. Defaults to no.  </dd> 
<dt><b>export-attributes</b></dt> 
<dd>Include attribute user IDs (photo IDs) while exporting. This is useful to export keys if they are going to be used by an OpenPGP program that does not accept attribute user IDs. Defaults to yes.  </dd> 
<dt><b>export-sensitive-revkeys</b></dt> 
<dd>Include designated revoker information that was marked as &quot;sensitive&quot;. Defaults to no.  </dd> 
<dt><b>export-reset-subkey-passwd</b></dt> 
<dd>When using the <b>--export-secret-subkeys</b> command, this option resets the passphrases for all exported subkeys to empty. This is useful when the exported subkey is to be used on an unattended machine where a passphrase doesn't necessarily make sense. Defaults to no.  </dd> 
<dt><b>export-clean</b></dt> 
<dd>Compact (remove all signatures from) user IDs on the key being exported if the user IDs are not usable. Also, do not export any signatures that are not usable. This includes signatures that were issued by keys that are not present on the keyring. This option is the same as running the <b>--edit-key</b> command &quot;clean&quot; before export except that the local copy of the key is not modified. Defaults to no.  </dd> 
<dt><b>export-minimal</b></dt> 
<dd>Export the smallest key possible. This removes all signatures except the most recent self-signature on each user ID. This option is the same as running the <b>--edit-key</b> command &quot;minimize&quot; before export except that the local copy of the key is not modified. Defaults to no.</dd>
</dl> 
<dl> 
<dt><b>--with-colons</b></dt> 
<dd>Print key listings delimited by colons. Note that the output will be encoded in UTF-8 regardless of any <b>--display-charset</b> setting. This format is useful when GnuPG is called from scripts and other programs as it is easily machine parsed. The details of this format are documented in the file ‘<i>doc/DETAILS</i>’, which is included in the GnuPG source distribution.  </dd> 
<dt><b>--fixed-list-mode</b></dt> 
<dd>Do not merge primary user ID and primary key in <b>--with-colon</b> listing mode and print all timestamps as seconds since 1970-01-01.  </dd> 
<dt><b>--with-fingerprint</b></dt> 
<dd>Same as the command <b>--fingerprint</b> but changes only the format of the output and may be used together with another command.  </dd>
</dl>

 <h3>OpenPGP protocol specific options.</h3>
<p> </p>

<dl> 
<dt><b>-t, --textmode</b></dt> 
 
<dt><b>--no-textmode</b></dt> 
<dd>Treat input files as text and store them in the OpenPGP canonical text form with standard &quot;CRLF&quot; line endings. This also sets the necessary flags to inform the recipient that the encrypted or signed data is text and may need its line endings converted back to whatever the local system uses. This option is useful when communicating between two platforms that have different line ending conventions (UNIX-like to Mac, Mac to Windows, etc). <b>--no-textmode</b> disables this option, and is the default. <p>If <b>-t</b> (but not <b>--textmode</b>) is used together with armoring and signing, this enables clearsigned messages. This kludge is needed for command-line compatibility with command-line versions of PGP; normally you would use <b>--sign</b> or <b>--clearsign</b> to select the type of the signature.</p>  </dd> 
<dt><b>--force-v3-sigs</b></dt> 
 
<dt><b>--no-force-v3-sigs</b></dt> 
<dd>OpenPGP states that an implementation should generate v4 signatures but PGP versions 5 through 7 only recognize v4 signatures on key material. This option forces v3 signatures for signatures on data. Note that this option implies <b>--no-ask-sig-expire</b>, and unsets <b>--sig-policy-url</b>, <b>--sig-notation</b>, and <b>--sig-keyserver-url</b>, as these features cannot be used with v3 signatures. <b>--no-force-v3-sigs</b> disables this option. Defaults to no.  </dd> 
<dt><b>--force-v4-certs</b></dt> 
 
<dt><b>--no-force-v4-certs</b></dt> 
<dd>Always use v4 key signatures even on v3 keys. This option also changes the default hash algorithm for v3 RSA keys from MD5 to SHA-1. <b>--no-force-v4-certs</b> disables this option.  </dd> 
<dt><b>--force-mdc</b></dt> 
<dd>Force the use of encryption with a modification detection code. This is always used with the newer ciphers (those with a blocksize greater than 64 bits), or if all of the recipient keys indicate MDC support in their feature flags.  </dd> 
<dt><b>--disable-mdc</b></dt> 
<dd>Disable the use of the modification detection code. Note that by using this option, the encrypted message becomes vulnerable to a message modification attack.  </dd> 
<dt><b>--personal-cipher-preferences <b>string</b></b></dt> 
<dd>Set the list of personal cipher preferences to <b>string</b>. Use <b>gpg --version</b> to get a list of available algorithms, and use <b>none</b> to set no preference at all. This allows the user to safely override the algorithm chosen by the recipient key preferences, as GPG will only select an algorithm that is usable by all recipients. The most highly ranked cipher in this list is also used for the <b>--symmetric</b> encryption command.  </dd> 
<dt><b>--personal-digest-preferences <b>string</b></b></dt> 
<dd>Set the list of personal digest preferences to <b>string</b>. Use <b>gpg --version</b> to get a list of available algorithms, and use <b>none</b> to set no preference at all. This allows the user to safely override the algorithm chosen by the recipient key preferences, as GPG will only select an algorithm that is usable by all recipients. The most highly ranked digest algorithm in this list is also used when signing without encryption (e.g. <b>--clearsign</b> or <b>--sign</b>).  </dd> 
<dt><b>--personal-compress-preferences <b>string</b></b></dt> 
<dd>Set the list of personal compression preferences to <b>string</b>. Use <b>gpg --version</b> to get a list of available algorithms, and use <b>none</b> to set no preference at all. This allows the user to safely override the algorithm chosen by the recipient key preferences, as GPG will only select an algorithm that is usable by all recipients. The most highly ranked compression algorithm in this list is also used when there are no recipient keys to consider (e.g. <b>--symmetric</b>).  </dd> 
<dt><b>--s2k-cipher-algo <b>name</b></b></dt> 
<dd>Use <b>name</b> as the cipher algorithm used to protect secret keys. The default cipher is AES128. This cipher is also used for conventional encryption if <b>--personal-cipher-preferences</b> and <b>--cipher-algo</b> is not given.  </dd> 
<dt><b>--s2k-digest-algo <b>name</b></b></dt> 
<dd>Use <b>name</b> as the digest algorithm used to mangle the passphrases. The default algorithm is SHA-1.  </dd> 
<dt><b>--s2k-mode <b>n</b></b></dt> 
<dd>Selects how passphrases are mangled. If <b>n</b> is 0 a plain passphrase (which is not recommended) will be used, a 1 adds a salt to the passphrase and a 3 (the default) iterates the whole process a number of times (see --s2k-count). Unless <b>--rfc1991</b> is used, this mode is also used for conventional encryption.  </dd> 
<dt><b>--s2k-count <b>n</b></b></dt> 
<dd>Specify how many times the passphrase mangling is repeated. This value may range between 1024 and 65011712 inclusive. The default is inquired from gpg-agent. Note that not all values in the 1024-65011712 range are legal and if an illegal value is selected, GnuPG will round up to the nearest legal value. This option is only meaningful if <b>--s2k-mode</b> is 3.   </dd>
</dl>

 <h3>Compliance options</h3>
<p> </p>
<p>These options control what GnuPG is compliant to. Only one of these options may be active at a time. Note that the default setting of this is nearly always the correct one. See the INTEROPERABILITY WITH OTHER OPENPGP PROGRAMS section below before using one of these options.</p>

<dl> 
<dt><b>--gnupg</b></dt> 
<dd>Use standard GnuPG behavior. This is essentially OpenPGP behavior (see <b>--openpgp</b>), but with some additional workarounds for common compatibility problems in different versions of PGP. This is the default option, so it is not generally needed, but it may be useful to override a different compliance option in the gpg.conf file.  </dd> 
<dt><b>--openpgp</b></dt> 
<dd>Reset all packet, cipher and digest options to strict OpenPGP behavior. Use this option to reset all previous options like <b>--s2k-*</b>, <b>--cipher-algo</b>, <b>--digest-algo</b> and <b>--compress-algo</b> to OpenPGP compliant values. All PGP workarounds are disabled.  </dd> 
<dt><b>--rfc4880</b></dt> 
<dd>Reset all packet, cipher and digest options to strict RFC-4880 behavior. Note that this is currently the same thing as <b>--openpgp</b>.  </dd> 
<dt><b>--rfc2440</b></dt> 
<dd>Reset all packet, cipher and digest options to strict RFC-2440 behavior.  </dd> 
<dt><b>--rfc1991</b></dt> 
<dd>Try to be more RFC-1991 (PGP 2.x) compliant. This option is deprecated will be removed in GnuPG 2.1.  </dd> 
<dt><b>--pgp2</b></dt> 
<dd>Set up all options to be as PGP 2.x compliant as possible, and warn if an action is taken (e.g. encrypting to a non-RSA key) that will create a message that PGP 2.x will not be able to handle. Note that `PGP 2.x' here means `MIT PGP 2.6.2'. There are other versions of PGP 2.x available, but the MIT release is a good common baseline. <p>This option implies <b>--rfc1991 --disable-mdc --no-force-v4-certs</b> <br/> <b> --escape-from-lines --force-v3-sigs --allow-weak-digest-algos</b> <br/> <b> --cipher-algo IDEA --digest-algo MD5 --compress-algo ZIP</b>. It also disables <b>--textmode</b> when encrypting.</p> <p>This option is deprecated will be removed in GnuPG 2.1. The reason for dropping PGP-2 support is that the PGP 2 format is not anymore considered safe (for example due to the use of the broken MD5 algorithm). Note that the decryption of PGP-2 created messages will continue to work.</p>  </dd> 
<dt><b>--pgp6</b></dt> 
<dd>Set up all options to be as PGP 6 compliant as possible. This restricts you to the ciphers IDEA (if the IDEA plugin is installed), 3DES, and CAST5, the hashes MD5, SHA1 and RIPEMD160, and the compression algorithms none and ZIP. This also disables --throw-keyids, and making signatures with signing subkeys as PGP 6 does not understand signatures made by signing subkeys. <p>This option implies <b>--disable-mdc --escape-from-lines</b> <b>--force-v3-sigs</b>.</p>  </dd> 
<dt><b>--pgp7</b></dt> 
<dd>Set up all options to be as PGP 7 compliant as possible. This is identical to <b>--pgp6</b> except that MDCs are not disabled, and the list of allowable ciphers is expanded to add AES128, AES192, AES256, and TWOFISH.  </dd> 
<dt><b>--pgp8</b></dt> 
<dd>Set up all options to be as PGP 8 compliant as possible. PGP 8 is a lot closer to the OpenPGP standard than previous versions of PGP, so all this does is disable <b>--throw-keyids</b> and set <b>--escape-from-lines</b>. All algorithms are allowed except for the SHA224, SHA384, and SHA512 digests.  </dd>
</dl>

 <h3>Doing things one usually doesn't want to do.</h3>
<p> </p>

<dl> 
<dt><b>-n</b></dt> 
 
<dt><b>--dry-run</b></dt> 
<dd>Don't make any changes (this is not completely implemented).  </dd> 
<dt><b>--list-only</b></dt> 
<dd>Changes the behaviour of some commands. This is like <b>--dry-run</b> but different in some cases. The semantic of this command may be extended in the future. Currently it only skips the actual decryption pass and therefore enables a fast listing of the encryption keys.  </dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--interactive</b></dt> 
<dd>Prompt before overwriting any files.  </dd> 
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
<dd>Set debugging flags. All flags are or-ed and <i>flags</i> may be given in C syntax (e.g. 0x0042).  </dd> 
<dt><b>--debug-all</b></dt> 
<dd>Set all useful debugging flags.  </dd> 
<dt><b>--debug-ccid-driver</b></dt> 
<dd>Enable debug output from the included CCID driver for smartcards. Note that this option is only available on some system.  </dd> 
<dt><b>--enable-progress-filter</b></dt> 
<dd>Enable certain PROGRESS status outputs. This option allows frontends to display a progress indicator while gpg is processing larger files. There is a slight performance overhead using it.  </dd> 
<dt><b>--status-fd <b>n</b></b></dt> 
<dd>Write special status strings to the file descriptor <b>n</b>. See the file DETAILS in the documentation for a listing of them.  </dd> 
<dt><b>--status-file <b>file</b></b></dt> 
<dd>Same as <b>--status-fd</b>, except the status data is written to file <b>file</b>.  </dd> 
<dt><b>--logger-fd <b>n</b></b></dt> 
<dd>Write log output to file descriptor <b>n</b> and not to STDERR.  </dd> 
<dt><b>--log-file <b>file</b></b></dt> 
 
<dt><b>--logger-file <b>file</b></b></dt> 
<dd>Same as <b>--logger-fd</b>, except the logger data is written to file <b>file</b>. Note that <b>--log-file</b> is only implemented for GnuPG-2.  </dd> 
<dt><b>--attribute-fd <b>n</b></b></dt> 
<dd>Write attribute subpackets to the file descriptor <b>n</b>. This is most useful for use with <b>--status-fd</b>, since the status messages are needed to separate out the various subpackets from the stream delivered to the file descriptor.  </dd> 
<dt><b>--attribute-file <b>file</b></b></dt> 
<dd>Same as <b>--attribute-fd</b>, except the attribute data is written to file <b>file</b>.  </dd> 
<dt><b>--comment <b>string</b></b></dt> 
 
<dt><b>--no-comments</b></dt> 
<dd>Use <b>string</b> as a comment string in clear text signatures and ASCII armored messages or keys (see <b>--armor</b>). The default behavior is not to use a comment string. <b>--comment</b> may be repeated multiple times to get multiple comment strings. <b>--no-comments</b> removes all comments. It is a good idea to keep the length of a single comment below 60 characters to avoid problems with mail programs wrapping such lines. Note that comment lines, like all other header lines, are not protected by the signature.  </dd> 
<dt><b>--emit-version</b></dt> 
 
<dt><b>--no-emit-version</b></dt> 
<dd>Force inclusion of the version string in ASCII armored output. If given once only the name of the program and the major number is emitted, given twice the minor is also emitted, given triple the micro is added, and given quad an operating system identification is also emitted. <b>--no-emit-version</b> (default) disables the version line.  </dd> 
<dt><b>--sig-notation <b>name=value</b></b></dt> 
 
<dt><b>--cert-notation <b>name=value</b></b></dt> 
 
<dt><b>-N, --set-notation <b>name=value</b></b></dt> 
<dd>Put the name value pair into the signature as notation data. <b>name</b> must consist only of printable characters or spaces, and must contain a '@' character in the form keyname@domain.example.com (substituting the appropriate keyname and domain name, of course). This is to help prevent pollution of the IETF reserved notation namespace. The <b>--expert</b> flag overrides the '@' check. <b>value</b> may be any printable string; it will be encoded in UTF8, so you should check that your <b>--display-charset</b> is set correctly. If you prefix <b>name</b> with an exclamation mark (!), the notation data will be flagged as critical (rfc4880:5.2.3.16). <b>--sig-notation</b> sets a notation for data signatures. <b>--cert-notation</b> sets a notation for key signatures (certifications). <b>--set-notation</b> sets both. <p>There are special codes that may be used in notation names. &quot;%k&quot; will be expanded into the key ID of the key being signed, &quot;%K&quot; into the long key ID of the key being signed, &quot;%f&quot; into the fingerprint of the key being signed, &quot;%s&quot; into the key ID of the key making the signature, &quot;%S&quot; into the long key ID of the key making the signature, &quot;%g&quot; into the fingerprint of the key making the signature (which might be a subkey), &quot;%p&quot; into the fingerprint of the primary key of the key making the signature, &quot;%c&quot; into the signature count from the OpenPGP smartcard, and &quot;%%&quot; results in a single &quot;%&quot;. %k, %K, and %f are only meaningful when making a key signature (certification), and %c is only meaningful when using the OpenPGP smartcard.</p>  </dd> 
<dt><b>--sig-policy-url <b>string</b></b></dt> 
 
<dt><b>--cert-policy-url <b>string</b></b></dt> 
 
<dt><b>--set-policy-url <b>string</b></b></dt> 
<dd>Use <b>string</b> as a Policy URL for signatures (rfc4880:5.2.3.20). If you prefix it with an exclamation mark (!), the policy URL packet will be flagged as critical. <b>--sig-policy-url</b> sets a policy url for data signatures. <b>--cert-policy-url</b> sets a policy url for key signatures (certifications). <b>--set-policy-url</b> sets both. <p>The same %-expandos used for notation data are available here as well.</p>  </dd> 
<dt><b>--sig-keyserver-url <b>string</b></b></dt> 
<dd>Use <b>string</b> as a preferred keyserver URL for data signatures. If you prefix it with an exclamation mark (!), the keyserver URL packet will be flagged as critical. <p>The same %-expandos used for notation data are available here as well.</p>  </dd> 
<dt><b>--set-filename <b>string</b></b></dt> 
<dd>Use <b>string</b> as the filename which is stored inside messages. This overrides the default, which is to use the actual filename of the file being encrypted.  </dd> 
<dt><b>--for-your-eyes-only</b></dt> 
 
<dt><b>--no-for-your-eyes-only</b></dt> 
<dd>Set the `for your eyes only' flag in the message. This causes GnuPG to refuse to save the file unless the <b>--output</b> option is given, and PGP to use a &quot;secure viewer&quot; with a claimed Tempest-resistant font to display the message. This option overrides <b>--set-filename</b>. <b>--no-for-your-eyes-only</b> disables this option.  </dd> 
<dt><b>--use-embedded-filename</b></dt> 
 
<dt><b>--no-use-embedded-filename</b></dt> 
<dd>Try to create a file with a name as embedded in the data. This can be a dangerous option as it enables overwriting files. Defaults to no.  </dd> 
<dt><b>--cipher-algo <b>name</b></b></dt> 
<dd>Use <b>name</b> as cipher algorithm. Running the program with the command <b>--version</b> yields a list of supported algorithms. If this is not used the cipher algorithm is selected from the preferences stored with the key. In general, you do not want to use this option as it allows you to violate the OpenPGP standard. <b>--personal-cipher-preferences</b> is the safe way to accomplish the same thing.  </dd> 
<dt><b>--digest-algo <b>name</b></b></dt> 
<dd>Use <b>name</b> as the message digest algorithm. Running the program with the command <b>--version</b> yields a list of supported algorithms. In general, you do not want to use this option as it allows you to violate the OpenPGP standard. <b>--personal-digest-preferences</b> is the safe way to accomplish the same thing.  </dd> 
<dt><b>--compress-algo <b>name</b></b></dt> 
<dd>Use compression algorithm <b>name</b>. &quot;zlib&quot; is RFC-1950 ZLIB compression. &quot;zip&quot; is RFC-1951 ZIP compression which is used by PGP. &quot;bzip2&quot; is a more modern compression scheme that can compress some things better than zip or zlib, but at the cost of more memory used during compression and decompression. &quot;uncompressed&quot; or &quot;none&quot; disables compression. If this option is not used, the default behavior is to examine the recipient key preferences to see which algorithms the recipient supports. If all else fails, ZIP is used for maximum compatibility. <p>ZLIB may give better compression results than ZIP, as the compression window size is not limited to 8k. BZIP2 may give even better compression results than that, but will use a significantly larger amount of memory while compressing and decompressing. This may be significant in low memory situations. Note, however, that PGP (all versions) only supports ZIP compression. Using any algorithm other than ZIP or &quot;none&quot; will make the message unreadable with PGP. In general, you do not want to use this option as it allows you to violate the OpenPGP standard. <b>--personal-compress-preferences</b> is the safe way to accomplish the same thing.</p>  </dd> 
<dt><b>--cert-digest-algo <b>name</b></b></dt> 
<dd>Use <b>name</b> as the message digest algorithm used when signing a key. Running the program with the command <b>--version</b> yields a list of supported algorithms. Be aware that if you choose an algorithm that GnuPG supports but other OpenPGP implementations do not, then some users will not be able to use the key signatures you make, or quite possibly your entire key.  </dd> 
<dt><b>--disable-cipher-algo <b>name</b></b></dt> 
<dd>Never allow the use of <b>name</b> as cipher algorithm. The given name will not be checked so that a later loaded algorithm will still get disabled.  </dd> 
<dt><b>--disable-pubkey-algo <b>name</b></b></dt> 
<dd>Never allow the use of <b>name</b> as public key algorithm. The given name will not be checked so that a later loaded algorithm will still get disabled.  </dd> 
<dt><b>--throw-keyids</b></dt> 
 
<dt><b>--no-throw-keyids</b></dt> 
<dd>Do not put the recipient key IDs into encrypted messages. This helps to hide the receivers of the message and is a limited countermeasure against traffic analysis. ([Using a little social engineering anyone who is able to decrypt the message can check whether one of the other recipients is the one he suspects.]) On the receiving side, it may slow down the decryption process because all available secret keys must be tried. <b>--no-throw-keyids</b> disables this option. This option is essentially the same as using <b>--hidden-recipient</b> for all recipients.  </dd> 
<dt><b>--not-dash-escaped</b></dt> 
<dd>This option changes the behavior of cleartext signatures so that they can be used for patch files. You should not send such an armored file via email because all spaces and line endings are hashed too. You can not use this option for data which has 5 dashes at the beginning of a line, patch files don't have this. A special armor header line tells GnuPG about this cleartext signature option.  </dd> 
<dt><b>--escape-from-lines</b></dt> 
 
<dt><b>--no-escape-from-lines</b></dt> 
<dd>Because some mailers change lines starting with &quot;From &quot; to &quot;&gt;From &quot; it is good to handle such lines in a special way when creating cleartext signatures to prevent the mail system from breaking the signature. Note that all other PGP versions do it this way too. Enabled by default. <b>--no-escape-from-lines</b> disables this option.  </dd> 
<dt><b>--passphrase-repeat <b>n</b></b></dt> 
<dd>Specify how many times <b>gpg</b> will request a new passphrase be repeated. This is useful for helping memorize a passphrase. Defaults to 1 repetition.  </dd> 
<dt><b>--passphrase-fd <b>n</b></b></dt> 
<dd>Read the passphrase from file descriptor <b>n</b>. Only the first line will be read from file descriptor <b>n</b>. If you use 0 for <b>n</b>, the passphrase will be read from STDIN. This can only be used if only one passphrase is supplied.  </dd> 
<dt><b>--passphrase-file <b>file</b></b></dt> 
<dd>Read the passphrase from file <b>file</b>. Only the first line will be read from file <b>file</b>. This can only be used if only one passphrase is supplied. Obviously, a passphrase stored in a file is of questionable security if other users can read this file. Don't use this option if you can avoid it.  </dd> 
<dt><b>--passphrase <b>string</b></b></dt> 
<dd>Use <b>string</b> as the passphrase. This can only be used if only one passphrase is supplied. Obviously, this is of very questionable security on a multi-user system. Don't use this option if you can avoid it.  </dd> 
<dt><b>--command-fd <b>n</b></b></dt> 
<dd>This is a replacement for the deprecated shared-memory IPC mode. If this option is enabled, user input on questions is not expected from the TTY but from the given file descriptor. It should be used together with <b>--status-fd</b>. See the file doc/DETAILS in the source distribution for details on how to use it.  </dd> 
<dt><b>--command-file <b>file</b></b></dt> 
<dd>Same as <b>--command-fd</b>, except the commands are read out of file <b>file</b>  </dd> 
<dt><b>--allow-non-selfsigned-uid</b></dt> 
 
<dt><b>--no-allow-non-selfsigned-uid</b></dt> 
<dd>Allow the import and use of keys with user IDs which are not self-signed. This is not recommended, as a non self-signed user ID is trivial to forge. <b>--no-allow-non-selfsigned-uid</b> disables.  </dd> 
<dt><b>--allow-freeform-uid</b></dt> 
<dd>Disable all checks on the form of the user ID while generating a new one. This option should only be used in very special environments as it does not ensure the de-facto standard format of user IDs.  </dd> 
<dt><b>--ignore-time-conflict</b></dt> 
<dd>GnuPG normally checks that the timestamps associated with keys and signatures have plausible values. However, sometimes a signature seems to be older than the key due to clock problems. This option makes these checks just a warning. See also <b>--ignore-valid-from</b> for timestamp issues on subkeys.  </dd> 
<dt><b>--ignore-valid-from</b></dt> 
<dd>GnuPG normally does not select and use subkeys created in the future. This option allows the use of such keys and thus exhibits the pre-1.0.7 behaviour. You should not use this option unless there is some clock problem. See also <b>--ignore-time-conflict</b> for timestamp issues with signatures.  </dd> 
<dt><b>--ignore-crc-error</b></dt> 
<dd>The ASCII armor used by OpenPGP is protected by a CRC checksum against transmission errors. Occasionally the CRC gets mangled somewhere on the transmission channel but the actual content (which is protected by the OpenPGP protocol anyway) is still okay. This option allows GnuPG to ignore CRC errors.  </dd> 
<dt><b>--ignore-mdc-error</b></dt> 
<dd>This option changes a MDC integrity protection failure into a warning. This can be useful if a message is partially corrupt, but it is necessary to get as much data as possible out of the corrupt message. However, be aware that a MDC protection failure may also mean that the message was tampered with intentionally by an attacker.  </dd> 
<dt><b>--allow-weak-digest-algos</b></dt> 
<dd>Signatures made with known-weak digest algorithms are normally rejected with an ``invalid digest algorithm'' message. This option allows the verification of signatures made with such weak algorithms. MD5 is the only digest algorithm considered weak by default. See also <b>--weak-digest</b> to reject other digest algorithms.  </dd> 
<dt><b>--weak-digest <b>name</b></b></dt> 
<dd>Treat the specified digest algorithm as weak. Signatures made over weak digests algorithms are normally rejected. This option can be supplied multiple times if multiple algorithms should be considered weak. See also <b>--allow-weak-digest-algos</b> to disable rejection of weak digests. MD5 is always considered weak, and does not need to be listed explicitly.   </dd> 
<dt><b>--no-default-keyring</b></dt> 
<dd>Do not add the default keyrings to the list of keyrings. Note that GnuPG will not operate without any keyrings, so if you use this option and do not provide alternate keyrings via <b>--keyring</b> or <b>--secret-keyring</b>, then GnuPG will still use the default public or secret keyrings.  </dd> 
<dt><b>--skip-verify</b></dt> 
<dd>Skip the signature verification step. This may be used to make the decryption faster if the signature verification is not needed.  </dd> 
<dt><b>--with-key-data</b></dt> 
<dd>Print key listings delimited by colons (like <b>--with-colons</b>) and print the public key data.  </dd> 
<dt><b>--fast-list-mode</b></dt> 
<dd>Changes the output of the list commands to work faster; this is achieved by leaving some parts empty. Some applications don't need the user ID and the trust information given in the listings. By using this options they can get a faster listing. The exact behaviour of this option may change in future versions. If you are missing some information, don't use this option.  </dd> 
<dt><b>--no-literal</b></dt> 
<dd>This is not for normal use. Use the source to see for what it might be useful.  </dd> 
<dt><b>--set-filesize</b></dt> 
<dd>This is not for normal use. Use the source to see for what it might be useful.  </dd> 
<dt><b>--show-session-key</b></dt> 
<dd>Display the session key used for one message. See <b>--override-session-key</b> for the counterpart of this option. <p>We think that Key Escrow is a Bad Thing; however the user should have the freedom to decide whether to go to prison or to reveal the content of one specific message without compromising all messages ever encrypted for one secret key. DON'T USE IT UNLESS YOU ARE REALLY FORCED TO DO SO.</p>  </dd> 
<dt><b>--override-session-key <b>string</b></b></dt> 
<dd>Don't use the public key but the session key <b>string</b>. The format of this string is the same as the one printed by <b>--show-session-key</b>. This option is normally not used but comes handy in case someone forces you to reveal the content of an encrypted message; using this option you can do this without handing out the secret key.  </dd> 
<dt><b>--ask-sig-expire</b></dt> 
 
<dt><b>--no-ask-sig-expire</b></dt> 
<dd>When making a data signature, prompt for an expiration time. If this option is not specified, the expiration time set via <b>--default-sig-expire</b> is used. <b>--no-ask-sig-expire</b> disables this option.  </dd> 
<dt><b>--default-sig-expire</b></dt> 
<dd>The default expiration time to use for signature expiration. Valid values are &quot;0&quot; for no expiration, a number followed by the letter d (for days), w (for weeks), m (for months), or y (for years) (for example &quot;2m&quot; for two months, or &quot;5y&quot; for five years), or an absolute date in the form YYYY-MM-DD. Defaults to &quot;0&quot;.  </dd> 
<dt><b>--ask-cert-expire</b></dt> 
 
<dt><b>--no-ask-cert-expire</b></dt> 
<dd>When making a key signature, prompt for an expiration time. If this option is not specified, the expiration time set via <b>--default-cert-expire</b> is used. <b>--no-ask-cert-expire</b> disables this option.  </dd> 
<dt><b>--default-cert-expire</b></dt> 
<dd>The default expiration time to use for key signature expiration. Valid values are &quot;0&quot; for no expiration, a number followed by the letter d (for days), w (for weeks), m (for months), or y (for years) (for example &quot;2m&quot; for two months, or &quot;5y&quot; for five years), or an absolute date in the form YYYY-MM-DD. Defaults to &quot;0&quot;.  </dd> 
<dt><b>--allow-secret-key-import</b></dt> 
<dd>This is an obsolete option and is not used anywhere.  </dd> 
<dt><b>--allow-multiple-messages</b></dt> 
 
<dt><b>--no-allow-multiple-messages</b></dt> 
<dd>Allow processing of multiple OpenPGP messages contained in a single file or stream. Some programs that call GPG are not prepared to deal with multiple messages being processed together, so this option defaults to no. Note that versions of GPG prior to 1.4.7 always allowed multiple messages. <p>Warning: Do not use this option unless you need it as a temporary workaround!</p>   </dd> 
<dt><b>--enable-special-filenames</b></dt> 
<dd>This options enables a mode in which filenames of the form ‘<i>-&amp;n</i>’, where n is a non-negative decimal number, refer to the file descriptor n and not to a file with that name.  </dd> 
<dt><b>--no-expensive-trust-checks</b></dt> 
<dd>Experimental use only.  </dd> 
<dt><b>--preserve-permissions</b></dt> 
<dd>Don't change the permissions of a secret keyring back to user read/write only. Use this option only if you really know what you are doing.  </dd> 
<dt><b>--default-preference-list <b>string</b></b></dt> 
<dd>Set the list of default preferences to <b>string</b>. This preference list is used for new keys and becomes the default for &quot;setpref&quot; in the edit menu.  </dd> 
<dt><b>--default-keyserver-url <b>name</b></b></dt> 
<dd>Set the default keyserver URL to <b>name</b>. This keyserver will be used as the keyserver URL when writing a new self-signature on a key, which includes key generation and changing preferences.  </dd> 
<dt><b>--list-config</b></dt> 
<dd>Display various internal configuration parameters of GnuPG. This option is intended for external programs that call GnuPG to perform tasks, and is thus not generally useful. See the file ‘<i>doc/DETAILS</i>’ in the source distribution for the details of which configuration items may be listed. <b>--list-config</b> is only usable with <b>--with-colons</b> set.  </dd> 
<dt><b>--gpgconf-list</b></dt> 
<dd>This command is similar to <b>--list-config</b> but in general only internally used by the <b>gpgconf</b> tool.  </dd> 
<dt><b>--gpgconf-test</b></dt> 
<dd>This is more or less dummy action. However it parses the configuration file and returns with failure if the configuration file would prevent <b>gpg</b> from startup. Thus it may be used to run a syntax check on the configuration file.  </dd>
</dl>

 <h3>Deprecated options</h3>
<p> </p>

<dl> 
<dt><b>--load-extension <b>name</b></b></dt> 
<dd>Load an extension module. If <b>name</b> does not contain a slash it is searched for in the directory configured when GnuPG was built (generally &quot;/usr/local/lib/gnupg&quot;). Extensions are not generally useful anymore, and the use of this option is deprecated.  </dd> 
<dt><b>--show-photos</b></dt> 
 
<dt><b>--no-show-photos</b></dt> 
<dd>Causes <b>--list-keys</b>, <b>--list-sigs</b>, <b>--list-public-keys</b>, <b>--list-secret-keys</b>, and verifying a signature to also display the photo ID attached to the key, if any. See also <b>--photo-viewer</b>. These options are deprecated. Use <b>--list-options [no-]show-photos</b> and/or <b>--verify-options</b> <b>[no-]show-photos</b> instead.  </dd> 
<dt><b>--show-keyring</b></dt> 
<dd>Display the keyring name at the head of key listings to show which keyring a given key resides on. This option is deprecated: use <b>--list-options [no-]show-keyring</b> instead.  </dd> 
<dt><b>--ctapi-driver <b>file</b></b></dt> 
<dd>Use <b>file</b> to access the smartcard reader. The current default is `libtowitoko.so'. Note that the use of this interface is deprecated; it may be removed in future releases.  </dd> 
<dt><b>--always-trust</b></dt> 
<dd>Identical to <b>--trust-model always</b>. This option is deprecated.  </dd> 
<dt><b>--show-notation</b></dt> 
 
<dt><b>--no-show-notation</b></dt> 
<dd>Show signature notations in the <b>--list-sigs</b> or <b>--check-sigs</b> listings as well as when verifying a signature with a notation in it. These options are deprecated. Use <b>--list-options [no-]show-notation</b> and/or <b>--verify-options [no-]show-notation</b> instead.  </dd> 
<dt><b>--show-policy-url</b></dt> 
 
<dt><b>--no-show-policy-url</b></dt> 
<dd>Show policy URLs in the <b>--list-sigs</b> or <b>--check-sigs</b> listings as well as when verifying a signature with a policy URL in it. These options are deprecated. Use <b>--list-options</b> <b>[no-]show-policy-url</b> and/or <b>--verify-options</b> <b>[no-]show-policy-url</b> instead.   </dd>
</dl>

 <h2>EXAMPLES</h2>
<dl> 
<dt><b>gpg -se -r <b>Bob</b> <b>file</b></b></dt> 
<dd>sign and encrypt for user Bob  </dd> 
<dt><b>gpg --clearsign <b>file</b></b></dt> 
<dd>make a clear text signature  </dd> 
<dt><b>gpg -sb <b>file</b></b></dt> 
<dd>make a detached signature  </dd> 
<dt><b>gpg -u 0x12345678 -sb <b>file</b></b></dt> 
<dd>make a detached signature with the key 0x12345678  </dd> 
<dt><b>gpg --list-keys <b>user_ID</b></b></dt> 
<dd>show keys  </dd> 
<dt><b>gpg --fingerprint <b>user_ID</b></b></dt> 
<dd>show fingerprint  </dd> 
<dt><b>gpg --verify <b>pgpfile</b></b></dt> 
 
<dt><b>gpg --verify <b>sigfile</b></b></dt> 
<dd>Verify the signature of the file but do not output the data. The second form is used for detached signatures, where <b>sigfile</b> is the detached signature (either ASCII armored or binary) and are the signed data; if this is not given, the name of the file holding the signed data is constructed by cutting off the extension (&quot;.asc&quot; or &quot;.sig&quot;) of <b>sigfile</b> or by asking the user for the filename.</dd>
</dl>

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
<dt><b>By word match.</b></dt> 
<dd>All words must match exactly (not case sensitive) but can appear in any order in the user ID or a subjects name. Words are any sequences of letters, digits, the underscore and all characters with bit 7 set.  </dd>
</dl> <pre>+Heinrich Heine duesseldorf</pre> 
<dl> 
<dt><b>By exact match on the subject's DN.</b></dt> 
<dd>This is indicated by a leading slash, directly followed by the RFC-2253 encoded DN of the subject. Note that you can't use the string printed by &quot;gpgsm --list-keys&quot; because that one as been reordered and modified for better readability; use --with-colons to print the raw (but standard escaped) RFC-2253 string  </dd>
</dl> <pre>/CN=Heinrich Heine,O=Poets,L=Paris,C=FR</pre> 
<dl> 
<dt><b>By exact match on the issuer's DN.</b></dt> 
<dd>This is indicated by a leading hash mark, directly followed by a slash and then directly followed by the rfc2253 encoded DN of the issuer. This should return the Root cert of the issuer. See note above.  </dd>
</dl> <pre>#/CN=Root Cert,O=Poets,L=Paris,C=FR</pre> 

<dl> 
<dt><b>By exact match on serial number and issuer's DN.</b></dt> 
<dd>This is indicated by a hash mark, followed by the hexadecimal representation of the serial number, then followed by a slash and the RFC-2253 encoded DN of the issuer. See note above.  </dd>
</dl> <pre>#4F03/CN=Root Cert,O=Poets,L=Paris,C=FR</pre> 
<dl> 
<dt><b>By keygrip</b></dt> 
<dd>This is indicated by an ampersand followed by the 40 hex digits of a keygrip. <b>gpgsm</b> prints the keygrip when using the command <b>--dump-cert</b>. It does not yet work for OpenPGP keys.  </dd>
</dl> <pre>&amp;D75F22C3F86E355877348498CDC92BD21010A480</pre> 

<dl> 
<dt><b>By substring match.</b></dt> 
<dd>This is the default mode but applications may want to explicitly indicate this by putting the asterisk in front. Match is not case sensitive.  </dd>
</dl> <pre>Heine
*Heine</pre> 

<p>Please note that we have reused the hash mark identifier which was used in old GnuPG versions to indicate the so called local-id. It is not anymore used and there should be no conflict when used with X.509 stuff.</p>
<p>Using the RFC-2253 format of DNs has the drawback that it is not possible to map them back to the original encoding, however we don't have to do this because our key database stores this encoding as meta data.</p>

 <h2>FILES</h2>
<p>There are a few configuration files to control certain aspects of <b>gpg</b>'s operation. Unless noted, they are expected in the current home directory (see: [option --homedir]).</p>

<dl> 
<dt><b>gpg.conf</b></dt> 
<dd>This is the standard configuration file read by <b>gpg</b> on startup. It may contain any valid long option; the leading two dashes may not be entered and the option may not be abbreviated. This default name may be changed on the command line (see: [gpg-option --options]). You should backup this file.  </dd>
</dl><p><br/>
Note that on larger installations, it is useful to put predefined files into the directory ‘<i>/etc/skel/.gnupg/</i>’ so that newly created users start up with a working configuration.</p><p>For internal purposes <b>gpg</b> creates and maintains a few other files; They all live in in the current home directory (see: [option --homedir]). Only the <b>gpg</b> may modify these files.</p>

<dl> 
<dt><b>~/.gnupg/pubring.gpg</b></dt> 
<dd>The public keyring. You should backup this file.  </dd> 
<dt><b>~/.gnupg/pubring.gpg.lock</b></dt> 
<dd>The lock file for the public keyring.  </dd> 
<dt><b>~/.gnupg/pubring.kbx</b></dt> 
 
<dt><b>~/.gnupg/pubring.kbx.lock</b></dt> 
<dd>A public keyring and its lock file used by GnuPG versions &gt;= 2. It is ignored by GnuPG 1.x  </dd> 
<dt><b>~/.gnupg/secring.gpg</b></dt> 
<dd>The secret keyring. You should backup this file.  </dd> 
<dt><b>~/.gnupg/trustdb.gpg</b></dt> 
<dd>The trust database. There is no need to backup this file; it is better to backup the ownertrust values (see: [option --export-ownertrust]).  </dd> 
<dt><b>~/.gnupg/trustdb.gpg.lock</b></dt> 
<dd>The lock file for the trust database.  </dd> 
<dt><b>~/.gnupg/random_seed</b></dt> 
<dd>A file used to preserve the state of the internal random pool.  </dd> 
<dt><b>~/.gnupg/secring.gpg.lock</b></dt> 
<dd>The lock file for the secret keyring.  </dd> 
<dt><b>~/.gnupg/openpgp-revocs.d/</b></dt> 
<dd>This is the directory where gpg stores pre-generated revocation certificates. The file name corresponds to the OpenPGP fingerprint of the respective key. It is suggested to backup those certificates and if the primary private key is not stored on the disk to move them to an external storage device. Anyone who can access theses files is able to revoke the corresponding key. You may want to print them out. You should backup all files in this directory and take care to keep this backup closed away.  </dd> 
<dt><b>/usr[/local]/share/gnupg/options.skel</b></dt> 
<dd>The skeleton options file.  </dd> 
<dt><b>/usr[/local]/lib/gnupg/</b></dt> 
<dd>Default location for extensions.  </dd>
</dl><p><br/>
Operation is further controlled by a few environment variables:</p>

<dl> 
<dt><b>HOME</b></dt> 
<dd>Used to locate the default home directory.  </dd> 
<dt><b>GNUPGHOME</b></dt> 
<dd>If set directory used instead of &quot;~/.gnupg&quot;.  </dd> 
<dt><b>GPG_AGENT_INFO</b></dt> 
<dd>Used to locate the gpg-agent. This is only honored when <b>--use-agent</b> is set. <p>The value consists of 3 colon delimited fields: The first is the path to the Unix Domain Socket, the second the PID of the gpg-agent and the protocol version which should be set to 1. When starting the gpg-agent as described in its documentation, this variable is set to the correct value. The option <b>--gpg-agent-info</b> can be used to override it.</p>  </dd> 
<dt><b>PINENTRY_USER_DATA</b></dt> 
<dd>This value is passed via gpg-agent to pinentry. It is useful to convey extra information to a custom pinentry.  </dd> 
<dt><b>COLUMNS</b></dt> 
 
<dt><b>LINES</b></dt> 
<dd>Used to size some displays to the full size of the screen.   </dd> 
<dt><b>LANGUAGE</b></dt> 
<dd>Apart from its use by GNU, it is used in the W32 version to override the language selection done through the Registry. If used and set to a valid and available language name (<i>langid</i>), the file with the translation is loaded from <p><b></b><i>gpgdir</i>/gnupg.nls/<i>langid</i>.mo. Here <i>gpgdir</i> is the directory out of which the gpg binary has been loaded. If it can't be loaded the Registry is tried and as last resort the native Windows locale system is used.</p>  </dd>
</dl>

 <h2>BUGS</h2>
<p>On older systems this program should be installed as setuid(root). This is necessary to lock memory pages. Locking memory pages prevents the operating system from writing memory pages (which may contain passphrases or other sensitive material) to disk. If you get no warning message about insecure memory your operating system supports locking without being root. The program drops root privileges as soon as locked memory is allocated.</p>
<p>Note also that some systems (especially laptops) have the ability to ``suspend to disk'' (also known as ``safe sleep'' or ``hibernate''). This writes all memory to disk before going into a low power or even powered off mode. Unless measures are taken in the operating system to protect the saved memory, passphrases or other sensitive material may be recoverable from it later.</p>
<p>Before you report a bug you should first search the mailing list archives for similar problems and second check whether such a bug has already been reported to our bug tracker at http://bugs.gnupg.org .</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpgv/">gpgv</a></b>(1),</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
