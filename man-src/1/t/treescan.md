---
title: "treescan(1)"
name: "treescan"
section: "1"
letter: "t"
url: "/docs/linux/man/1-treescan/"
description: "treescan – scan directory trees, list dirs/files, stat, sync, grep"
---

<p>treescan – scan directory trees, list dirs/files, stat, sync, grep</p> <h2>SYNOPSIS</h2>
<pre><code>   treescan [OPTION...] [PATH...]
      -q, --quiet    do not print list of files/directories
      -0, --print0   use null character instead of newline to separate names
      -s, --stat     call stat on every entry, to get stat data into cache
      -d, --dirs     only list dirs
      -f, --files    only list files
      -p, --progress regularly print progress to stderr
          --sync     open/fsync/close every entry
      -g, --grep=RE  only list files that match the given perl RegEx</code></pre><h2>DESCRIPTION</h2>
<p>The <i>treescan</i> command scans directories and their contents recursively. By default it lists all files and directories (with trailing &quot;/&quot;), but it can optionally do various other things.</p>
<p>If no paths are given, <i>treescan</i> will use &quot;.&quot;, the current directory.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-q, --quiet</dt> 
<dd>By default, <i>treescan</i> prints the full paths of all directories or files it finds. This option disables printing of filenames completely. This is useful if you want to run <i>treescan</i> solely for its side effects, such as pulling &quot;stat&quot; data into memory.</dd> 
<dt>-0, --print0</dt> 
<dd>Instead of using newlines, use null characters after each filename. This is useful to avoid quoting problems when piping the result into other programs (for example, GNU <i>grep</i>, <i>xargs</i> and so on all have options to deal with this).</dd> 
<dt>-s, --stat</dt> 
<dd>Normally, <i>treescan</i> will use heuristics to avoid most &quot;stat&quot; calls, which is what makes it so fast. This option forces it to &quot;stat&quot; every file. <p>This is only useful for the side effect of pulling the &quot;stat&quot; data into the cache. If your disk cache is big enough, it will be filled with file meta data after <i>treescan</i> is done, which can speed up subsequent commands considerably. Often, you can run <i>treescan</i> in parallel with other directory-scanning programs to speed them up.</p> </dd> 
<dt>-d, --dirs</dt> 
<dd>Only lists directories, not file paths. This is useful if you quickly want a list of directories and their subdirectories.</dd> 
<dt>-f, --files</dt> 
<dd>Only list files, not directories. This is useful if you want to operate on all files in a hierarchy, and the directories would ony get in the way.</dd> 
<dt>-p, --progress</dt> 
<dd>Regularly print some progress information to standard error. This is useful to get some progress information on long running tasks. Since the progress is printed to standard error, you can pipe the output of <i>treescan</i> into other programs as usual.</dd> 
<dt>--sync</dt> 
<dd>The &quot;--sync&quot; option can be used to make sure all the files/dirs in a tree are sync'ed to disk. For example this could be useful after unpacking an archive, to make sure the files hit the disk before deleting the archive file itself.</dd> 
<dt>-g, --grep=RE</dt> 
<dd>This applies a perl regular expression (see the perlre manpage) to all paths that would normally be printed and will only print matching paths. <p>The regular expression uses an &quot;/s&quot; (single line) modifier by default, so newlines are matched by &quot;.&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
