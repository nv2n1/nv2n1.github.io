---
title: "borg2-repo-compress(1)"
name: "borg2-repo-compress"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-repo-compress/"
description: "borg-repo-compress – Repository (re-)compression."
---

<p>borg-repo-compress - Repository (re-)compression.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] repo-compress [options]</code></pre><h2>DESCRIPTION</h2>
<p>Repository (re-)compression (and/or re-obfuscation).</p>
<p>Reads all repository objects and recompresses the ones that are not already using the compression type/level and obfuscation level given via <b>--compression</b>. Without <b>--compression</b>, that is the repository's default compression (see <b>borg repo-create</b>), else lz4.</p>
<p>The repository is processed one pack file at a time: a pack is read as a whole and, if it holds objects that need recompression, rewritten as a whole - objects already using the desired compression are copied into the rewritten pack unchanged. A pack whose objects all already use the desired compression is not touched at all. Please note that the outcome of recompressing a chunk might not always be the desired compression type/level - if no compression gives a shorter output, that might be chosen; such chunks are kept as they are.</p>
<p><b>borg repo-compress</b> does not rewrite packs that <b>borg check</b> recorded as corrupt and warns about them. <b>borg check --repair --verify-data</b> deletes the corrupt chunks by rewriting their packs. It does not remove damage outside any chunk (e.g. bytes appended to a pack): a pack with such damage and no corrupt chunk stays recorded corrupt and is not rewritten, a pack that also has a corrupt chunk is rewritten with that damage copied into the new pack (refs #10026).</p>
<p>Rewriting a pack invalidates every client's cached chunk index, so the next borg operation of each client will re-fetch the chunk index from the repository.</p>
<p>This command needs free space in the repository for the rewritten pack files (roughly one pack file size while running).</p>
<p>If the <b>borg repo-compress</b> process receives a SIGINT signal (Ctrl-C), it stops at the next pack boundary, leaving the repository and its chunk index in a consistent state; running it again later processes the remaining packs.</p>
<p>Both <b>--progress</b> and <b>--stats</b> are recommended when <b>borg repo-compress</b> is used interactively.</p>
<p>You do <b>not</b> need to run <b>borg compact</b> after <b>borg repo-compress</b>.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details. Default: the repository default (see borg repo-create), else lz4.</dd> 
<dt><b>-s<b>,</b><b> --stats</b></b></dt> 
<dd>print statistics</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Recompress repository contents
$ borg repo-compress --progress --compression=zstd,3
# Recompress and obfuscate repository contents
$ borg repo-compress --progress --compression=obfuscate,1,zstd,3
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
