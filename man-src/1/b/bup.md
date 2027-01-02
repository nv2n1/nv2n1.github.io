---
title: "bup(1)"
name: "bup"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup/"
description: "bup – Backup program using rolling checksums and git file formats"
---

<p>bup – Backup program using rolling checksums and git file formats</p> <h2>SYNOPSIS</h2>
<pre><code>bup [global options...] &lt;command&gt; [options...]</code></pre><h2>DESCRIPTION</h2>
<p>bup is a program for making backups of your files using the git file format.</p>
<p>Unlike <a href="/docs/linux/man/1-git/">git</a>(1) itself, bup is optimized for handling huge data sets including individual very large files (such a virtual machine images). However, once a backup set is created, it can still be accessed using git tools.</p>
<p>Subcommands are described in separate man pages. For example bup-init(1) covers bup init.</p> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>print bup’s version number. Equivalent to bup version.</dd> 
<dt>-d, --bup-dir=<i>BUP_DIR</i></dt> 
<dd>use the given BUP_DIR parameter as the bup repository location, instead of reading it from the $BUP_DIR environment variable or using the default ~/.bup location.</dd>
</dl> <h2>COMMONLY USED SUBCOMMANDS</h2>
<dl> 
<dt>bup-fsck(1)</dt> 
<dd>Check backup sets for damage and add redundancy information</dd> 
<dt>bup-ftp(1)</dt> 
<dd>Browse backup sets using an ftp-like client</dd> 
<dt>bup-fuse(1)</dt> 
<dd>Mount your backup sets as a filesystem</dd> 
<dt>bup-help(1)</dt> 
<dd>Print detailed help for the given command</dd> 
<dt>bup-index(1)</dt> 
<dd>Create or display the index of files to back up</dd> 
<dt>bup-on(1)</dt> 
<dd>Backup a remote machine to the local one</dd> 
<dt>bup-restore(1)</dt> 
<dd>Extract files from a backup set</dd> 
<dt>bup-save(1)</dt> 
<dd>Save files into a backup set (note: run “bup index” first)</dd> 
<dt>bup-web(1)</dt> 
<dd>Launch a web server to examine backup sets</dd>
</dl> <h2>RARELY USED SUBCOMMANDS</h2>
<dl> 
<dt>bup-damage(1)</dt> 
<dd>Deliberately destroy data</dd> 
<dt>bup-drecurse(1)</dt> 
<dd>Recursively list files in your filesystem</dd> 
<dt>bup-init(1)</dt> 
<dd>Initialize a bup repository</dd> 
<dt>bup-join(1)</dt> 
<dd>Retrieve a file backed up using bup-split(1)</dd> 
<dt>bup-ls(1)</dt> 
<dd>Browse the files in your backup sets</dd> 
<dt>bup-margin(1)</dt> 
<dd>Determine how close your bup repository is to armageddon</dd> 
<dt>bup-memtest(1)</dt> 
<dd>Test bup memory usage statistics</dd> 
<dt>bup-midx(1)</dt> 
<dd>Index objects to speed up future backups</dd> 
<dt>bup-newliner(1)</dt> 
<dd>Make sure progress messages don’t overlap with output</dd> 
<dt>bup-random(1)</dt> 
<dd>Generate a stream of random output</dd> 
<dt>bup-server(1)</dt> 
<dd>The server side of the bup client-server relationship</dd> 
<dt>bup-split(1)</dt> 
<dd>Split a single file into its own backup set</dd> 
<dt>bup-tick(1)</dt> 
<dd>Wait for up to one second.</dd> 
<dt>bup-version(1)</dt> 
<dd>Report the version number of your copy of bup.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>BUP_ASSUME_GIT_VERSION_IS_FINE</dt> 
<dd>If set to true, yes, or 1, assume the version of git in the path is acceptable.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1) and the <i>README</i> file from the bup distribution.</p>
<p>The home of bup is at <a href="http://github.com/bup/bup/">http://github.com/bup/bup/</a>.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
