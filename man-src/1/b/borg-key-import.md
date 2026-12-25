---
title: "borg-key-import(1)"
name: "borg-key-import"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-key-import/"
description: "borg-key-import – Import the repository key from backup"
---

<p>borg-key-import - Import the repository key from backup</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key import [options] [REPOSITORY] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>This command restores a key previously backed up with the export command.</p>
<p>If the <b>--paper</b> option is given, the import will be an interactive process in which each line is checked for plausibility before proceeding to the next line. For this format, PATH must not be provided.</p>
<p>For repositories using keyfile encryption, the key file which <b>borg key</b> <b>import</b> writes to depends on several factors. If the <b>BORG_KEY_FILE</b> environment variable is set and non-empty, <b>borg key import</b> creates or overwrites the file named by <b>$BORG_KEY_FILE</b>. Otherwise, <b>borg</b> <b>key import</b> searches in the <b>$BORG_KEYS_DIR</b> directory for a key file associated with the repository. If a key file is found in <b>$BORG_KEYS_DIR</b>, <b>borg key import</b> overwrites it; otherwise, <b>borg</b> <b>key import</b> creates a new key file in <b>$BORG_KEYS_DIR</b>.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3>
<p>REPOSITORY</p> <dl> 
<dt><b>PATH</b></dt> 
<dd>path to the backup ('-' to read from stdin)</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--paper</b></dt> 
<dd>interactively import from a backup done with <b>--paper</b></dd>
</dl><h2>EXAMPLES</h2>
<p>This command can be used to create a related repository:</p> <h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-key-export(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
