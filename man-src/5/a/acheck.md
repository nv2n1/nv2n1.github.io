---
title: "acheck(5)"
name: "acheck"
section: "5"
letter: "a"
url: "/docs/linux/man/5-acheck/"
description: ".acheck – Acheck configuration file"
---

<p>.acheck – Acheck configuration file</p> <h2>DESCRIPTION</h2>
<p>This is the configuration file for acheck. If it exists, it must be at the top of your home directory (<i></i><i>$HOME</i><i></i>). This file is optional unless you don't want to use default values.</p>
<p>Lines beginning with a number sign (`<b>#</b>') and empty lines will be ignored. Spaces at the beginning and the end of a line will also be ignored as well as tabulators. If you need spaces at the end or the beginning of a value you can use apostrophes (`<b>&quot;</b>'). An option line starts with it's name followed by a value. An equal sign is optional. A comment starts with the number sign, there can be any number of spaces and/or tab stops in front of the #. Some possible examples:</p>

<pre> # this line is ignored
 option   value
 option = value                               # this is a comment
 option        &quot;value ending with space   &quot;
</pre>
<p>You have to escape number signs with a backslash (`<b>\</b>') to use it in a value.</p>
<p>Default values are provided into square brackets, they should be suitable for most installations.</p> <h2>SPELLING</h2>
<p>Define if you want to use ispell for checking spelling and how to use it.</p>
<dl> 
<dt><i>check_spelling</i></dt> 
<dd>use Aspell for spelling if set to `<b>yes</b>' [yes]</dd> 
<dt><i>dictionary</i></dt> 
<dd>Language dictionary to use with Aspell, use default if empty [empty]</dd> 
<dt><i>word_letters</i></dt> 
<dd>regular expression to define characters allowed to write a word, pattern matches according locale [\w]</dd> 
<dt><i></i><i>$review_mode</i><i></i></dt> 
<dd>set to `<b>yes</b>' if you want review comments to be added in the output file after parsed line, otherwise just fix error [no]</dd>
</dl> <h2>COLORS</h2>
<p>Set text colors for clear presentation.</p>
<p>The recognized colors (all of which should be fairly intuitive) are: <b>clear</b>, <b>reset</b>, <b>dark</b>, <b>bold</b>, <b>underline</b>, <b>underscore</b>, <b>blink</b>, <b>reverse</b>, <b>concealed</b>, <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, <b>white</b>, <b>on_black</b>, <b>on_red</b>, <b>on_green</b>, <b>on_yellow</b>, <b>on_blue</b>, <b>on_magenta</b>, <b>on_cyan</b>, and <b>on_white</b>. Case is not significant. Underline and underscore are equivalent, as are clear and reset, so use whichever is the most intuitive to you. The <i>color</i> alone sets the foreground color, and <i>on_color</i> sets the background color.</p>
<p>Note that not all colors are supported by all terminal types, and some terminals may not support any of these sequences. Dark, blink, and concealed in particular are frequently not implemented.</p>
<dl> 
<dt><i>error_color</i></dt> 
<dd>color used to highlight errors, this should highlight space characters [bold on_red]</dd> 
<dt><i>fix_color</i></dt> 
<dd>color used to highlight suggestions, this should highlight space characters [bold on_green]</dd> 
<dt><i>error_head_color</i></dt> 
<dd>color used to display the error line header [bold red]</dd> 
<dt><i>error_color</i></dt> 
<dd>color used to display the suggestion line header [bold green]</dd> 
<dt><i>comment_color</i></dt> 
<dd>color used for comments and hints [cyan]</dd>
</dl> <h2>OTHERS</h2>
<dl> 
<dt><i>bak_ext</i></dt> 
<dd>extension for backup files [bak]</dd> 
<dt><i>comment</i></dt> 
<dd>comment string for review [&gt;&gt; ]</dd> 
<dt><i>debug</i></dt> 
<dd>verbosity level [0]</dd>
</dl>
<p>Verbosity Levels:</p>
<dl> 
<dt><i>0</i> quiet, normal</dt> 
<dd>only warnings and errors</dd> 
<dt><i>1</i> debug</dt> 
<dd>names of subroutines</dd> 
<dt><i>2</i> debug verbose</dt> 
<dd>names and arguments of subroutines</dd> 
<dt><i>3</i> .. <i>5</i> debug very verbose</dt> 
<dd>output parsing and checking details</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-acheck/">acheck</a></i>(1), <i><a href="/docs/linux/man/5-acheck-rules/">acheck-rules</a></i>(5)</p> <h2>AUTHOR</h2>
<p>Nicolas Bertolissio &lt;bertol@debian.org&gt;</p>
