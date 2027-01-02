---
title: "ddtcrc(5)"
name: "ddtcrc"
section: "5"
letter: "d"
url: "/docs/linux/man/5-ddtcrc/"
description: ".ddtcrc – ddtc script configuration file."
---

<p>.ddtcrc – ddtc script configuration file.</p> <h2>DESCRIPTION</h2>
<p>This is the configuration file for ddtc. If it exists, it must be at the top of your home directory (<i>$HOME</i><i></i>). This file is optional unless you don't want to use default values.</p>
<p>Lines beginning with a number sign (`<b>#</b>') and empty lines will be ignored. Spaces at the beginning and the end of a line will also be ignored as well as tabulators. If you need spaces at the end or the beginning of a value you can use apostrophes (`<b>&quot;</b>'). An option line starts with it's name followed by a value. An equal sign is optional. A comment starts with the number sign, there can be any number of spaces and/or tab stops in front of the #. Some possible examples:</p>

<pre> # this line is ignored
 option   value
 option = value                               # this is a comment
 option        &quot;value ending with space   &quot;
</pre>
<p>You have to escape number signs with a backslash (`<b>\</b>') to use it in a value.</p>
<p>Default values are provided into square brackets, they should be suitable for most installations.</p>
<p>You can use the configuration menu from interactive mode to edit it.</p> <h2>GENERAL</h2>
<dl> 
<dt><i>base_dir</i></dt> 
<dd>base directory, sub-directory of your <i>$HOME</i><i></i> unless an absolute path (i.e. beginning with `/') is provided [ddts]</dd> 
<dt><i>comment</i></dt> 
<dd>comment string for review, a space character will be added to this string [&gt;&gt;]</dd> 
<dt><i>clean_regex</i></dt> 
<dd>regular expression to remove file with <i>clean</i> command [~\$|\.old\$|\.bak\$]</dd> 
<dt><i>language</i></dt> 
<dd>language extension to use when asking for new documents to translate or to review [none]</dd> 
<dt><i>editor</i></dt> 
<dd>text editor [sensible-editor]</dd> 
<dt><i>ddtc_bug</i></dt> 
<dd>whether reviews are sent in a special way to prevent updating ddts parts databases or not. [no] <p>Caution: if set to `<b>yes</b>', the `reply to accept modification' ddts feature doesn't work anymore and the whole language team should use ddtc. Ask your language team coordinator before setting this option.</p> </dd>
</dl> <h2>EMAIL</h2>
<dl> 
<dt><i>mail_out</i></dt> 
<dd>your email address [first found in $ENV{EMAIL}, $ENV{DEBEMAIL} or none]</dd> 
<dt><i>mail_in</i></dt> 
<dd>the mail address you want the ddts to answer to. This is the address the ddts uses for your identification so you <b>must</b> use this if you need to set <i>mail_out</i> to another value [<i>mail_out</i>]</dd> 
<dt><i>mail_server</i></dt> 
<dd>email address of the server [desc@ddtp.debian.org]</dd> 
<dt><i>mail_encoding</i></dt> 
<dd>mail encoding for mime [8bit]</dd> 
<dt><i>mail_charset</i></dt> 
<dd>mail charset for mime [ISO-8859-1 for lack of charset used by ddts]</dd> 
<dt><i>mail_self</i></dt> 
<dd>set to `<b>yes</b>' if you want to be sent a copy of outgoing mail [yes]</dd>
</dl> <h2>MENU COLORS</h2>
<p>Set text colors for clear presentation.</p>
<p>The recognized colors (all of which should be fairly intuitive) are: <b>clear</b>, <b>reset</b>, <b>dark</b>, <b>bold</b>, <b>underline</b>, <b>underscore</b>, <b>blink</b>, <b>reverse</b>, <b>concealed</b>, <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, <b>white</b>, <b>on_black</b>, <b>on_red</b>, <b>on_green</b>, <b>on_yellow</b>, <b>on_blue</b>, <b>on_magenta</b>, <b>on_cyan</b>, and <b>on_white</b>. Case is not significant. Underline and underscore are equivalent, as are clear and reset, so use whichever is the most intuitive to you. The <i>color</i> alone sets the foreground color, and <i>on_color</i> sets the background color.</p>
<p>Note that not all colors are supported by all terminal types, and some terminals may not support any of these sequences. Dark, blink, and concealed in particular are frequently not implemented.</p>
<dl> 
<dt>menu_title_color</dt> 
<dd>color used for menu title [bold cyan]</dd> 
<dt>menu_letter_color</dt> 
<dd>color used for the letter to be entered [bold cyan]</dd> 
<dt>menu_text_color</dt> 
<dd>color used for the menu item description [cyan]</dd>
</dl> <h2>EXAMPLE</h2>
<p>A ddtc configuration example file can be found at <i>/usr/share/doc/ddtc/ddtcrc</i>.</p> <h2>SEE ALSO</h2>
<p><b>ddtc</b>(1).</p> <h2>AUTHOR</h2>
<p>Nicolas Bertolissio &lt;bertol@debian.org&gt;</p>
