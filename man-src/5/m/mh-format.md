---
title: "mh-format(5)"
name: "mh-format"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mh-format/"
description: "mh-format – formatting language for nmh message system"
---

<p>mh-format – formatting language for nmh message system</p> <h2>DESCRIPTION</h2>
<p>Several <b>nmh</b> commands utilize either a <i>format</i> string or a <i>format</i> file during their execution. For example, <b>scan</b> uses a format string to generate its listing of messages; <b>repl</b> uses a format file to generate message replies, and so on.</p>
<p>There are a number of scan listing formats available, including <i>nmh/etc/scan.time</i>, <i>nmh/etc/scan.size</i>, and <i>nmh/etc/scan.timely</i>. Look in <i>/etc/nmh</i> for other <b>scan</b> and <b>repl</b> format files which may have been written at your site.</p>
<p>You can have your local <b>nmh</b> expert write new format commands or modify existing ones, or you can try your hand at it yourself. This manual section explains how to do that. Note: some familiarity with the C <b>printf</b> routine is assumed.</p>
<p>A format string consists of ordinary text combined with special, multi-character, escape sequences which begin with `%'. When specifying a format string, the usual C backslash characters are honored: `\b', `\f', `\n', `\r', and `\t'. Continuation lines in format files end with `\' followed by the newline character. A literal `%' can be inserted into a format file by using the sequence `%%'.</p> <h3>SYNTAX</h3>
<p>Format strings are built around <i>escape sequences</i>. There are three types of escape sequence: header <i>components</i>, built-in <i>functions</i>, and flow <i>control</i>. Comments may be inserted in most places where a function argument is not expected. A comment begins with `%;' and ends with a (non-escaped) newline.</p> <h3>Component escapes</h3>
<p>A <i>component</i> escape is specified as `%{<i>component</i>}', and exists for each header in the message being processed. For example, `%{<i>date</i>}' refers to the “Date:” field of the message. All component escapes have a string value. Such values are usually compressed by converting any control characters (tab and newline included) to spaces, then eliding any leading or multiple spaces. Some commands, however, may interpret some component escapes differently; be sure to refer to each command's manual entry for details. Some commands (such as <i><a href="/docs/linux/man/8-ap/">ap</a></i>(8) and <i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1)<i>)</i> use a special component `%{<i>text</i>}' to refer to the text being processed; see their respective man pages for details and examples.</p> <h3>Function escapes</h3>
<p>A <i>function</i> escape is specified as `%(<i>function</i>)'. All functions are built-in, and most have a string or integer value. A function escape may take an <i>argument</i>. The argument follows the function escape (and any separating whitespace is discarded) as in the following example:</p>
 <pre>%(<i>function</i> <i>argument</i>)</pre> <p>In addition to literal numbers or strings, the argument to a function escape can be another function, or a component, or a control escape. When the argument is a function or a component, the argument is specified without a leading `%'. When the argument is a control escape, it is specified with a leading `%'.</p> <h3>Control escapes</h3>
<p>A <i>control</i> escape is one of: `%&lt;', `%?', `%|', or `%&gt;'. These are combined into the conditional execution construct:</p>
 <pre>%&lt; <i>condition</i> <i>format-text</i>
%? <i>condition</i> <i>format-text</i>
    ...
%| <i>format-text</i>
%&gt;</pre> <p>(Extra white space is shown here only for clarity.) These constructs, which may be nested without ambiguity, form a general <b>if-elseif-else-endif</b> block where only one of the format-texts is interpreted. In other words, `%&lt;' is like the &quot;if&quot;, `%?' is like the &quot;elseif&quot;, `%|' is like &quot;else&quot;, and `%&gt;' is like &quot;endif&quot;.</p>
<p>A `%&lt;' or `%?' control escape causes its condition to be evaluated. This condition is a <i>component</i> or <i>function</i>. For components and functions whose value is an integer, the condition is true if it is non-zero, and false if zero. For components and functions whose value is a string, the condition is true it is a non-empty string, and false if an empty string.</p>
<p>The `%?' control escape is optional, and can be used multiple times in a conditional block. The `%|' control escape is also optional, but may only be used once.</p> <h3>Function escapes</h3>
<p>Functions expecting an argument generally require an argument of a particular type. In addition to the integer and string types, these include:</p>
 <pre><i>Argument	Description	Example Syntax</i>
literal	A literal number	%(<i>func</i> 1234)
	or string		%(<i>func</i> text string)
comp	Any component		%(<i>func</i>{<i>in-reply-to</i>})
date	A date component	%(<i>func</i>{<i>date</i>})
addr	An address component	%(<i>func</i>{<i>from</i>})
expr	Nothing	%(<i>func</i>)
	or a subexpression	%(<i>func</i>(<i>func2</i>))
	or control escape	%(<i>func</i> %&lt;{<i>reply-to</i>}%|%{<i>from</i>}%&gt;)</pre> <p>The <i>date</i> and <i>addr</i> types have the same syntax as the component type, <i>comp</i>, but require a header component which is a date, or address, string, respectively.</p>
<p>Most arguments not of type <i>expr</i> are required. When escapes are nested (via expr arguments), evaluation is done from innermost to outermost. As noted above, for the <i>expr</i> argument type, functions and components are written without a leading `%'. Control escape arguments must use a leading `%', preceded by a space.</p>
<p>For example,</p>
 <pre>%&lt;(mymbox{from}) To: %{to}%&gt;</pre> <p>writes the value of the header component “From:” to the internal register named str; then (<i>mymbox</i>) reads str and writes its result to the internal register named <i>num</i>; then the control escape, `%&lt;', evaluates <i>num</i>. If <i>num</i> is non-zero, the string “To:” is printed followed by the value of the header component “To:”.</p> <h3>Evaluation</h3>
<p>The evaluation of format strings is performed by a small virtual machine. The machine is capable of evaluating nested expressions (as described above) and, in addition, has an integer register <i>num</i>, and a text string register <i>str</i>. When a function escape that accepts an optional argument is processed, and the argument is not present, the current value of either <i>num</i> or <i>str</i> is substituted as the argument: the register used depends on the function, as listed below.</p>
<p>Component escapes write the value of their message header in <i>str</i>. Function escapes write their return value in <i>num</i> for functions returning integer or boolean values, and in <i>str</i> for functions returning string values. (The boolean type is a subset of integers, with usual values 0=false and 1=true.) Control escapes return a boolean value, setting <i>num</i> to 1 if the last explicit condition evaluated by a `%&lt;' or `%?' control escape succeeded, and 0 otherwise.</p>
<p>All component escapes, and those function escapes which return an integer or string value, evaluate to their value as well as setting <i>str</i> or <i>num</i>. Outermost escape expressions in these forms will print their value, but outermost escapes which return a boolean value do not result in printed output.</p> <h3>Functions</h3>
<p>The function escapes may be roughly grouped into a few categories.</p>
 <pre><i>Function	Argument	Return	Description</i>
msg		integer	message number
cur		integer	message is current (0 or 1)
unseen		integer	message is unseen (0 or 1)
size		integer	size of message
strlen		integer	length of <i>str</i>
width		integer	column width of terminal
charleft		integer	bytes left in output buffer
timenow		integer	seconds since the Unix epoch
me		string	the user's mailbox (username)
myhost		string	the user's local hostname
myname		string	the user's name
localmbox		string	the complete local mailbox
eq	literal	boolean	<i>num</i> == <i>arg</i>
ne	literal	boolean	<i>num</i> != <i>arg</i>
gt	literal	boolean	<i>num</i> &gt; <i>arg</i>
match	literal	boolean	<i>str</i> contains <i>arg</i>
amatch	literal	boolean	<i>str</i> starts with <i>arg</i>
plus	literal	integer	<i>arg</i> plus <i>num</i>
minus	literal	integer	<i>arg</i> minus <i>num</i>
multiply	literal	integer	<i>num</i> multiplied by <i>arg</i>
divide	literal	integer	<i>num</i> divided by <i>arg</i>
modulo	literal	integer	<i>num</i> modulo <i>arg</i>
num	literal	integer	Set <i>num</i> to <i>arg</i>.
num		integer	Set <i>num</i> to zero.
lit 	literal	string	Set <i>str</i> to <i>arg</i>.
lit		string	Clear <i>str</i>.
getenv 	literal	string	Set <i>str</i> to environment value of <i>arg</i>
profile	literal	string	Set <i>str</i> to profile or context
			component <i>arg</i> value
nonzero	expr	boolean	<i>num</i> is non-zero
zero	expr	boolean	<i>num</i> is zero
null	expr	boolean	<i>str</i> is empty
nonnull	expr	boolean	<i>str</i> is non-empty
void	expr		Set <i>str</i> or <i>num</i>
comp	comp	string	Set <i>str</i> to component text
compval	comp	integer	Set <i>num</i> to “<b>atoi</b>(<i>comp</i>)”
decode	expr	string	decode <i>str</i> as RFC 2047 (MIME-encoded)
			component
unquote	expr	string	remove RFC 2822 quotes from <i>str</i>
trim	expr		trim trailing whitespace from <i>str</i>
trimr	expr	string	Like %(trim), also returns string
kilo	expr	string	express in SI units: 15.9K, 2.3M, etc.
			%(kilo) scales by factors of 1000,
kibi	expr	string	express in IEC units: 15.5Ki, 2.2Mi.
			%(kibi) scales by factors of 1024.
ordinal	expr	string	Output ordinal suffix based on value
			of <i>num</i> (st, nd, rd, th)
putstr	expr		print <i>str</i>
putstrf	expr		print <i>str</i> in a fixed width
putnum	expr		print <i>num</i>
putnumf	expr		print <i>num</i> in a fixed width
putlit	expr		print <i>str</i> without space compression
zputlit	expr		print <i>str</i> without space compression;
			<i>str</i> must occupy no width on display
bold		string	set terminal bold mode
underline		string	set terminal underlined mode
standout		string	set terminal standout mode
resetterm		string	reset all terminal attributes
hascolor		boolean	terminal supports color
fgcolor	literal	string	set terminal foreground color
bgcolor	literal	string	set terminal background color
formataddr	expr		append <i>arg</i> to <i>str</i> as a
			(comma separated) address list
concataddr	expr		append <i>arg</i> to <i>str</i> as a
			(comma separated) address list,
			including duplicates,
			see Special Handling
putaddr	literal		print <i>str</i> address list with
			<i>arg</i> as optional label;
			get line width from <i>num</i></pre> <p>The (<i>me</i>) function returns the username of the current user. The (<i>myhost</i>) function returns the <b>localname</b> entry in <i>mts.conf</i>, or the local hostname if <b>localname</b> is not configured. The (<i>myname</i>) function will return the value of the <b>SIGNATURE</b> environment variable if set, otherwise it will return the passwd GECOS field (truncated at the first comma if it contains one) for the current user. The (<i>localmbox</i>) function will return the complete form of the local mailbox, suitable for use in a “From” header. It will return the “<i>Local-Mailbox</i>” profile entry if there is one; if not, it will be equivalent to:</p>
 <pre>%(myname) &lt;%(me)@%(myhost)&gt;</pre> <p>The following functions require a date component as an argument:</p>
 <pre><i>Function	Argument	Return	Description</i>
sec	date	integer	seconds of the minute
min	date	integer	minutes of the hour
hour	date	integer	hours of the day (0-23)
wday	date	integer	day of the week (Sun=0)
day	date	string	day of the week (abbrev.)
weekday	date	string	day of the week
sday	date	integer	day of the week known?
			(1=explicit,0=implicit,-1=unknown)
mday	date	integer	day of the month
yday	date	integer	day of the year
mon	date	integer	month of the year
month	date	string	month of the year (abbrev.)
lmonth	date	string	month of the year
year	date	integer	year (may be &gt; 100)
zone	date	integer	timezone in minutes
tzone	date	string	timezone string
szone	date	integer	timezone explicit?
			(1=explicit,0=implicit,-1=unknown)
date2local	date		coerce date to local timezone
date2gmt	date		coerce date to GMT
dst	date	integer	daylight savings in effect? (0 or 1)
clock	date	integer	seconds since the Unix epoch
rclock	date	integer	seconds prior to current time
tws	date	string	official RFC 822 rendering
pretty	date	string	user-friendly rendering
nodate	date	integer	returns 1 if date is invalid</pre> <p>The following functions require an address component as an argument. The return value of functions noted with `*' is computed from the first address present in the header component.</p>
 <pre><i>Function	Argument	Return	Description</i>
proper	addr	string	official RFC 822 rendering
friendly	addr	string	user-friendly rendering
addr	addr	string	mbox@host or host!mbox rendering*
pers	addr	string	the personal name*
note	addr	string	commentary text*
mbox	addr	string	the local mailbox*
mymbox	addr	integer	list has the user's address? (0 or 1)
getmymbox	addr	string	the user's (first) address,
			with personal name
getmyaddr	addr	string	the user's (first) address,
			without personal name
host	addr	string	the host domain*
nohost	addr	integer	no host was present (0 or 1)*
type	addr	integer	host type* (0=local,1=network,
			-1=uucp,2=unknown)
path	addr	string	any leading host route*
ingrp	addr	integer	address was inside a group (0 or 1)*
gname	addr	string	name of group*</pre> <p>(A clarification on (<i>mymbox</i>{<i>comp</i>}) is in order. This function checks each of the addresses in the header component “<i>comp</i>” against the user's mailbox name and any “<i>Alternate-Mailboxes</i>”. It returns true if any address matches. However, it also returns true if the “<i>comp</i>” header is not present in the message. If needed, the (<i>null</i>) function can be used to explicitly test for this case.)</p>
<p>The <i>friendly</i>{<i>comp</i>}) call will return any double-quoted “personal name” (that is, anything before &lt;&gt;), then it will return that. If there's no personal name but there is a “note” (comments string after an email address), it will return that. If there is neither of those it will just return the bare email address.</p>
 <h3>Formatting</h3>
<p>When a function or component escape is interpreted and the result will be printed immediately, an optional field width can be specified to print the field in exactly a given number of characters. For example, a numeric escape like %4(<i>size</i>) will print at most 4 digits of the message size; overflow will be indicated by a `?' in the first position (like `?234'). A string escape like %4(<i>me</i>) will print the first 4 characters and truncate at the end. Short fields are padded at the right with the fill character (normally, a blank). If the field width argument begins with a leading zero, then the fill character is set to a zero.</p>
<p>The functions (<i>putnumf</i>) and (<i>putstrf</i>) print their result in exactly the number of characters specified by their leading field width argument. For example, %06(<i>putnumf</i>(<i>size</i>)) will print the message size in a field six characters wide filled with leading zeros; %14(<i>putstrf</i>{<i>from</i>}) will print the “From:” header component in fourteen characters with trailing spaces added as needed. Using a negative value for the field width causes right-justification within the field, with padding on the left up to the field width. Padding is with spaces except for a left-padded <i>putnumf</i> when the width starts with zero. The functions (<i>putnum</i>) and (<i>putstr</i>) are somewhat special: they print their result in the minimum number of characters required, and ignore any leading field width argument. The (<i>putlit</i>) function outputs the exact contents of the str register without any changes such as duplicate space removal or control character conversion. Similarly, the (<i>zputlit</i>) function outputs the exact contents of the str register, but requires that those contents not occupy any output width. It can therefore be used for outputting terminal escape sequences.</p>
<p>There are a limited number of function escapes to output terminal escape sequences. These sequences are retrieved from the <i><a href="/docs/linux/man/5-terminfo/">terminfo</a></i>(5) database according to the current terminal setting. The (<i>bold</i>), (<i>underline</i>), and (<i>standout</i>) escapes set bold mode, underline mode, and standout mode respectively. (<i>hascolor</i>) can be used to determine if the current terminal supports color. (<i>fgcolor</i>) and (<i>bgcolor</i>) set the foreground and background colors respectively. Both of these escapes take one literal argument, the color name, which can be one of: black, red, green, yellow, blue, magenta, cyan, white. (<i>resetterm</i>) resets all terminal attributes to their default setting. These terminal escapes should be used in conjunction with (<i>zputlit</i>) (preferred) or (<i>putlit</i>), as the normal (<i>putstr</i>) function will strip out control characters.</p>
<p>The available output width is kept in an internal register; any output exceeding this width will be truncated. The one exception to this is that (<i>zputlit</i>) functions will still be executed if a terminal reset code is being placed at the end of a line.</p> <h3>Special Handling</h3>
<p>Some functions have different behavior depending on the command they are invoked from.</p>
<p>In <b>repl</b> the (<i>formataddr</i>) function stores all email addresses encountered into an internal cache and will use this cache to suppress duplicate addresses. If you need to create an address list that includes previously-seen addresses you may use the (<i>concataddr</i>) function, which is identical to (<i>formataddr</i>) in all other respects. Note that (<i>concataddr</i>) does <i>not</i> add addresses to the duplicate-suppression cache.</p> <h3>Other Hints and Tips</h3>
<p>Sometimes, the writer of a format function is confused because output is duplicated. The general rule to remember is simple: If a function or component escape begins with a `%', it will generate text in the output file. Otherwise, it will not.</p>
<p>A good example is a simple attempt to generate a To: header based on the From: and Reply-To: headers:</p>
 <pre>%(formataddr %&lt;{reply-to}%|%{from})%(putaddr To: )</pre> <p>Unfortunately, if the Reply-to: header is <i>not</i> present, the output line will be something like:</p>
 <pre>My From User &lt;from@example.com&gt;To: My From User &lt;from@example.com&gt;</pre> <p>What went wrong? When performing the test for the <b>if</b> clause (%&lt;), the component is not output because it is considered an argument to the <b>if</b> statement (so the rule about not starting with % applies). But the component escape in our <b>else</b> statement (everything after the `%|') is <i>not</i> an argument to anything; it begins with a %, and thus the value of that component is output. This also has the side effect of setting the <i>str</i> register, which is later picked up by the (<i>formataddr</i>) function and then output by (<i>putaddr</i>). The example format string above has another bug: there should always be a valid width value in the <i>num</i> register when (<i>putaddr</i>) is called, otherwise bad formatting can take place.</p>
<p>The solution is to use the (<i>void</i>) function; this will prevent the function or component from outputting any text. With this in place (and using (<i>width</i>) to set the <i>num</i> register for the width) a better implementation would look like:</p>
 <pre>%(formataddr %&lt;{reply-to}%|%(void{from})%(void(width))%(putaddr To: )</pre> <p>It should be noted here that the side effects of function and component escapes are still in force and, as a result, each component test in the <b>if-elseif-else-endif</b> clause sets the <i>str</i> register.</p>
<p>As an additional note, the (<i>formataddr</i>) and (<i>concataddr</i>) functions have special behavior when it comes to the <i>str</i> register. The starting point of the register is saved and is used to build up entries in the address list.</p>
<p>You will find the <i><a href="/docs/linux/man/1-fmttest/">fmttest</a></i>(1) utility invaluable when debugging problems with format strings.</p> <h3>Examples</h3>
<p>With all the above in mind, here is a breakdown of the default format string for <b>scan</b>. The first part is:</p>
 <pre>%4(msg)%&lt;(cur)+%| %&gt;%&lt;{replied}-%?{encrypted}E%| %&gt;</pre> <p>which says that the message number should be printed in four digits. If the message is the current message then a `+', else a space, should be printed; if a “Replied:” field is present then a `-', else if an “Encrypted:” field is present then an `E', otherwise a space, should be printed. Next:</p>
 <pre>%02(mon{date})/%02(mday{date})</pre> <p>the month and date are printed in two digits (zero filled) separated by a slash. Next,</p>
 <pre>%&lt;{date} %|*%&gt;</pre> <p>If a “Date:” field is present it is printed, followed by a space; otherwise a `*' is printed. Next,</p>
 <pre>%&lt;(mymbox{from})%&lt;{to}To:%14(decode(friendly{to}))%&gt;%&gt;</pre> <p>if the message is from me, and there is a “To:” header, print “To:” followed by a “user-friendly” rendering of the first address in the “To:” field; any MIME-encoded characters are decoded into the actual characters. Continuing,</p>
 <pre>%&lt;(zero)%17(decode(friendly{from}))%&gt;</pre> <p>if either of the above two tests failed, then the “From:” address is printed in a mime-decoded, “user-friendly” format. And finally,</p>
 <pre>%(decode{subject})%&lt;{body}&lt;&lt;%{body}&gt;&gt;%&gt;</pre> <p>the mime-decoded subject and initial body (if any) are printed.</p>
<p>For a more complicated example, consider a possible <i>replcomps</i> format file.</p>
 <pre>%(lit)%(formataddr %&lt;{reply-to}</pre> <p>This clears <i>str</i> and formats the “Reply-To:” header if present. If not present, the else-if clause is executed.</p>
 <pre>%?{from}%?{sender}%?{return-path}%&gt;)\</pre> <p>This formats the “From:”, “Sender:” and “Return-Path:” headers, stopping as soon as one of them is present. Next:</p>
 <pre>%&lt;(nonnull)%(void(width))%(putaddr To: )\n%&gt;\</pre> <p>If the <i>formataddr</i> result is non-null, it is printed as an address (with line folding if needed) in a field <i>width</i> wide, with a leading label of “To:”.</p>
 <pre>%(lit)%(formataddr{to})%(formataddr{cc})%(formataddr(me))\</pre> <p><i>str</i> is cleared, and the “To:” and “Cc:” headers, along with the user's address (depending on what was specified with the “-cc” switch to <i>repl</i>) are formatted.</p>
 <pre>%&lt;(nonnull)%(void(width))%(putaddr cc: )\n%&gt;\</pre> <p>If the result is non-null, it is printed as above with a leading label of “cc:”.</p>
 <pre>%&lt;{fcc}Fcc: %{fcc}\n%&gt;\</pre> <p>If a <b>-fcc</b> <i>folder</i> switch was given to <b>repl</b> (see <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1) for more details about %{<i>fcc</i>}), an “Fcc:” header is output.</p>
 <pre>%&lt;{subject}Subject: Re: %{subject}\n%&gt;\</pre> <p>If a subject component was present, a suitable reply subject is output.</p>
 <pre>%&lt;{message-id}In-Reply-To: %{message-id}\n%&gt;\
%&lt;{message-id}References: %&lt;{references} %{references}%&gt;\
%{message-id}\n%&gt;
--------</pre> <p>If a message-id component was present, an “In-Reply-To:” header is output including the message-id, followed by a “References:” header with references, if present, and the message-id. As with all plain-text, the row of dashes are output as-is.</p>
<p>This last part is a good example for a little more elaboration. Here's that part again in pseudo-code:</p>
 <pre>if (comp_exists(message-id))  then
	print (“In-reply-to: ”)
	print (message-id.value)
	print (“\n”)
endif
if (comp_exists(message-id)) then
	print (“References: ”)
	if (comp_exists(references)) then
	      print(references.value);
	endif
	print (message-id.value)
	print (“\n”)
endif</pre> <p>One more example: Currently, <b>nmh</b> supports very large message numbers, and it is not uncommon for a folder to have far more than 10000 messages. Nonetheless (as noted above) the various scan format strings, inherited from older MH versions, are generally hard-coded to 4 digits for the message number. Thereafter, formatting problems occur. The nmh format strings can be modified to behave more sensibly with larger message numbers:</p>
 <pre>%(void(msg))%&lt;(gt 9999)%(msg)%|%4(msg)%&gt;</pre> <p>The current message number is placed in <i>num</i>. (Note that (<i>msg</i>) is a function escape which returns an integer, it is not a component.) The (<i>gt</i>) conditional is used to test whether the message number has 5 or more digits. If so, it is printed at full width, otherwise at 4 digits.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-scan/">scan</a></i>(1), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1), <i><a href="/docs/linux/man/1-fmttest/">fmttest</a></i>(1)</p> <h2>CONTEXT</h2>
<p>None</p>
