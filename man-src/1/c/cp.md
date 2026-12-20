---

title: "cp(1)"
name: "cp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cp/"
description: "cp – copy files and directories"
---

<p>cp – copy files and directories</p> <h2>SYNOPSIS</h2>
<pre><code>cp [OPTION]... [-T] SOURCE DEST
  
  cp [OPTION]... SOURCE... DIRECTORY
  
  cp [OPTION]... -t DIRECTORY SOURCE...</code></pre><h2>DESCRIPTION</h2>
<p>Copy SOURCE to DEST, or multiple SOURCE(s) to DIRECTORY.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --archive</b></dt> 
<dd>same as <b>-dR</b> <b>--preserve</b>=<i>all</i></dd> 
<dt><b>--attributes-only</b></dt> 
<dd>don't copy the file data, just the attributes</dd> 
<dt><b>--backup[=CONTROL]</b></dt> 
<dd>make a backup of each existing destination file</dd> 
<dt><b>-b</b></dt> 
<dd>like <b>--backup</b> but does not accept an argument</dd> 
<dt><b>--copy-contents</b></dt> 
<dd>copy contents of special files when recursive</dd> 
<dt><b>-d</b></dt> 
<dd>same as <b>--no-dereference</b> <b>--preserve</b>=<i>links</i></dd> 
<dt><b>--debug</b></dt> 
<dd>explain how a file is copied. Implies <b>-v</b></dd> 
<dt><b>-f, --force</b></dt> 
<dd>if an existing destination file cannot be opened, remove it and try again (this option is ignored when the <b>-n</b> option is also used)</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>prompt before overwrite (overrides a previous <b>-n</b> option)</dd> 
<dt><b>-H</b></dt> 
<dd>follow command-line symbolic links in SOURCE</dd> 
<dt><b>-L, --dereference</b></dt> 
<dd>always follow symbolic links in SOURCE</dd> 
<dt><b>-P, --no-dereference</b></dt> 
<dd>never follow symbolic links in SOURCE</dd> 
<dt><b>--keep-directory-symlink</b></dt> 
<dd>follow existing symlinks to directories</dd> 
<dt><b>-l, --link</b></dt> 
<dd>hard link files instead of copying</dd> 
<dt><b>-n, --no-clobber</b></dt> 
<dd>(deprecated) do not overwrite an existing file and do not fail</dd>
</dl>
<dl> 
 
<dd>(overrides a <b>-u</b> or previous</dd>
</dl>
<dl> 
<dt><b>-i</b> option). See also <b>--update</b>; equivalent to</dt> 
<dd><b>--update</b>=<i>none</i>.</dd> 
<dt><b>-p</b></dt> 
<dd>same as <b>--preserve</b>=<i>mode,ownership,timestamps</i></dd> 
<dt><b>--preserve[=ATTR_LIST]</b></dt> 
<dd>preserve the specified attributes</dd> 
<dt><b>--no-preserve=ATTR_LIST</b></dt> 
<dd>don't preserve the specified attributes</dd> 
<dt><b>--parents</b></dt> 
<dd>use full source file name under DIRECTORY</dd> 
<dt><b>-R, -r, --recursive</b></dt> 
<dd>copy directories recursively</dd> 
<dt><b>--reflink[=WHEN]</b></dt> 
<dd>control clone/CoW copies. See below</dd> 
<dt><b>--remove-destination</b></dt> 
<dd>remove each existing destination file before attempting to open it (contrast with <b>--force</b>)</dd> 
<dt><b>--sparse=WHEN</b></dt> 
<dd>control creation of sparse files. See below</dd> 
<dt><b>--strip-trailing-slashes</b></dt> 
<dd>remove any trailing slashes from each SOURCE argument</dd> 
<dt><b>-s, --symbolic-link</b></dt> 
<dd>make symbolic links instead of copying</dd> 
<dt><b>-S, --suffix=SUFFIX</b></dt> 
<dd>override the usual backup suffix</dd> 
<dt><b>-t, --target-directory=DIRECTORY</b></dt> 
<dd>copy all SOURCE arguments into DIRECTORY</dd> 
<dt><b>-T, --no-target-directory</b></dt> 
<dd>treat DEST as a normal file</dd> 
<dt><b>--update[=UPDATE]</b></dt> 
<dd>control which existing files are updated; UPDATE={all,none,none-fail,older(default)}</dd> 
<dt><b>-u</b></dt> 
<dd>equivalent to <b>--update</b>[=<i>older</i>]. See below</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>explain what is being done</dd> 
<dt><b>-x, --one-file-system</b></dt> 
<dd>stay on this file system</dd> 
<dt><b>-Z</b></dt> 
<dd>set SELinux security context of destination file to default type</dd> 
<dt><b>--context[=CTX]</b></dt> 
<dd>like <b>-Z</b>, or if CTX is specified then set the SELinux or SMACK security context to CTX</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>ATTR_LIST is a comma-separated list of attributes. Attributes are 'mode' for permissions (including any ACL and xattr permissions), 'ownership' for user and group, 'timestamps' for file timestamps, 'links' for hard links, 'context' for security context, 'xattr' for extended attributes, and 'all' for all attributes.</p>
<p>By default, sparse SOURCE files are detected by a crude heuristic and the corresponding DEST file is made sparse as well. That is the behavior selected by <b>--sparse</b>=<i>auto</i>. Specify <b>--sparse</b>=<i>always</i> to create a sparse DEST file whenever the SOURCE file contains a long enough sequence of zero bytes. Use <b>--sparse</b>=<i>never</i> to inhibit creation of sparse files.</p>
<p>UPDATE controls which existing files in the destination are replaced. 'all' is the default operation when an <b>--update</b> option is not specified, and results in all existing files in the destination being replaced. 'none' is like the <b>--no-clobber</b> option, in that no files in the destination are replaced, and skipped files do not induce a failure. 'none-fail' also ensures no files are replaced in the destination, but any skipped files are diagnosed and induce a failure. 'older' is the default operation when <b>--update</b> is specified, and results in files being replaced if they're older than the corresponding source file.</p>
<p>By default or with <b>--reflink</b>=<i>auto</i>, cp will try a lightweight copy, where the data blocks are copied only when modified, falling back to a standard copy if this is not possible. With <b>--reflink</b>[=<i>always</i>] cp will fail if CoW is not supported, while <b>--reflink</b>=<i>never</i> ensures a standard copy is performed.</p>
<p>The backup suffix is '~', unless set with <b>--suffix</b> or SIMPLE_BACKUP_SUFFIX. The version control method may be selected via the <b>--backup</b> option or through the VERSION_CONTROL environment variable. Here are the values:</p>
<dl> 
<dt>none, off</dt> 
<dd>never make backups (even if <b>--backup</b> is given)</dd> 
<dt>numbered, t</dt> 
<dd>make numbered backups</dd> 
<dt>existing, nil</dt> 
<dd>numbered if numbered backups exist, simple otherwise</dd> 
<dt>simple, never</dt> 
<dd>always make simple backups</dd>
</dl>
<p>As a special case, cp makes a backup of SOURCE when the force and backup options are given and SOURCE and DEST are the same name for an existing, regular file.</p> <h2>AUTHOR</h2>
<p>Written by Torbjorn Granlund, David MacKenzie, and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-install/">install</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/cp&gt; <br/> or available locally via: info '(coreutils) cp invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
