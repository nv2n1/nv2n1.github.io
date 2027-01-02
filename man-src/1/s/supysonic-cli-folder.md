---
title: "supysonic-cli-folder(1)"
name: "supysonic-cli-folder"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supysonic-cli-folder/"
description: "supysonic-cli-folder – Supysonic folder management commands"
---

<p>supysonic-cli-folder – Supysonic folder management commands</p> <h2>SYNOPSIS</h2>
<p>supysonic-cli folder --help</p><p>supysonic-cli folder list</p><p>supysonic-cli folder add &lt;name&gt; &lt;path&gt;</p><p>supysonic-cli folder delete &lt;name&gt;</p><p>supysonic-cli folder scan [--force] [--background | --foreground] &lt;name&gt;</p><h2>DESCRIPTION</h2>
<p>The <b>supysonic-cli folder</b> subcommand manages your library folders, where the audio files are located. This allows one to list, add, delete and scan the folders.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b>list</b></dt> 
<dd>List all the folders.</dd> 
<dt><b>add</b> &lt;<i>name</i>&gt; &lt;<i>path</i>&gt;</dt> 
<dd>Add a new library folder called &lt;<i>name</i>&gt; and located at &lt;<i>path</i>&gt;. &lt;<i>name</i>&gt; must be unique and &lt;<i>path</i>&gt; pointing to an existing directory. If <b>supysonic-daemon</b> is running it will start to listen for changes in this folder but will not scan files already present in the folder.</dd> 
<dt><b>delete</b> &lt;<i>name</i>&gt;</dt> 
<dd>Delete the folder called &lt;<i>name</i>&gt;.</dd> 
<dt><b>scan</b> [<i>--force</i>] [<i>--background</i> | <i>--foreground</i>] &lt;<i>name</i>&gt;</dt> 
<dd>Scan the specified folders. If none is given, all the registered folders are scanned.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows help and exits. Depending on where this option appears it will either list the available commands or display help for a specific command.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force scan of already known files even if they haven't changed. Might be useful if an update to supysonic adds new metadata to audio files.</dd> 
<dt><b>--background</b></dt> 
<dd>Scan in the background. Requires the <b>supysonic-daemon</b> to be running.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Scan in the foreground, blocking the process while the scan is running.</dd>
</dl><p>If neither <b>--background</b> nor <b>--foreground</b> is provided, supysonic-cli will try to connect to the daemon to initiate a background scan, falling back to a foreground scan if it isn't available.</p> <h2>EXAMPLES</h2>
<p>To add a new folder to your music library, you can do something like this:</p> 
<pre>$ supysonic-cli folder add MyLibrary /home/username/Music
</pre>
<p>Once you've added a folder, you will need to scan it:</p> 
<pre>$ supysonic-cli folder scan MyLibrary
</pre>
<p>The audio files residing in <b>/home/username/Music</b> will now appear under the <b>MyLibrary</b> folder on the clients.</p> <h2>SEE ALSO</h2>
<p><b>supysonic-cli (1)</b>, <b>supysonic-cli-user (1)</b>, <b>supysonic-server (1)</b>, <b>supysonic-daemon (1)</b></p> <h2>AUTHOR</h2>
<p>Louis-Philippe Véronneau, Alban Féron</p> <h2>COPYRIGHT</h2>
<p>2013-2023, Alban Féron</p>
