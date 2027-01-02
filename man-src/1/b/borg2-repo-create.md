---
title: "borg2-repo-create(1)"
name: "borg2-repo-create"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-repo-create/"
description: "borg-repo-create – Creates a new, empty repository."
---

<p>borg-repo-create - Creates a new, empty repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] repo-create [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a new, empty repository. A repository is a <b>borgstore</b> store containing the deduplicated data from zero or more archives.</p>
<p>Repository creation can be quite slow for some kinds of stores (e.g. for <b>sftp:</b>) - this is due to borgstore pre-creating all directories needed, making usage of the store faster.</p> <h3>Encryption mode TL;DR</h3>
<p>The encryption mode can only be configured when creating a new repository - you can neither configure it on a per-archive basis nor change the mode of an existing repository. This example will likely NOT give optimum performance on your machine (performance tips will come below):</p> 
<pre>borg repo-create --encryption aes256-ocb --key-location repokey
</pre>
<p>Borg will:</p> <dl> 
<dt>1.</dt> 
<dd>Ask you to come up with a passphrase.</dd> 
<dt>2.</dt> 
<dd>Create a borg key (which contains some random secrets. See <i>key_files</i>).</dd> 
<dt>3.</dt> 
<dd>Derive a &quot;key encryption key&quot; from your passphrase</dd> 
<dt>4.</dt> 
<dd>Encrypt and sign the key with the key encryption key</dd> 
<dt>5.</dt> 
<dd>Store the encrypted borg key in the repository (as an object in the <b>keys/</b> namespace of the store). This is why it is essential to use a secure passphrase.</dd> 
<dt>6.</dt> 
<dd>Encrypt and sign your backups to prevent anyone from reading or forging them unless they have the key and know the passphrase. Make sure to keep a backup of your key <b>outside</b> the repository - do not lock yourself out by &quot;leaving your keys inside your car&quot; (see <i>borg_key_export</i>). The encryption is done locally - if you use a remote repository, the remote machine never sees your passphrase, your unencrypted key or your unencrypted files. Chunking and ID generation are also based on your key to improve your privacy.</dd> 
<dt>7.</dt> 
<dd>Use the key when extracting files to decrypt them and to verify that the contents of the backups have not been accidentally or maliciously altered.</dd>
</dl><h3>Picking a passphrase</h3>
<p>Make sure you use a good passphrase. Not too short, not too simple. The real encryption / decryption key is encrypted with / locked by your passphrase. If an attacker gets your key, they cannot unlock and use it without knowing the passphrase.</p>
<p>Be careful with special or non-ASCII characters in your passphrase:</p> <ul> <li>Borg processes the passphrase as Unicode (and encodes it as UTF-8), so it does not have problems dealing with even the strangest characters.</li> <li>BUT: that does not necessarily apply to your OS/VM/keyboard configuration.</li>
</ul><p>So better use a long passphrase made from simple ASCII characters than one that includes non-ASCII stuff or characters that are hard or impossible to enter on a different keyboard layout.</p>
<p>You can change your passphrase for existing repositories at any time; it will not affect the encryption/decryption key or other secrets.</p>
<p>Borg also accepts an empty passphrase. The repository is still encrypted with a random key then, but that key is not protected: with <b>repokey</b> storage, anybody who can read the repository can also unlock the key, which is as good as no encryption at all (with <b>keyfile</b> storage, the key is only on your client, so an empty passphrase may be acceptable if e.g. the client's disk is encrypted). You can add a passphrase later with <b>borg key change-passphrase</b>. <b>borg repo-info</b> shows whether the key has an empty passphrase.</p> <h3>Choosing a crypto suite</h3>
<p>Depending on your hardware, hashing and crypto performance may vary widely. The easiest way to find out what is fastest is to run <b>borg benchmark cpu</b>.</p>
<p><b>--encryption</b> (<b>required</b>) selects the mode:</p> <ul> <li><b>aes256-ocb</b>: AES256 in OCB mode (encryption + authentication).</li> <li><b>chacha20-poly1305</b>: ChaCha20 + Poly1305 (encryption + authentication).</li> <li><b>authenticated-sha256</b> / <b>authenticated-blake3</b>: no encryption, but authentication (tamper detection) using HMAC-SHA-256 resp. keyed BLAKE3.</li>
</ul><p><b>--id-hash</b> selects the id hash function of the <b>encrypted</b> modes:</p> <ul> <li><b>sha256</b> (default): HMAC-SHA-256.</li> <li><b>blake3</b>: BLAKE3. Often faster on CPUs without SHA hardware acceleration.</li>
</ul><p>For the modes that do not encrypt, the hash is not just used for the chunk ids, it also is what protects your data - therefore it is part of the mode name there and <b>--id-hash</b> does not apply to them.</p>
<p><b>--key-location</b> selects where the key is stored (orthogonal to the crypto suite):</p> <ul> <li><b>repokey</b> (default): the key is stored in the repository (under <b>keys/</b>). Pick this if you want ease-of-use and &quot;passphrase&quot; security is good enough.</li> <li><b>keyfile</b>: the key is stored in your home directory (in <b>~/.config/borg/keys</b>). Pick this if you want &quot;passphrase and having-the-key&quot; security.</li>
</ul><p>You can move the key between these locations later with <b>borg key change-location</b>. This also applies to the <b>authenticated-*</b> modes: they do not encrypt your data, but they still have a key (used for the id hash and the authentication), so <b>--key-location</b> selects where that key is stored, just like for the encrypted modes.</p>
<p>If you do <b>not</b> want to encrypt the contents of your backups, but still want to detect malicious tampering, use <b>--encryption authenticated-sha256</b> (or <b>-blake3</b>). These modes are like an encrypted mode minus the data encryption. To normally work with <b>authenticated-*</b> repositories, you will need the passphrase, but there is an emergency workaround; see <b>BORG_WORKAROUNDS=authenticated_no_key</b> docs.</p> <h3>Repository defaults</h3>
<p><b>--compression</b> sets the repository's default compression: the commands that compress data (<b>borg create</b>, <b>borg recreate</b>, <b>borg import-tar</b>, <b>borg transfer</b>, <b>borg repo-compress</b>) use it if no compression was given via <b>--compression</b>, the environment or the default config file (<b>default.yaml</b>). Without a repository default, they use lz4. See <b>borg help compression</b> for the compression specs.</p>
<p><b>--chunker-params</b> sets the repository's default chunker parameters: <b>borg create</b> and <b>borg import-tar</b> use them if no chunker parameters were given (in the same ways as above). <b>borg recreate</b> and <b>borg transfer</b> only rechunk if <b>--chunker-params</b> is given, with <b>--chunker-params default</b>, they rechunk to the repository's default chunker parameters. Without a repository default, the built-in default chunker parameters are used.</p>
<p>This is useful if several clients back up into the same repository or if some commands are run manually: they all compress and chunk the same way without having to give these options. Using the same chunker parameters is important for deduplication. <b>borg repo-info</b> shows the defaults.</p>
<p>The defaults are stored in the repository and protected by the repository key: changing them (e.g. removing an <b>obfuscate</b> compression) needs the key. The defaults object is always written, also when no default was given, so removing it is noticed, too: the commands refuse to run if it is missing or fails the authentication. <b>borg check</b> reports such an object, <b>borg check --repair</b> replaces it by empty defaults (the built-in defaults are used then).</p> <h3>Creating a related repository</h3>
<p>You can use <b>borg repo-create --other-repo ORIG_REPO ...</b> to create a related repository that uses the same secret key material as the given other/original repository.</p>
<p>By default, only the ID key and chunker secret will be the same (these are important for deduplication) and the AE crypto keys will be newly generated random keys.</p>
<p>Optionally, if you use <b>--copy-crypt-key</b> you can also keep the same crypt_key (used for authenticated encryption). This might be desired, for example, if you want to have fewer keys to manage.</p>
<p>Creating related repositories is useful, for example, if you want to use <b>borg transfer</b> later.</p> <h3>Creating a related repository for data migration from Borg 1.2 or 1.4</h3>
<p>You can use <b>borg repo-create --other-repo ORIG_REPO --from-borg1 ...</b> to create a related repository that uses the same secret key material as the given other/original repository.</p>
<p>Then use <b>borg transfer --other-repo ORIG_REPO --from-borg1 ...</b> to transfer the archives.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--other-repo</b><i> SRC_REPOSITORY</i></dt> 
<dd>reuse the key material from the other repository</dd> 
<dt><b>--from-borg1</b></dt> 
<dd>other repository is Borg 1.x</dd> 
<dt><b>-e</b><i> ENCRYPTION,<b></b></i><b><b> --encryption</b></b><i><b> ENCRYPTION</b></i></dt> 
<dd>select the mode: 'aes256-ocb', 'chacha20-poly1305', 'authenticated-sha256' or 'authenticated-blake3' <b>(required)</b></dd> 
<dt><b>-i</b><i> HASH,<b></b></i><b><b> --id-hash</b></b><i><b> HASH</b></i></dt> 
<dd>select the id hash function of the encrypted modes: 'sha256' or 'blake3'. The 'authenticated-sha256' and 'authenticated-blake3' modes name their hash themselves.</dd> 
<dt><b>--key-location</b><i> LOCATION</i></dt> 
<dd>where to store the key: 'repokey' (in the repository, default) or 'keyfile' (in the local keys directory).</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>set the default compression of the repository, see the output of the &quot;borg help compression&quot; command for details. Default: no repository default (lz4 is used).</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>set the default chunker parameters of the repository (same format as for borg create). Default: no repository default (fastcdc,19,23,21,2 is used).</dd> 
<dt><b>--copy-crypt-key</b></dt> 
<dd>copy the crypt_key (used for authenticated encryption) from the key of the other repository (default: new random key).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Local repository
$ export BORG_REPO=/path/to/repo
# Recommended AEAD cryptographic modes (key stored in the repository by default)
$ borg repo-create --encryption=aes256-ocb
$ borg repo-create --encryption=chacha20-poly1305
# No encryption, only authentication (not recommended)
$ borg repo-create --encryption=authenticated-sha256
# For the encrypted modes, --encryption (the cipher / AE algorithm) and --id-hash
# (the id hash function) are chosen independently. --id-hash defaults to sha256;
# use blake3 if it is faster on your hardware (run 'borg benchmark cpu' to find out).
$ borg repo-create --encryption=aes256-ocb --id-hash=blake3
$ borg repo-create --encryption=chacha20-poly1305 --id-hash=blake3
# The 'authenticated-*' modes name their id hash themselves, so they
# do not take a separate --id-hash.
$ borg repo-create --encryption=authenticated-blake3
# Where the key is stored (--key-location) is also chosen independently.
# --key-location defaults to repokey.
# repokey: stores the encrypted key inside the repository
$ borg repo-create --encryption=aes256-ocb --key-location=repokey
# keyfile: stores the encrypted key in the config dir's keys/ subdir
# (e.g. ~/.config/borg/keys/ on Linux, ~/Library/Application Support/borg/keys/ on macOS)
$ borg repo-create --encryption=aes256-ocb --key-location=keyfile
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i>borg-repo-delete(1)</i>, <i>borg-repo-list(1)</i>, <i><a href="/docs/linux/man/1-borg-check/">borg-check</a>(1)</i>, <i>borg-benchmark-cpu(1)</i>, <i><a href="/docs/linux/man/1-borg-key-import/">borg-key-import</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-key-export/">borg-key-export</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-key-change-passphrase/">borg-key-change-passphrase</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
