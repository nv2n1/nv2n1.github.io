---

title: "ln(1)"
name: "ln"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ln/"
description: "ln – make links between files"
---

<p>ln – make links between files</p> <h2>SYNOPSIS</h2>
<pre><code>ln [OPTION]... [-T] TARGET LINK_NAME
  
  ln [OPTION]... TARGET
  
  ln [OPTION]... TARGET... DIRECTORY
  
  ln [OPTION]... -t DIRECTORY TARGET...</code></pre><h2>DESCRIPTION</h2>
<p>In the 1st form, create a link to TARGET with the name LINK_NAME. In the 2nd form, create a link to TARGET in the current directory. In the 3rd and 4th forms, create links to each TARGET in DIRECTORY. Create hard links by default, symbolic links with <b>--symbolic</b>. By default, each destination (name of new link) should not already exist. When creating hard links, each TARGET must exist. Symbolic links can hold arbitrary text; if later resolved, a relative link is interpreted in relation to its parent directory.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--backup[=CONTROL]</b></dt> 
<dd>make a backup of each existing destination file</dd> 
<dt><b>-b</b></dt> 
<dd>like <b>--backup</b> but does not accept an argument</dd> 
<dt><b>-d, -F, --directory</b></dt> 
<dd>allow the superuser to attempt to hard link directories, if supported by the system</dd> 
<dt><b>-f, --force</b></dt> 
<dd>remove existing destination files</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>prompt whether to remove destinations</dd> 
<dt><b>-L, --logical</b></dt> 
<dd>dereference TARGETs that are symbolic links</dd> 
<dt><b>-n, --no-dereference</b></dt> 
<dd>treat LINK_NAME as a normal file if it is a symbolic link to a directory</dd> 
<dt><b>-P, --physical</b></dt> 
<dd>make hard links directly to symbolic links</dd> 
<dt><b>-r, --relative</b></dt> 
<dd>with <b>-s</b>, create links relative to link location</dd> 
<dt><b>-s, --symbolic</b></dt> 
<dd>make symbolic links instead of hard links</dd> 
<dt><b>-S, --suffix=SUFFIX</b></dt> 
<dd>override the usual backup suffix</dd> 
<dt><b>-t, --target-directory=DIRECTORY</b></dt> 
<dd>specify the DIRECTORY in which to create the links</dd> 
<dt><b>-T, --no-target-directory</b></dt> 
<dd>treat LINK_NAME as a normal file always</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>print name of each linked file</dd> 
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
</dl>
<p>Using <b>-s</b> ignores <b>-L</b> and <b>-P</b>. Otherwise, the last option specified controls behavior when a TARGET is a symbolic link, defaulting to <b>-P</b>.</p> <h2>AUTHOR</h2>
<p>Written by Mike Parker and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-symlink/">symlink</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/ln&gt; <br/> or available locally via: info '(coreutils) ln invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
