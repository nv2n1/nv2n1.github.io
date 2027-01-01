---
title: "inetutils-telnet(1)"
name: "inetutils-telnet"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetutils-telnet/"
description: "telnet – user interface to the TELNET protocol"
---

<p><code>telnet</code> – user interface to the TELNET protocol</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>telnet</code></td> <td>[<var>options ...</var>] [<var>host</var> [<var>port</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>telnet</code> command is used to communicate with another host using the TELNET protocol. If <code>telnet</code> is invoked without the <var>host</var> argument, it enters command mode, indicated by its prompt (<code>telnet&gt;</code>). In this mode, it accepts and executes the commands listed below. If it is invoked with arguments, it performs an <code>open</code> command with those arguments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-4,</code> <code>--ipv4</code></dt> 
<dd>Use IPv4 to connect to hosts.</dd> 
<dt><code>-6,</code> <code>--ipv6</code></dt> 
<dd>Use IPv6 to connect to hosts.</dd> 
<dt><code>-8</code>, <code>--binary</code></dt> 
<dd>Specifies an 8-bit data path. This causes an attempt to negotiate the <code>TELNET BINARY</code> option on both input and output.</dd> 
<dt><code>-L</code>, <code>--binary-output</code></dt> 
<dd>Specifies an 8-bit data path on output. This causes the BINARY option to be negotiated on output.</dd> 
<dt><code>-e</code>, <code>--escape</code> <var>escape-char</var></dt> 
<dd>Sets the initial <code>telnet</code> escape character to <var>escape-char.</var> If <var>escape-char</var> is omitted, then there will be no escape character.</dd> 
<dt><code>-E</code>, <code>--no-escape</code></dt> 
<dd>Stops any character from being recognized as an escape character.</dd> 
<dt><code>-a</code>, <code>--login</code></dt> 
<dd>Attempt automatic login. Currently, this sends the user name via the <code>USER</code> variable of the <code>ENVIRON</code> option if supported by the remote system. The name used is that of the current user as returned by getlogin(2) if it agrees with the current user ID, otherwise it is the name associated with the user ID.</dd> 
<dt><code>-K</code>, <code>--no-login</code></dt> 
<dd>Specifies no automatic login to the remote system.</dd> 
<dt><code>-l</code>, <code>--user</code> <var>user</var></dt> 
<dd>When connecting to the remote system, if the remote system understands the <code>ENVIRON</code> option, then <var>user</var> will be sent to the remote system as the value for the variable USER. This option implies the <code>-a</code> option. This option may also be used with the <code>open</code> command.</dd> 
<dt><code>-n</code>, <code>--trace</code> <var>tracefile</var></dt> 
<dd>Opens <var>tracefile</var> for recording trace information. See the <code>set tracefile</code> command below.</dd> 
<dt><code>-r</code>, <code>--rlogin</code></dt> 
<dd>Specifies a user interface similar to <a href="/docs/linux/man/1-rlogin/">rlogin</a>(1). In this mode, the escape character is set to the tilde (~) character, unless modified by the -e option.</dd> 
<dt><code>-c</code>, <code>--no-rc</code></dt> 
<dd>Disables the reading of the user's .telnetrc file. (See the <code>toggle skiprc</code> command on this man page.)</dd> 
<dt><code>-d</code>, <code>--debug</code></dt> 
<dd>Sets the initial value of the <code>debug</code> toggle to <code>TRUE</code></dd> 
<dt><code>-x</code>, <code>--encrypt</code></dt> 
<dd>Turns on encryption of the data stream if possible.</dd> 
<dt><code>-X</code>, <code>--disable-auth</code> <var>atype</var></dt> 
<dd>Disables the <var>atype</var> type of authentication.</dd> 
<dt><code>-k</code>, <code>--realm</code> <var>realm</var></dt> 
<dd>If Kerberos authentication is being used, the <code>-k</code> option requests that telnet obtain tickets for the remote host in realm realm instead of the remote host's realm, as determined by krb_realmofhost(3).</dd> 
<dt><var>host</var></dt> 
<dd>Indicates the official name, an alias, or the Internet address of a remote host.</dd> 
<dt><var>port</var></dt> 
<dd>Indicates a port number (address of an application). If a number is not specified, the default <code>telnet</code> port is used.</dd>
</dl> <h2>OPERATION</h2>
<p>When in rlogin mode, a line of the form ~. disconnects from the remote host; ~ is the telnet escape character. Similarly, the line ~^Z suspends the telnet session. The line ~^] escapes to the normal telnet escape prompt.</p>
<p>Once a connection has been opened, <code>telnet</code> will attempt to enable the <code>TELNET LINEMODE</code> option. If this fails, then <code>telnet</code> will revert to one of two input modes: either “character at a time” or “old line by line” depending on what the remote system supports.</p>
<p>When <code>LINEMODE</code> is enabled, character processing is done on the local system, under the control of the remote system. When input editing or character echoing is to be disabled, the remote system will relay that information. The remote system will also relay changes to any special characters that happen on the remote system, so that they can take effect on the local system.</p>
<p>In “character at a time” mode, most text typed is immediately sent to the remote host for processing.</p>
<p>In “old line by line” mode, all text is echoed locally, and (normally) only completed lines are sent to the remote host. The “local echo character” (initially “^E”) may be used to turn off and on the local echo (this would mostly be used to enter passwords without the password being echoed).</p>
<p>If the <code>LINEMODE</code> option is enabled, or if the <code>localchars</code> toggle is <code>TRUE</code> (the default for “old line by line“; see below), the user's <code>quit</code>, <code>intr</code>, and <code>flush</code> characters are trapped locally, and sent as TELNET protocol sequences to the remote side. If <code>LINEMODE</code> has ever been enabled, then the user's <code>susp</code> and <code>eof</code> are also sent as TELNET protocol sequences, and <code>quit</code> is sent as a <code>TELNET ABORT</code> instead of <code>BREAK</code> There are options (see <code>toggle</code> <code>autoflush</code> and <code>toggle</code> <code>autosynch</code> below) which cause this action to flush subsequent output to the terminal (until the remote host acknowledges the TELNET sequence) and flush previous terminal input (in the case of <code>quit</code> and <code>intr</code>).</p>
<p>While connected to a remote host, <code>telnet</code> command mode may be entered by typing the <code>telnet</code> “escape character” (initially “^]”). When in command mode, the normal terminal editing conventions are available.</p>
<p>The following <code>telnet</code> commands are available. Only enough of each command to uniquely identify it need be typed (this is also true for arguments to the <code>mode</code>, <code>set</code>, <code>toggle</code>, <code>unset</code>, <code>slc</code>, <code>environ</code>, and <code>display</code> commands).</p>
<dl> 
<dt><code>auth</code> <var>argument ...</var></dt> 
<dd>The auth command manipulates the information sent through the <code>TELNET AUTHENTICATE</code> option. Valid arguments for the auth command are as follows: <dl> 
<dt><code>disable</code> <var>type</var></dt> 
<dd>Disables the specified type of authentication. To obtain a list of available types, use the <code>auth disable ?</code> command.</dd> 
<dt><code>enable</code> <var>type</var></dt> 
<dd>Enables the specified type of authentication. To obtain a list of available types, use the <code>auth enable ?</code> command.</dd> 
<dt><code>status</code></dt> 
<dd>Lists the current status of the various types of authentication.</dd> </dl> </dd> 
<dt><code>close</code></dt> 
<dd>Close a TELNET session and return to command mode.</dd> 
<dt><code>display</code> <var>argument ...</var></dt> 
<dd>Displays all, or some, of the <code>set</code> and <code>toggle</code> values (see below).</dd> 
<dt><code>encrypt</code> <var>argument ...</var></dt> 
<dd>The encrypt command manipulates the information sent through the <code>TELNET ENCRYPT</code> option. <p>Note: Because of export controls, the <code>TELNET ENCRYPT</code> option is not supported outside of the United States and Canada.</p> <p>Valid arguments for the encrypt command are as follows:</p> <dl> 
<dt><code>disable</code> <var>type</var> <code>[input|output]</code></dt> 
<dd>Disables the specified type of encryption. If you omit the input and output, both input and output are disabled. To obtain a list of available types, use the <code>encrypt disable ?</code> command.</dd> 
<dt><code>enable</code> <var>type</var> <code>[input|output]</code></dt> 
<dd>Enables the specified type of encryption. If you omit input and output, both input and output are enabled. To obtain a list of available types, use the <code>encrypt enable ?</code> command.</dd> 
<dt><code>input</code></dt> 
<dd>This is the same as the <code>encrypt start input</code> command.</dd> 
<dt><code>-input</code></dt> 
<dd>This is the same as the <code>encrypt stop input</code> command.</dd> 
<dt><code>output</code></dt> 
<dd>This is the same as the <code>encrypt start output</code> command.</dd> 
<dt><code>-output</code></dt> 
<dd>This is the same as the <code>encrypt stop output</code> command.</dd> 
<dt><code>start</code> <code>[input|output]</code></dt> 
<dd>Attempts to start encryption. If you omit <code>input</code> and <code>output,</code> both input and output are enabled. To obtain a list of available types, use the <code>encrypt enable ?</code> command.</dd> 
<dt><code>status</code></dt> 
<dd>Lists the current status of encryption.</dd> 
<dt><code>stop</code> <code>[input|output]</code></dt> 
<dd>Stops encryption. If you omit input and output, encryption is on both input and output.</dd> 
<dt><code>type</code> <var>type</var></dt> 
<dd>Sets the default type of encryption to be used with later <code>encrypt start</code> or <code>encrypt stop</code> commands.</dd> </dl> </dd> 
<dt><code>environ</code> <var>arguments...</var></dt> 
<dd>The <code>environ</code> command is used to manipulate the the variables that my be sent through the <code>TELNET ENVIRON</code> option. The initial set of variables is taken from the users environment, with only the <code>DISPLAY</code> and <code>PRINTER</code> variables being exported by default. The <code>USER</code> variable is also exported if the <code>-a</code> or <code>-l</code> options are used. <br/> Valid arguments for the <code>environ</code> command are: <dl> 
<dt><code>define</code> <var>variable value</var></dt> 
<dd>Define the variable <var>variable</var> to have a value of <var>value.</var> Any variables defined by this command are automatically exported. The <var>value</var> may be enclosed in single or double quotes so that tabs and spaces may be included.</dd> 
<dt><code>undefine</code> <var>variable</var></dt> 
<dd>Remove <var>variable</var> from the list of environment variables.</dd> 
<dt><code>export</code> <var>variable</var></dt> 
<dd>Mark the variable <var>variable</var> to be exported to the remote side.</dd> 
<dt><code>unexport</code> <var>variable</var></dt> 
<dd>Mark the variable <var>variable</var> to not be exported unless explicitly asked for by the remote side.</dd> 
<dt><code>list</code></dt> 
<dd>List the current set of environment variables. Those marked with a <code>*</code> will be sent automatically, other variables will only be sent if explicitly requested.</dd> 
<dt><code>?</code></dt> 
<dd>Prints out help information for the <code>environ</code> command.</dd> </dl> </dd> 
<dt><code>logout</code></dt> 
<dd>Sends the <code>TELNET LOGOUT</code> option to the remote side. This command is similar to a <code>close</code> command; however, if the remote side does not support the <code>LOGOUT</code> option, nothing happens. If, however, the remote side does support the <code>LOGOUT</code> option, this command should cause the remote side to close the TELNET connection. If the remote side also supports the concept of suspending a user's session for later reattachment, the logout argument indicates that you should terminate the session immediately.</dd> 
<dt><code>mode</code> <var>type</var></dt> 
<dd><var>Type</var> is one of several options, depending on the state of the TELNET session. The remote host is asked for permission to go into the requested mode. If the remote host is capable of entering that mode, the requested mode will be entered. <dl> 
<dt><code>character</code></dt> 
<dd>Disable the <code>TELNET LINEMODE</code> option, or, if the remote side does not understand the <code>LINEMODE</code> option, then enter “character at a time“ mode.</dd> 
<dt><code>line</code></dt> 
<dd>Enable the <code>TELNET LINEMODE</code> option, or, if the remote side does not understand the <code>LINEMODE</code> option, then attempt to enter “old-line-by-line“ mode.</dd> 
<dt><code>isig</code> (<code>-isig</code>)</dt> 
<dd>Attempt to enable (disable) the <code>TRAPSIG</code> mode of the <code>LINEMODE</code> option. This requires that the <code>LINEMODE</code> option be enabled.</dd> 
<dt><code>edit</code> (<code>-edit</code>)</dt> 
<dd>Attempt to enable (disable) the <code>EDIT</code> mode of the <code>LINEMODE</code> option. This requires that the <code>LINEMODE</code> option be enabled.</dd> 
<dt><code>softtabs</code> (<code>-softtabs</code>)</dt> 
<dd>Attempt to enable (disable) the <code>SOFT_TAB</code> mode of the <code>LINEMODE</code> option. This requires that the <code>LINEMODE</code> option be enabled.</dd> 
<dt><code>litecho</code> (<code>-litecho</code>)</dt> 
<dd>Attempt to enable (disable) the <code>LIT_ECHO</code> mode of the <code>LINEMODE</code> option. This requires that the <code>LINEMODE</code> option be enabled.</dd> 
<dt><code>?</code></dt> 
<dd>Prints out help information for the <code>mode</code> command.</dd> </dl> </dd> 
<dt><code>open</code> <var>host</var> [[<code>-l</code>] <var>user</var>][<code>-</code> <var>port</var>]</dt> 
<dd>Open a connection to the named host. If no port number is specified, <code>telnet</code> will attempt to contact a TELNET server at the default port. The host specification may be either a host name (see <a href="/docs/linux/man/5-hosts/">hosts</a>(5)) or an Internet address specified in the “dot notation” (see <a href="/docs/linux/man/3-inet/">inet</a>(3)). The [<code>-l</code>] option may be used to specify the user name to be passed to the remote system via the <code>ENVIRON</code> option. When connecting to a non-standard port, <code>telnet</code> omits any automatic initiation of TELNET options. When the port number is preceded by a minus sign, the initial option negotiation is done. After establishing a connection, the file .telnetrc in the users home directory is opened. Lines beginning with a # are comment lines. Blank lines are ignored. Lines that begin without white space are the start of a machine entry. The first thing on the line is the name of the machine that is being connected to. The rest of the line, and successive lines that begin with white space are assumed to be <code>telnet</code> commands and are processed as if they had been typed in manually to the <code>telnet</code> command prompt.</dd> 
<dt><code>quit</code></dt> 
<dd>Close any open TELNET session and exit <code>telnet</code>. An end of file (in command mode) will also close a session and exit.</dd> 
<dt><code>send</code> <var>arguments</var></dt> 
<dd>Sends one or more special character sequences to the remote host. The following are the arguments which may be specified (more than one argument may be specified at a time): <dl> 
<dt><code>abort</code></dt> 
<dd>Sends the <code>TELNET ABORT</code> (Abort processes) sequence.</dd> 
<dt><code>ao</code></dt> 
<dd>Sends the <code>TELNET AO</code> (Abort Output) sequence, which should cause the remote system to flush all output <i>from</i> the remote system <i>to</i> the user's terminal.</dd> 
<dt><code>ayt</code></dt> 
<dd>Sends the <code>TELNET AYT</code> (Are You There) sequence, to which the remote system may or may not choose to respond.</dd> 
<dt><code>brk</code></dt> 
<dd>Sends the <code>TELNET BRK</code> (Break) sequence, which may have significance to the remote system.</dd> 
<dt><code>ec</code></dt> 
<dd>Sends the <code>TELNET EC</code> (Erase Character) sequence, which should cause the remote system to erase the last character entered.</dd> 
<dt><code>el</code></dt> 
<dd>Sends the <code>TELNET EL</code> (Erase Line) sequence, which should cause the remote system to erase the line currently being entered.</dd> 
<dt><code>eof</code></dt> 
<dd>Sends the <code>TELNET EOF</code> (End Of File) sequence.</dd> 
<dt><code>eor</code></dt> 
<dd>Sends the <code>TELNET EOR</code> (End of Record) sequence.</dd> 
<dt><code>escape</code></dt> 
<dd>Sends the current <code>telnet</code> escape character (initially “^”).</dd> 
<dt><code>ga</code></dt> 
<dd>Sends the <code>TELNET GA</code> (Go Ahead) sequence, which likely has no significance to the remote system.</dd> 
<dt><code>getstatus</code></dt> 
<dd>If the remote side supports the <code>TELNET STATUS</code> command, <code>getstatus</code> will send the subnegotiation to request that the server send its current option status.</dd> 
<dt><code>ip</code></dt> 
<dd>Sends the <code>TELNET IP</code> (Interrupt Process) sequence, which should cause the remote system to abort the currently running process.</dd> 
<dt><code>nop</code></dt> 
<dd>Sends the <code>TELNET NOP</code> (No OPeration) sequence.</dd> 
<dt><code>susp</code></dt> 
<dd>Sends the <code>TELNET SUSP</code> (SUSPend process) sequence.</dd> 
<dt><code>synch</code></dt> 
<dd>Sends the <code>TELNET SYNCH</code> sequence. This sequence causes the remote system to discard all previously typed (but not yet read) input. This sequence is sent as TCP urgent data (and may not work if the remote system is a 4.2BSD system -- if it doesn't work, a lower case “r” may be echoed on the terminal).</dd> 
<dt><code>do</code> <var>cmd</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dont</code> <var>cmd</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>will</code> <var>cmd</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>wont</code> <var>cmd</var></dt> 
<dd>Sends the <code>TELNET DO</code> <var>cmd</var> sequence. <var>Cmd</var> can be either a decimal number between 0 and 255, or a symbolic name for a specific <code>TELNET</code> command. <var>Cmd</var> can also be either <code>help</code> or <code>?</code> to print out help information, including a list of known symbolic names.</dd> 
<dt><code>?</code></dt> 
<dd>Prints out help information for the <code>send</code> command.</dd> </dl> </dd> 
<dt><code>set</code> <var>argument value</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>unset</code> <var>argument value</var></dt> 
<dd>The <code>set</code> command will set any one of a number of <code>telnet</code> variables to a specific value or to <code>TRUE</code>. The special value <code>off</code> turns off the function associated with the variable, this is equivalent to using the <code>unset</code> command. The <code>unset</code> command will disable or set to <code>FALSE</code> any of the specified functions. The values of variables may be interrogated with the <code>display</code> command. The variables which may be set or unset, but not toggled, are listed here. In addition, any of the variables for the <code>toggle</code> command may be explicitly set or unset using the <code>set</code> and <code>unset</code> commands. <dl> 
<dt><code>ayt</code></dt> 
<dd>If TELNET is in localchars mode, or <code>LINEMODE</code> is enabled, and the status character is typed, a <code>TELNET AYT</code> sequence (see <code>send ayt</code> preceding) is sent to the remote host. The initial value for the &quot;Are You There&quot; character is the terminal's status character.</dd> 
<dt><code>echo</code></dt> 
<dd>This is the value (initially “^E”) which, when in “line by line” mode, toggles between doing local echoing of entered characters (for normal processing), and suppressing echoing of entered characters (for entering, say, a password).</dd> 
<dt><code>eof</code></dt> 
<dd>If <code>telnet</code> is operating in <code>LINEMODE</code> or “old line by line” mode, entering this character as the first character on a line will cause this character to be sent to the remote system. The initial value of the eof character is taken to be the terminal's <code>eof</code> character.</dd> 
<dt><code>erase</code></dt> 
<dd>If <code>telnet</code> is in <code>localchars</code> mode (see <code>toggle</code> <code>localchars</code> below), <b>and</b> if <code>telnet</code> is operating in “character at a time” mode, then when this character is typed, a <code>TELNET EC</code> sequence (see <code>send</code> <code>ec</code> above) is sent to the remote system. The initial value for the erase character is taken to be the terminal's <code>erase</code> character.</dd> 
<dt><code>escape</code></dt> 
<dd>This is the <code>telnet</code> escape character (initially “^[”) which causes entry into <code>telnet</code> command mode (when connected to a remote system).</dd> 
<dt><code>flushoutput</code></dt> 
<dd>If <code>telnet</code> is in <code>localchars</code> mode (see <code>toggle</code> <code>localchars</code> below) and the <code>flushoutput</code> character is typed, a <code>TELNET AO</code> sequence (see <code>send</code> <code>ao</code> above) is sent to the remote host. The initial value for the flush character is taken to be the terminal's <code>flush</code> character.</dd> 
<dt><code>forw1</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>forw2</code></dt> 
<dd>If TELNET is operating in <code>LINEMODE</code>, these are the characters that, when typed, cause partial lines to be forwarded to the remote system. The initial value for the forwarding characters are taken from the terminal's eol and eol2 characters.</dd> 
<dt><code>interrupt</code></dt> 
<dd>If <code>telnet</code> is in <code>localchars</code> mode (see <code>toggle</code> <code>localchars</code> below) and the <code>interrupt</code> character is typed, a <code>TELNET IP</code> sequence (see <code>send</code> <code>ip</code> above) is sent to the remote host. The initial value for the interrupt character is taken to be the terminal's <code>intr</code> character.</dd> 
<dt><code>kill</code></dt> 
<dd>If <code>telnet</code> is in <code>localchars</code> mode (see <code>toggle</code> <code>localchars</code> below), <code>and</code> if <code>telnet</code> is operating in “character at a time” mode, then when this character is typed, a <code>TELNET EL</code> sequence (see <code>send</code> <code>el</code> above) is sent to the remote system. The initial value for the kill character is taken to be the terminal's <code>kill</code> character.</dd> 
<dt><code>lnext</code></dt> 
<dd>If <code>telnet</code> is operating in <code>LINEMODE</code> or “old line by line“ mode, then this character is taken to be the terminal's <code>lnext</code> character. The initial value for the lnext character is taken to be the terminal's <code>lnext</code> character.</dd> 
<dt><code>quit</code></dt> 
<dd>If <code>telnet</code> is in <code>localchars</code> mode (see <code>toggle</code> <code>localchars</code> below) and the <code>quit</code> character is typed, a <code>TELNET BRK</code> sequence (see <code>send</code> <code>brk</code> above) is sent to the remote host. The initial value for the quit character is taken to be the terminal's <code>quit</code> character.</dd> 
<dt><code>reprint</code></dt> 
<dd>If <code>telnet</code> is operating in <code>LINEMODE</code> or “old line by line“ mode, then this character is taken to be the terminal's <code>reprint</code> character. The initial value for the reprint character is taken to be the terminal's <code>reprint</code> character.</dd> 
<dt><code>rlogin</code></dt> 
<dd>This is the rlogin escape character. If set, the normal TELNET escape character is ignored unless it is preceded by this character at the beginning of a line. This character, at the beginning of a line followed by a &quot;.&quot; closes the connection; when followed by a ^Z it suspends the telnet command. The initial state is to disable the rlogin escape character.</dd> 
<dt><code>start</code></dt> 
<dd>If the <code>TELNET TOGGLE-FLOW-CONTROL</code> option has been enabled, then this character is taken to be the terminal's <code>start</code> character. The initial value for the kill character is taken to be the terminal's <code>start</code> character.</dd> 
<dt><code>stop</code></dt> 
<dd>If the <code>TELNET TOGGLE-FLOW-CONTROL</code> option has been enabled, then this character is taken to be the terminal's <code>stop</code> character. The initial value for the kill character is taken to be the terminal's <code>stop</code> character.</dd> 
<dt><code>susp</code></dt> 
<dd>If <code>telnet</code> is in <code>localchars</code> mode, or <code>LINEMODE</code> is enabled, and the <code>suspend</code> character is typed, a <code>TELNET SUSP</code> sequence (see <code>send</code> <code>susp</code> above) is sent to the remote host. The initial value for the suspend character is taken to be the terminal's <code>suspend</code> character.</dd> 
<dt><code>tracefile</code></dt> 
<dd>This is the file to which the output, caused by <code>netdata</code> or <code>option</code> tracing being <code>TRUE</code>, will be written. If it is set to “<code>-</code>”, then tracing information will be written to standard output (the default).</dd> 
<dt><code>worderase</code></dt> 
<dd>If <code>telnet</code> is operating in <code>LINEMODE</code> or “old line by line“ mode, then this character is taken to be the terminal's <code>worderase</code> character. The initial value for the worderase character is taken to be the terminal's <code>worderase</code> character.</dd> 
<dt><code>?</code></dt> 
<dd>Displays the legal <code>set</code> (<code>unset</code>) commands.</dd> </dl> </dd> 
<dt><code>slc</code> <var>state</var></dt> 
<dd>The <code>slc</code> command (Set Local Characters) is used to set or change the state of the the special characters when the <code>TELNET LINEMODE</code> option has been enabled. Special characters are characters that get mapped to TELNET commands sequences (like <code>ip</code> or <code>quit</code>) or line editing characters (like <code>erase</code> and <code>kill</code>). By default, the local special characters are exported. <dl> 
<dt><code>check</code></dt> 
<dd>Verify the current settings for the current special characters. The remote side is requested to send all the current special character settings, and if there are any discrepancies with the local side, the local side will switch to the remote value.</dd> 
<dt><code>export</code></dt> 
<dd>Switch to the local defaults for the special characters. The local default characters are those of the local terminal at the time when <code>telnet</code> was started.</dd> 
<dt><code>import</code></dt> 
<dd>Switch to the remote defaults for the special characters. The remote default characters are those of the remote system at the time when the TELNET connection was established.</dd> 
<dt><code>?</code></dt> 
<dd>Prints out help information for the <code>slc</code> command.</dd> </dl> </dd> 
<dt><code>status</code></dt> 
<dd>Show the current status of <code>telnet</code>. This includes the peer one is connected to, as well as the current mode.</dd> 
<dt><code>toggle</code> <var>arguments ...</var></dt> 
<dd>Toggle (between <code>TRUE</code> and <code>FALSE</code>) various flags that control how <code>telnet</code> responds to events. These flags may be set explicitly to <code>TRUE</code> or <code>FALSE</code> using the <code>set</code> and <code>unset</code> commands listed above. More than one argument may be specified. The state of these flags may be interrogated with the <code>display</code> command. Valid arguments are: <dl> 
<dt><code>authdebug</code></dt> 
<dd>Turns on debugging information for the authentication code.</dd> 
<dt><code>autoflush</code></dt> 
<dd>If <code>autoflush</code> and <code>localchars</code> are both <code>TRUE</code>, then when the <code>ao</code>, or <code>quit</code> characters are recognized (and transformed into TELNET sequences; see <code>set</code> above for details), <code>telnet</code> refuses to display any data on the user's terminal until the remote system acknowledges (via a <code>TELNET TIMING MARK</code> option) that it has processed those TELNET sequences. The initial value for this toggle is <code>TRUE</code> if the terminal user had not done an &quot;stty noflsh&quot;, otherwise <code>FALSE</code> (see <a href="/docs/linux/man/1-stty/">stty</a>(1)).</dd> 
<dt><code>autodecrypt</code></dt> 
<dd>When the <code>TELNET ENCRYPT</code> option is negotiated, by default the actual encryption (decryption) of the data stream does not start automatically. The autoencrypt (autodecrypt) command states that encryption of the output (input) stream should be enabled as soon as possible.  <p>Note: Because of export controls, the <code>TELNET ENCRYPT</code> option is not supported outside the United States and Canada.</p> </dd> 
<dt><code>autologin</code></dt> 
<dd>If the remote side supports the <code>TELNET AUTHENTICATION</code> option TELNET attempts to use it to perform automatic authentication. If the <code>AUTHENTICATION</code> option is not supported, the user's login name are propagated through the <code>TELNET ENVIRON</code> option. This command is the same as specifying <var>a</var> option on the <code>open</code> command.</dd> 
<dt><code>autosynch</code></dt> 
<dd>If <code>autosynch</code> and <code>localchars</code> are both <code>TRUE</code>, then when either the <code>intr</code> or <code>quit</code> characters is typed (see <code>set</code> above for descriptions of the <code>intr</code> and <code>quit</code> characters), the resulting TELNET sequence sent is followed by the <code>TELNET SYNCH</code> sequence. This procedure <code>should</code> cause the remote system to begin throwing away all previously typed input until both of the TELNET sequences have been read and acted upon. The initial value of this toggle is <code>FALSE</code>.</dd> 
<dt><code>binary</code></dt> 
<dd>Enable or disable the <code>TELNET BINARY</code> option on both input and output.</dd> 
<dt><code>inbinary</code></dt> 
<dd>Enable or disable the <code>TELNET BINARY</code> option on input.</dd> 
<dt><code>outbinary</code></dt> 
<dd>Enable or disable the <code>TELNET BINARY</code> option on output.</dd> 
<dt><code>crlf</code></dt> 
<dd>If this is <code>TRUE</code>, then carriage returns will be sent as <code>&lt;CR&gt;&lt;LF&gt;</code>. If this is <code>FALSE</code>, then carriage returns will be send as <code>&lt;CR&gt;&lt;NUL&gt;</code>. The initial value for this toggle is <code>FALSE</code>.</dd> 
<dt><code>crmod</code></dt> 
<dd>Toggle carriage return mode. When this mode is enabled, most carriage return characters received from the remote host will be mapped into a carriage return followed by a line feed. This mode does not affect those characters typed by the user, only those received from the remote host. This mode is not very useful unless the remote host only sends carriage return, but never line feed. The initial value for this toggle is <code>FALSE</code>.</dd> 
<dt><code>debug</code></dt> 
<dd>Toggles socket level debugging (useful only to the <code>super user</code>). The initial value for this toggle is <code>FALSE</code>.</dd> 
<dt><code>encdebug</code></dt> 
<dd>Turns on debugging information for the encryption code.</dd> 
<dt><code>localchars</code></dt> 
<dd>If this is <code>TRUE</code>, then the <code>flush</code>, <code>interrupt</code>, <code>quit</code>, <code>erase</code>, and <code>kill</code> characters (see <code>set</code> above) are recognized locally, and transformed into (hopefully) appropriate TELNET control sequences (respectively <code>ao</code>, <code>ip</code>, <code>brk</code>, <code>ec</code>, and <code>el</code>; see <code>send</code> above). The initial value for this toggle is <code>TRUE</code> in “old line by line” mode, and <code>FALSE</code> in “character at a time” mode. When the <code>LINEMODE</code> option is enabled, the value of <code>localchars</code> is ignored, and assumed to always be <code>TRUE</code>. If <code>LINEMODE</code> has ever been enabled, then <code>quit</code> is sent as <code>abort</code>, and <code>eof and</code> <code>suspend</code> are sent as <code>eof and</code> <code>susp</code>, see <code>send</code> above).</dd> 
<dt><code>netdata</code></dt> 
<dd>Toggles the display of all network data (in hexadecimal format). The initial value for this toggle is <code>FALSE</code>.</dd> 
<dt><code>options</code></dt> 
<dd>Toggles the display of some internal <code>telnet</code> protocol processing (having to do with TELNET options). The initial value for this toggle is <code>FALSE</code>.</dd> 
<dt><code>prettydump</code></dt> 
<dd>When the <code>netdata</code> toggle is enabled, if <code>prettydump</code> is enabled the output from the <code>netdata</code> command will be formatted in a more user readable format. Spaces are put between each character in the output, and the beginning of any TELNET escape sequence is preceded by a '*' to aid in locating them.</dd> 
<dt><code>skiprc</code></dt> 
<dd>When the skiprc toggle is <code>TRUE</code>, TELNET skips the reading of the .telnetrc file in the users home directory when connections are opened. The initial value for this toggle is <code>FALSE.</code></dd> 
<dt><code>termdata</code></dt> 
<dd>Toggles the display of all terminal data (in hexadecimal format). The initial value for this toggle is <code>FALSE</code>.</dd> 
<dt><code>verbose_encrypt</code></dt> 
<dd>When the <code>verbose_encrypt</code> toggle is <code>TRUE</code>, TELNET prints out a message each time encryption is enabled or disabled. The initial value for this toggle is <code>FALSE.</code> Note: Because of export controls, data encryption is not supported outside of the United States and Canada.</dd> 
<dt><code>?</code></dt> 
<dd>Displays the legal <code>toggle</code> commands.</dd> </dl> </dd> 
<dt><code>z</code></dt> 
<dd>Suspend <code>telnet</code>. This command only works when the user is using the <a href="/docs/linux/man/1-csh/">csh</a>(1).</dd> 
<dt><code>!</code> [<var>command</var>]</dt> 
<dd>Execute a single command in a subshell on the local system. If <code>command</code> is omitted, then an interactive subshell is invoked.</dd> 
<dt><code>?</code> [<var>command</var>]</dt> 
<dd>Get help. With no arguments, <code>telnet</code> prints a help summary. If a command is specified, <code>telnet</code> will print the help information for just that command.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>telnet</code> uses at least the <code>HOME</code>, <code>SHELL</code>, <code>DISPLAY</code>, and <code>TERM</code> environment variables. Other environment variables may be propagated to the other side via the <code>TELNET ENVIRON</code> option.</p> <h2>FILES</h2>
<dl> 
<dt>~/.telnetrc</dt> 
<dd>user customized telnet startup values</dd>
</dl> <h2>HISTORY</h2>
<p>The <code>telnet</code> command appeared in 4.2BSD.</p> <h2>NOTES</h2>
<p>On some remote systems, echo has to be turned off manually when in “old line by line” mode.</p>
<p>In “old line by line” mode or <code>LINEMODE</code> the terminal's <code>eof</code> character is only recognized (and sent to the remote system) when it is the first character on a line.</p>
