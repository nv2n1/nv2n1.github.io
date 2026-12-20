---
title: "chcon(1)"
name: "chcon"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chcon/"
description: "chcon – change file security context"
---

<p>chcon – change file security context</p> <h2>SYNOPSIS</h2>
<pre><code>chcon [OPTION]... CONTEXT FILE...
  
  chcon [OPTION]... [-u USER] [-r ROLE] [-l
    RANGE] [-t TYPE] FILE...
  
  chcon [OPTION]... --reference=RFILE FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Change the SELinux security context of each FILE to CONTEXT. With <b>--reference</b>, change the security context of each FILE to that of RFILE.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--dereference</b></dt> 
<dd>affect the referent of each symbolic link (this is the default), rather than the symbolic link itself</dd> 
<dt><b>-h, --no-dereference</b></dt> 
<dd>affect symbolic links instead of any referenced file</dd> 
<dt><b>-u, --user=USER</b></dt> 
<dd>set user USER in the target security context</dd> 
<dt><b>-r, --role=ROLE</b></dt> 
<dd>set role ROLE in the target security context</dd> 
<dt><b>-t, --type=TYPE</b></dt> 
<dd>set type TYPE in the target security context</dd> 
<dt><b>-l, --range=RANGE</b></dt> 
<dd>set range RANGE in the target security context</dd> 
<dt><b>--no-preserve-root</b></dt> 
<dd>do not treat '/' specially (the default)</dd> 
<dt><b>--preserve-root</b></dt> 
<dd>fail to operate recursively on '/'</dd> 
<dt><b>--reference=RFILE</b></dt> 
<dd>use RFILE's security context rather than specifying a CONTEXT value</dd> 
<dt><b>-R, --recursive</b></dt> 
<dd>operate on files and directories recursively</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>output a diagnostic for every file processed</dd>
</dl>
<p>The following options modify how a hierarchy is traversed when the <b>-R</b> option is also specified. If more than one is specified, only the final one takes effect. <b>-P</b> is the default.</p>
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
</dl> <h2>AUTHOR</h2>
<p>Written by Russell Coker and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/chcon&gt; <br/> or available locally via: info '(coreutils) chcon invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
