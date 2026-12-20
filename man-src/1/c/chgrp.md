---
title: "chgrp(1)"
name: "chgrp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chgrp/"
description: "chgrp – change group ownership"
---

<p>chgrp – change group ownership</p> <h2>SYNOPSIS</h2>
<pre><code>chgrp [OPTION]... GROUP FILE...
  
  chgrp [OPTION]... --reference=RFILE FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Change the group of each FILE to GROUP. With <b>--reference</b>, change the group of each FILE to that of RFILE.</p>
<dl> 
<dt><b>-c, --changes</b></dt> 
<dd>like verbose but report only when a change is made</dd> 
<dt><b>-f, --silent, --quiet</b></dt> 
<dd>suppress most error messages</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>output a diagnostic for every file processed</dd> 
<dt><b>--dereference</b></dt> 
<dd>affect the referent of each symbolic link (this is the default), rather than the symbolic link itself</dd> 
<dt><b>-h, --no-dereference</b></dt> 
<dd>affect symbolic links instead of any referenced file; useful only on systems that can change the ownership of a symlink</dd> 
<dt><b>--from=CURRENT_OWNER:CURRENT_GROUP</b></dt> 
<dd>change the ownership of each file only if its current owner and/or group match those specified here. Either may be omitted, in which case a match is not required for the omitted attribute</dd> 
<dt><b>--no-preserve-root</b></dt> 
<dd>do not treat '/' specially (the default)</dd> 
<dt><b>--preserve-root</b></dt> 
<dd>fail to operate recursively on '/'</dd> 
<dt><b>--reference=RFILE</b></dt> 
<dd>use RFILE's ownership rather than specifying values. RFILE is always dereferenced if a symbolic link.</dd> 
<dt><b>-R, --recursive</b></dt> 
<dd>operate on files and directories recursively</dd>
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
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>chgrp staff /u</dt> 
<dd>Change the group of /u to &quot;staff&quot;.</dd> 
<dt>chgrp -hR staff /u</dt> 
<dd>Change the group of /u and subfiles to &quot;staff&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/chgrp&gt; <br/> or available locally via: info '(coreutils) chgrp invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
