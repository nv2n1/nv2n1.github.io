---

title: "gettext(1)"
name: "gettext"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gettext/"
description: "gettext – translate message"
---

<p>gettext – translate message</p> <h2>SYNOPSIS</h2>
<pre><code>gettext [OPTION] [[TEXTDOMAIN] MSGID]
  
  gettext [OPTION] -s [MSGID]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gettext</b> program translates a natural language message into the user's language, by looking up the translation in a message catalog.</p>
<p>Display native language translation of a textual message.</p> <h3>Options and arguments:</h3>
<dl> 
<dt><b>-d</b>, <b>--domain</b>=<i>TEXTDOMAIN</i></dt> 
<dd>retrieve translated messages from TEXTDOMAIN</dd> 
<dt><b>-c</b>, <b>--context</b>=<i>CONTEXT</i></dt> 
<dd>specify context for MSGID</dd> 
<dt><b>-e</b></dt> 
<dd>enable expansion of some escape sequences</dd> 
<dt><b>-n</b></dt> 
<dd>suppress trailing newline</dd> 
<dt><b>-E</b></dt> 
<dd>(ignored for compatibility)</dd> 
<dt>[TEXTDOMAIN] MSGID</dt> 
<dd>retrieve translated message corresponding to MSGID from TEXTDOMAIN</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p>If the TEXTDOMAIN parameter is not given, the domain is determined from the environment variable TEXTDOMAIN. If the message catalog is not found in the regular directory, another location can be specified with the environment variable TEXTDOMAINDIR. When used with the <b>-s</b> option the program behaves like the 'echo' command. But it does not simply copy its arguments to stdout. Instead those messages found in the selected catalog are translated. Standard search directory: /usr/share/locale</p> <h2>AUTHOR</h2>
<p>Written by Ulrich Drepper.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1995-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gettext</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gettext</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gettext</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
