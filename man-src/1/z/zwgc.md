---
title: "zwgc(1)"
name: "zwgc"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zwgc/"
description: "zwgc – Zephyr Windowgram Client program"
---

<p>zwgc – Zephyr Windowgram Client program</p> <h2>SYNOPSIS</h2>
<pre><code>zwgc [ -reenter ] [ -nofork ] [ -ttymode ] [ -f filename ] [ -subfile filename ] [ -loc text ] [ -default portname ] [ -disable portname ] ... [ output driver options ] [ X Toolkit options... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Zwgc</i> is the main <i>zephyr(1)</i> client. It is responsible for receiving selected zephyr notices on behalf of the user, formatting them, and displaying them using one or more of the output devices.</p>
 <h3>Selection of Zephyr Notices</h3>
<p><i>Zwgc</i> subscribes to various notice classes and instances on behalf of the user. Only notices in the subscription list will be received. The subscription list is composed of the default subscriptions (stored on the server), the user's subscriptions file, and any subscriptions made using <i>zctl</i>(1). The user's subscription file defaults to <i>$HOME/.zephyr.subs</i>, or it can be specified with the -subfile option. If &quot;-&quot; is specified as the subscription filename, the subscriptions will be read from standard input.</p>

<p>The <i>zctl</i> command is used to manipulate and change subscriptions. See the <i>zctl</i>(1) man page for details.</p>
 <h3>Zephyr Description Files</h3>
<p><i>Zwgc</i> formats its output messages according to the commands in its description file. The user's description file (<i>$HOME/.zwgc.desc</i> by default, or whatever is specified by -f) is read, or the system file is read if the user's does not exist.</p>
<p>Every time a notice is received, <i>zwgc</i> runs through the description file, and executes the appropriate commands.</p>
 <h3>Zephyr Description File Syntax</h3>
<p>A description file is simply a list of commands. Whitespace (spaces, tabs, and line breaks) is used to separate tokens. The type and amount of whitespace separating tokens is irrelevant. Comments can be delimited by # and newline (for line-oriented comments, e.g. &quot;# this is a comment&quot; on a line by itself) or by /* and */ (e.g. &quot;/* this is a comment */&quot;).</p>
 <h2>DESCRIPTION LANGUAGE</h2> <h3>Expressions</h3>
<p>Expressions are used by certain commands. They are composed from string literals, variable references, function calls, and operators. Parentheses can be used anywhere in an expression to group expressions or increase readability.</p>
<p>String literals are specified by putting the contents in &quot;double quotes&quot;.</p>
<p>Variables are set using the <b>set</b> command (see &quot;COMMANDS&quot;, below). They are referenced in an expression by using the form <i>$varname</i>. Some variables are set by default for each notice. All other variables retain their values between notice interpretations, so that if you set a variable, it retains that value until later modified.</p>
<p>Functions are called using a C-like syntax, <b>fname</b>(<i>expr1</i>,<i>expr2</i>), where <b>fname</b> is the function name and <i>expr</i><b>n</b> are the arguments.</p>
<p>Binary operators use infix notation, such as &quot;a == b&quot;.</p>
<p>Some commands use an expression list (exprlist), which is simply a set of expressions separated by whitespace (e.g. $var1 &quot;lit1&quot; $var2).</p>
 <h3>Default variables</h3>
<p>The following variables are always available:</p>
<dl> 
<dt><b>1, ...</b></dt> 
<dd>Numeric variables are assigned values corresponding to that field in the notice (the body of each notice is conceptually an array of fields, each terminated with a null character). If the number is greater than the number of fields actually in the notice, the value is &quot;&quot;. For example, the standard zwrite messages have two fields: $1 is the signature, and $2 is the text of the message.</dd> 
<dt><b>auth</b></dt> 
<dd>An indication of the authenticity of the notice. ``yes'' means the notice is authentic, ``no'' means it is not, and ``forged'' means that the message claimed to be authentic but the verification of the claim failed. The ``forged'' indication usually appears when a user has changed his Kerberos tickets with <i><a href="/docs/linux/man/1-kinit/">kinit</a></i>(1) but has not run ``zctl sub'' to register this change with the Zephyr servers.</dd> 
<dt><b>class</b></dt> 
<dd>The class of the current notice.</dd> 
<dt><b>date</b></dt> 
<dd>The date on which the notice was sent.</dd> 
<dt><b>default</b></dt> 
<dd>The default output format for the current notice</dd> 
<dt><b>error</b></dt> 
<dd>An error message from the port read/write commands.</dd> 
<dt><b>fromhost</b></dt> 
<dd>The full name of the host from which the notice appears to have been sent. <i>This is not fully reliable,</i> as the information used to determine this hostname is not guaranteed to be correct (even for authentic messages).</dd> 
<dt><b>fullsender</b></dt> 
<dd>The notice sender's name, including the zephyr realm name.</dd> 
<dt><b>instance</b></dt> 
<dd>The instance of the current notice.</dd> 
<dt><b>kind</b></dt> 
<dd>The kind of notice.</dd> 
<dt><b>message</b></dt> 
<dd>The full text of the message, with nulls converted to newlines.</dd> 
<dt><b>number_of_fields</b></dt> 
<dd>The number of fields in the message (a string representation of a decimal number).</dd> 
<dt><b>opcode</b></dt> 
<dd>The opcode of the current notice.</dd> 
<dt><b>output_driver</b></dt> 
<dd>The name of the output driver in use.</dd> 
<dt><b>port</b></dt> 
<dd>The port from which the notice was sent.</dd> 
<dt><b>realm</b></dt> 
<dd>The local zephyr realm.</dd> 
<dt><b>recipient</b></dt> 
<dd>The recipient for the current notice. If the notice is a multicast (sent to several people), the recipient is set to ``*''.</dd> 
<dt><b>sender</b></dt> 
<dd>Usually a shortened version of fullsender. If the realm of the sender is equal to the realm of the recipient, <i>sender</i> omits the realm name.</dd> 
<dt><b>time</b></dt> 
<dd>The time of day at which the notice was sent.</dd> 
<dt><b>user</b></dt> 
<dd>The full zephyr name of the user (e.g. marc@ATHENA.MIT.EDU).</dd> 
<dt><b>version</b></dt> 
<dd>The current version of <i>zwgc</i>.</dd> 
<dt><b>zephyr_version</b></dt> 
<dd>The protocol version of the notice.</dd>
</dl>
<p>All of these variables (except for error, output_driver, and version) are re-set before each notice is processed.</p>
 <h3>Functions</h3>
<p>Following is a list of functions available for use in the description file.</p>
<dl> 
<dt><b>buffer</b><i>()</i></dt> 
<dd>The contents of the current output buffer.</dd> 
<dt><b>downcase</b><i>(expr)</i></dt> 
<dd>Returns the value of <i>expr</i>, converted to lower case.</dd> 
<dt><b>get</b><i>(expr)</i></dt> 
<dd>Returns a line from the port named <i>expr</i>. If there is no text waiting on the port (e.g. the program connected to the port has not printed any output), this function will wait until it can read a line of text from the port.</dd> 
<dt><b>getenv</b><i>(expr)</i></dt> 
<dd>Returns the value of the environment variable <i>expr</i>, or the empty string if it does not exist.  </dd> 
<dt><b>lany</b><i>(expr1, expr2), </i><b>rany</b><i>(expr1, expr2)</i></dt> 
<dd>Return a number of characters equal to the length of <i>expr2</i> from the beginning (<b>lany</b>) or end (<b>rany</b>) of <i>expr1</i> (e.g. lany(&quot;1234567890&quot;,&quot;foo&quot;) would return &quot;123&quot;). If <i>expr1</i> is a variable reference, the variable is modified to remove the characters returned. If <i>expr2</i> is longer than <i>expr1</i>, the value of <i>expr1</i> is returned (and <i>expr1</i> is set to &quot;&quot;, if a variable).</dd> 
<dt><b>lbreak</b><i>(expr1, expr2), </i><b>rbreak</b><i>(expr1, expr2)</i></dt> 
<dd><i>Expr2</i> defines a set of characters. The function returns the longest initial (<b>lbreak</b>) or final (<b>rbreak</b>) string from <i>expr1</i> composed of characters <i>not</i> in this set (e.g. lbreak(&quot;characters&quot;, &quot;tuv&quot;) would return &quot;charac&quot;). If <i>expr1</i> is a variable reference, the variable is modified to remove the characters returned. If no characters in <i>expr2</i> are in <i>expr1, </i>then<i> expr1 </i> is returned (and <i>expr1</i> is set to &quot;&quot;, if a variable).</dd> 
<dt><b>lspan</b><i>(expr1, expr2), </i><b>rspan</b><i>(expr1, expr2)</i></dt> 
<dd>These functions are the negation of the <b>break</b> functions; the returned string consists of characters <i>in</i> the set defined by <i>expr2</i></dd> 
<dt><b>protect</b><i>(expr)</i></dt> 
<dd>Returns a string which will be evaluated identically to <i>expr</i>, but will not affect any surrounding environments. That is, any characters which could close outside environments are quoted, and any environments in <i>expr</i> which are not closed at the end are closed.</dd> 
<dt><b>substitute</b><i>(expr)</i></dt> 
<dd>Evaluates variable references of the form <i>$variable</i> in expr and converts $$ to $.</dd> 
<dt><b>upcase</b><i>(expr)</i></dt> 
<dd>Returns the value of <i>expr</i>, converted to upper case.</dd> 
<dt><b>verbatim</b><i>(expr)</i></dt> 
<dd>Returns a string that will be displayed exactly as <i>expr</i> looks. Anything which could be mistaken for an environment is quoted.</dd> 
<dt><b>stylestrip</b><i>(expr)</i></dt> 
<dd>Returns <i>expr</i> with all environments stripped out.</dd> 
<dt><b>zvar</b><i>(expr)</i></dt> 
<dd>Returns the value of the zephyr variable <i>expr</i>, or the empty string if it does not exist. [Zephyr variables can be set and examined with <i>zctl</i>(1).]  </dd>
</dl> <h3>Operators</h3>
<p>Following is a list of operators which can be used in the description file to compose expressions:</p>
<dl> 
<dt><i>expr1</i><b> + </b><i>expr2</i></dt> 
<dd>String concatenation of <i>expr1</i> and <i>expr2</i></dd> 
<dt><i>expr1</i><b> == </b><i>expr2</i></dt> 
<dd>True if the two expressions are equal, false otherwise.</dd> 
<dt><i>expr1</i><b> =~ </b><i>expr2</i></dt> 
<dd>True if the regular expression pattern <i>expr2</i> matches <i>expr1.</i></dd> 
<dt><i>expr1</i><b> !~ </b><i>expr2</i></dt> 
<dd>Negation of &quot;=~&quot;.</dd> 
<dt><i>expr1</i><b> != </b><i>expr2</i></dt> 
<dd>Negation of &quot;==&quot;</dd> 
<dt><i>expr1</i><b> and </b><i>expr2</i>, <i>expr1</i><b> &amp; </b><i>expr2</i></dt> 
<dd>True if <i>expr1</i> and <i>expr2</i> are both true.</dd> 
<dt><i>expr1</i><b> or </b><i>expr2</i>, <i>expr1</i><b> | </b><i>expr2</i></dt> 
<dd>True if either of <i>expr1</i> or <i>expr2</i> are true.</dd> 
<dt><b>! </b><i>expr1</i>, <b>not </b><i>expr1</i></dt> 
<dd>The logical negation of <i>expr1.</i>  </dd>
</dl> <h3>Commands</h3>
<p>Following is a list of the commands usable in the description language:</p>
<dl> 
<dt><b>appendport</b><i> expr1 expr2</i></dt> 
<dd>Creates a port called <i>expr1</i>. All output to the port will be appended to the file <i>expr2</i>. There is no input. If the file is created, its mode is set to read-write, owner only (no access for others).</dd> 
<dt><b>break</b></dt> 
<dd>Exits the innermost if, case, or while block.</dd> 
<dt><b>case </b><i>expr1</i> [ ((<b>match </b><i>expr</i> [,<i>expr ...</i>]) | <b>default</b>)<i> commands </i>] ... <b>endcase</b></dt> 
<dd>Evaluates <i>expr1</i>. Then, each of the match expressions is evaluated in order. The first time an expression matches <i>expr1</i>, then the body of commands under it is executed, and the rest of the case statement is skipped. This compare is case-insensitive. default always matches, so it should always appear as the last set of commands. See the default description file for an example of use.</dd> 
<dt><b>clearbuf</b></dt> 
<dd>Clears the output buffer (see below for details on buffering).</dd> 
<dt><b>closeinput</b><i> expr</i></dt> 
<dd>Closes the file associated with <i>expr</i>.</dd> 
<dt><b>closeoutput</b><i> expr</i></dt> 
<dd>Sends an EOF (end-of-file) to the process if <i>expr</i> was a port created by execport, or closes the file if it was created by outputport or appendport.</dd> 
<dt><b>closeport</b><i> expr</i></dt> 
<dd>Closes both input and output of <i>expr</i> as defined above.</dd> 
<dt><b>fields</b><i> variable1 ...</i></dt> 
<dd>sets the list of variables to be equal to the fields in the notice. If there are more variables than fields, the extra variables are left empty.</dd> 
<dt><b>exec</b><i> exprlist</i></dt> 
<dd>Executes a program without any input or output. A command named by <i>exprlist</i> is executed. Each expression is used as an argument to the program; the first expression names the program (it may be either an absolute pathname, or a program name; the user's PATH is searched to find simple program names).</dd> 
<dt><b>execport</b><i> expr1 exprlist</i></dt> 
<dd>Creates a port called <i>expr1</i>. A command named by <i>exprlist</i> is executed, as described above for <b>exec</b>. All output to the port is sent to the standard input of the process. Reading from the port will return the standard output of the process.</dd> 
<dt><b>exit</b></dt> 
<dd>Completes processing of the current notice. The remainder of the description file is ignored after execution of this command.</dd> 
<dt><b>if </b><i>expr1 </i><b>then </b><i>commands1</i> [<b>elseif </b><i>expr2 </i><b>then </b><i>commands2</i>] ... [<b>else </b><i>commandsn</i>] <b>endif</b></dt> 
<dd>If <i>expr1</i> evaluates to true, execute <i>commands1</i><i>, etc. [A conditional</i> <i>construct, similar to the constructs in the C shell (csh).]</i></dd> 
<dt><b>inputport</b><i> expr1 expr2</i></dt> 
<dd>Creates a port called <i>expr1</i>. All input from the port comes from the file <i>expr2</i>. There is no output.</dd> 
<dt><b>noop</b></dt> 
<dd>does nothing</dd> 
<dt><b>outputport</b><i> expr1 expr2</i></dt> 
<dd>Creates a port called <i>expr1</i>. The file <i>expr2</i> will be truncated, or created if it does not exist. All output to the port will be appended to the file <i>expr2</i>. There is no input. If the file is created, its mode is set to read-write, owner only (no access for others).</dd> 
<dt><b>print</b><i> expr1 ...</i></dt> 
<dd>adds the values of the expressions to the current output buffer. The values of the expressions are separated by spaces in the output.</dd> 
<dt><b>put [<i>expr </i>[<i>exprlist</i>]]</b></dt> 
<dd>Sends data to a port. If <i>expr</i> is provided, then it is used as the port, otherwise the port used is the port corresponding to the default output device. If <i>exprlist</i> is provided, the expressions in the list are sent to the port, separated by spaces. If it is omitted, then the contents of the output buffer are sent as the data.</dd> 
<dt><b>set</b><i> variable </i><b>=</b><i> expr</i></dt> 
<dd>sets <i>variable</i> equal to <i>expr</i>. Variable can later be referenced by <i>$variable</i>.</dd> 
<dt><b>show</b><i> text </i><b>endshow</b></dt> 
<dd>Appends text to the output buffer. This command is special, because the string does not need to be quoted. Whitespace at the beginning or end of the lines of text is ignored. The <i>endshow</i> must appear as the first token on a line (it may only be preceded on that line by whitespace). Variable substitutions and formatting commands (but not expressions or functions) are processed in the text. Example: <pre>show
   this is some text
   from: $sender
endshow</pre> </dd> 
<dt><b>while</b><i> expr </i><b>do</b><i> statements </i><b>endwhile</b></dt> 
<dd>Executes <i>statements</i> until <i>expr</i> is false.  </dd>
</dl> <h2>PORTS</h2>
<p>Ports are an abstraction encompassing all I/O forms of which zwgc is capable. There are pre-existing output ports corresponding to each of the output devices, and more ports can be created with the port commands described above.</p>
 <h2>OUTPUT</h2>
<p>The output is usually collected in the <i>output buffer</i> and saved until a <i>put</i> command sends the output to an output device (such as an X display or a terminal). The output buffer is implicitly cleared after each notice is completely processed.</p>

<p>Output devices are implemented as output ports. A message is displayed in a device-dependent manner when a string is output to the port corresponding to the output device. Formatting commands are embedded in the text as @ commands of the form @command(text). Command names are case-insensitive and consist of alphanumeric characters and underscores. Valid brackets are () [] {} and &lt;&gt;. If the command name is empty (such as in ``<b>@(foo)</b>''), then a new environment with no changes is created (This is useful to temporarily change some parameter of the output, such as the font).</p>
<p>The following output devices are supported:</p>
<dl> 
<dt>stdout</dt> 
<dd>Sends the string to standard output exactly as is.</dd> 
<dt>stderr</dt> 
<dd>Sends the string to standard error exactly as is.</dd> 
<dt>plain</dt> 
<dd>Sends the string with all formatting environments removed to standard output.</dd> 
<dt>tty</dt> 
<dd>Does formatting on the message according to @ commands embedded in the text. The output, with appropriate mode-changing sequences, is sent to the standard output. The appropriate characteristics of the display are taken from the TERMCAP entry (see <i><a href="/docs/linux/man/5-termcap/">termcap</a></i>(5)) for the terminal named by the TERM environment variable. Supported @ commands are:</dd>
</dl> <dl> 
<dt>@roman</dt> 
<dd>Roman (plain) letters (turns off all special modes).</dd> 
<dt>@b or @bold</dt> 
<dd>Bold letters. If not available, reverse video, else underline.</dd> 
<dt>@i or @italic</dt> 
<dd>Italic letters (underlining, if available).</dd> 
<dt>@beep</dt> 
<dd>&quot;bl&quot; termcap entry, else &quot;^G&quot; (beep the terminal); limited to once per message.</dd> 
<dt>@l or @left</dt> 
<dd>left aligned</dd> 
<dt>@c or @center</dt> 
<dd>center aligned</dd> 
<dt>@r or @right</dt> 
<dd>right aligned</dd>
<dd>Other @-commands are silently ignored.</dd></dl>
<dl> 
<dt>X</dt> 
<dd>Displays one window per string output to the port. The output is formatted according to @ commands embedded in the string. Supported @ commands are:</dd>
</dl> <dl> 
<dt>@roman</dt> 
<dd>turns off @italic and @bold</dd> 
<dt>@b or @bold</dt> 
<dd>turns on boldface</dd> 
<dt>@i or @italic</dt> 
<dd>turns on italics</dd> 
<dt>@l or @left</dt> 
<dd>left aligned</dd> 
<dt>@c or @center</dt> 
<dd>center aligned</dd> 
<dt>@r or @right</dt> 
<dd>right aligned</dd> 
<dt>@large</dt> 
<dd>large type size</dd> 
<dt>@medium</dt> 
<dd>medium type size</dd> 
<dt>@small</dt> 
<dd>small type size</dd> 
<dt>@beep</dt> 
<dd>Ring the X bell (limited to once per message)</dd> 
<dt>@font</dt> 
<dd>sets the current font to the font specified in the contents of the environment (e.g. @font(fixed)). This will remain in effect for the rest of the environment (a temporary change can be achieved by enclosing the font-change in an @(...) environment). If the named font is not available, the font ``fixed'' is used instead.</dd> 
<dt>@color</dt> 
<dd>sets the color to the color specified in the contents of the environment. The color name should appear in the X color name database. This color will remain in effect for the rest of the environment. If the named color is not available, the default foreground color is used.</dd>
<dd>Any other environment name not corresponding to the above environment names will set the current ``substyle.''</dd> 
 
<dd>The attributes of a given block of text are determined by any active environments, evaluated in the context of the current style and substyle.</dd> 
 
<dd>The style is specific to each window. Its name has three dot (``.'') separated fields, which are by default the values of the class, instance, and recipient variables, with all dots changed to underscores (``_'') and all letters converted to lowercase. The style can be altered by setting the <i>style</i> variable. Note that it <b>must always</b> have exactly two ``.'' characters in it.</dd> 
 
<dd>The substyle is determined by @ commands in the message text.</dd> 
 
<dd>Zwgc variables which the X output device reads are:</dd></dl> <dl> 
<dt>default_X_geometry</dt> 
<dd>default geometry for notices, set from resources</dd> 
<dt>X_geometry</dt> 
<dd>overrides geometry in resource file, if set</dd> 
<dt>default_X_background</dt> 
<dd>default background color for notices, set from resources</dd> 
<dt>X_background</dt> 
<dd>overrides bgcolor in resource file, if set</dd> 
<dt>style</dt> 
<dd>style, as described above</dd>
<dd>The expected geometry values are described below.</dd> 
 
<dd>The fonts and color for a piece of text are determined by the styles defined in the X resources file. The following resources relating to text style are used by zwgc:</dd></dl> <dl> 
<dt>zwgc.style.<i>stylenames</i>.geometry</dt> 
<dd>geometry for messages of the specified style</dd> 
<dt>zwgc.style.<i>stylenames</i>.background</dt> 
<dd>background color for messages of the specified style</dd> 
<dt>zwgc.style.<i>stylenames</i>.substyle.<i>substylename</i>.fontfamily</dt> 
<dd>fontfamily name for the specified style and substyle</dd> 
<dt>zwgc.style.<i>stylenames</i>.substyle.<i>substylename</i>.foreground</dt> 
<dd>foreground color for the specified style and substyle</dd> 
<dt>zwgc.fontfamily.<i>fontfamilyname</i>.<i>size</i>.<i>face</i></dt> 
<dd>specifies the fonts for a given fontfamily. <i>size</i> is one of small, medium, or large, and <i>face</i> is one of roman, bold, italic, or bolditalic.</dd>
<dd>The best way to get started in customizing X resources for <i>zwgc</i> is to examine the default application resources and other users' resources to understand how they specify the default appearance.  </dd></dl> <h2>X RESOURCES</h2>
<p>Other X resources used by <i>zwgc</i> are listed below. Entries like</p>

<pre>zwgc*option: value
Zwgc*option: value
zwgc.option: value
*option: value
.option: value
</pre>
<p>will work.</p>
<p>An entry labeled with zwgc*option in any of the sources takes precedence over Zwgc*option, which takes precedence over *option entries. The following sources are searched in order:</p>
<pre>command-line arguments (-xrm)
contents of file named by XENVIRONMENT environment variable
X server resource database (see <i>xrdb</i>(1))
application resources file
</pre>
<p>Logical values can be ( Yes On True T ) or ( No Off False nil ).</p>
<dl> 
<dt><b>OPTION:</b></dt> 
<dd><b>MEANING [default]:</b></dd> 
<dt>cursorCode</dt> 
<dd>number of a code from the cursorfont (should be an even integer, see <i>&lt;X11/cursorfont.h&gt;</i>) to use for the windows.</dd> 
<dt>foreground</dt> 
<dd>Primary foreground color</dd> 
<dt>Foreground</dt> 
<dd>Secondary foreground color (if foreground not set) [BlackPixel is the default if neither is set]</dd> 
<dt>background</dt> 
<dd>Primary background color</dd> 
<dt>Background</dt> 
<dd>Secondary background color (if background not set) [WhitePixel is the default if neither is set]</dd> 
<dt>borderColor</dt> 
<dd>Primary border color</dd> 
<dt>BorderColor</dt> 
<dd>Secondary border color (if borderColor not set) [BlackPixel is the default if neither is set]</dd> 
<dt>pointerColor</dt> 
<dd>Primary mouse pointer color [foreground color is the default if not set]</dd> 
<dt>reverseVideo</dt> 
<dd>(logical) Toggles foreground and background (and border, if it matches foreground or background).</dd> 
<dt>ReverseVideo</dt> 
<dd>Secondary toggle, if reverseVideo is not set. [off is the default if neither is set]</dd> 
<dt>borderWidth</dt> 
<dd>Primary border width selector</dd> 
<dt>BorderWidth</dt> 
<dd>Secondary border width selector (if borderWidth is not set) [1 is the default value if neither is set]</dd> 
<dt>internalBorder</dt> 
<dd>Primary border between edge and text</dd> 
<dt>InternalBorder</dt> 
<dd>Secondary selector (if internalBorder not set) [2 is the default value if neither is set]</dd> 
<dt>geometry</dt> 
<dd>Primary POSITION (not size) geometry specifier. The geometry should be of the form &quot;{+|-}x{+|-}y&quot;, specifying an (x,y) coordinate for a corner of the window displaying the notice. The interpretation of positive and negative location specifications follows the X conventions. A special location of `c' for either x or y indicates that the window should be centered along that axis. Example: a geometry of &quot;+0+c&quot; specifies the window should be at the top of the screen, centered horizontally.</dd> 
<dt>Geometry</dt> 
<dd>Secondary position specifer. [+0+0 is the default if neither is set.]</dd> 
<dt>resetSaver</dt> 
<dd>(logical) Primary value to force screen to unsave when a message first appears.</dd> 
<dt>ResetSaver</dt> 
<dd>(logical) Secondary value to force screen to unsave. [default True]</dd> 
<dt>reverseStack</dt> 
<dd>(logical) Primary value to specify that zwgc should attempt to stack WindowGram windows such that the oldest messages normally show on top. Some X window managers may silently ignore <i>zwgc</i>'s attempts to restack its windows. This option can cause some unusual interactions with other windows if the user manually restacks either the other windows or the WindowGram windows.</dd> 
<dt>ReverseStack</dt> 
<dd>Secondary value to enable reverse stacking. [default False]</dd> 
<dt>title</dt> 
<dd>(string) Primary window title</dd> 
<dt>Title</dt> 
<dd>Secondary window title [defaults to the last pathname component of the program name, usually &quot;zwgc&quot;]</dd> 
<dt>transient</dt> 
<dd>(logical) Primary value which determines if zephyrgram windows will be created with the <b>WM_TRANSIENT_FOR</b> property set. If this resource is true, the property will be set, telling certain windowmanagers to treat zephyrgram windows specially. For instance, <i>twm</i> will not put decorations on transient windows, <i>mwm</i> will not let you iconify them, and <i>uwm</i> ignores the resource entirely.</dd> 
<dt>Transient</dt> 
<dd>Secondary transient determining value [default False]</dd> 
<dt>allDesktops</dt> 
<dd>(logical) Primary value which determines if zephyrgram windows should appear on all desktops, for those window managers which support multiple desktops (sometimes referred to as workspaces). When this resource is true (the default), <i>zwgc</i> sets the <b>_NET_WM_DESKTOP</b> property to 0xFFFFFFFF for each zephyrgram window, indicating that it should appear on all desktops.</dd> 
<dt>AllDesktops</dt> 
<dd>Secondary value determining whether zephyrgram windows should appear on all desktops.</dd> 
<dt>scrollDelete</dt> 
<dd>(logical) If true, scrolling over a zgram will cause it to be deleted</dd> 
<dt>ScrollDelete</dt> 
<dd>Secondary value to enable deletion of a zgram by scrolling over it [default False]</dd> 
<dt>enableDelete</dt> 
<dd>(logical) If true, zwgc creates a WM_PROTOCOLS property on all zgrams, with WM_DELETE_WINDOW as contents.</dd> 
<dt>EnableDelete</dt> 
<dd>Secondary value to enable WM_DELETE_WINDOW protocol on zgrams [default False]</dd> 
<dt>minTimeToLive</dt> 
<dd>Primary value which specifies the minimum amount of time (``minimum time to live'') a WindowGram must be on-screen (in milliseconds) until it can be destroyed. This feature is useful to avoid accidentally clicking on new WindowGrams when trying to delete old ones.</dd> 
<dt>MinTimeToLive</dt> 
<dd>Secondary value of ``minimum time to live.''</dd> 
<dt>iconName</dt> 
<dd>(string) Primary icon name</dd> 
<dt>IconName</dt> 
<dd>Secondary icon name [defaults to the last pathname component of the program name, usually &quot;zwgc&quot;]</dd> 
<dt>name</dt> 
<dd>(string) Primary window class name</dd> 
<dt>name</dt> 
<dd>Secondary window class name [defaults to the last pathname component of the program name, usually &quot;zwgc&quot;]</dd> 
<dt>synchronous</dt> 
<dd>(logical) Primary X synchronous mode specifier. On means to put the X library into synchronous mode.</dd> 
<dt>Synchronous</dt> 
<dd>Secondary X synchronous mode specifier. [default is `off']</dd>
</dl>
<p>The window class is always &quot;Zwgc&quot;.</p> <h2>X BUTTONS</h2>
<p>Clicking and releasing any button without the shift key depressed while the pointer remains inside a WindowGram window will cause it to disappear. If the pointer leaves the window while the button is depressed, the window does not disappear; this provides a way to avoid accidentally losing messages.</p>
<p>If the control button is held down while clicking on a WindowGram, then that WindowGram and all windowgrams under the point where the button is released will be erased.</p>
<p><b>WARNING:</b> If you do this with too many WindowGrams under the mouse, it is possible for your subscriptions to be lost. If <i>zctl retrieve</i> returns nothing, then issue a <i>zctl load</i> command to re-subscribe to your default set of subscriptions. If you use znol, then <i>znol</i> <i>-q &amp;</i> will restore the subscriptions you need for <i>znol</i>.</p>
<p>Portions of the text of a message may be selected for &quot;pasting&quot; into other X applications by using the shift key in cooperation with the pointer buttons. Holding the Shift key while depressing Button1 (usually the left button) will set a marker at the text under the pointer. Dragging the pointer with Shift-Button1 still depressed extends the selection from the start point, until the button is released. The end of the selection may also be indicated by releasing Button1, holding down the Shift key, and pressing Button3 (usually the right button) at the desired endpoint of the selection. The selection will appear with the text and background colors reversed.</p>
 <h2>ADDITIONAL X FEATURES</h2>
<p>If <i>zwgc</i> receives a WM_DELETE_WINDOW, it destroys the zephyrgram as if it were clicked on.</p>
<p>If a zephyrgram is unmapped, it is removed from the stacking order used by reverseStack.</p>
 <h2>COMMAND LINE</h2>
<p><i>zwgc</i> is normally invoked from <i>$HOME/.xsession</i> in the foreground. When it has successfully set your location and obtained subscriptions, it will put itself into the background (unless the -nofork option has been specified). At this point it is safe to invoke additional zephyr commands, such as <i>znol</i>(1). (You can also put these commands in the <i>initprogs</i> Zephyr variable; the value of this variable is passed as the argument to the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) library call during initialization.) <i>zwgc</i> will exit with an exit status of 0 if it was able to open the X display successfully or 1 if it couldn't open the display and the Zephyr variable <i>fallback</i> was set to ``false''. If <i>fallback</i> is set to ``true'', <i>zwgc</i> will fall back to ``ttymode'' (making the tty driver the default output device) if it can't open the X display. If <i>fallback</i> is not set and the display cannot be opened, <i>zwgc</i> prints an explanatory message and exits with a status of 1.</p>
<p>If the <i>-ttymode</i> option is specified, <i>zwgc</i> will ignore any X display and use the terminal as its primary output device. This flag overrides any setting of the fallback variable.</p>
<p>If the <i>-loc</i> option is specified, <i>zwgc</i> will use the specified string as the tty field for the location it sets. This allows users to potentially specify more useful auxiliary information than their ttys or display names.</p>
<p>The <i>-reenter</i> option is provided for compatibility with the previous version of <i>zwgc</i>.</p>
<p><i>zwgc</i> will exit cleanly (unset location and cancel subscriptions) on:</p>
<pre>	SIGTERM
	SIGHUP
	XIOError (with a message to stderr)</pre><p>SIGHUP is what it expects to get upon logout. Also, the signals SIGINT, SIGQUIT, and SIGTSTP are ignored because they can be sent inadvertently, and bizarre side-effects can result. If you want them to be acted on, then run <i>zwgc -nofork &amp;</i></p><p>If <i>zwgc</i> receives a SIGUSR1, it will rewrite the file used to store the WindowGram port number ($WGFILE or /tmp/wg.<i>uid</i>), in the event that the file has been lost.</p> <h2>CONTROL MESSAGES</h2>
<p>In order to allow some special user controls over the behavior of <i>zwgc</i>, certain Zephyr control notices can be sent directly to <i>zwgc</i> using the <i>zctl</i>(1) program. Currently implemented controls are</p>
<dl> 
<dt>wg_read</dt> 
<dd>tell <i>zwgc</i> to re-read the current description file.</dd> 
<dt>wg_shutdown</dt> 
<dd>tell <i>zwgc</i> to cancel all subscriptions and stop acting on incoming notices. <i>zwgc</i> saves the subscriptions that were in effect at the time of the shutdown so that it can restore them later if needed.</dd> 
<dt>wg_startup</dt> 
<dd>tell <i>zwgc</i> to restart from being shutdown and reinstall the saved subscriptions.</dd>
</dl>
<p>Other control messages may be implemented in the future.</p>
 <h2>EXAMPLES</h2>
<p>For an example of a description file, see <i>/etc/zephyr/zwgc.desc</i>. For an example of X resources, see <i>/etc/zephyr/zwgc_resources</i>.</p>
 <h2>BUGS</h2>
<p>The X selection code can highlight the wrong portions of messages containing formatted text placed with the @center() or @right() directives.</p>
<p>If you are using Kerberos support and get new tickets (using ``kinit''), you must send a subscription notice to the server (using a command such as ``zctl load /dev/null'') or all received Zephyr notices will appear to be unauthentic. (If all received Zephyr notices appear to be forged, your tickets have probably expired, in which case you must get new tickets and then run ``zctl load /dev/null''.)</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.zwgc.desc</dt> 
<dd>Default location of user's description file</dd> 
<dt>/etc/zephyr/zwgc.desc</dt> 
<dd>System-wide description file</dd> 
<dt>/etc/zephyr/zwgc_resources</dt> 
<dd>Default X application resources.</dd> 
<dt>$ZEPHYR_VARS or $HOME/.zephyr.vars</dt> 
<dd>File containing variable definitions</dd> 
<dt>$HOME/.zephyr.subs</dt> 
<dd>Supplementary subscription file</dd> 
<dt>$HOME/.Xresources</dt> 
<dd>Standard X resources file</dd> 
<dt>$WGFILE or /tmp/wg.<i>uid</i></dt> 
<dd>File used to store WindowGram port number for other clients</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-csh/">csh</a>(1), <a href="/docs/linux/man/1-kinit/">kinit</a>(1), <a href="/docs/linux/man/1-xrdb/">xrdb</a>(1), zctl(1), zephyr(1), znol(1), X(1), <a href="/docs/linux/man/3-getenv/">getenv</a>(3), <a href="/docs/linux/man/3-system/">system</a>(3), <a href="/docs/linux/man/5-termcap/">termcap</a>(5), zephyrd(8), zhm(8) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>AUTHORS</h2>
<pre>John Carr (MIT/Project Athena) &lt;jfc@athena.mit.edu&gt;
Marc Horowitz (MIT/Project Athena) &lt;marc@athena.mit.edu&gt;
Mark Lillibridge (MIT/Project Athena) &lt;mdl@CS.CMU.EDU&gt;</pre> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1989 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
