---
title: "fmttest(1)"
name: "fmttest"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fmttest/"
description: "fmttest – test programs in nmh's mh-format(5) language"
---

<p>fmttest – test programs in nmh's <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) language</p> <h2>SYNOPSIS</h2>
<pre><code>fmttest [-help] [-version] [-form formatfile] [-format formatstring] [-address | -raw | -date | -message] [-file | -nofile] [--component component-text] [-dupaddrs | -nodupaddrs] [-ccme | -noccme] [-outsize size-in-characters] [-width column-width] [-msgnum number] [-msgcur flag] [-msgsize size] [-unseen flag] [-dump | -nodump] [-trace | -notrace] [+folder] [msgs | strings]</code></pre><h2>DESCRIPTION</h2>
<p><b>fmttest</b> is used to test programs written for the <b>nmh</b> format language as specified by <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5). It is also intended to replace the <b>ap</b>, <b>dp</b>, and <b>fmtdump</b> programs.</p> <h3>Format Program Selection</h3>
<p>The <b>-format</b> <i>string</i> and <b>-form</b> <i>formatfile</i> specify a format string or file to read. A format string, if given, must be a single argument to the <b>-format</b> switch. If a format file name is passed to the <b>-form</b>, switch, the file is searched for using the normal <b>nmh</b> rules: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p> <h3>Mode Selection and Component Specification</h3>
<p><b>fmttest</b> has four operating modes - address, raw, date, and message - which are selected by the <b>-address</b>, <b>-raw</b>, <b>-date</b>, and <b>-message</b> switches, respectively.</p>
<p>Address mode treats every argument as an email address to be processed by nmh's email parser using the specified format program. The parsed address is made available as a special %{<i>text</i>} component escape, and the output from the program is printed on standard output. If there was an error parsing the email address the error message is stored in the %{<i>error</i>} component escape. If no format program is given on the command line, the following default program is used:</p>
 <pre>%&lt;{error}%{error}: %{text}%|%(putstr(proper{text}))%&gt;</pre> <p>Address mode is equivalent to <i><a href="/docs/linux/man/8-ap/">ap</a></i>(8).</p>
<p>In raw mode, no processing of the specified arguments is done. Each argument is run against the specified format program with the argument text available in the %{<i>text</i>} component. You must specify a format with <b>-form</b> or <b>-format</b> when using raw mode.</p>
<p>Date mode is identical to raw mode, with one exception: if no format is specified, the following format string is used:</p>
 <pre>%&lt;(nodate{text})error: %{text}%|%(putstr(pretty{text}))%&gt;</pre> <p>Date mode is equivalent to <i><a href="/docs/linux/man/8-dp/">dp</a></i>(8).</p>
<p>In message mode the arguments to <b>fmttest</b> are interpreted as an optional folder and messages. <b>fmttest</b> will read each specified message and make all of the components in the message available to the format program. Also, the appropriate information for the %(<i>msg</i>), %(<i>cur</i>), %(<i>unseen</i>), and %(<i>size</i>) function escapes will be made available for each message. If the <b>-file</b> switch is given, the arguments are interpreted as filenames instead of message numbers, but otherwise the behavior is the same (except that the %(<i>msg</i>), %(<i>cur</i>), and %(<i>unseen</i>) function escapes will not provide any useful information).</p>
<p>The default format used in address mode is the default format used by <b>scan</b>. The following command can replicate the functionality of the <b>repl</b> command.</p>
 <pre>fmttest -nodupaddrs -form replcomps -outsize max [+folder] message</pre> <p>Regardless of the mode, other components can be provided to the format program by the use of the <b>--component</b> switch. For example, the following program will test the use of the “<b>encrypted</b>” component:</p>
 <pre>fmttest --encrypted yes -message cur</pre> <p>In message mode, components supplied on the command line will override components from messages.</p> <h3>Additional Switches</h3>
<p>The <b>-dupaddrs</b> and <b>-nodupaddrs</b> switches control whether duplicate addresses are allowed or suppressed by the <b>FORMATADDR</b> instruction, which is used by the `%(<i>formataddr</i>)' function escape. In normal operation duplicate addresses are only suppressed by <b>repl</b>.</p>
<p>The <b>-ccme</b> and <b>-noccme</b> switches control whether or not to count the user's local mailbox as a duplicate address. This replicates the behavior of the <b>-cc</b> <i>me</i> switch to <b>repl</b>, and only applies if <b>-nodupaddrs</b> is in effect.</p>
<p>The <b>-outsize</b> switch controls the maximum number of printable characters that the format engine will produce. Characters marked as non-printing by the format engine with `%(<i>zputlit</i>)', characters with zero width, and extra bytes that are part of a multibyte character are not counted against this total. Two special values are supported: “<i>max</i>”, which means as many characters as the format engine can produce (limited by internal buffers), and “<i>width</i>”, which will set the value to the width of the terminal. In message mode it defaults to “<i>width</i>”, otherwise the default is “<i>max</i>”.</p>
<p>The <b>-width</b> switch controls the column width which is used by the `%(<i>width</i>)' function escape. It defaults to the terminal width.</p>
<p>The <b>-msgnum</b>, <b>-msgcur</b>, <b>-msgsize</b>, and the <b>-unseen</b> switches all control the values used, respectively, by the following function escapes: `%(<i>num</i>)', `%(<i>cur</i>)', `%(<i>size</i>)', and `%(<i>unseen</i>)'. If none are supplied, these values are taken from the message in message mode; in all other modes the default values are 0.</p> <h3>Compiling and Tracing Format Programs</h3>
<p>The <b>-dump</b> switch outputs the complete set of format instructions for the specified format program. The <b>-trace</b> switch will output each format instruction as it is being executed, and show the values of the <i>num</i> and <i>str</i> registers if they have changed from the previous instruction. The output buffer is also printed if it has changed from the previous instruction.</p> <h3>Format Instructions</h3>
<p>It should be noted that there is not a one-to-one correspondence between format escapes and format instructions; many instructions have side effects. Instructions prefixed with “<i>LV</i>” generally return a integer into the <i>num</i> (value) register; instructions prefixed with a “<i>LS</i>” return a string into the <i>str</i> register.</p>

<pre><i>Instruction	Description</i>
COMP	Output component
COMPF	Formatted output component
LIT	Output literal text
CHAR	Output single character
NUM	Output the <i>num</i> register
NUMF	Formatted output of the <i>num</i> register
STR	Output the <i>str</i> register
STRF	Formatted output of the <i>str</i> register
STRFW	Not used
PUTADDR	Output address list in <i>str</i> register
STRLIT	Output <i>str</i>, no space compression
STRLITZ	Like <b>STRLIT</b>, but not counted against width
LS_COMP	Write component to <i>str</i> register
LS_LIT	Write literal to <i>str</i> register
LS_GETENV	Write environment var to <i>str</i> register
LS_DECODECOMP	Decode RFC 2047 encoded component to <i>str</i> register
LS_DECODE	Decode RFC 2047 encoded string to <i>str</i> register
LS_TRIM		Trim trailing whitespace from <i>str</i> register
LV_COMP		Convert component to integer, store in <i>num</i> register
LV_COMPFLAG	Set <i>num</i> to 1 if <b>TRUE</b> set in component
LV_LIT	Load literal value into <i>num</i> register
LV_DAT	Load value from <i>dat</i> array into <i>num</i> register (see note)
LV_STRLEN	Set <i>num</i> to the length of <i>str</i>
LV_PLUS_L	Add value to <i>num</i> register
LV_MINUS_L	Subtract value from <i>num</i> register
LV_DIVIDE_L	Divide <i>num</i> register by value
LV_MODULO_L	<i>num</i> modulo value
LV_CHAR_LEFT	Store remaining number of printable chars in <i>num</i>
LS_MONTH	Write short name of month to <i>str</i> from date component
LS_LMONTH	Write long name of month to <i>str</i> from date component
LS_ZONE		Write time zone offset to <i>str</i> from date component
LS_DAY		Write short name of day of week to <i>str</i> from date component
LS_WEEKDAY	Write long name of day of week to <i>str</i> from date component
LS_822DATE	Write RFC 822 compatible date to <i>str</i> from date component
LS_PRETTY	Write date with “pretty” timezone to <i>str</i>
LV_SEC	Write date component seconds to <i>num</i>
LV_MIN	Write date component minutes to <i>num</i>
LV_HOUR	Write date component hour to <i>num</i>
LV_MON	Write date component numeric month to <i>num</i> (start at 1)
LV_YEAR	Write date component year to <i>num</i>
LV_YDAY	Write date component Julian day to <i>num</i>
LV_WDAY	Write date component day of week to <i>num</i> (0 == Sunday)
LV_ZONE	Write date component time zone offset to <i>num</i>
LV_CLOCK	Write date component in Unix epoch time to <i>num</i>
LV_RCLOCK	Write offset of date component from current time to <i>num</i>
LV_DAYF	Write 1 to <i>num</i> if day of week is explicit
LV_DST	Write 1 to <i>num</i> if DST is in effect for date component
LV_ZONEF	Write 1 to <i>num</i> if timezone is explicit
LS_ADDR	Write email address of addr component to <i>str</i>
LS_PERS	Write personal name of addr component to <i>str</i>
LS_MBOX	Write mailbox (username) of addr component to <i>str</i>
LS_HOST	Write host of addr component to <i>str</i>
LS_PATH	Write host route of addr component to <i>str</i>
LS_GNAME	Write group name of addr component to <i>str</i>
LS_NOTE	Write note portion of addr component to <i>str</i>
LS_822ADDR	Write “proper” RFC 822 version of addr component to <i>str</i>
LS_FRIENDLY	Write friendly (name or note) of address component to <i>str</i>
LS_UNQUOTE	Remove RFC 2822 quotes from string
LV_HOSTTYPE	Set <i>num</i> to type of host (0=local, 1=network)
LV_INGRPF	Set <i>num</i> to 1 if address was inside of group
LV_NOHOSTF	Set <i>num</i> to 1 of no host was present in address component
LOCALDATE	Convert date component to local timezone
GMTDATE	Convert date component to GMT
PARSEDATE	Parse date component
PARSEADDR	Parse address component
FORMATADDR	Add address component to list in <i>str</i>
CONCATADDR	Like <b>FORMATADDR</b>, but will not suppress duplicates
MYMBOX	Set <i>num</i> if address component is a local address
SAVESTR		Save <i>str</i> register temporarily
DONE	End program
NOP	No operation
GOTO	Jump to new instruction
IF_S_NULL	Branch if <i>str</i> is <b>NULL</b>
IF_S	Branch if <i>str</i> is not <b>NULL</b>
IF_V_EQ	Branch if <i>num</i> is equal to value
IF_V_NE	Branch if <i>num</i> is not equal to value
IF_V_GT	Branch if <i>num</i> is greater than value
IF_MATCH	Branch if <i>str</i> contains string
IF_AMATCH	Branch if <i>str</i> starts with string
S_NULL	Set <i>num</i> to 1 if <i>str</i> is <b>NULL</b>
S_NONNULL	Set <i>num</i> to 1 if <i>str</i> is not <b>NULL</b>
V_EQ	Set <i>num</i> to 1 if <i>num</i> equals value
V_NE	Set <i>num</i> to 1 if <i>num</i> does not equal value
V_GT	Set <i>num</i> to 1 if <i>num</i> is greater than value
V_MATCH	Set <i>num</i> to 1 if <i>str</i> contains string
V_AMATCH	Set <i>num</i> to 1 if <i>str</i> starts with string</pre>
<p>The <b>LV_DAT</b> instruction is a bit special. Callers of the format library pass in an array of integers that are used by certain format escapes. The current list of format escapes and the indexes they use are:</p>
 <pre>dat[0]	%(<i>num</i>)
dat[1]	%(<i>cur</i>)
dat[2]	%(<i>size</i>)
dat[3]	%(<i>width</i>)
dat[4]	%(<i>unseen</i>)</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1), <i><a href="/docs/linux/man/8-ap/">ap</a></i>(8), <i><a href="/docs/linux/man/8-dp/">dp</a></i>(8), <i><a href="/docs/linux/man/8-fmtdump/">fmtdump</a></i>(8)</p> <h2>DEFAULTS</h2>
<pre>`<b>-message</b>'
`<b>-nofile</b>'
`<b>-dupaddrs</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder.</p> <h2>BUGS</h2>
<p>It shouldn't require as much code from other programs as it does.</p>
