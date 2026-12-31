---

title: "mhl(1)"
name: "mhl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhl/"
description: "mhl – produce formatted listings of nmh messages"
---

<p>mhl – produce formatted listings of nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/mhl [-help] [-version] [-bell | -nobell] [-clear | -noclear] [-folder +folder] [-form formfile] [-length lines] [-width columns] [-moreproc program] [-nomoreproc] [-fmtproc program] [-nofmtproc] [files ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mhl</b> is an <b>nmh</b> command for filtering and/or displaying text messages. It is the default method of displaying text messages for <b>nmh</b> (it is the default <i>showproc</i>).</p>
<p>As with <b>more</b>, each of the messages specified as arguments (or the standard input) will be output. If more than one message file is specified, the user will be prompted prior to each one, and a &lt;RETURN&gt; or &lt;EOT&gt; will begin the output, with &lt;RETURN&gt; clearing the screen (if appropriate), and &lt;EOT&gt; (usually CTRL-D) suppressing the screen clear. An &lt;INTERRUPT&gt; (usually CTRL-C) will abort the current message output, prompting for the next message (if there is one), and a &lt;QUIT&gt; (usually CTRL- will terminate the program (without core dump).</p>
<p>The <b>-bell</b> option tells <b>mhl</b> to ring the terminal's bell at the end of each page, while the <b>-clear</b> option tells <b>mhl</b> to clear the screen at the end of each page (or output a formfeed after each message). Both of these switches (and their inverse counterparts) take effect only if the profile entry <i>moreproc</i> is defined but empty, and <b>mhl</b> is outputting to a terminal. If the <i>moreproc</i> entry is defined and non-empty, and <b>mhl</b> is outputting to a terminal, then <b>mhl</b> will cause the <i>moreproc</i> to be placed between the terminal and <b>mhl</b> and the switches are ignored. Furthermore, if the <b>-clear</b> switch is used and <i>mhl</i>'s output is directed to a terminal, then <b>mhl</b> will consult the TERM and TERMCAP environment variables to determine the user's terminal type in order to find out how to clear the screen. If the <b>-clear</b> switch is given and <b>mhl</b>'s output is not directed to a terminal (e.g., a pipe or a file), then <b>mhl</b> will send a formfeed after each message.</p>
<p>To override the default <i>moreproc</i> and the profile entry, use the <b>-moreproc</b> <i>program</i> switch. Note that <b>mhl</b> will never start a <i>moreproc</i> if invoked on a hardcopy terminal.</p>
<p>The <b>-length</b> <i>length</i> and <b>-width</b> <i>width</i> switches set the screen length and width, respectively. These default to the values indicated by TERMCAP, if appropriate, otherwise they default to 40 and 80, respectively.</p>
<p>The default format file used by <b>mhl</b> is called “<i>mhl.format</i>”. <b>mhl</b> will first search for this file in the user's <b>nmh</b> directory, and will then search in the directory <i>/etc/nmh</i>. This default can be changed by using the <b>-form</b> <i>formatfile</i> switch.</p>
<p>Finally, the <b>-folder</b> <i>+folder</i> switch sets the <b>nmh</b> folder name, which is used for the “messagename:” field described below. The environment variable <b>$mhfolder</b> is consulted for the default value, which <b>next</b>, <b>show</b>, and <b>prev</b> initialize appropriately.</p>
<p><b>mhl</b> operates in two phases: 1) read and parse the format file, and 2) process each message (file). During phase 1, an internal description of the format is produced as a structured list. In phase 2, this list is walked for each message, outputting message information under the format constraints from the format file.</p>
<p>The format file can contain information controlling screen clearing, screen size, wrap-around control, transparent text, component ordering, and component formatting. Also, a list of components to ignore may be specified, and a couple of “special” components are defined to provide added functionality. Message output will be in the order specified by the order in the format file.</p>
<p>Each line of a format file has one of the following forms:</p>
 <pre>;comment
:cleartext
variable[,variable...]
component:[variable,...]</pre> <ul> <li>A line beginning with a `;' is a comment, and is ignored.</li> <li>A line beginning with a `:' is clear text, and is output exactly as is.</li> <li>A line containing only a `:' produces a blank line in the output.</li> <li>A line beginning with “component:” defines the format for the specified component,</li> <li>Remaining lines define the global environment.</li>
</ul>
<p>For example, the line:</p>

<p>width=80,length=40,clearscreen,overflowtext=&quot;***&quot;,overflowoffset=5</p>
<p>defines the screen size to be 80 columns by 40 rows, specifies that the screen should be cleared prior to each page, that the overflow indentation is 5, and that overflow text should be flagged with “***”.</p>
<p>Following are all of the current variables and their arguments. If they follow a component, they apply only to that component, otherwise, their affect is global. Since the whole format is parsed before any output processing, the last global switch setting for a variable applies to the whole message if that variable is used in a global context (i.e., bell, clearscreen, width, length).</p>
 <pre><i>variable	type	semantics</i>
width	integer	screen width or component width
length	integer	screen length or component length
offset	integer	positions to indent “component: ”
overflowtext	string	text to use at the beginning of an
		overflow line
overflowoffset	integer	positions to indent overflow lines
compwidth	integer	positions to indent component text
		after the first line is output
uppercase	flag	output text of this component in all
		upper case
nouppercase	flag	don't uppercase
clearscreen	flag/G	clear the screen prior to each page
noclearscreen	flag/G	don't clearscreen
bell	flag/G	ring the bell at the end of each page
nobell	flag/G	don't bell
component	string/L	name to use instead of “component” for
		this component
nocomponent	flag	don't output “component: ” for this
		component
center	flag	center component on line (works for
		one-line components only)
nocenter	flag	don't center
leftadjust	flag	strip off leading whitespace on each
		line of text
noleftadjust	flag	don't leftadjust
rtrim	flag	trim whitespace at end of text lines
nortrim	flag	retain whitespace at end of text
		lines (default)
compress	flag	change newlines in text to spaces
nocompress	flag	don't compress
wrap	flag	Wrap lines that exceed width (default)
nowrap	flag	Do not perform line wrapping
split	flag	don't combine multiple fields into
		a single field
nosplit	flag	combine multiple fields into
		a single field
newline	flag	print newline at end of components
		(this is the default)
nonewline	flag	don't print newline at end of components
formatfield	string	format string for this component
		(see below)
decode	flag	decode text as RFC 2047 encoded
		header field
addrfield	flag	field contains addresses
datefield	flag	field contains dates
format	flag	Run component through formatproc filter
		(body only)
noformat	flag	Do not run component through
		formatproc filter (default)
formatarg	string	Argument to format filter</pre> <p>To specify the value of integer-valued and string-valued variables, follow their name with an equals-sign and the value. Integer-valued variables are given decimal values, while string-valued variables are given arbitrary text bracketed by double-quotes. If a value is suffixed by “/G” or “/L”, then its value is useful in a global-only or local-only context (respectively).</p>
<p>A line of the form:</p>

<p>ignores=component,...</p>
<p>specifies a list of components which are never output.</p>
<p>The component “MessageName” (case-insensitive) will output the actual message name (file name) preceded by the folder name if one is specified or found in the environment. The format is identical to that produced by the <b>-header</b> option to <b>show</b>.</p>
<p>The component “Extras” will output all of the components of the message which were not matched by explicit components, or included in the ignore list. If this component is not specified, an ignore list is not needed since all non-specified components will be ignored.</p>
<p>If “nocomponent” is <i>not</i> specified, then the component name will be output as it appears in the format file.</p>
<p>The default format file is:</p>
 <pre>; mhl.format
;
; default message filter for `show'
;
:
overflowtext=&quot;***&quot;,overflowoffset=5
leftadjust,compwidth=9
ignores=msgid,message-id,received,content-type,content-transfer-encoding,content-id
Resent-To:formatfield=&quot;%(unquote(decode{text}))&quot;
Resent-cc:formatfield=&quot;%(unquote(decode{text}))&quot;
Resent-From:formatfield=&quot;%(unquote(decode{text}))&quot;
Date:formatfield=&quot;%&lt;(nodate{text})%{text}%|%(pretty{text})%&gt;&quot;
To:formatfield=&quot;%(unquote(decode{text}))&quot;
cc:formatfield=&quot;%(unquote(decode{text}))&quot;
From:formatfield=&quot;%(unquote(decode{text}))&quot;
Subject:decode
:
extras:nocomponent
:
body:nocomponent,overflowtext=,overflowoffset=0,noleftadjust</pre> <p>The variable “formatfield” specifies a format string (see <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5)). The flag variables “addrfield” and “datefield” (which are mutually exclusive), tell <b>mhl</b> to interpret the escapes in the format string as either addresses or dates, respectively.</p>
<p>By default, <b>mhl</b> does not apply any formatting string to fields containing address or dates (see <i><a href="/docs/linux/man/5-mh-mail/">mh-mail</a></i>(5) for a list of these fields). Note that this results in faster operation since <b>mhl</b> must parse both addresses and dates in order to apply a format string to them. If desired, <b>mhl</b> can be given a default format string for either address or date fields (but not both). To do this, on a global line specify: either the flag addrfield or datefield, along with the appropriate formatfield variable string.</p>
<p>The “format” flag specifies that this component will be run through the filter program specified by the <i>formatproc</i> profile entry. This filter program is expected to read data on standard input and output data on standard output. Currently the “format” flag is only supported for the “body” component. The component name will be prefixed to the output <i>after</i> the filter has been run. The expected use of this is to filter a message body to create more pleasing text to use in a reply message. A suggested filter to use for <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1) is as follows:</p>

<p>body:component=&quot;&gt;&quot;,overflowtext=&quot;&gt;&quot;,overflowoffset=0,format,nowrap</p>
<p>The <b>-fmtproc</b> and <b>-nofmtproc</b> switches can be used to override the <i>formatproc</i> profile entry.</p>
<p>The <i>formatarg</i> option specifies a string that is used as an argument to the format filter. This string is processed by <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) and all of the message components are available for use. Multiple <i>formatarg</i> options can be used to build up multiple arguments to the format filter.</p> <h2>FILES</h2>
<pre>^/etc/nmh/mhl.format~^The message template
^or &lt;mh-dir&gt;/mhl.format~^Rather than the standard template
^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^moreproc:~^Program to use as interactive front-end
^formatproc:~^Program to use as a filter for components that
^^have the “format” flag set.</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-show/">show</a></i>(1), <i><a href="/docs/linux/man/8-ap/">ap</a></i>(8), <i><a href="/docs/linux/man/8-dp/">dp</a></i>(8)</p> <h2>DEFAULTS</h2>
<pre>`<b>-bell</b>'
`<b>-noclear</b>'
`<b>-length 40</b>'
`<b>-width 80</b>'</pre> <h2>CONTEXT</h2>
<p>None</p> <h2>BUGS</h2>
<p>There should be some way to pass `bell' and `clear' information to the front-end.</p>
<p>The “nonewline” option interacts badly with “compress” and “split”.</p>
<p>The “format” option really should work on something other than the body component.</p>
