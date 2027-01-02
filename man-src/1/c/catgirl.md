---
title: "catgirl(1)"
name: "catgirl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catgirl/"
description: "catgirl – IRC client"
---

<p><code>catgirl</code> – IRC client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>catgirl</code></td> <td>[<code>-Relqv</code>] [<code>-C</code> <var>copy</var>] [<code>-H</code> <var>hash</var>] [<code>-I</code> <var>highlight</var>] [<code>-N</code> <var>notify</var>] [<code>-O</code> <var>open</var>] [<code>-S</code> <var>bind</var>] [<code>-T</code>[<var>timestamp</var>]] [<code>-a</code> <var>plain</var>] [<code>-c</code> <var>cert</var>] [<code>-h</code> <var>host</var>] [<code>-i</code> <var>ignore</var>] [<code>-j</code> <var>join</var>] [<code>-k</code> <var>priv</var>] [<code>-m</code> <var>mode</var>] [<code>-n</code> <var>nick</var>] [<code>-p</code> <var>port</var>] [<code>-r</code> <var>real</var>] [<code>-s</code> <var>save</var>] [<code>-t</code> <var>trust</var>] [<code>-u</code> <var>user</var>] [<code>-w</code> <var>pass</var>] [<var>config ...</var>]</td> </tr>
</table><table> <tr> <td><code>catgirl</code></td> <td><code>-o</code> [<code>-S</code> <var>bind</var>] [<code>-h</code> <var>host</var>] [<code>-p</code> <var>port</var>] [<var>config ...</var>]</td> </tr>
</table><table> <tr> <td><code>catgirl</code></td> <td><code>-g</code> <var>cert</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>catgirl</code> IRC client provides a curses interface for TLS-only Internet Relay Chat. The only required option is <code>-h</code>, the host name to connect to. See EXAMPLES for managing further configuration. Type <code>/help</code> in <code>catgirl</code> to view the list of COMMANDS and KEY BINDINGS.</p>
<p>Options can be loaded from files listed on the command line. Files are searched for in $XDG_CONFIG_DIRS/catgirl (usually ~/.config/catgirl) unless the path starts with ‘<code>/</code>’, ‘<code>./</code>’ or ‘<code>../</code>’. Files and flags listed later on the command line take precedence over those listed earlier.</p>
<p>Each option is placed on a line, and lines beginning with ‘<code>#</code>’ are ignored. The options are listed below following their corresponding flags.</p>
<dl> 
<dt><code>-C</code> <var>util</var> | <code>copy</code> = <var>util</var></dt> 
<dd>Set the utility used by <code>/copy</code>. Subsequent <code>copy</code> options append arguments to <var>util</var>. The URL to copy is provided to <var>util</var> on standard input. The default is the first available of pbcopy(1), wl-copy(1), <a href="/docs/linux/man/1-xclip/">xclip</a>(1), xsel(1).</dd> 
<dt><code>-H</code> <var>seed,bound</var> | <code>hash</code> = <var>seed,bound</var></dt> 
<dd>Set the initial seed of the nick and channel color hash function and the maximum IRC color value produced by the function. The default is 0,75. To use only colors from the 16-color terminal set, use 0,15. To disable nick and channel colors, use 0,0.</dd> 
<dt><code>-I</code> <var>pattern</var> | <code>highlight</code> = <var>pattern</var></dt> 
<dd>Add a case-insensitive message highlight pattern, which may contain ‘<code>*</code>’, ‘<code>?</code>’ and ‘<code>[]</code>’ wildcards as in <a href="/docs/linux/man/7-glob/">glob</a>(7). The format of the pattern is as follows: <p><var>nick</var>[<var>!user@host</var> [<var>command</var> [<var>channel</var> [<var>message</var>]]]]</p> <p>The commands which can be matched are: <b>INVITE</b>, <b>JOIN</b>, <b>NICK</b>, <b>NOTICE</b>, <b>PART</b>, <b>PRIVMSG</b>, <b>QUIT</b>, <b>SETNAME</b>.</p> </dd> 
<dt><code>-N</code> <var>util</var> | <code>notify</code> = <var>util</var></dt> 
<dd>Send notifications using a utility. Subsequent <code>notify</code> options append arguments to <var>util</var>. The window name and message are provided to <var>util</var> as two additional arguments, appropriate for <a href="/docs/linux/man/1-notify-send/">notify-send</a>(1).</dd> 
<dt><code>-O</code> <var>util</var> | <code>open</code> = <var>util</var></dt> 
<dd>Set the utility used by <code>/open</code>. Subsequent <code>open</code> options append arguments to <var>util</var>. The URL to open is provided to <var>util</var> as an argument. The default is the first available of <a href="/docs/linux/man/1-open/">open</a>(1), <a href="/docs/linux/man/1-xdg-open/">xdg-open</a>(1).</dd> 
<dt><code>-R</code> | <code>restrict</code></dt> 
<dd>Disable the <code>/copy</code>, <code>/exec</code> and <code>/open</code> commands, the <code>notify</code> option, and viewing this manual with <code>/help</code>.</dd> 
<dt><code>-S</code> <var>host</var> | <code>bind</code> = <var>host</var></dt> 
<dd>Bind to source address <var>host</var> when connecting to the server. To connect from any address over IPv4 only, use 0.0.0.0. To connect from any address over IPv6 only, use ::.</dd> 
<dt><code>-T</code>[<var>format</var>] | <code>timestamp</code> [= <var>format</var>]</dt> 
<dd>Show timestamps by default, in the specified <a href="/docs/linux/man/3-strftime/">strftime</a>(3) <var>format</var>. The format string may contain raw IRC formatting codes. The default format is &quot;%X&quot;.</dd> 
<dt><code>-a</code> <var>user</var>:<var>pass</var> | <code>sasl-plain</code> = <var>user</var>:<var>pass</var></dt> 
<dd>Authenticate as <var>user</var> with <var>pass</var> using SASL PLAIN. Leave <var>pass</var> blank to prompt for the password.</dd> 
<dt><code>-c</code> <var>path</var> | <code>cert</code> = <var>path</var></dt> 
<dd>Load the TLS client certificate from <var>path</var>. The <var>path</var> is searched for in the same manner as configuration files. If the private key is in a separate file, it is loaded with <code>priv</code>. With <code>sasl-external</code>, authenticate using SASL EXTERNAL. Certificates can be generated with <code>-g</code>.</dd> 
<dt><code>-e</code> | <code>sasl-external</code></dt> 
<dd>Authenticate using SASL EXTERNAL, also known as CertFP. The TLS client certificate is loaded with <code>cert</code>. See Configuring CertFP.</dd> 
<dt><code>-g</code> <var>path</var></dt> 
<dd>Generate a TLS client certificate using openssl(1) and write it to <var>path</var>.</dd> 
<dt><code>-h</code> <var>host</var> | <code>host</code> = <var>host</var></dt> 
<dd>Connect to <var>host</var>.</dd> 
<dt><code>-i</code> <var>pattern</var> | <code>ignore</code> = <var>pattern</var></dt> 
<dd>Add a case-insensitive message ignore pattern, which may contain ‘<code>*</code>’, ‘<code>?</code>’ and ‘<code>[]</code>’ wildcards as in <a href="/docs/linux/man/7-glob/">glob</a>(7). The format of the pattern is as follows: <p><var>nick</var>[<var>!user@host</var> [<var>command</var> [<var>channel</var> [<var>message</var>]]]]</p> <p>The commands which can be matched are: <b>INVITE</b>, <b>JOIN</b>, <b>NICK</b>, <b>NOTICE</b>, <b>PART</b>, <b>PRIVMSG</b>, <b>QUIT</b>, <b>SETNAME</b>.</p> </dd> 
<dt><code>-j</code> <var>channels</var> [<var>keys</var>] | <code>join</code> = <var>channels</var> [<var>keys</var>]</dt> 
<dd>Join the comma-separated list of <var>channels</var> with the optional comma-separated list of channel <var>keys</var>.</dd> 
<dt><code>-k</code> <var>path</var> | <code>priv</code> = <var>priv</var></dt> 
<dd>Load the TLS client private key from <var>path</var>. The <var>path</var> is searched for in the same manner as configuration files.</dd> 
<dt><code>-l</code> | <code>log</code></dt> 
<dd>Log chat events to files in paths $XDG_DATA_HOME/catgirl/log/network/channel/YYYY-MM-DD.log.</dd> 
<dt><code>-m</code> <var>mode</var> | <code>mode</code> = <var>mode</var></dt> 
<dd>Set the user <var>mode</var>.</dd> 
<dt><code>-n</code> <var>nick</var> [<var>...</var>] | <code>nick</code> = <var>nick</var> [<var>...</var>]</dt> 
<dd>Set nickname to <var>nick</var>. The default nickname is the value of the environment variable <code>USER</code>. Additional space-separated nicks will be tried in order if the first is not available, and all nicks are treated as highlight words.</dd> 
<dt><code>-o</code></dt> 
<dd>Print the server certificate chain to standard output in PEM format and exit.</dd> 
<dt><code>-p</code> <var>port</var> | <code>port</code> = <var>port</var></dt> 
<dd>Connect to <var>port</var>. The default port is 6697.</dd> 
<dt><code>-q</code> | <code>quiet</code></dt> 
<dd>Raise the default message visibility threshold for new windows, hiding general events (joins, quits, etc.).</dd> 
<dt><code>-r</code> <var>real</var> | <code>real</code> = <var>real</var></dt> 
<dd>Set realname to <var>real</var>. The default realname is the same as the nickname.</dd> 
<dt><code>-s</code> <var>name</var> | <code>save</code> = <var>name</var></dt> 
<dd>Save and load the contents of windows from <var>name</var> in $XDG_DATA_DIRS/catgirl, or an absolute or relative path if <var>name</var> starts with ‘<code>/</code>’, ‘<code>./</code>’, or ‘<code>../</code>’.</dd> 
<dt><code>-t</code> <var>path</var> | <code>trust</code> = <var>path</var></dt> 
<dd>Trust the self-signed certificate loaded from <var>path</var> and disable server name verification. The <var>path</var> is searched for in the same manner as configuration files. See Connecting to Servers with Self-signed Certificates.</dd> 
<dt><code>-u</code> <var>user</var> | <code>user</code> = <var>user</var></dt> 
<dd>Set username to <var>user</var>. The default username is the same as the nickname.</dd> 
<dt><code>-v</code> | <code>debug</code></dt> 
<dd>Log raw IRC messages to the <b>&lt;debug&gt;</b> window as well as standard error if it is not a terminal.</dd> 
<dt><code>-w</code> <var>pass</var> | <code>pass</code> = <var>pass</var></dt> 
<dd>Log in with the server password <var>pass</var>. Leave <var>pass</var> blank to prompt for the password.</dd>
</dl> <h3>Configuring CertFP</h3>
<ol> <li>Generate a new TLS client certificate: <pre>$ catgirl -g ~/.config/catgirl/example.pem</pre> </li> <li>Connect to the server using the certificate: <pre>cert = example.pem
# or: $ catgirl -c example.pem</pre> </li> <li>Identify with services or use <code>sasl-plain</code>, then add the certificate fingerprint to your account: <pre>/ns CERT ADD</pre> </li> <li>Enable SASL EXTERNAL to require successful authentication when connecting (not possible on all networks): <pre>cert = example.pem
sasl-external
# or: $ catgirl -e -c example.pem</pre> </li>
</ol> <h3>Connecting to Servers with Self-signed Certificates</h3>
<ol> <li>Connect to the server and write its certificate to a file: <pre>$ catgirl -o -h irc.example.org &gt; ~/.config/catgirl/example.pem</pre> </li> <li>Configure <code>catgirl</code> to trust the certificate: <pre>trust = example.pem
# or: $ catgirl -t example.pem</pre> </li>
</ol> <h2>INTERFACE</h2>
<p>The <code>catgirl</code> interface is split into three areas.</p> <h3>Status Line</h3>
<p>The top line of the terminal shows window statuses. Only the currently active window and windows with activity are listed. The status line for a window might look like this:</p> <pre>1+ #ascii.town +3 ~7 @</pre> <p>The number on the left is the window number. Following it may be one of ‘<code>-</code>’, ‘<code>+</code>’, ‘<code>++</code>’, as well as ‘<code>=</code>’. These indicate the message visibility threshold and mute status of the window.</p>
<p>On the right side, the number following ‘<code>+</code>’ indicates the number of unread messages. The number following ‘<code>~</code>’ indicates how many lines are below the scroll position. An ‘<code>@</code>’ indicates that there is unsent input in the window's Input Line.</p>
<p><code>catgirl</code> will also set the terminal title, if possible, to the name of the network and active window, followed by the unread count for that window, and the unread count for all other windows in parentheses.</p> <h3>Chat Area</h3>
<p>The chat area shows messages and events. Regular messages are shown with the nick between ‘<code>&lt;&gt;</code>’ angle brackets. Actions are shown with the nick preceded by ‘<code>*</code>’. Notices are shown with the nick between ‘<code>-</code>’ hyphens.</p>
<p>Blank lines are inserted into the chat as unread markers.</p>
<p>While scrolling, the most recent 5 lines of chat are kept visible below a marker line.</p> <h3>Input Line</h3>
<p>The bottom line of the terminal is where messages and commands are entered. When entering a message, action or notice, your nick appears on the left, as it would in the Chat Area. When entering a command, no nick is shown.</p>
<p>Formatting codes are shown in the input line as reverse-video uppercase letters. These will not appear in the sent message.</p>
<p>Input that is too long to send as a single message will have a red background starting at the point where it will be split into a second message.</p> <h2>COMMANDS</h2>
<p>Any unique prefix can be used to abbreviate a command. For example, <code>/join</code> can be typed <code>/j</code>.</p> <h3>Chat Commands</h3>
<dl> 
<dt><code>/away</code> [<var>message</var>]</dt> 
<dd>Set or clear your away status.</dd> 
<dt><code>/cs</code> <var>command</var></dt> 
<dd>Send a command to ChanServ.</dd> 
<dt><code>/invite</code> <var>nick</var></dt> 
<dd>Invite a user to the channel.</dd> 
<dt><code>/join</code> [<var>channel</var> [<var>key</var>]]</dt> 
<dd>Join the named channel, the current channel, or the channel you've been invited to.</dd> 
<dt><code>/list</code> [<var>channel</var>]</dt> 
<dd>List channels.</dd> 
<dt><code>/me</code> [<var>action</var>]</dt> 
<dd>Send an action message.</dd> 
<dt><code>/msg</code> <var>nick message</var></dt> 
<dd>Send a private message.</dd> 
<dt><code>/names</code></dt> 
<dd>List users in the channel.</dd> 
<dt><code>/nick</code> <var>nick</var></dt> 
<dd>Change nicknames.</dd> 
<dt><code>/notice</code> <var>message</var></dt> 
<dd>Send a notice.</dd> 
<dt><code>/ns</code> <var>command</var></dt> 
<dd>Send a command to NickServ.</dd> 
<dt><code>/ops</code></dt> 
<dd>List channel operators.</dd> 
<dt><code>/part</code> [<var>message</var>]</dt> 
<dd>Leave the channel.</dd> 
<dt><code>/query</code> <var>nick</var></dt> 
<dd>Start a private conversation.</dd> 
<dt><code>/quit</code> [<var>message</var>]</dt> 
<dd>Quit IRC.</dd> 
<dt><code>/quote</code> <var>command</var></dt> 
<dd>Send a raw IRC command. Use <code>M--</code> to show unknown replies.</dd> 
<dt><code>/say</code> <var>message</var></dt> 
<dd>Send a regular message.</dd> 
<dt><code>/setname</code> <var>name</var></dt> 
<dd>Update realname if supported by the server.</dd> 
<dt><code>/topic</code> [<var>topic</var>]</dt> 
<dd>Show or set the topic of the channel. Press <code>Tab</code> twice to copy the current topic.</dd> 
<dt><code>/whois</code> [<var>nick</var>]</dt> 
<dd>Query information about a user or yourself.</dd> 
<dt><code>/whowas</code> <var>nick</var></dt> 
<dd>Query past information about a user.</dd>
</dl> <h3>UI Commands</h3>
<dl> 
<dt><code>/close</code> [<var>name</var> | <var>num</var>]</dt> 
<dd>Close the named, numbered or current window.</dd> 
<dt><code>/copy</code> [<var>nick</var> | <var>substring</var>]</dt> 
<dd>Copy the most recent URL from <var>nick</var> or matching <var>substring</var>.</dd> 
<dt><code>/debug</code></dt> 
<dd>Toggle logging in the <b>&lt;debug&gt;</b> window.</dd> 
<dt><code>/exec</code> <var>command</var></dt> 
<dd>Run <var>command</var> with <code>SHELL</code> and interpret its output as input to the current window, including as commands.</dd> 
<dt><code>/help</code></dt> 
<dd>View this manual. Type <code>q</code> to return to <code>catgirl</code>.</dd> 
<dt><code>/help</code> <var>topic</var></dt> 
<dd>List the server help for a topic. Try <code>/help index</code> for a list of topics.</dd> 
<dt><code>/highlight</code> [<var>pattern</var>]</dt> 
<dd>List message highlight patterns or temporarily add a pattern. To permanently add a pattern, use the <code>highlight</code> option.</dd> 
<dt><code>/ignore</code> [<var>pattern</var>]</dt> 
<dd>List message ignore patterns or temporarily add a pattern. To permanently add a pattern, use the <code>ignore</code> option.</dd> 
<dt><code>/move</code> [<var>name</var>] <var>num</var></dt> 
<dd>Move the named or current window to number.</dd> 
<dt><code>/o ...</code></dt> 
<dd>Alias of <code>/open</code>.</dd> 
<dt><code>/open</code> [<var>count</var>]</dt> 
<dd>Open each of <var>count</var> most recent URLs.</dd> 
<dt><code>/open</code> <var>nick</var> | <var>substring</var></dt> 
<dd>Open the most recent URL from <var>nick</var> or matching <var>substring</var>.</dd> 
<dt><code>/unhighlight</code> <var>pattern</var></dt> 
<dd>Temporarily remove a message highlight pattern.</dd> 
<dt><code>/unignore</code> <var>pattern</var></dt> 
<dd>Temporarily remove a message ignore pattern.</dd> 
<dt><code>/window</code></dt> 
<dd>List all windows.</dd> 
<dt><code>/window</code> <var>name</var> | <var>substring</var></dt> 
<dd>Switch to window by name or matching substring.</dd> 
<dt><code>/window</code> <var>num</var> | <code>/</code><var>num</var></dt> 
<dd>Switch to window by number.</dd>
</dl> <h3>Operator Commands</h3>
<dl> 
<dt><code>/ban</code> [<var>mask ...</var>]</dt> 
<dd>List or ban masks from the channel.</dd> 
<dt><code>/deop</code> [<var>nick ...</var>]</dt> 
<dd>Revoke channel operator status from users or yourself.</dd> 
<dt><code>/devoice</code> [<var>nick ...</var>]</dt> 
<dd>Revoke voice from users or yourself in the channel.</dd> 
<dt><code>/except</code> [<var>mask ...</var>]</dt> 
<dd>List or add masks to the channel ban exception list.</dd> 
<dt><code>/invex</code> [<var>mask ...</var>]</dt> 
<dd>List or add masks to the channel invite list.</dd> 
<dt><code>/kick</code> <var>nick</var> [<var>message</var>]</dt> 
<dd>Kick a user from the channel.</dd> 
<dt><code>/mode</code> [<var>modes</var>] [<var>param ...</var>]</dt> 
<dd>Show or set channel modes. In the <b>&lt;network&gt;</b> window, show or set user modes.</dd> 
<dt><code>/op</code> [<var>nick ...</var>]</dt> 
<dd>Grant users or yourself channel operator status.</dd> 
<dt><code>/unban</code> <var>mask ...</var></dt> 
<dd>Unban masks from the channel.</dd> 
<dt><code>/unexcept</code> <var>mask ...</var></dt> 
<dd>Remove masks from the channel ban exception list.</dd> 
<dt><code>/uninvex</code> <var>mask ...</var></dt> 
<dd>Remove masks from the channel invite list.</dd> 
<dt><code>/voice</code> [<var>nick ...</var>]</dt> 
<dd>Grant users or yourself voice in the channel.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>The <code>catgirl</code> interface provides <a href="/docs/linux/man/1-emacs/">emacs</a>(1)-like line editing as well as keys for IRC formatting. The prefixes <code>C-</code> and <code>M-</code> represent the control and meta (alt) modifiers, respectively.</p> <h3>Line Editing</h3>
<dl> 
<dt><code>C-a</code></dt> 
<dd>Move to beginning of line.</dd> 
<dt><code>C-b</code></dt> 
<dd>Move left.</dd> 
<dt><code>C-d</code></dt> 
<dd>Delete next character.</dd> 
<dt><code>C-e</code></dt> 
<dd>Move to end of line.</dd> 
<dt><code>C-f</code></dt> 
<dd>Move right.</dd> 
<dt><code>C-k</code></dt> 
<dd>Delete to end of line.</dd> 
<dt><code>C-t</code></dt> 
<dd>Transpose characters.</dd> 
<dt><code>C-u</code></dt> 
<dd>Delete to beginning of line.</dd> 
<dt><code>C-w</code></dt> 
<dd>Delete previous word.</dd> 
<dt><code>C-x</code></dt> 
<dd>Expand a text macro beginning with ‘<code>\</code>’.</dd> 
<dt><code>C-y</code></dt> 
<dd>Paste previously deleted text.</dd> 
<dt><code>M-Enter</code></dt> 
<dd>Insert a newline without sending a command.</dd> 
<dt><code>M-b</code></dt> 
<dd>Move to previous word.</dd> 
<dt><code>M-d</code></dt> 
<dd>Delete next word.</dd> 
<dt><code>M-f</code></dt> 
<dd>Move to next word.</dd> 
<dt><code>M-q</code></dt> 
<dd>Collapse all whitespace.</dd> 
<dt><code>Tab</code></dt> 
<dd>Complete nick, channel, command or macro.</dd>
</dl>
<p>Arrow and navigation keys also work as expected.</p> <h3>Window Keys</h3>
<dl> 
<dt><code>C-l</code></dt> 
<dd>Redraw the UI.</dd> 
<dt><code>C-n</code></dt> 
<dd>Switch to next window.</dd> 
<dt><code>C-p</code></dt> 
<dd>Switch to previous window.</dd> 
<dt><code>C-r</code></dt> 
<dd>Scroll to previous line matching input.</dd> 
<dt><code>C-s</code></dt> 
<dd>Scroll to next line matching input.</dd> 
<dt><code>C-v</code></dt> 
<dd>Scroll down a page.</dd> 
<dt><code>M-+</code></dt> 
<dd>Raise message visibility threshold, hiding ignored messages, general events (joins, quits, etc.), or non-highlighted messages.</dd> 
<dt><code>M--</code></dt> 
<dd>Lower message visibility threshold, showing ignored messages and unknown replies.</dd> 
<dt><code>M-=</code></dt> 
<dd>Toggle mute. Muted windows do not appear in the status line unless you are mentioned.</dd> 
<dt><code>M-/</code></dt> 
<dd>Switch to previously selected window.</dd> 
<dt><code>M-&lt;</code></dt> 
<dd>Scroll to top.</dd> 
<dt><code>M-&gt;</code></dt> 
<dd>Scroll to bottom.</dd> 
<dt><code>M-</code><var>n</var></dt> 
<dd>Switch to window by number 0–9.</dd> 
<dt><code>M-a</code></dt> 
<dd>Cycle through unread windows.</dd> 
<dt><code>M-l</code></dt> 
<dd>List the contents of the window without word-wrapping and with timestamps. Press <code>Enter</code> to return to <code>catgirl</code>.</dd> 
<dt><code>M-m</code></dt> 
<dd>Insert a blank line in the window.</dd> 
<dt><code>M-n</code></dt> 
<dd>Scroll to next highlight.</dd> 
<dt><code>M-p</code></dt> 
<dd>Scroll to previous highlight.</dd> 
<dt><code>M-s</code></dt> 
<dd>Reveal spoiler text.</dd> 
<dt><code>M-t</code></dt> 
<dd>Toggle timestamps.</dd> 
<dt><code>M-u</code></dt> 
<dd>Scroll to first unread line.</dd> 
<dt><code>M-v</code></dt> 
<dd>Scroll up a page.</dd>
</dl> <h3>IRC Formatting</h3>
<dl> 
<dt><code>C-z C-v</code></dt> 
<dd>Insert the next input character literally.</dd> 
<dt><code>C-z b</code></dt> 
<dd>Toggle bold.</dd> 
<dt><code>C-z c</code></dt> 
<dd>Set or reset color.</dd> 
<dt><code>C-z i</code></dt> 
<dd>Toggle italics.</dd> 
<dt><code>C-z o</code></dt> 
<dd>Reset formatting.</dd> 
<dt><code>C-z p</code></dt> 
<dd>Manually toggle paste mode.</dd> 
<dt><code>C-z r</code></dt> 
<dd>Toggle reverse color.</dd> 
<dt><code>C-z s</code></dt> 
<dd>Set spoiler text (black on black).</dd> 
<dt><code>C-z u</code></dt> 
<dd>Toggle underline.</dd>
</dl>
<p>Some color codes can be inserted with the following:</p>
<table> <tr> <td><code>C-z A</code></td> <td>gray</td> <td><code>C-z N</code></td> <td>brown (dark red)</td> </tr> <tr> <td><code>C-z B</code></td> <td>blue</td> <td><code>C-z O</code></td> <td>orange (dark yellow)</td> </tr> <tr> <td><code>C-z C</code></td> <td>cyan</td> <td><code>C-z P</code></td> <td>pink (light magenta)</td> </tr> <tr> <td><code>C-z G</code></td> <td>green</td> <td><code>C-z R</code></td> <td>red</td> </tr> <tr> <td><code>C-z K</code></td> <td>black</td> <td><code>C-z W</code></td> <td>white</td> </tr> <tr> <td><code>C-z M</code></td> <td>magenta</td> <td><code>C-z Y</code></td> <td>yellow</td> </tr>
</table>
<p>To set other colors, follow <code>C-z c</code> by one or two digits for the foreground color, optionally followed by a comma and one or two digits for the background color. To reset color, follow <code>C-z c</code> by a non-digit.</p>
<p>The color numbers are as follows:</p>
<table> <tr> <td> 0</td> <td>white</td> <td> 8</td> <td>yellow</td> </tr> <tr> <td> 1</td> <td>black</td> <td> 9</td> <td>light green</td> </tr> <tr> <td> 2</td> <td>blue</td> <td>10</td> <td>cyan</td> </tr> <tr> <td> 3</td> <td>green</td> <td>11</td> <td>light cyan</td> </tr> <tr> <td> 4</td> <td>red</td> <td>12</td> <td>light blue</td> </tr> <tr> <td> 5</td> <td>brown (dark red)</td> <td>13</td> <td>pink (light magenta)</td> </tr> <tr> <td> 6</td> <td>magenta</td> <td>14</td> <td>gray</td> </tr> <tr> <td> 7</td> <td>orange (dark yellow)</td> <td>15</td> <td>light gray</td> </tr> <tr> <td>99</td> <td>default</td> <td></td> <td></td> </tr>
</table> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>SHELL</code></dt> 
<dd>The shell used by <code>/exec</code>. The default is /bin/sh.</dd> 
<dt><code>USER</code></dt> 
<dd>The default nickname.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_DIRS/catgirl</dt> 
<dd>Configuration files are searched for first in <code>$XDG_CONFIG_HOME</code>, usually ~/.config, followed by the colon-separated list of paths <code>$XDG_CONFIG_DIRS</code>, usually /etc/xdg.</dd> 
<dt>~/.config/catgirl</dt> 
<dd>The most likely location of configuration files.</dd> 
<dt>$XDG_DATA_DIRS/catgirl</dt> 
<dd>Save files are searched for first in <code>$XDG_DATA_HOME</code>, usually ~/.local/share, followed by the colon-separated list of paths <code>$XDG_DATA_DIRS</code>, usually /usr/local/share:/usr/share.</dd> 
<dt>~/.local/share/catgirl</dt> 
<dd>The most likely location of save files.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>catgirl</code> client exits 0 if requested by the user, <code>EX_UNAVAILABLE</code> (69) if the connection is lost, and &gt;0 if any other error occurs.</p> <h2>EXAMPLES</h2>
<p>Join <code>#ascii.town</code> from the command line:</p> <pre>$ catgirl -h irc.tilde.chat -j '#ascii.town'</pre> <p>Create a configuration file in ~/.config/catgirl/tilde:</p> <pre>host = irc.tilde.chat
join = #ascii.town</pre> <p>Load the configuration file:</p> <pre>$ catgirl tilde</pre> <h2>STANDARDS</h2>
<ul> <li><cite>Adam and Attila Molnar, invite-notify Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/invite-notify">https://ircv3.net/specs/extensions/invite-notify</a>.</cite></li> <li><cite>Jack Allnutt, Val Lorentz, and Daniel Oaks, Modern IRC Client Protocol, <i>ircdocs</i>, <a href="https://modern.ircdocs.horse/index.html">https://modern.ircdocs.horse/index.html</a>.</cite></li> <li><cite>Kiyoshi Aman, Kyle Fuller, Stéphan Kochen, Alexey Sokolov, and James Wheare, Message Tags, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/message-tags">https://ircv3.net/specs/extensions/message-tags</a>.</cite></li> <li><cite>Kiyoshi Aman, extended-join Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/extended-join">https://ircv3.net/specs/extensions/extended-join</a>.</cite></li> <li><cite>Waldo Bastian, Ryan Lortie, and Lennart Poettering, XDG Base Directory Specification, <a href="https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html">https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html</a>, November 24, 2010.</cite></li> <li><cite>Christine Dodrill, Ryan, and James Wheare, chghost Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/chghost">https://ircv3.net/specs/extensions/chghost</a>.</cite></li> <li><cite>Kyle Fuller, Stéphan Kochen, Alexey Sokolov, and James Wheare, server-time Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/server-time">https://ircv3.net/specs/extensions/server-time</a>.</cite></li> <li><cite>Lee Hardy, Perry Lorier, Kevin L. Mitchell, Attila Molnar, Daniel Oakley, William Pitcock, and James Wheare, Client Capability Negotiation, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/core/capability-negotiation">https://ircv3.net/specs/core/capability-negotiation</a>.</cite></li> <li><cite>S. Josefsson, The Base16, Base32, and Base64 Data Encodings, <i>IETF</i>, RFC 4648, <a href="https://tools.ietf.org/html/rfc4648">https://tools.ietf.org/html/rfc4648</a>, October 2006.</cite></li> <li><cite>C. Kalt, Internet Relay Chat: Client Protocol, <i>IETF</i>, RFC 2812, <a href="https://tools.ietf.org/html/rfc2812">https://tools.ietf.org/html/rfc2812</a>, April 2000.</cite></li> <li><cite>Janne Mareike Koschinski, setname Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/setname">https://ircv3.net/specs/extensions/setname</a>.</cite></li> <li><cite>Mantas Mikulėnas, userhost-in-names Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/userhost-in-names">https://ircv3.net/specs/extensions/userhost-in-names</a>.</cite></li> <li><cite>Daniel Oaks, IRC Formatting, <i>ircdocs</i>, <a href="https://modern.ircdocs.horse/formatting.html">https://modern.ircdocs.horse/formatting.html</a>.</cite></li> <li><cite>Daniel Oaks, Standard Replies Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/standard-replies">https://ircv3.net/specs/extensions/standard-replies</a>.</cite></li> <li><cite>J. Oikarinen and D. Reed, Internet Relay Chat Protocol, <i>IETF</i>, RFC 1459, <a href="https://tools.ietf.org/html/rfc1459">https://tools.ietf.org/html/rfc1459</a>, May 1993.</cite></li> <li><cite>William Pitcock and Jilles Tjoelker, IRCv3.1 SASL Authentication, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/sasl-3.1">https://ircv3.net/specs/extensions/sasl-3.1</a>.</cite></li> <li><cite>William Pitcock, multi-prefix Extension, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/multi-prefix">https://ircv3.net/specs/extensions/multi-prefix</a>.</cite></li> <li><cite>James Wheare, Message IDs, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/extensions/message-ids">https://ircv3.net/specs/extensions/message-ids</a>.</cite></li> <li><cite>James Wheare, reply Client Tag, <i>IRCv3 Working Group</i>, <a href="https://ircv3.net/specs/client-tags/reply">https://ircv3.net/specs/client-tags/reply</a>.</cite></li> <li><cite>K. Zeilenga, Ed., The PLAIN Simple Authentication and Security Layer (SASL) Mechanism, <i>IETF</i>, RFC 4616, <a href="https://tools.ietf.org/html/rfc4616">https://tools.ietf.org/html/rfc4616</a>, August 2006.</cite></li>
</ul> <h3>Extensions</h3>
<p>The <code>catgirl</code> client implements the <b>causal.agency/consumer</b> vendor-specific IRCv3 capability offered by pounce(1). The consumer position is stored in the <code>save</code> file.</p> <h2>AUTHORS</h2>
<p>June McEnroe &lt;<a href="mailto:june@causal.agency">june@causal.agency</a>&gt;</p> <h2>BUGS</h2>
<p>Send mail to &lt;<a href="mailto:list+catgirl@causal.agency">list+catgirl@causal.agency</a>&gt; or join <code>#ascii.town</code> on <code>irc.tilde.chat</code>.</p>
