---
title: "borg2-key-change-passphrase(1)"
name: "borg2-key-change-passphrase"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-key-change-passphrase/"
description: "borg-key-change-passphrase – Changes the repository key file passphrase."
---

<p>borg-key-change-passphrase - Changes the repository key file passphrase.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key change-passphrase [options]</code></pre><h2>DESCRIPTION</h2>
<p>The key files used for repository encryption are optionally passphrase protected. This command can be used to change this passphrase.</p>
<p>Please note that this command only changes the passphrase, but not any secret protected by it (like e.g. encryption/MAC keys or chunker seed). Thus, changing the passphrase after passphrase and borg key got compromised does not protect future (nor past) backups to the same repository.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h2>EXAMPLES</h2> 
<pre># Create a key file protected repository
$ borg repo-create --encryption=aes256-ocb --key-location=keyfile -v
Initializing repository at &quot;/path/to/repo&quot;
Enter new passphrase:
Enter same passphrase again:
Do you want your passphrase to be displayed for verification? [yN]: n
Remember your passphrase. Your data will be inaccessible without it.
Key in &quot;/root/.config/borg/keys/f23b5f0703c06dc7d9d889b5867496d8cb8ef5b42a5005221d3c7373ec6d6353&quot; created.
Keep this key safe. Your data will be inaccessible without it.
...
# Change key file passphrase
$ borg key change-passphrase -v
Enter passphrase for key /root/.config/borg/keys/f23b5f0703c06dc7d9d889b5867496d8cb8ef5b42a5005221d3c7373ec6d6353:
Enter new passphrase:
Enter same passphrase again:
Do you want your passphrase to be displayed for verification? [yN]: n
Remember your passphrase. Your data will be inaccessible without it.
Key updated
Key location: /root/.config/borg/keys/4881c2f73d9f173bd4c4d30a9f397a596bc742bfa1f652fac3f83cee3f26cb00
</pre>
<p><b>Note:</b></p> <p>Automatically placed key files are named after the <i>store hash &lt;store_hash&gt;</i> of their own contents, not after the repository directory name. Because changing the passphrase re-encrypts the key, the key file is rewritten under a new name and the previous one is removed — that is why the two paths above differ. Use <b>BORG_KEY_FILE</b> if you want to choose the key file name yourself.</p><p>The key file paths shown above are the defaults for Linux (<b>~/.config/borg/keys/</b>). On macOS, key files are stored in <b>~/Library/Application Support/borg/keys/</b>. On Windows, they are stored in <b>C:\Users\&lt;user&gt;\AppData\Roaming\borg\keys\</b>. See <i>env_vars</i> for details.</p>

<pre># Import a previously-exported key into a key file, using BORG_KEY_FILE to
# choose the output key file (creating or overwriting it).
# --key-location=keyfile is required: &quot;borg key import&quot; defaults to
# --key-location=repokey, which stores the key in the repository and
# ignores BORG_KEY_FILE.
$ BORG_KEY_FILE=/path/to/output-key borg key import --key-location=keyfile /path/to/exported
</pre>
<p>Fully automated using environment variables:</p> 
<pre>$ BORG_NEW_PASSPHRASE=old borg repo-create --encryption=aes256-ocb
# now &quot;old&quot; is the current passphrase.
$ BORG_PASSPHRASE=old BORG_NEW_PASSPHRASE=new borg key change-passphrase
# now &quot;new&quot; is the current passphrase.
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
