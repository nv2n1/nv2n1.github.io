---
title: "borg-key-change-passphrase(1)"
name: "borg-key-change-passphrase"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-key-change-passphrase/"
description: "borg-key-change-passphrase – Change repository key file passphrase"
---

<p>borg-key-change-passphrase - Change repository key file passphrase</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key change-passphrase [options]
  [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>The key files used for repository encryption are optionally passphrase- protected. This command can be used to change this passphrase.</p>
<p>Please note that this command only changes the passphrase, but not any secret protected by it (e.g., encryption/MAC keys or the chunker seed). Thus, changing the passphrase after the passphrase and Borg key were compromised does not protect future (nor past) backups to the same repository.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3>
<p>REPOSITORY</p> <h2>EXAMPLES</h2> 
<pre># Create a key file protected repository
$ borg init --encryption=keyfile -v /path/to/repo
Initializing repository at &quot;/path/to/repo&quot;
Enter new passphrase:
Enter same passphrase again:
Remember your passphrase. Your data will be inaccessible without it.
Key in &quot;/root/.config/borg/keys/mnt_backup&quot; created.
Keep this key safe. Your data will be inaccessible without it.
Synchronizing chunks cache...
Archives: 0, w/ cached Idx: 0, w/ outdated Idx: 0, w/o cached Idx: 0.
Done.
# Change key file passphrase
$ borg key change-passphrase -v /path/to/repo
Enter passphrase for key /root/.config/borg/keys/mnt_backup:
Enter new passphrase:
Enter same passphrase again:
Remember your passphrase. Your data will be inaccessible without it.
Key updated
# Import a previously-exported key into the specified
# key file (creating or overwriting the output key)
# (keyfile repositories only)
$ BORG_KEY_FILE=/path/to/output-key borg key import /path/to/repo /path/to/exported
</pre>
<p>Fully automated using environment variables:</p> 
<pre>$ BORG_NEW_PASSPHRASE=old borg init -e=repokey repo
# now &quot;old&quot; is the current passphrase.
$ BORG_PASSPHRASE=old BORG_NEW_PASSPHRASE=new borg key change-passphrase repo
# now &quot;new&quot; is the current passphrase.
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
