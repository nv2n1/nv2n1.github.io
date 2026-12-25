---
title: "borg-delete(1)"
name: "borg-delete"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-delete/"
description: "borg-delete – Delete an existing repository or archives"
---

<p>borg-delete - Delete an existing repository or archives</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] delete [options] [REPOSITORY_OR_ARCHIVE]
    [ARCHIVE...]</code></pre><h2>DESCRIPTION</h2>
<p>This command deletes an archive from the repository or the complete repository.</p>
<p>Important: When deleting archives, repository disk space is <b>not</b> freed until you run <b>borg compact</b>.</p>
<p>When you delete a complete repository, the security info and local cache for it (if any) are also deleted. Alternatively, you can delete just the local cache with the <b>--cache-only</b> option, or keep the security info with the <b>--keep-security-info</b> option.</p>
<p>When in doubt, use <b>--dry-run --list</b> to see what would be deleted.</p>
<p>When using <b>--stats</b>, you will get some statistics about how much data was deleted - the &quot;Deleted data&quot; deduplicated size there is most interesting as that is how much your repository will shrink. Please note that the &quot;All archives&quot; stats refer to the state after deletion. <b>--stats</b> can be slow - if you want something faster, use <b>--quick-stats</b> (this skips the repository-wide &quot;All archives&quot; statistics). The <b>--stats</b> / <b>--quick-stats</b> and <b>--dry-run</b> options are mutually exclusive.</p>
<p>You can delete multiple archives by specifying a shell pattern to match multiple archives using the <b>--glob-archives GLOB</b> option (for more info on these patterns, see <i>borg_patterns</i>).</p>
<p>To avoid accidentally deleting archives, especially when using glob patterns, it might be helpful to use the <b>--dry-run</b> to test out the command without actually making any changes to the repository.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY_OR_ARCHIVE</b></dt> 
<dd>repository or archive to delete</dd> 
<dt><b>ARCHIVE</b></dt> 
<dd>archives to delete</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change repository</dd> 
<dt><b>--list</b></dt> 
<dd>output verbose list of archives</dd> 
<dt><b>-s<b>,</b><b> --stats</b></b></dt> 
<dd>print statistics for the deleted archive</dd> 
<dt><b>--quick-stats</b></dt> 
<dd>print only deletion statistics, skipping repository-wide statistics</dd> 
<dt><b>--cache-only</b></dt> 
<dd>delete only the local cache for the given repository</dd> 
<dt><b>--force</b></dt> 
<dd>force deletion of corrupted archives, use <b>--force --force</b> in case <b>--force</b> does not work.</dd> 
<dt><b>--keep-security-info</b></dt> 
<dd>keep the local security info when deleting a repository</dd> 
<dt><b>--save-space</b></dt> 
<dd>work slower, but using less space</dd> 
<dt><b>-c</b><i> SECONDS,<b></b></i><b><b> --checkpoint-interval</b></b><i><b> SECONDS</b></i></dt> 
<dd>write checkpoint every SECONDS seconds (Default: 1800)</dd>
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
<pre># delete a single backup archive:
$ borg delete /path/to/repo::Monday
# actually free disk space:
$ borg compact /path/to/repo
# delete all archives whose names begin with the machine's hostname followed by &quot;-&quot;
$ borg delete --glob-archives '{hostname}-*' /path/to/repo
# delete all archives whose names contain &quot;-2012-&quot;
$ borg delete --glob-archives '*-2012-*' /path/to/repo
# see what would be deleted if delete were run without --dry-run
$ borg delete --list --dry-run -a '*-May-*' /path/to/repo
# delete the whole repository and the related local cache:
$ borg delete /path/to/repo
You requested to completely DELETE the repository *including* all archives it contains:
repo                                 Mon, 2016-02-15 19:26:54
root-2016-02-15                      Mon, 2016-02-15 19:36:29
newname                              Mon, 2016-02-15 19:50:19
Type 'YES' if you understand this and want to continue: YES
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-compact(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
