---

title: "mv(1)"
name: "mv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mv/"
description: "mv – move (rename) files"
---

<p>mv – move (rename) files</p> <h2>SYNOPSIS</h2>
<pre><code>mv [OPTION]... [-T] SOURCE DEST
  
  mv [OPTION]... SOURCE... DIRECTORY
  
  mv [OPTION]... -t DIRECTORY SOURCE...</code></pre><h2>DESCRIPTION</h2>
<p>Rename SOURCE to DEST, or move SOURCE(s) to DIRECTORY.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--backup[=CONTROL]</b></dt> 
<dd>make a backup of each existing destination file</dd> 
<dt><b>-b</b></dt> 
<dd>like <b>--backup</b> but does not accept an argument</dd> 
<dt><b>--debug</b></dt> 
<dd>explain how a file is copied. Implies <b>-v</b></dd> 
<dt><b>--exchange</b></dt> 
<dd>exchange source and destination</dd> 
<dt><b>-f, --force</b></dt> 
<dd>do not prompt before overwriting</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>prompt before overwrite</dd> 
<dt><b>-n, --no-clobber</b></dt> 
<dd>do not overwrite an existing file</dd>
</dl>
<p>If you specify more than one of <b>-i</b>, <b>-f</b>, <b>-n</b>, only the final one takes effect.</p>
<dl> 
<dt><b>--no-copy</b></dt> 
<dd>do not copy if renaming fails</dd> 
<dt><b>--strip-trailing-slashes</b></dt> 
<dd>remove any trailing slashes from each SOURCE argument</dd> 
<dt><b>-S, --suffix=SUFFIX</b></dt> 
<dd>override the usual backup suffix</dd> 
<dt><b>-t, --target-directory=DIRECTORY</b></dt> 
<dd>move all SOURCE arguments into DIRECTORY</dd> 
<dt><b>-T, --no-target-directory</b></dt> 
<dd>treat DEST as a normal file</dd> 
<dt><b>--update[=UPDATE]</b></dt> 
<dd>control which existing files are updated; UPDATE={all,none,none-fail,older(default)}</dd> 
<dt><b>-u</b></dt> 
<dd>equivalent to <b>--update</b>[=<i>older</i>]. See below</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>explain what is being done</dd> 
<dt><b>-Z, --context</b></dt> 
<dd>set SELinux security context of destination file to default type</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>UPDATE controls which existing files in the destination are replaced. 'all' is the default operation when an <b>--update</b> option is not specified, and results in all existing files in the destination being replaced. 'none' is like the <b>--no-clobber</b> option, in that no files in the destination are replaced, and skipped files do not induce a failure. 'none-fail' also ensures no files are replaced in the destination, but any skipped files are diagnosed and induce a failure. 'older' is the default operation when <b>--update</b> is specified, and results in files being replaced if they're older than the corresponding source file.</p>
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
</dl> <h2>AUTHOR</h2>
<p>Written by Mike Parker, David MacKenzie, and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-rename/">rename</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/mv&gt; <br/> or available locally via: info '(coreutils) mv invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
