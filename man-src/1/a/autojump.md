---
title: "autojump(1)"
name: "autojump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autojump/"
description: "autojump – Sometimes it's convenient to jump to a child directory (sub-directory of current directory) rather than typing out the full name."
---

<h3>NAME</h3>
<p>autojump - a faster way to navigate your filesystem</p> <h3>DESCRIPTION</h3>
<p>autojump is a faster way to navigate your filesystem. It works by maintaining a database of the directories you use the most from the command line.</p>
<p><i>autojump must be loaded before it can be used.</i></p>
<p><i>Directories must be visited first before they can be jumped to.</i></p> <h3>USAGE</h3>
<p>j<i> is a convenience wrapper function around autojump</i>. Any option that can be used with autojump<i> can be used with</i> <i>j</i> and vice versa.</p>

<dl> 
<dt>•</dt> 
<dd>Load autojump</dd>
<dd> <pre>. /usr/share/autojump/autojump.sh
<i></i></pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Jump To A Directory That Contains foo<i>:</i></dd>
<dd> <pre>j foo
<i></i></pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Jump To A Child Directory:</dd>
</dl> <p>Sometimes it's convenient to jump to a child directory (sub-directory of current directory) rather than typing out the full name.</p>
<dl> 
 
<dd> <pre>jc bar
<i></i></pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Open File Manager To Directories (instead of jumping):</dd>
</dl> <p>Instead of jumping to a directory, you can open a file explorer window (Mac Finder, Windows Explorer, GNOME Nautilus, etc.) to the directory instead.</p>
<dl> 
 
<dd> <pre>jo music
<i></i></pre> </dd>
</dl>
<p>Opening a file manager to a child directory is also supported:</p>
<dl> 
 
<dd> <pre>jco images
<i></i></pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Using Multiple Arguments:</dd>
</dl> <p>Let's assume the following database:</p>
<dl> 
 
<dd> <pre>30   /home/user/mail/inbox
10   /home/user/work/inbox
<i></i></pre> </dd>
</dl>
<p>j in<i> would jump into /home/user/mail/inbox as the higher</i> <i>weighted entry.</i> <i>However you can pass multiple arguments to autojump to prefer a</i> <i>different entry.</i> <i>In the above example, j w in</i> would then change directory to /home/user/work/inbox.</p> <p>For more options refer to help:</p>
<dl> 
 
<dd> <pre>autojump --help
<i></i></pre> </dd>
</dl> <h3>KNOWN ISSUES</h3>
<dl> 
<dt>•</dt> 
<dd>autojump does not support directories that begin with -<i>.</i></dd> 
<dt>•</dt> 
<dd>For bash users, autojump keeps track of directories by modifying $PROMPT_COMMAND<i>.</i> <i>Do not overwrite $PROMPT_COMMAND</i>:</dd>
<dd> <pre>export PROMPT_COMMAND=&quot;history -a&quot;
<i></i></pre> </dd></dl>
<p>Instead append to the end of the existing $PROMPT_COMMAND:</p>
<dl> 
 
<dd> <pre>export PROMPT_COMMAND=&quot;${PROMPT_COMMAND:+$PROMPT_COMMAND ;} history -a&quot;
<i></i></pre> </dd>
</dl> <h3>REPORTING BUGS</h3>
<p>For any questions or issues please visit:</p>
<dl> 
 
<dd> <pre>https://github.com/joelthelion/autojump/issues
<i></i></pre> </dd>
</dl> <h3>AUTHORS</h3>
<p>autojump was originally written by Joël Schaerer, and currently maintained by William Ting. More contributors can be found in AUTHORS<i>.</i></p> <h3>COPYRIGHT</h3>
<p>Copyright © 2016 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
