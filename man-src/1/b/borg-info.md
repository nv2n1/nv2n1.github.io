---
title: "borg-info(1)"
name: "borg-info"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-info/"
description: "borg-info – Show archive details such as disk space used"
---

<p>borg-info - Show archive details such as disk space used</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] info [options] [REPOSITORY_OR_ARCHIVE]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays detailed information about the specified archive or repository.</p>
<p>Please note that the deduplicated sizes of the individual archives do not add up to the deduplicated size of the repository (&quot;all archives&quot;), because the two mean different things:</p>
<p>This archive / deduplicated size = amount of data stored ONLY for this archive = unique chunks of this archive. All archives / deduplicated size = amount of data stored in the repository = all chunks in the repository.</p>
<p>Borg archives can only contain a limited amount of file metadata. The size of an archive relative to this limit depends on a number of factors, mainly the number of files, the lengths of paths and other metadata stored for files. This is shown as <i>utilization of maximum supported archive size</i>.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY_OR_ARCHIVE</b></dt> 
<dd>repository or archive to display information about</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--json</b></dt> 
<dd>format output as JSON</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-P</b><i> PREFIX,<b></b></i><b><b> --prefix</b></b><i><b> PREFIX</b></i></dt> 
<dd>only consider archive names starting with this prefix. (deprecated)</dd> 
<dt><b>-a</b><i> GLOB,<b></b></i><b><b> --glob-archives</b></b><i><b> GLOB</b></i></dt> 
<dd>only consider archive names matching the glob. sh: rules apply (without actually using the sh: prefix), see &quot;borg help patterns&quot;.</dd> 
<dt><b>--sort-by</b><i> KEYS</i></dt> 
<dd>Comma-separated list of sorting keys; valid keys are: timestamp, archive, name, id; default is: timestamp</dd> 
<dt><b>--first</b><i> N</i></dt> 
<dd>consider first N archives after other filters were applied</dd> 
<dt><b>--last</b><i> N</i></dt> 
<dd>consider last N archives after other filters were applied</dd>
</dl><h2>EXAMPLES</h2> 
<pre>$ borg info /path/to/repo::2017-06-29T11:00-srv
Archive name: 2017-06-29T11:00-srv
Archive fingerprint: b2f1beac2bd553b34e06358afa45a3c1689320d39163890c5bbbd49125f00fe5
Comment:
Hostname: myhostname
Username: root
Time (start): Thu, 2017-06-29 11:03:07
Time (end): Thu, 2017-06-29 11:03:13
Duration: 5.66 seconds
Number of files: 17037
Command line: /usr/sbin/borg create /path/to/repo::2017-06-29T11:00-srv /srv
Utilization of max. archive size: 0%
------------------------------------------------------------------------------
                       Original size      Compressed size    Deduplicated size
This archive:               12.53 GB             12.49 GB              1.62 kB
All archives:              121.82 TB            112.41 TB            215.42 GB
                       Unique chunks         Total chunks
Chunk index:                 1015213            626934122
$ borg info /path/to/repo --last 1
Archive name: 2017-06-29T11:00-srv
Archive fingerprint: b2f1beac2bd553b34e06358afa45a3c1689320d39163890c5bbbd49125f00fe5
Comment:
Hostname: myhostname
Username: root
Time (start): Thu, 2017-06-29 11:03:07
Time (end): Thu, 2017-06-29 11:03:13
Duration: 5.66 seconds
Number of files: 17037
Command line: /usr/sbin/borg create /path/to/repo::2017-06-29T11:00-srv /srv
Utilization of max. archive size: 0%
------------------------------------------------------------------------------
                       Original size      Compressed size    Deduplicated size
This archive:               12.53 GB             12.49 GB              1.62 kB
All archives:              121.82 TB            112.41 TB            215.42 GB
                       Unique chunks         Total chunks
Chunk index:                 1015213            626934122
$ borg info /path/to/repo
Repository ID: d857ce5788c51272c61535062e89eac4e8ef5a884ffbe976e0af9d8765dedfa5
Location: /path/to/repo
Encrypted: Yes (repokey)
Cache: /root/.cache/borg/d857ce5788c51272c61535062e89eac4e8ef5a884ffbe976e0af9d8765dedfa5
Security dir: /root/.config/borg/security/d857ce5788c51272c61535062e89eac4e8ef5a884ffbe976e0af9d8765dedfa5
------------------------------------------------------------------------------
                       Original size      Compressed size    Deduplicated size
All archives:              121.82 TB            112.41 TB            215.42 GB
                       Unique chunks         Total chunks
Chunk index:                 1015213            626934122
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-list(1)</i>, <i>borg-diff(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
