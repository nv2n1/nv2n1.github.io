---
title: "vfind(1)"
name: "vfind"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfind/"
description: "vfind – find attributed software objects (ASOs)"
---

<p>vfind – find attributed software objects (ASOs)</p> <h2>SYNOPSIS</h2>
<pre><code>vfind [ options ] pathname-list expression</code></pre><h2>DESCRIPTION</h2>
<p><b>Vfind</b> recursively descends the directory hierarchy for each pathname in the pathname-list seeking asos that match a boolean expression written in the primaries given below. In the description, the argument <i>n</i> is used as a decimal integer where <i>+n</i> means more than <i>n</i>, <i>-n</i> means less than <i>n</i> and <i>n</i> means exactly <i>n</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-version</b></dt> 
<dd>print version information about the <b>vfind</b> program itself. No other action given will be performed.</dd> 
<dt><b>-?, -help</b></dt> 
<dd>print brief instructions about using <b>vfind</b>.</dd> 
<dt><b>-cache</b></dt> 
<dd>match a boolean expression also for aso residing in the <i>derived</i> <i>object cache</i>.</dd> 
<dt><b>-cut</b> <i>nesting depth</i></dt> 
<dd>causes <b>vfind</b> to descend the filesystem hierarchy down to nesting depth <i>nesting depth</i>.</dd> 
<dt><b>-force</b></dt> 
<dd><b>Vfind</b> normally ignores saved asos iff a AtFS directory is a symbolic link. If the <b>-force</b> option is given <b>vfind</b> takes also symbolic AtFS directories into consideration.</dd> 
<dt><b>-hits</b></dt> 
<dd>causes <b>vfind</b> to return the number of expressions yielding true during evaluation.</dd> 
<dt><b>-xdev</b></dt> 
<dd>causes <b>vfind</b> not to traverse down into a file system different from the one on which current argument pathname resides.</dd>
</dl> <h2>PRIMARIES</h2>
<dl> 
<dt><b>-atime</b> n</dt> 
<dd>True if the aso has been accessed in <i>n</i> days.</dd> 
<dt><b>-ctime</b> n</dt> 
<dd>True if status of the aso has been changed in <i>n</i> days.</dd> 
<dt><b>-mtime</b> n</dt> 
<dd>True if the aso has been modified in <i>n</i> days.</dd> 
<dt><b>-stime</b> n</dt> 
<dd>True if the aso has been saved in <i>n</i> days.</dd> 
<dt><b>-ltime</b> n</dt> 
<dd>True if the aso has been locked in <i>n</i> days.</dd> 
<dt><b>-exec</b> command</dt> 
<dd>True if the executed command returns a zero value as exit status. The end of the command must be punctated by an ecscaped semicolon. A command argument `{}' is replaced by the system name of the current aso.</dd> 
<dt><b>-exit</b> n</dt> 
<dd>Terminates vfind and returns n as the exit status.</dd> 
<dt><b>-vl</b></dt> 
<dd>Always true; causes the current aso to be printed together with its associated statistics. This includes protection mode, <i>AtFS</i> version state, user, host, size in bytes, modification time respectively saving time. The format is identical to that of ``vl -l''.</dd> 
<dt><b>-name</b> name</dt> 
<dd>True if the name argument matches the filename component of the current aso. Normal Shell argument syntax may be used if escaped.</dd> 
<dt><b>-perm</b> onum</dt> 
<dd>True if the aso permission flags exactly match the octal numer <i>onum</i>. If <i>onum</i> is prefixed by a minus sign, more flag bits (017777) become significant and the flags are compared: <i>(flags&amp;onum)==onum</i>.</dd> 
<dt><b>-print</b></dt> 
<dd>Always true; causes the relative path of the current aso to be printed.</dd> 
<dt><b>-prune</b></dt> 
<dd>Always true; has the side effect of pruning the tree, iff the current file is a directory.</dd> 
<dt><b>-SinceName</b> name</dt> 
<dd>True if the current aso is older than the corresponding aso having the symbolic name <b>name</b>.</dd> 
<dt><b>-symbolic</b> name</dt> 
<dd>True if the current aso has the symbolic name <i>name</i>. See <b>vadm(1)</b> or <b>save(1)</b> on how to attach a symbolic name to an aso.</dd> 
<dt><b>-state</b> state</dt> 
<dd>True if the state of the current aso matches state <i>state</i>, where <i>state</i> is <b>busy</b>, <b>save</b>, <b>proposed</b>, <b>published</b>, <b>accessed</b>, or <b>frozen</b>.</dd> 
<dt><b>-type</b> c</dt> 
<dd>True if the type of the current aso is <i>c</i>, where c is <b>b</b>, <b>c</b>, <b>d</b>, <b>f</b>, <b>l</b>, or <b>s</b> for block special file, character special file, directory, plain file, symbolic link, or socket.</dd> 
<dt><b>-uda</b> uda</dt> 
<dd>True if the current <b>aso</b> has an user defined attribute matching uda <i>uda</i>, where <i>uda</i> is of the form <i>name[=value]</i>.</dd> 
<dt><b>-user</b> user</dt> 
<dd>True if the current aso belongs to user <i>user</i>, where <i>user</i> is a login name optinally followed by a domainname (e.g. uli@cs.tu-berlin.de).</dd> 
<dt><b>-last</b></dt> 
<dd>True if the current aso is the last version of the development line.</dd> 
<dt><b>-first</b></dt> 
<dd>True if the current aso is the first version of the development line.</dd> 
<dt><b>-locked</b></dt> 
<dd>True if the current aso is locked.</dd> 
<dt><b>-locker</b> user</dt> 
<dd>True if the current aso is locked by user <i>user</i>, where <i>user</i> is a login name optionally followed by a domainname.</dd> 
<dt><b>-eq</b> vnum</dt> 
<dd>True if the version number of the current aso matches version number <i>vnum</i>, where <i>vnum</i> is <i>generation.revision</i>.</dd> 
<dt><b>-lt</b> vnum</dt> 
<dd>True if the version number of the current aso is less than the version number <i>vnum</i>.</dd> 
<dt><b>-le</b> vnum</dt> 
<dd>True if the version number of the current aso is less equal than the version number <i>vnum</i>.</dd> 
<dt><b>-gt</b> vnum</dt> 
<dd>True if the version number of the current aso is greater than the version number <i>vnum</i>.</dd> 
<dt><b>-ge</b> vnum</dt> 
<dd>True if the version number of the current aso is greater equal than the version number <i>vnum</i>.</dd> 
<dt><b>-newer</b> file</dt> 
<dd>True if the current aso is more recently than the argument file which can be an aso (e.g. vfind.c[1.6]).</dd> 
<dt><b>-size</b> n</dt> 
<dd>True if the file is n blocks long (512 bytes per block).</dd>
</dl>
<p>The primaries may be combined using the operators <b>(</b>, <b>)</b> for grouping, <b>!</b> for negation, <b>-a</b> for concatenation (may be omitted) and <b>-o</b> for alternation of primaries. Parentheses and the exclamation mark are special to the Shell and must be escaped.</p>
<p><b>vfind</b> does not descent AtFS directories, so the AtFS archives are never selected.</p> <h2>EXAMPLES</h2>
<p>To find all asos whose state is busy and that have the symbolic name &quot;foobar&quot;:</p>
<dl> 
 
<dd>vfind / -state busy -symbolic foobar -print</dd>
</dl>
<p>To find the latest proposed version of foo.c in the current directory:</p>
<dl> 
 
<dd>vfind -prune 0 . -name foo.c -state proposed -last -print</dd>
</dl> <h2>SEE ALSO</h2>
<p>vl(1), <a href="/docs/linux/man/1-find/">find</a>(1)</p> <h2>INCOMPATIBILITIES</h2>
<p>The following <b><a href="/docs/linux/man/1-find/">find</a>(1)</b> primaries are not recognized or implemented: -link, -nouser, -group, -nogroup, -inum, and -ok.</p> <h2>AUTHOR</h2>
<p>Uli.Pralle@cs.tu-berlin.de <br/> Steve Emerson (steve@unidata.ucar.edu) contributed the primary 'SinceName'.</p>
