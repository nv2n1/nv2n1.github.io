---

title: "chmod(1)"
name: "chmod"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chmod/"
description: "chmod – change file mode bits"
---

<p>chmod – change file mode bits</p> <h2>SYNOPSIS</h2>
<pre><code>chmod [OPTION]... MODE[,MODE]...
    FILE...
  
  chmod [OPTION]... OCTAL-MODE FILE...
  
  chmod [OPTION]... --reference=RFILE FILE...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>chmod</b>. <b>chmod</b> changes the file mode bits of each given file according to <i>mode</i>, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits.</p>
<p>The format of a symbolic mode is [<b>ugoa</b>...][[<b>-+=</b>][<i>perms</i>...]...], where <i>perms</i> is either zero or more letters from the set <b>rwxXst</b>, or a single letter from the set <b>ugo</b>. Multiple symbolic modes can be given, separated by commas.</p>
<p>A combination of the letters <b>ugoa</b> controls which users' access to the file will be changed: the user who owns it (<b>u</b>), other users in the file's group (<b>g</b>), other users not in the file's group (<b>o</b>), or all users (<b>a</b>). If none of these are given, the effect is as if (<b>a</b>) were given, but bits that are set in the umask are not affected.</p>
<p>The operator <b>+</b> causes the selected file mode bits to be added to the existing file mode bits of each file; <b>-</b> causes them to be removed; and <b>=</b> causes them to be added and causes unmentioned bits to be removed except that a directory's unmentioned set user and group ID bits are not affected.</p>
<p>The letters <b>rwxXst</b> select file mode bits for the affected users: read (<b>r</b>), write (<b>w</b>), execute (or search for directories) (<b>x</b>), execute/search only if the file is a directory or already has execute permission for some user (<b>X</b>), set user or group ID on execution (<b>s</b>), restricted deletion flag or sticky bit (<b>t</b>). Instead of one or more of these letters, you can specify exactly one of the letters <b>ugo</b>: the permissions granted to the user who owns the file (<b>u</b>), the permissions granted to other users who are members of the file's group (<b>g</b>), and the permissions granted to users that are in neither of the two preceding categories (<b>o</b>).</p>
<p>A numeric mode is from one to four octal digits (0-7), derived by adding up the bits with values 4, 2, and 1. Omitted digits are assumed to be leading zeros. The first digit selects the set user ID (4) and set group ID (2) and restricted deletion or sticky (1) attributes. The second digit selects permissions for the user who owns the file: read (4), write (2), and execute (1); the third selects permissions for other users in the file's group, with the same values; and the fourth for other users not in the file's group, with the same values.</p>
<p><b>chmod</b> doesn't change the permissions of symbolic links; the <b>chmod</b> system call cannot change their permissions on most systems, and most systems ignore permissions of symbolic links. However, for each symbolic link listed on the command line, <b>chmod</b> changes the permissions of the pointed-to file. In contrast, <b>chmod</b> ignores symbolic links encountered during recursive directory traversals. Options that modify this behavior are described in the <b>OPTIONS</b> section.</p> <h2>SETUID AND SETGID BITS</h2>
<p><b>chmod</b> clears the set-group-ID bit of a regular file if the file's group ID does not match the user's effective group ID or one of the user's supplementary group IDs, unless the user has appropriate privileges. Additional restrictions may cause the set-user-ID and set-group-ID bits of <i>MODE</i> or <i>RFILE</i> to be ignored. This behavior depends on the policy and functionality of the underlying <b>chmod</b> system call. When in doubt, check the underlying system behavior.</p>
<p>For directories <b>chmod</b> preserves set-user-ID and set-group-ID bits unless you explicitly specify otherwise. You can set or clear the bits with symbolic modes like <b>u+s</b> and <b>g-s</b>. To clear these bits for directories with a numeric mode requires an additional leading zero like <b>00755</b>, leading minus like <b>-6000</b>, or leading equals like <b>=755</b>.</p> <h2>RESTRICTED DELETION FLAG OR STICKY BIT</h2>
<p>The restricted deletion flag or sticky bit is a single bit, whose interpretation depends on the file type. For directories, it prevents unprivileged users from removing or renaming a file in the directory unless they own the file or the directory; this is called the <i>restricted deletion flag</i> for the directory, and is commonly found on world-writable directories like <b>/tmp</b>. For regular files on some older systems, the bit saves the program's text image on the swap device so it will load more quickly when run; this is called the <i>sticky bit</i>.</p> <h2>OPTIONS</h2>
<p>Change the mode of each FILE to MODE. With <b>--reference</b>, change the mode of each FILE to that of RFILE.</p>
<dl> 
<dt><b>-c, --changes</b></dt> 
<dd>like verbose but report only when a change is made</dd> 
<dt><b>-f, --silent, --quiet</b></dt> 
<dd>suppress most error messages</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>output a diagnostic for every file processed</dd> 
<dt><b>--dereference</b></dt> 
<dd>affect the referent of each symbolic link, rather than the symbolic link itself</dd> 
<dt><b>-h, --no-dereference</b></dt> 
<dd>affect each symbolic link, rather than the referent</dd> 
<dt><b>--no-preserve-root</b></dt> 
<dd>do not treat '/' specially (the default)</dd> 
<dt><b>--preserve-root</b></dt> 
<dd>fail to operate recursively on '/'</dd> 
<dt><b>--reference=RFILE</b></dt> 
<dd>use RFILE's mode instead of specifying MODE values. RFILE is always dereferenced if a symbolic link.</dd> 
<dt><b>-R, --recursive</b></dt> 
<dd>change files and directories recursively</dd>
</dl>
<p>The following options modify how a hierarchy is traversed when the <b>-R</b> option is also specified. If more than one is specified, only the final one takes effect. <b>-H</b> is the default.</p>
<dl> 
<dt><b>-H</b></dt> 
<dd>if a command line argument is a symlink to a directory, traverse it</dd> 
<dt><b>-L</b></dt> 
<dd>traverse every symbolic link to a directory encountered</dd> 
<dt><b>-P</b></dt> 
<dd>do not traverse any symbolic links</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Each MODE is of the form '[ugoa]*([-+=]([rwxXst]*|[ugo]))+|[-+=][0-7]+'.</p> <h2>AUTHOR</h2>
<p>Written by David MacKenzie and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/chmod&gt; <br/> or available locally via: info '(coreutils) chmod invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
