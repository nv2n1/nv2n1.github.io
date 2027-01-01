---
title: "File::DirList(3)"
name: "file-dirlist"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-dirlist/"
description: "File::DirList – provide a sorted list of directory content"
---

<p>File::DirList – provide a sorted list of directory content</p>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::DirList;
    #
    my @list = File::DirList::list('.', 'dn', 1, 0);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to get a list of directory content. It is a simple wrapper around DirHandle and <b>sort()</b></p>
<p>The module has two methods:</p>
<dl> 
<dt>&quot;list($dirName, $sortMode, $noLinks, $hideDotFiles, $showSelf)&quot;</dt> 
<dd>Produces a list, accepting 5 parameters:</dd>
</dl> <dl> 
<dt>$dirName</dt> 
<dd>Name of the directory to list</dd> 
<dt>$sortMode</dt> 
<dd>Describes how list should be sorted. <p>This is a string containing the following symbols, with uppercase representing the reverse sort:</p> </dd>
</dl> <dl> 
<dt>&quot;d&quot; or &quot;D&quot;</dt> 
<dd>&quot;Directory&quot; sort. 'd' means all the directories will precede files, 'D' means reverse.</dd> 
<dt>&quot;n&quot; or &quot;N&quot;</dt> 
<dd>Sort by file (or subdirectory) name.</dd> 
<dt>&quot;i&quot; or &quot;I&quot;</dt> 
<dd>Same as 'n' but case insensitive.</dd> 
<dt>&quot;m&quot; or &quot;M&quot;</dt> 
<dd>Sort by modification time.</dd> 
<dt>&quot;c&quot; or &quot;C&quot;</dt> 
<dd>Sort by creation time.</dd> 
<dt>&quot;a&quot; or &quot;A&quot;</dt> 
<dd>Sort by access time.</dd> 
<dt>&quot;s&quot; or &quot;S&quot;</dt> 
<dd>Sort by size.</dd>
</dl> <p>$sortMode is interpreted from left to right. If the first comparison produces an equal result next one is used. For example, string &quot;<i>'din'</i>&quot; produces a list with all the directories preceding files, directories and files are sorted by name case insensitively, with lowercase letters preceding upper case.</p> <dl> 
<dt>$noLinks</dt> 
<dd>If &quot;true&quot; symbolic links will not be examined. Set it on platforms without symlink support.</dd> 
<dt>$hideDotFiles</dt> 
<dd>If &quot;true&quot; <i>'dot'</i> files will not be reported.</dd> 
<dt>$showSelf</dt> 
<dd>If &quot;true&quot; <i>'.'</i> directory entry will be reported.</dd>
</dl> <p>Returned value is an array reference, sorted as described by $sortMode.</p>
<p>Array elements are array references representing an item.</p>
<p>The individual item's array contains 17 elements:</p>
<dl> 
<dt>&quot;[0..12]&quot;</dt> 
<dd>Result of <b>stat()</b> for this item. For valid symbolic links, the stat of the target item is returned.</dd> 
<dt>&quot;[13]&quot;</dt> 
<dd>Name of the item.</dd> 
<dt>&quot;[14]&quot;</dt> 
<dd>Is item a directory? Contains 0 for non-directory items, 1 for directories, 2 for '..', 3 for '.'. Used by &quot;d or D&quot; sorting.</dd> 
<dt>&quot;[15]&quot;</dt> 
<dd>Is item a link? 0 for non-links, 1 for valid links, &quot;-1&quot; for invalid links.</dd> 
<dt>&quot;[16]&quot;</dt> 
<dd>Link target. &quot;<i>undef</i>&quot; for non-links, target path for links.</dd>
</dl> <p>[15] and [16] are set to non-link if $examineLinks is &quot;false&quot;.</p> <dl> 
<dt>&quot;sortList($list, $sortMode)&quot;</dt> 
<dd>Used to re-sort a list produced by &quot;list()&quot; <p>Parameters are</p> </dd>
</dl> <dl> 
<dt>$lis</dt> 
<dd>Reference to a list produced by &quot;list()&quot;</dd> 
<dt>$sortMode</dt> 
<dd>Sorting rules.</dd>
</dl> <p>Return value is similar to &quot;list()&quot;</p> <h3>EXPORT</h3>
<p>None by default</p> <h2>SEE ALSO</h2>
<p>DirHandle, stat, lstat, sort</p> <h2>AUTHOR</h2>
<p>Daniel Podolsky, &lt;tpaba@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Daniel Podolsky, &lt;tpaba@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
