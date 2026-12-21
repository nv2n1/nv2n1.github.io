---

title: "install(1)"
name: "install"
section: "1"
letter: "i"
url: "/docs/linux/man/1-install/"
description: "install – copy files and set attributes"
---

<p>install – copy files and set attributes</p> <h2>SYNOPSIS</h2>
<pre><code>install [OPTION]... [-T] SOURCE DEST
  
  install [OPTION]... SOURCE... DIRECTORY
  
  install [OPTION]... -t DIRECTORY SOURCE...
  
  install [OPTION]... -d DIRECTORY...</code></pre><h2>DESCRIPTION</h2>
<p>This install program copies files (often just compiled) into destination locations you choose. If you want to download and install a ready-to-use package on a GNU/Linux system, you should instead be using a package manager like <b>yum</b>(1) or <b>apt-get</b>(1).</p>
<p>In the first three forms, copy SOURCE to DEST or multiple SOURCE(s) to the existing DIRECTORY, while setting permission modes and owner/group. In the 4th form, create all components of the given DIRECTORY(ies).</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--backup[=CONTROL]</b></dt> 
<dd>make a backup of each existing destination file</dd> 
<dt><b>-b</b></dt> 
<dd>like <b>--backup</b> but does not accept an argument</dd> 
<dt><b>-c</b></dt> 
<dd>(ignored)</dd> 
<dt><b>-C, --compare</b></dt> 
<dd>compare content of source and destination files, and if no change to content, ownership, and permissions, do not modify the destination at all</dd> 
<dt><b>-d, --directory</b></dt> 
<dd>treat all arguments as directory names; create all components of the specified directories</dd> 
<dt><b>-D</b></dt> 
<dd>create all leading components of DEST except the last, or all components of <b>--target-directory</b>, then copy SOURCE to DEST</dd> 
<dt><b>--debug</b></dt> 
<dd>explain how a file is copied. Implies <b>-v</b></dd> 
<dt><b>-g, --group=GROUP</b></dt> 
<dd>set group ownership, instead of process' current group</dd> 
<dt><b>-m, --mode=MODE</b></dt> 
<dd>set permission mode (as in chmod), instead of rwxr-xr-x</dd> 
<dt><b>-o, --owner=OWNER</b></dt> 
<dd>set ownership (super-user only)</dd> 
<dt><b>-p, --preserve-timestamps</b></dt> 
<dd>apply access/modification times of SOURCE files to corresponding destination files</dd> 
<dt><b>-s, --strip</b></dt> 
<dd>strip symbol tables</dd> 
<dt><b>--strip-program=PROGRAM</b></dt> 
<dd>program used to strip binaries</dd> 
<dt><b>-S, --suffix=SUFFIX</b></dt> 
<dd>override the usual backup suffix</dd> 
<dt><b>-t, --target-directory=DIRECTORY</b></dt> 
<dd>copy all SOURCE arguments into DIRECTORY</dd> 
<dt><b>-T, --no-target-directory</b></dt> 
<dd>treat DEST as a normal file</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>print the name of each created file or directory</dd> 
<dt><b>--preserve-context</b></dt> 
<dd>preserve SELinux security context</dd> 
<dt><b>-Z</b></dt> 
<dd>set SELinux security context of destination file and each created directory, to default type</dd> 
<dt><b>--context[=CTX]</b></dt> 
<dd>like <b>-Z</b>, or if CTX is specified then set the SELinux or SMACK security context to CTX</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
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
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cp/">cp</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/install&gt; <br/> or available locally via: info '(coreutils) install invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
