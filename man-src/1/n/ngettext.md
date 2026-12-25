---

title: "ngettext(1)"
name: "ngettext"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ngettext/"
description: "ngettext – translate message and choose plural form"
---

<p>ngettext – translate message and choose plural form</p> <h2>SYNOPSIS</h2>
<pre><code>ngettext [OPTION] [TEXTDOMAIN] MSGID
    MSGID-PLURAL COUNT</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ngettext</b> program translates a natural language message into the user's language, by looking up the translation in a message catalog, and chooses the appropriate plural form, which depends on the number <i>COUNT</i> and the language of the message catalog where the translation was found.</p>
<p>Display native language translation of a textual message whose grammatical form depends on a number.</p> <h3>Options and arguments:</h3>
<dl> 
<dt><b>-d</b>, <b>--domain</b>=<i>TEXTDOMAIN</i></dt> 
<dd>retrieve translated message from TEXTDOMAIN</dd> 
<dt><b>-c</b>, <b>--context</b>=<i>CONTEXT</i></dt> 
<dd>specify context for MSGID</dd> 
<dt><b>-e</b></dt> 
<dd>enable expansion of some escape sequences</dd> 
<dt><b>-E</b></dt> 
<dd>(ignored for compatibility)</dd> 
<dt>[TEXTDOMAIN]</dt> 
<dd>retrieve translated message from TEXTDOMAIN</dd> 
<dt>MSGID MSGID-PLURAL</dt> 
<dd>translate MSGID (singular) / MSGID-PLURAL (plural)</dd> 
<dt>COUNT</dt> 
<dd>choose singular/plural form based on this value</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p>If the TEXTDOMAIN parameter is not given, the domain is determined from the environment variable TEXTDOMAIN. If the message catalog is not found in the regular directory, another location can be specified with the environment variable TEXTDOMAINDIR. Standard search directory: /usr/share/locale</p> <h2>AUTHOR</h2>
<p>Written by Ulrich Drepper and Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1995-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ngettext</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ngettext</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ngettext</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
