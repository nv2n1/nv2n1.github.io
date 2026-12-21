---

title: "test(1)"
name: "test"
section: "1"
letter: "t"
url: "/docs/linux/man/1-test/"
description: "test – check file types and compare values"
---

<p>test – check file types and compare values</p> <h2>SYNOPSIS</h2>
<pre><code>test EXPRESSION
  
  test
  
  [ EXPRESSION ]
  
  [ ]
  
  [ OPTION</code></pre><h2>DESCRIPTION</h2>
<p>Exit with the status determined by EXPRESSION.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>An omitted EXPRESSION defaults to false. Otherwise, EXPRESSION is true or false and sets exit status. It is one of:</p>
<dl> 
<dt>( EXPRESSION )</dt> 
<dd>EXPRESSION is true</dd> 
<dt>! EXPRESSION</dt> 
<dd>EXPRESSION is false</dd> 
<dt>EXPRESSION1 <b>-a</b> EXPRESSION2</dt> 
<dd>both EXPRESSION1 and EXPRESSION2 are true</dd> 
<dt>EXPRESSION1 <b>-o</b> EXPRESSION2</dt> 
<dd>either EXPRESSION1 or EXPRESSION2 is true</dd> 
<dt><b>-n STRING</b></dt> 
<dd>the length of STRING is nonzero</dd> 
<dt>STRING</dt> 
<dd>equivalent to <b>-n</b> STRING</dd> 
<dt><b>-z STRING</b></dt> 
<dd>the length of STRING is zero</dd> 
<dt>STRING1 = STRING2</dt> 
<dd>the strings are equal</dd> 
<dt>STRING1 != STRING2</dt> 
<dd>the strings are not equal</dd> 
<dt>STRING1 &gt; STRING2</dt> 
<dd>STRING1 is greater than STRING2 in the current locale</dd> 
<dt>STRING1 &lt; STRING2</dt> 
<dd>STRING1 is less than STRING2 in the current locale</dd> 
<dt><b>INTEGER1 -eq INTEGER2</b></dt> 
<dd>INTEGER1 is equal to INTEGER2</dd> 
<dt><b>INTEGER1 -ge INTEGER2</b></dt> 
<dd>INTEGER1 is greater than or equal to INTEGER2</dd> 
<dt><b>INTEGER1 -gt INTEGER2</b></dt> 
<dd>INTEGER1 is greater than INTEGER2</dd> 
<dt><b>INTEGER1 -le INTEGER2</b></dt> 
<dd>INTEGER1 is less than or equal to INTEGER2</dd> 
<dt><b>INTEGER1 -lt INTEGER2</b></dt> 
<dd>INTEGER1 is less than INTEGER2</dd> 
<dt><b>INTEGER1 -ne INTEGER2</b></dt> 
<dd>INTEGER1 is not equal to INTEGER2</dd> 
<dt><b>FILE1 -ef FILE2</b></dt> 
<dd>FILE1 and FILE2 have the same device and inode numbers</dd> 
<dt><b>FILE1 -nt FILE2</b></dt> 
<dd>FILE1 is newer (modification date) than FILE2</dd> 
<dt><b>FILE1 -ot FILE2</b></dt> 
<dd>FILE1 is older than FILE2</dd> 
<dt><b>-b FILE</b></dt> 
<dd>FILE exists and is block special</dd> 
<dt><b>-c FILE</b></dt> 
<dd>FILE exists and is character special</dd> 
<dt><b>-d FILE</b></dt> 
<dd>FILE exists and is a directory</dd> 
<dt><b>-e FILE</b></dt> 
<dd>FILE exists</dd> 
<dt><b>-f FILE</b></dt> 
<dd>FILE exists and is a regular file</dd> 
<dt><b>-g FILE</b></dt> 
<dd>FILE exists and is set-group-ID</dd> 
<dt><b>-G FILE</b></dt> 
<dd>FILE exists and is owned by the effective group ID</dd> 
<dt><b>-h FILE</b></dt> 
<dd>FILE exists and is a symbolic link (same as <b>-L</b>)</dd> 
<dt><b>-k FILE</b></dt> 
<dd>FILE exists and has its sticky bit set</dd> 
<dt><b>-L FILE</b></dt> 
<dd>FILE exists and is a symbolic link (same as <b>-h</b>)</dd> 
<dt><b>-N FILE</b></dt> 
<dd>FILE exists and has been modified since it was last read</dd> 
<dt><b>-O FILE</b></dt> 
<dd>FILE exists and is owned by the effective user ID</dd> 
<dt><b>-p FILE</b></dt> 
<dd>FILE exists and is a named pipe</dd> 
<dt><b>-r FILE</b></dt> 
<dd>FILE exists and the user has read access</dd> 
<dt><b>-s FILE</b></dt> 
<dd>FILE exists and has a size greater than zero</dd> 
<dt><b>-S FILE</b></dt> 
<dd>FILE exists and is a socket</dd> 
<dt><b>-t FD</b></dt> 
<dd>file descriptor FD is opened on a terminal</dd> 
<dt><b>-u FILE</b></dt> 
<dd>FILE exists and its set-user-ID bit is set</dd> 
<dt><b>-w FILE</b></dt> 
<dd>FILE exists and the user has write access</dd> 
<dt><b>-x FILE</b></dt> 
<dd>FILE exists and the user has execute (or search) access</dd>
</dl>
<p>Except for <b>-h</b> and <b>-L</b>, all FILE-related tests dereference symbolic links. Beware that parentheses need to be escaped (e.g., by backslashes) for shells. INTEGER may also be <b>-l</b> STRING, which evaluates to the length of STRING.</p>
<p>Binary <b>-a</b> and <b>-o</b> are ambiguous. Use 'test EXPR1 &amp;&amp; test EXPR2' or 'test EXPR1 || test EXPR2' instead.</p>
<p>'[' honors <b>--help</b> and <b>--version</b>, but 'test' treats them as STRINGs.</p>
<p>Your shell may have its own version of test and/or [, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p> <h2>AUTHOR</h2>
<p>Written by Kevin Braunsdorf and Matthew Bradburn.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-access/">access</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/test&gt; <br/> or available locally via: info '(coreutils) test invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
