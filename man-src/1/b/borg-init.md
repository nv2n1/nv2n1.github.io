---
title: "borg-init(1)"
name: "borg-init"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-init/"
description: "borg-init – Initialize an empty repository"
---

<p>borg-init - Initialize an empty repository</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] init [options] [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>This command initializes an empty repository. A repository is a filesystem directory containing the deduplicated data from zero or more archives.</p> <h3>Encryption mode TL;DR</h3>
<p>The encryption mode can only be configured when creating a new repository. You can neither configure encryption on a per-archive basis, nor change the encryption mode of an existing repository. You should thus take possible future use into account when deciding on an encryption mode.</p>
<p>As a general rule of thumb, use <b>repokey</b> with a strong passphrase:</p> <p>borg init --encryption repokey /path/to/repo</p><p>However, there are many reasons to choose differently. See the section below for details. In any case, Borg will:</p> <dl> 
<dt>1.</dt> 
<dd>Ask you to enter a unique and strong passphrase.</dd> 
<dt>2.</dt> 
<dd>Create a random Borg key (which actually consists of three random secrets, see <i>key_files</i> for details).</dd> 
<dt>3.</dt> 
<dd>Encrypt the Borg key with your passphrase.</dd> 
<dt>4.</dt> 
<dd>Store the encrypted Borg key inside the repository directory (with <b>repokey</b> and <b>repokey-blake2</b> modes; with <b>keyfile</b> and <b>keyfile-blake2</b> modes the Borg key is stored in your home directory instead, see below). Since we usually have to assume that an attacker could gain access to the repository (that's why we encrypt the data in the first place), choosing a strong and unique passphrase is absolutely crucial.</dd> 
<dt>5.</dt> 
<dd>Encrypt and sign your backups with the Borg key to prevent anyone from reading or forging them unless they have the Borg key <i>and</i> know the passphrase.</dd> 
<dt>6.</dt> 
<dd>Use the Borg key to decrypt and thus access the data stored in your repository, e.g. when extracting files. The contents can also be verified to detect accidental corruption or malicious tampering.</dd>
</dl><p>As you can see, you always need <i>both</i> the Borg key and passphrase to access your data. Thus it's crucial to keep a backup of your key <i>outside</i> both the repository and the system you create backups of. You can easily run into a &quot;leaving your keys inside your car&quot; situation otherwise. See <i>borg_key_export</i> to create a backup of your key (e.g., by printing it on paper).</p>
<p>Encryption is done locally - i.e., if you back up to a remote machine, the remote machine neither sees your passphrase, nor your unencrypted Borg key, nor your unencrypted files. Chunking and ID generation are based on your key to improve privacy.</p>
<p><b>About hardware acceleration:</b></p>
<p>Borg encrypts data with AES, which is pretty fast thanks to hardware acceleration on basically all modern Intel, AMD, and ARM CPUs since around the early 2010s (very cheap models since the mid-2010s).</p>
<p>As the hashing algorithm, Borg can use either SHA256 or BLAKE2b. ARM CPUs support hardware-accelerated SHA256 hashing since ARMv7 with NEON (around 2011), or ARMv8 (around 2013). AMD CPUs support it since Zen 1 (around 2017), i.e. all AMD Ryzen CPUs. Intel CPUs support it since Ice Lake on mobile (10th gen, around 2021), and Rocket Lake on desktop (11th gen, around 2021). Very cheap models have received support a few years later. If your CPU doesn't support hardware-accelerated SHA256 hashing, you might want to give BLAKE2b hashing a try - it's likely faster then. So, instead of <b>repokey</b> mode, use <b>repokey-blake2</b> (or any of the other <b>-blake2</b> modes for that matter).</p>
<p>Hardware acceleration is always used automatically when available.</p> <h3>Picking a passphrase</h3>
<p>Make sure you use a good passphrase. Not too short, not too simple. The real encryption / decryption key is encrypted with / locked by your passphrase. If an attacker gets your borg key, they can't unlock and use it without knowing the passphrase.</p>
<p>Be careful with special or non-ASCII characters in your passphrase:</p> <ul> <li>Borg processes the passphrase as Unicode (and encodes it as UTF-8), so it does not have problems dealing with even the strangest characters.</li> <li>BUT: that does not necessarily apply to your OS / VM / keyboard configuration.</li>
</ul><p>So it is better to use a long passphrase made from simple ASCII characters than one that includes non-ASCII characters or characters that are hard or impossible to enter on a different keyboard layout.</p>
<p>You can change your passphrase for existing repositories at any time; it won't affect the encryption/decryption key or other secrets. See <i>borg_key_change-passphrase</i>.</p> <h3>More about encryption modes</h3>
<p>Choosing the right encryption mode isn't always easy and many factors can change which mode is best for you. However, note that you can't really do anything <i>wrong</i> if you choose <b>repokey</b> with a strong passphrase. So, if you're not sure, choose <b>repokey</b> (or <b>repokey-blake2</b>, depending on your hardware, see above).</p>
<p>Borg supports the following encryption modes:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Hash/MAC</td> <td style="border-right-style: solid;">Not encrypted, not authenticated</td> <td style="border-right-style: solid;">Not encrypted, authenticated</td> <td>Encrypted (AEAD w/ AES), authenticated</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SHA-256</td> <td style="border-right-style: solid;"><b>none</b></td> <td style="border-right-style: solid;"><b>authenticated</b></td> <td><b>repokey</b> <b>keyfile</b></td> </tr> <tr> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">n/a</td> <td style="border-right-style: solid;"><b>authenticated-blake2</b></td> <td><b>repokey-blake2</b> <b>keyfile-blake2</b></td> </tr>
</table>
<p>Borg 1.0 and older support <b>none</b>, <b>repokey</b>, and <b>keyfile</b> modes only. If you need such old clients to be able to access your repo, you can't use any of the other modes.</p>
<p><b>About modes without encryption:</b></p>
<p>Avoid using <b>none</b> mode. If you think about using <b>none</b> mode, please reconsider and be absolutely sure. Using any mode other than <b>none</b> allows Borg to detect accidental corruption or malicious tampering with the repo. It also prevents denial-of-service attacks against clients. Instead of <b>none</b> mode, you likely want to use <b>authenticated</b> mode, or <b>repokey</b> or <b>keyfile</b> modes with an empty passphrase instead (see below).</p>
<p>If you don't want to encrypt your data, use <b>authenticated</b> or <b>authenticated-blake2</b> modes. These modes require a passphrase in normal operation, but in emergency situations you can access the repo without the passphrase with <b>BORG_WORKAROUNDS=authenticated_no_key</b> (see <i>environment-variables</i>).</p>
<p>If you just don't want to choose a passphrase, use <b>keyfile</b> or <b>keyfile-blake2</b> modes with an empty passphrase. These modes are generally safe even without a passphrase, but keeping an offsite backup of the Borg key is also important then. See below for details.</p>
<p>If you can assure that an attacker can't gain access to your repo, e.g. when independently encrypting your repository disk or filesystem, you can think about using <b>repokey</b> or <b>repokey-blake2</b> modes with an empty passphrase. However, keep in mind that if an attacker still somehow manages to gain access, they have full access to your repo. In such situations choosing <b>repokey</b> over <b>authenticated</b> mode has the advantage of allowing you to add a passphrase later using <i>borg_key_change-passphrase</i>.</p>
<p><b>About modes with encryption:</b></p>
<p>With <b>repokey</b> and <b>repokey-blake2</b> modes the key is stored with the repo and encrypted with your passphrase. If an attacker gains access to your repo and knows the passphrase, he can access and tamper with the repo. The repo's security thus relies on the strength of your passphrase. Creating an offsite backup of your Borg key (e.g., by printing it on paper) is recommended, see <i>borg_key_export</i>.</p>
<p>If you're thinking about storing the passphrase on the disk of the system you're backing up, consider using the <b>keyfile</b> method instead. It generally provides the same or better security then.</p>
<p>With <b>keyfile</b> and <b>keyfile-blake2</b> modes the key is stored on your local machine (in <b>~/.config/borg/keys</b>) instead. An attacker gaining access to your repo then needs both the Borg key, and your passphrase to access and tamper with the repo. However, if you lose the key, you lose access to the repo, too. You <b>must</b> create an offsite backup of your Borg key, e.g. by printing it on paper. Storing a copy of the Borg key on the system you're creating backups of is <b>NOT</b> sufficient. Use <i>borg_key_export</i> to create the backup.</p>
<p>The <b>keyfile</b> and <b>keyfile-blake2</b> modes allow for &quot;passphrase and having-the-key&quot; security when using a strong passphrase, but can also be used with an empty passphrase. Storing a (easily readable) passphrase on the disk of the system you're backing up with <b>keyfile</b> and <b>keyfile-blake2</b> modes adds no security over using an empty passphrase.</p>
<p><b>Technical details:</b></p>
<p><b>repokey</b> and <b>keyfile</b> use AES-CTR-256 for encryption and HMAC-SHA256 for authentication in an encrypt-then-MAC (EtM) construction. The chunk ID hash is HMAC-SHA256 (with a separate key). These modes are compatible with all Borg versions.</p>
<p><b>repokey-blake2</b> and <b>keyfile-blake2</b> are also authenticated encryption modes, but use BLAKE2b-256 instead of HMAC-SHA256 for authentication. The chunk ID hash is a keyed BLAKE2b-256 hash. These modes are only compatible with Borg 1.1 and later.</p>
<p><b>authenticated</b> mode uses no encryption, but authenticates repo contents through the same HMAC-SHA256 hash as the <b>repokey</b> and <b>keyfile</b> modes (it uses it as the chunk ID hash). The key is stored like <b>repokey</b> within the repo. This mode is only compatible with Borg 1.1 and later.</p>
<p><b>authenticated-blake2</b> is like <b>authenticated</b>, but uses the keyed BLAKE2b-256 hash from the other BLAKE2b modes. This mode is only compatible with Borg 1.1 and later.</p>
<p><b>none</b> mode uses no encryption and no authentication. It uses SHA256 as chunk ID hash. This mode is not recommended as it is vulnerable to DoS attacks by an attacker (for example, crafting content that causes hash index collisions). Do not use it if untrusted clients use the repository. See <i>internals_hashindex</i> for details. This mode is compatible with all Borg versions.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>repository to create</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-e</b><i> MODE,<b></b></i><b><b> --encryption</b></b><i><b> MODE</b></i></dt> 
<dd>select encryption key mode <b>(required)</b></dd> 
<dt><b>--append-only</b></dt> 
<dd>create an append-only mode repository. Note that this only affects the low level structure of the repository, and running <i>delete</i> or <i>prune</i> will still be allowed. See <i>append_only_mode</i> in Additional Notes for more details.</dd> 
<dt><b>--storage-quota</b><i> QUOTA</i></dt> 
<dd>Set storage quota of the new repository (e.g. 5G, 1.5T). Default: no quota.</dd> 
<dt><b>--make-parent-dirs</b></dt> 
<dd>create the parent directories of the repository directory, if they are missing.</dd> 
<dt><b>--import-related-secrets</b><i> PATH</i></dt> 
<dd>import related secrets from PATH</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Local repository, repokey encryption, BLAKE2b (often faster, since Borg 1.1)
$ borg init --encryption=repokey-blake2 /path/to/repo
# Local repository (no encryption)
$ borg init --encryption=none /path/to/repo
# Remote repository (accesses a remote borg via ssh)
# repokey: stores the (encrypted) key into &lt;REPO_DIR&gt;/config
$ borg init --encryption=repokey-blake2 user@hostname:backup
# Remote repository (accesses a remote borg via ssh)
# keyfile: stores the (encrypted) key into ~/.config/borg/keys/
$ borg init --encryption=keyfile user@hostname:backup
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-create(1)</i>, <i>borg-delete(1)</i>, <i>borg-check(1)</i>, <i>borg-list(1)</i>, <i>borg-key-import(1)</i>, <i>borg-key-export(1)</i>, <i>borg-key-change-passphrase(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
