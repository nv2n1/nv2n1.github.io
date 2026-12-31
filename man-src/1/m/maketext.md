---

title: "maketext(1)"
name: "maketext"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maketext/"
description: "maketext – translate and make messages"
---

<p>maketext – translate and make messages</p> <h2>SYNOPSIS</h2>
<pre><code>  maketext [OPTION] [--domain=TEXTDOMAIN] MSGKEY [PARAM...]
  maketext [OPTION] -s MSGKEY [PARAM...]</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;maketext&quot; script translates a natural language message into the user's language, by looking up the translation in a message MO file, and process the plural transformation with Maketext.</p>
<p>The &quot;maketext&quot; script is a command-line interface to <b>Locale::Maketext::Gettext</b>(3) (and <b>Locale::Maketext</b>(3)). It can be used in shell scripts, etc, to translate, maketext and return the result. By this way, it enables Maketext to be integrated into other programming languages/systems, like bash/csh, python, PHP, C, etc. It works like the command-line program gettext.</p>
<p>For example:</p>

<pre>  % maketext -s &quot;[*,_1,virus was,viruses were] found in [*,_2,file,files].&quot; 0 1
  0 viruses were found in 1 file.
  % maketext -s &quot;[*,_1,virus was,viruses were] found in [*,_2,file,files].&quot; 1 3
  1 virus was found in 3 files.
  %
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>-d,--domain=TEXTDOMAIN</dt> 
<dd>Retrieve translated messages from TEXTDOMAIN.</dd> 
<dt>-s</dt> 
<dd>Adds a new line to the end of the output so that it behaves like the `echo' or the `gettext' command.</dd> 
<dt>-h,--help</dt> 
<dd>Display the help messages.</dd> 
<dt>-V,--version</dt> 
<dd>Display version information and exit.</dd> 
<dt>MSGKEY</dt> 
<dd>The original text used to look up translated text.</dd> 
<dt>PARAM...</dt> 
<dd>Parameters to Maketext for the plural and other text functions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TEXTDOMAIN</dt> 
<dd>TEXTDOMAIN is used to determine the text domain when the -d parameter is not given.</dd> 
<dt>TEXTDOMAINDIR</dt> 
<dd>TEXTDOMAINDIR is used to search the message catalog/MO file if it does not reside in the system locale directories.</dd>
</dl> <h2>NOTES</h2>
<p>Maketext language function override, like &quot;quant&quot; or &quot;numerate&quot;, is not available here. Suggestions are welcome.</p>
<p>The current system locale directory search order is: /usr/share/locale, /usr/lib/locale, /usr/local/share/locale, /usr/local/lib/locale. Suggestions are welcome.</p> <h2>BUGS</h2>
<p>Report bugs to imacat &lt;imacat@mail.imacat.idv.tw&gt;</p> <h2>SEE ALSO</h2>
<p><b>Locale::Maketext</b>(3), <b>Locale::Maketext::TPJ13</b>(3), <b>Locale::Maketext::Gettext</b>(3), <b>Locale::Maketext::Gettext::Functions</b>(3), <b><a href="/docs/linux/man/3-bindtextdomain/">bindtextdomain</a></b>(3), <b><a href="/docs/linux/man/3-textdomain/">textdomain</a></b>(3). Also, please refer to the official GNU gettext manual at &lt;https://www.gnu.org/software/gettext/manual/&gt;.</p> <h2>AUTHOR</h2>
<p>imacat &lt;imacat@mail.imacat.idv.tw&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2021 imacat. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
