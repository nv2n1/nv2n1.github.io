---

title: "rdfind(1)"
name: "rdfind"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdfind/"
description: "rdfind – finds duplicate files"
---

<p>rdfind – finds duplicate files</p> <h2>SYNOPSIS</h2>
<pre><code>rdfind [ options ] directory1 | file1 [ directory2 | file2 ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rdfind</b> finds duplicate files across and/or within several directories. It calculates checksum only if necessary. rdfind runs in O(Nlog(N)) time with N being the number of files.</p>
<p>If two (or more) equal files are found, the program decides which of them is the original and the rest are considered duplicates. This is done by ranking the files to each other and deciding which has the highest rank. See section RANKING for details.</p>
<p>By default, no action is taken besides creating a file with the detected files and showing the possible amount of saved space.</p>
<p>If you need better control over the ranking than given, you can use some preprocessor which sorts the file names in desired order and then run the program using xargs. See examples below for how to use find and xargs in conjunction with rdfind.</p>
<p>To include files or directories that have names starting with -, use rdfind ./- to not confuse them with options.</p>
 <h2>RANKING</h2>
<p>Given two or more equal files, the one with the highest rank is selected to be the original and the rest are duplicates. The rules of ranking are given below, where the rules are executed from start until an original has been found. Given two files A and B which have equal size and content, the ranking is as follows:</p>
<p>If A was found while scanning an input argument earlier than B, A is higher ranked.</p>
<p>If A was found at a directory depth lower than B, A is higher ranked (A is closer to the root).</p>
<p>if A and B are found during scanning of the same input argument and share the same directory depth, the one that ranks highest depends on if deterministic operation is enabled. This is on by default, see option <b>-deterministic</b>). If enabled, which one ranks highest is unspecified but deterministic. If disabled, the one that was reported first from the file system is highest ranked.</p>
 <h2>OPTIONS</h2>
<p>Searching options etc:</p>
<dl> 
<dt><b>-ignoreempty</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Ignore empty files. Setting this to true (the default) is equivalent to -minsize 1, false is equivalent to -minsize 0.</dd> 
<dt><b>-minsize</b> <b><i>N</i></b></dt> 
<dd>Ignores files with less than N bytes. Default is 1, meaning empty files are ignored.</dd> 
<dt><b>-maxsize</b> <b><i>N</i></b></dt> 
<dd>Ignores files with N bytes or more. Default is 0, which means this check is disabled.</dd> 
<dt><b>-followsymlinks</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Follow symlinks. Default is false.</dd> 
<dt><b>-removeidentinode</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Removes items found which have identical inode and device ID. Default is true.</dd> 
<dt><b>-checksum</b> <b><i>md5</i>|<i>sha1</i>|<i>sha256</i>|<i>sha512</i></b></dt> 
<dd>What type of checksum to be used: md5, sha1, sha256 or sha512. The default is sha1 since version 1.4.0.</dd> 
<dt><b>-deterministic</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>If set (the default), sort files of equal rank in an unspecified but deterministic order. This makes the behaviour independent of in which order files are listed when querying the file system.</dd>
</dl>
<p>Action options:</p>
<dl> 
<dt><b>-makesymlinks</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Replace duplicate files with symbolic links. Default is false.</dd> 
<dt><b>-makehardlinks</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Replace duplicate files with hard links. Default is false.</dd> 
<dt><b>-makeresultsfile</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Make a results file in the current directory. Default is true. If the file exists, it is overwritten. This does not affect whether items are deleted. See -dryrun for how to disable deletions.</dd> 
<dt><b>-outputname</b> <b><i>name</i></b></dt> 
<dd>Make the results file name to be &quot;name&quot; instead of the default results.txt.</dd> 
<dt><b>-deleteduplicates</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Delete (unlink) files. Default is false.</dd>
</dl>
<p>General options:</p>
<dl> 
<dt><b>-sleep</b> <b><i>X</i>ms</b></dt> 
<dd>Sleeps X milliseconds between reading each file, to reduce load. Default is 0 (no sleep). Note that only a few values are supported at present: 0,1-5,10,25,50,100 milliseconds.</dd> 
<dt><b>-n</b>, <b>-dryrun</b> <b><i>true</i>|<i>false</i></b></dt> 
<dd>Displays what should have been done, don't actually delete or link anything. Default is false.</dd> 
<dt><b>-h</b>, <b>-help</b>, <b>--help</b></dt> 
<dd>Displays a brief help message.</dd> 
<dt><b>-v</b>, <b>-version</b>, <b>--version</b></dt> 
<dd>Displays the version number.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Search for duplicate files in the home directory and a backup directory:</dt> 
<dd><b>rdfind ~ /mnt/backup</b></dd> 
<dt>Delete duplicates in a backup directory:</dt> 
<dd><b>rdfind -deleteduplicates true /mnt/backup</b></dd> 
<dt>Search for duplicate files in directories called foo:</dt> 
<dd><b>find . -type d -name foo -print0 |xargs -0 rdfind</b></dd>
</dl> <h2>FILES</h2>
<p><i>results.txt</i> (the default name is results.txt and can be changed with option outputname, see above) The results file results.txt will contain one row per duplicate file found, along with a header row explaining the columns. A text describes why the file is considered a duplicate:</p>
<p>DUPTYPE_UNKNOWN some internal error</p>
<p>DUPTYPE_FIRST_OCCURRENCE the file that is considered to be the original.</p>
<p>DUPTYPE_WITHIN_SAME_TREE files in the same tree (found when processing the directory in the same input argument as the original)</p>
<p>DUPTYPE_OUTSIDE_TREE the file is found during processing another input argument than the original.</p>   <h2>EXIT VALUES</h2>
<p>0 on success, nonzero otherwise.</p> <h2>BUGS/FEATURES</h2>
<p>When specifying the same directory twice, it keeps the first encountered as the most important (original), and the rest as duplicates. This might not be what you want.</p>
<p>The symlink creates absolute links. This might not be what you want. To create relative links instead, you may use the symlink (2) command, which is able to convert absolute links to relative links.</p>
<p>Older versions unfortunately contained a misspelling on the word occurrence. This is now corrected (since 1.3), which might affect user scripts parsing the output file written by rdfind.</p>
 <h2>SECURITY CONSIDERATIONS</h2>
<p>Avoid manipulating the directories while rdfind is reading. rdfind is quite brittle in that case. Especially, when deleting or making links, rdfind can be subject to a symlink attack. Use with care!</p> <h2>AUTHOR</h2>
<p>Paul Dreik 2006-2018, reachable at rdfind@pauldreik.se Rdfind can be found at https://rdfind.pauldreik.se/</p>
<p>Do you find rdfind useful? Drop me a line! It is always fun to hear from people who actually use it and what data collections they run it on.</p> <h2>THANKS</h2>
<p>Several persons have helped with suggestions and improvements: Niels Möller, Carl Payne and Salvatore Ansani. Thanks also to you who tested the program and sent me feedback.</p> <h2>VERSION</h2>
<p>1.6.0 (release date 2023-06-17)</p> <h2>COPYRIGHT</h2>
<p>This program is distributed under GPLv2 or later, at your option.</p> <h2>SEE ALSO</h2>
<p><b>md5sum,</b> <b>sha1sum,</b> <b>find,</b> <b>symlinks</b></p>
