---

title: "mmv(1)"
name: "mmv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmv/"
description: "mmv – move/copy/link multiple files by wildcard patterns"
---

<p>mmv – move/copy/link multiple files by wildcard patterns</p> <h2>SYNOPSIS</h2>
<pre><code>mmv [-m|-x|-r|-c|-o|-a|-l|-s] [-h] [-d|-p] [-g|-t] [-v|-n] FROM TO</code></pre><h2>DESCRIPTION</h2>
<p>move/copy/link multiple files by wildcard patterns</p>
<p>The FROM pattern is a shell glob pattern, in which `*' stands for any number of characters and `?' stands for a single character.</p>
<p>Use #[l|u]N in the TO pattern to get the string matched by the Nth FROM pattern wildcard [lowercased|uppercased].</p>
<p>Patterns should be quoted on the command line.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-h</b>, <b>--hidden</b></dt> 
<dd>treat dot files normally (default=off)</dd> 
<dt><b>-D</b>, <b>--makedirs</b></dt> 
<dd>create non-existent directories (default=off)</dd> 
<dt><b>-m</b>, <b>--move</b></dt> 
<dd>move source file to target name</dd> 
<dt><b>-x</b>, <b>--copydel</b></dt> 
<dd>copy source to target, then delete source</dd> 
<dt><b>-r</b>, <b>--rename</b></dt> 
<dd>rename source to target in same directory</dd> 
<dt><b>-c</b>, <b>--copy</b></dt> 
<dd>copy source to target, preserving source permissions</dd> 
<dt><b>-o</b>, <b>--overwrite</b></dt> 
<dd>overwrite target with source, preserving target permissions</dd> 
<dt><b>-l</b>, <b>--hardlink</b></dt> 
<dd>link target name to source file</dd> 
<dt><b>-s</b>, <b>--symlink</b></dt> 
<dd>symlink target name to source file</dd> 
<dt><b>-d</b>, <b>--force</b></dt> 
<dd>perform file deletes and overwrites without confirmation</dd> 
<dt><b>-p</b>, <b>--protect</b></dt> 
<dd>treat file deletes and overwrites as errors</dd> 
<dt><b>-g</b>, <b>--go</b></dt> 
<dd>skip any erroneous actions</dd> 
<dt><b>-t</b>, <b>--terminate</b></dt> 
<dd>erroneous actions are treated as errors</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>report all actions performed</dd> 
<dt><b>-n</b>, <b>--dryrun</b></dt> 
<dd>only report which actions would be performed</dd>
</dl>
<p><i>Mmv</i> moves (or copies or links, as specified) each source file matching a <i>from</i> pattern to the target name specified by the <i>to</i> pattern. This multiple action is performed safely, i.e. without any unexpected deletion of files due to collisions of target names with existing filenames or with other target names. Furthermore, before doing anything, <i>mmv</i> attempts to detect any errors that would result from the entire set of actions specified and gives the user the choice of either proceeding by avoiding the offending parts or aborting. <i>mmv</i> does support large files (LFS) but it does <i>not</i> support sparse files (i.e. it explodes them).</p>
<p>Older versions of <i>mmv</i> supported interactive editing of the rename etc. operations, but using a fragile system that could not cope with certain characters, such as spaces, in filenames. Users who require this functionality can use <i>qmv</i>(1) and friends (in the <i>renameutils</i> package).</p>
<p> <br/> The Task Options <br/>
</p>
<p>Whether <i>mmv</i> moves, copies, or links is governed by the first set of options given above. If none of these are specified, the task is given by the command name under which <i>mmv</i> was invoked:</p>
<p> <br/> command name	default task</p>
<p> <br/> mmv			--copydel <br/> mcp			--copy <br/> mln			--hardlink</p>
<p>The task option choices are:</p>
<dl> 
<dt><b>--move</b>:</dt> 
<dd>move source file to target name. Both must be on the same device. If the source file is a symbolic link, moves the link without checking if the link's target from the new directory is different than the old.</dd> 
<dt><b>--copydel</b>:</dt> 
<dd>same as --move, except cross-device moves are done by copying, then deleting source. When copying, sets the permission bits and file modification time of the target file to that of the source file.</dd> 
<dt><b>--rename</b>:</dt> 
<dd>rename source file or directory to target name. The target name must not include a path: the file remains in the same directory in all cases.</dd> 
<dt><b>--copy</b>:</dt> 
<dd>copy source file to target name. Sets the file modification time and permission bits of the target file to that of the source file, regardless of whether the target file already exists. Chains and cycles (to be explained below) are not allowed.</dd> 
<dt><b>--overwrite</b>:</dt> 
<dd>overwrite target name with source file. If target file exists, it is overwritten, keeping its original owner and permission bits. If it does not exist, it is created, with read-write permission bits set according to <i><a href="/docs/linux/man/1-umask/">umask</a></i>(1), and the execute permission bits copied from the source file. In either case, the file modification time is set to the current time.</dd> 
<dt><b>--hardlink</b>:</dt> 
<dd>link target name to source file. Both must be on the same device, and the source must not be a directory. Chains and cycles are not allowed.</dd> 
<dt><b>--symlink</b>:</dt> 
<dd>same as --hardlink, but use symbolic links instead of hard links. For the resulting link to aim back at the source, either the source name must begin with a '/', or the target must reside in either the current or the source directory. If none of these conditions are met, the link is refused. However, source and target can reside on different devices, and the source can be a directory.</dd>
</dl>
<p>Only one of these options may be given, and it applies to all matching files.</p>
<p> <br/> The <i>From</i> Pattern <br/>
</p>
<p>The <i>from</i> pattern is a filename with embedded wildcards: '*', '?', '['...']', and ';'. The first three have their usual <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1) meanings of, respectively, matching any string of characters, matching any single character, and matching any one of a set of characters.</p>
<p>Between the '[' and ']', a range from character 'a' through character 'z' is specified with &quot;a-z&quot;. The set of matching characters can be negated by inserting a '^' after the '['. Thus, &quot;[^b-e2-5_]&quot; will match any character but 'b' through 'e', '2' through '5', and '_'.</p>
<p>Note that paths are allowed in the patterns, and wildcards may be intermingled with slashes arbitrarily. The ';' wildcard is useful for matching files at any depth in the directory tree. It matches the same as &quot;*/&quot; repeated any number of times, including zero, and can only occur either at the beginning of the pattern or following a '/'. Thus &quot;;*.c&quot; will match all &quot;.c&quot; files in or below the current directory, while &quot;/;*.c&quot; will match them anywhere on the file system.</p>
<p>In addition, if the <i>from</i> pattern (or the <i>to</i> pattern) begins with &quot;~/&quot;, the '~' is replaced with the home directory name. (Note that the &quot;~user&quot; feature of <i><a href="/docs/linux/man/1-csh/">csh</a></i>(1) is not implemented.) However, the '~' is not treated as a wildcard, in the sense that it is not assigned a wildcard index (see below).</p>
<p>The directories &quot;.&quot; and &quot;..&quot; are only matched against completely explicit <i>from</i> patterns (i.e. not containing wildcards).</p>
<p>Files beginning with '.' are only matched against <i>from</i> patterns that begin with an explicit '.'. However, if -h is specified, they are matched normally.</p>
<p>Warning: since the shell normally expands wildcards before passing the command-line arguments to <i>mmv</i>, it is usually necessary to enclose the command-line <i>from</i> and <i>to</i> patterns in quotes.</p>
<p> <br/> The <i>To</i> Pattern <br/>
</p>
<p>The <i>to</i> pattern is a filename with embedded <i>wildcard</i> <i>indexes</i>, where an index consists of the character '#' followed by a string of digits. When a source file matches a <i>from</i> pattern, a target name for the file is constructed out of the <i>to</i> pattern by replacing the wildcard indexes by the actual characters that matched the referenced wildcards in the source name. Thus, if the <i>from</i> pattern is &quot;abc*.*&quot; and the <i>to</i> pattern is &quot;xyz#2.#1&quot;, then &quot;abc.txt&quot; is targeted to &quot;xyztxt.&quot;. (The first '*' matched &quot;&quot;, and the second matched &quot;txt&quot;.) Similarly, for the pattern pair &quot;;*.[clp]&quot; -&gt; &quot;#1#3/#2&quot;, &quot;foo1/foo2/prog.c&quot; is targeted to &quot;foo1/foo2/c/prog&quot;. Note that there is no '/' following the &quot;#1&quot; in the <i>to</i> pattern, since the string matched by any ';' is always either empty or ends in a '/'. In this case, it matches &quot;foo1/foo2/&quot;.</p>
<p>To convert the string matched by a wildcard to either lowercase or uppercase before embedding it in the target name, insert 'l' or 'u', respectively, between the '#' and the string of digits.</p>
<p>The <i>to</i> pattern, like the <i>from</i> pattern, can begin with a &quot;~/&quot; (see above). This does not necessitate enclosing the <i>to</i> pattern in quotes on the command line since <i><a href="/docs/linux/man/1-csh/">csh</a></i>(1) expands the '~' in the exact same manner as <i>mmv</i> (or, in the case of <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1), does not expand it at all).</p>
<p>For all task options other than -r, if the target name is a directory, the real target name is formed by appending a '/' followed by the last component of the source file name. For example, &quot;mmv dir1/a dir2&quot; will, if &quot;dir2&quot; is indeed a directory, actually move &quot;dir1/a&quot; to &quot;dir2/a&quot;. However, if &quot;dir2/a&quot; already exists and is itself a directory, this is considered an error.</p>
<p>To strip any character (e.g. '*', '?', or '#') of its special meaning to <i>mmv</i>, as when the actual replacement name must contain the character '#', precede the special character with a '\' (and enclose the argument in quotes because of the shell). This also works to terminate a wildcard index when it has to be followed by a digit in the filename, e.g. &quot;a#1\1&quot;.</p>
<p> <br/> Chains and Cycles <br/>
</p>
<p>A chain is a sequence of specified actions where the target name of one action refers to the source file of another action. For example,</p>
<p>mmv <br/> a b <br/> b c</p>
<p>specifies the chain &quot;a&quot; -&gt; &quot;b&quot; -&gt; &quot;c&quot;. A cycle is a chain where the last target name refers back to the first source file, e.g. &quot;mmv a a&quot;. <i>Mmv</i> detects chains and cycles regardless of the order in which their constituent actions are actually given. Where allowed, i.e. in moving and renaming files, chains and cycles are handled gracefully, by performing them in the proper order. Cycles are broken by first renaming one of the files to a temporary name.</p>
<p> <br/> Collisions and Deletions <br/>
</p>
<p>When any two or more matching files would have to be moved, copied, or linked to the same target filename, <i>mmv</i> detects the condition as an error before performing any actions. Furthermore, <i>mmv</i> checks if any of its actions will result in the destruction of existing files. If the -d (delete) option is specified, all file deletions or overwrites are done silently. Under -p (protect), all deletions or overwrites (except those specified with &quot;(*)&quot; on the standard input, see below) are treated as errors. And if neither option is specified, the user is queried about each deletion or overwrite separately. (The terminal is used for interactive queries, not standard input.)</p>
<p> <br/> Error Handling <br/>
</p>
<p>Whenever any error in the user's action specifications is detected, an error message is given on the standard output, and <i>mmv</i> proceeds to check the rest of the specified actions. Once all errors are detected, <i>mmv</i> asks the user whether to continue by avoiding the erroneous actions or to abort altogether. This and all other queries may be avoided by specifying either the -g (go) or -t (terminate) option. The former will resolve all difficulties by avoiding the erroneous actions; the latter will abort <i>mmv</i> if any errors are detected. Specifying either of them defaults <i>mmv</i> to -p, unless -d is specified (see above). Thus, -g and -t are most useful when running <i>mmv</i> in the background or in a shell script, when interactive queries are undesirable.</p>
<p> <br/> Reports <br/>
</p>
<p>Once the actions to be performed are determined, <i>mmv</i> performs them silently, unless either the -v (verbose) or -n (no-execute) option is specified. The former causes <i>mmv</i> to report each performed action on the standard output as</p>
<p>a -&gt; b : done.</p>
<p>Here, &quot;a&quot; and &quot;b&quot; would be replaced by the source and target names, respectively. If the action deletes the old target, a &quot;(*)&quot; is inserted after the the target name. Also, the &quot;-&gt;&quot; symbol is modified when a cycle has to be broken: the '&gt;' is changed to a '^' on the action prior to which the old target is renamed to a temporary, and the '-' is changed to a '=' on the action where the temporary is used.</p>
<p>Under -n, none of the actions are performed, but messages like the above are printed on the standard output with the &quot;: done.&quot; omitted.</p>
<p>Although <i>mmv</i> attempts to predict all mishaps prior to performing any specified actions, accidents may happen. For example, <i>mmv</i> does not check for adequate free space when copying. Thus, despite all efforts, it is still possible for an action to fail after some others have already been done. To make recovery as easy as possible, <i>mmv</i> reports which actions have already been done and which are still to be performed after such a failure occurs. It then aborts, not attempting to do anything else.</p> <h2>EXAMPLES</h2>
<p>Rename all <i>*.jpeg</i> files in the current directory to <i>*.jpg</i>:</p>
<p> <br/> mmv '*.jpeg' '#1.jpg' <br/>
</p>
<p>Replace the first occurrence of <i>abc</i> with <i>xyz</i> in all files in the current directory:</p>
<p> <br/> mmv '*abc*' '#1xyz#2' <br/>
</p>
<p>Rename files ending in <i>.html.en</i>, <i>.html.de</i>, etc. to ending in <i>.en.html</i>, <i>.de.html</i>, etc. in the current directory:</p>
<p> <br/> mmv '*.html.??' '#1.#2#3.html' <br/>
</p>
<p>Rename music files from <i>&lt;track no.&gt; - &lt;interpreter&gt; - &lt;song title&gt;.ogg</i> to <i>&lt;interpreter&gt; - &lt;track no.&gt; - &lt;song title&gt;.ogg</i> in the current directory:</p>
<p> <br/> mmv '* - * - *.ogg' '#2 - #1 - #3.ogg' <br/>
</p>
 <h2>EXIT STATUS</h2>
<p><i>Mmv</i> exits with status 1 if it aborts before doing anything, with status 2 if it aborts due to failure after completing some of the actions, and with status 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mv/">mv</a>(1), <a href="/docs/linux/man/1-cp/">cp</a>(1), <a href="/docs/linux/man/1-ln/">ln</a>(1), <a href="/docs/linux/man/1-umask/">umask</a>(1), qmv(1), qcp(1), imv(1), icp(1)</p> <h2>AUTHOR</h2>
<p>Written by Vladimir Lanin and Reuben Thomas.</p> <h2>BUGS</h2>
<p>If the search pattern is not quoted, the shell expands the wildcards. <i>Mmv</i> then (usually) gives some error message, but cannot determine that the lack of quotes is the cause.</p>
<p>To avoid difficulties in semantics and error checking, <i>mmv</i> refuses to create directories.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Reuben Thomas &lt;rrt@sc3d.org&gt;. <br/> Copyright © 1990 Vladimir Lanin. Licence GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
