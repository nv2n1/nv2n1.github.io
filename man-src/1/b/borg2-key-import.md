---
title: "borg2-key-import(1)"
name: "borg2-key-import"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-key-import/"
description: "borg-key-import – Imports the repository key from backup."
---

<p>borg-key-import - Imports the repository key from backup.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key import [options] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>This command restores a key previously backed up with the export command.</p>
<p>If the <b>--paper</b> option is given, the import will be an interactive process in which each line is checked for plausibility before proceeding to the next line. For this format PATH must not be given.</p>
<p>Where the imported key is stored is decided by <b>--key-location</b>:</p> <ul> <li><b>repokey</b> (the default): the key is stored <b>in the repository</b>, no local key file is written.</li> <li><b>keyfile</b>: the key is stored in a local key file.</li>
</ul><p>The key file that <b>--key-location=keyfile</b> writes to depends on several factors. If the <b>BORG_KEY_FILE</b> environment variable is set and non-empty, <b>borg key import</b> creates or overwrites the file named by <b>$BORG_KEY_FILE</b>. Otherwise, <b>borg key import</b> searches the <b>$BORG_KEYS_DIR</b> directory for a key file associated with the repository. If one is found there, <b>borg key</b> <b>import</b> overwrites it; otherwise it creates a new key file in <b>$BORG_KEYS_DIR</b>.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>PATH</b></dt> 
<dd>path to the backup ('-' to read from stdin)</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--paper</b></dt> 
<dd>interactively import from a backup done with <b>--paper</b></dd> 
<dt><b>--key-location</b><i> LOCATION</i></dt> 
<dd>where to store the imported key: 'repokey' (in the repository, default) or 'keyfile' (in the local keys directory)</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-key-export/">borg-key-export</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
