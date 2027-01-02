---
title: "borg2-key-export(1)"
name: "borg2-key-export"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-key-export/"
description: "borg-key-export – Exports a borg key of the repository for backup."
---

<p>borg-key-export - Exports a borg key of the repository for backup.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key export [options] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>This command backs up the borg key.</p>
<p>If repository encryption is used, the repository is inaccessible without the borg key (and the passphrase that protects the borg key). If a repository is not encrypted, but authenticated, the borg key is still needed to access the repository normally.</p>
<p>For repositories using <b>keyfile</b> encryption the key is kept locally on the system that is capable of doing backups. To guard against loss or corruption of this key, the key needs to be backed up independently of the main data backup.</p>
<p>For repositories using <b>repokey</b> encryption or <b>authenticated</b> mode the key is kept in the repository. A backup is thus not strictly needed, but guards against the repository becoming inaccessible if the key is corrupted or lost.</p>
<p>Note that the backup produced does not include the passphrase itself (i.e. the exported key stays encrypted). In order to regain access to a repository, one needs both the exported key and the original passphrase. Keep the exported key and the passphrase at safe places.</p>
<p>A repository may have more than one borg key (each protected by its own passphrase, see <b>borg key add</b>). Select which borg key to export with <b>--label</b> or <b>--key</b> (its key id or a unique prefix, see <b>borg key list</b>). If the repository has only a single borg key, no selector is required.</p>
<p>There are three backup formats. The normal backup format is suitable for digital storage as a file. The <b>--paper</b> backup format is optimized for printing and typing in while importing, with per line checks to reduce problems with manual input. The <b>--qr-html</b> creates a printable HTML template with a QR code and a copy of the <b>--paper</b>-formatted key.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>PATH</b></dt> 
<dd>where to store the backup</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--label</b><i> LABEL</i></dt> 
<dd>export the borg key with this label</dd> 
<dt><b>--key</b><i> ID</i></dt> 
<dd>export the borg key with this id (or unique id prefix)</dd> 
<dt><b>--paper</b></dt> 
<dd>Create an export suitable for printing and later type-in</dd> 
<dt><b>--qr-html</b></dt> 
<dd>Create an HTML file suitable for printing and later type-in or QR scan</dd>
</dl><h2>EXAMPLES</h2> 
<pre>borg key export &gt; encrypted-key-backup
borg key export --paper &gt; encrypted-key-backup.txt
borg key export --qr-html &gt; encrypted-key-backup.html
# Or pass the output file as an argument instead of redirecting stdout:
borg key export encrypted-key-backup
borg key export --paper encrypted-key-backup.txt
borg key export --qr-html encrypted-key-backup.html
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-key-import/">borg-key-import</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
