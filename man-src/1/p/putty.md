---

title: "putty(1)"
name: "putty"
section: "1"
letter: "p"
url: "/docs/linux/man/1-putty/"
description: "putty – GUI SSH, Telnet, Rlogin, and SUPDUP client for X"
---

<p><b>putty</b> - GUI SSH, Telnet, Rlogin, and SUPDUP client for X</p> <h2>SYNOPSIS</h2>
<pre><code>putty [ options ] [ host ]</code></pre><h2>DESCRIPTION</h2>
<p><b>putty</b> is a graphical SSH, Telnet, Rlogin, and SUPDUP client for X. It is a direct port of the Windows SSH client of the same name.</p> <h2>OPTIONS</h2>
<p>The command-line options supported by <b>putty</b> are:</p>
<dl> 
<dt><b>--display</b> <i>display-name</i></dt> 
<dd>Specify the X display on which to open <b>putty</b>. (Note this option has a double minus sign, even though none of the others do. This is because this option is supplied automatically by GTK. Sorry.)</dd> 
<dt><b>-fn</b> <i>font-name</i></dt> 
<dd>Specify the font to use for normal text displayed in the terminal. For example, <b>-fn fixed</b>, <b>-fn &quot;Monospace 12&quot;</b>.</dd> 
<dt><b>-fb</b> <i>font-name</i></dt> 
<dd>Specify the font to use for bold text displayed in the terminal. If the <b>BoldAsColour</b> resource is set to 1 (the default), bold text will be displayed in different colours instead of a different font, so this option will be ignored. If <b>BoldAsColour</b> is set to 0 or 2 and you do not specify a bold font, <b>putty</b> will overprint the normal font to make it look bolder.</dd> 
<dt><b>-fw</b> <i>font-name</i></dt> 
<dd>Specify the font to use for double-width characters (typically Chinese, Japanese and Korean text) displayed in the terminal.</dd> 
<dt><b>-fwb</b> <i>font-name</i></dt> 
<dd>Specify the font to use for bold double-width characters (typically Chinese, Japanese and Korean text). Like <b>-fb</b>, this will be ignored unless the <b>BoldAsColour</b> resource is set to 0 or 2.</dd> 
<dt><b>-geometry</b> <i>geometry</i></dt> 
<dd>Specify the size of the terminal, in rows and columns of text. See <b>X</b>(<i>7</i>) for more information on the syntax of geometry specifications.</dd> 
<dt><b>-sl</b> <i>lines</i></dt> 
<dd>Specify the number of lines of scrollback to save off the top of the terminal.</dd> 
<dt><b>-fg</b> <i>colour</i></dt> 
<dd>Specify the foreground colour to use for normal text.</dd> 
<dt><b>-bg</b> <i>colour</i></dt> 
<dd>Specify the background colour to use for normal text.</dd> 
<dt><b>-bfg</b> <i>colour</i></dt> 
<dd>Specify the foreground colour to use for bold text, if the <b>BoldAsColour</b> resource is set to 1 (the default) or 2.</dd> 
<dt><b>-bbg</b> <i>colour</i></dt> 
<dd>Specify the foreground colour to use for bold reverse-video text, if the <b>BoldAsColour</b> resource is set to 1 (the default) or 2. (This colour is best thought of as the bold version of the background colour; so it only appears when text is displayed <i>in</i> the background colour.)</dd> 
<dt><b>-cfg</b> <i>colour</i></dt> 
<dd>Specify the foreground colour to use for text covered by the cursor.</dd> 
<dt><b>-cbg</b> <i>colour</i></dt> 
<dd>Specify the background colour to use for text covered by the cursor. In other words, this is the main colour of the cursor.</dd> 
<dt><b>-title</b> <i>title</i></dt> 
<dd>Specify the initial title of the terminal window. (This can be changed under control of the server.)</dd> 
<dt><b>-sb-</b> or <b>+sb</b></dt> 
<dd>Tells <b>putty</b> not to display a scroll bar.</dd> 
<dt><b>-sb</b></dt> 
<dd>Tells <b>putty</b> to display a scroll bar: this is the opposite of <b>-sb-</b>. This is the default option: you will probably only need to specify it explicitly if you have changed the default using the <b>ScrollBar</b> resource.</dd> 
<dt><b>-log</b> <i>logfile</i>, <b>-sessionlog</b> <i>logfile</i></dt> 
<dd>This option makes <b>putty</b> log all the terminal output to a file as well as displaying it in the terminal.</dd> 
<dt><b>-sshlog</b> <i>logfile</i></dt> 
 
<dt><b>-sshrawlog</b> <i>logfile</i></dt> 
<dd>For SSH connections, these options make <b>putty</b> log protocol details to a file. (Some of these may be sensitive, although by default an effort is made to suppress obvious passwords.)</dd>
</dl> <p><b>-sshlog</b> logs decoded SSH packets and other events (those that <b>-v</b> would print). <b>-sshrawlog</b> additionally logs the raw encrypted packet data.</p> <dl> 
<dt><b>-logoverwrite</b></dt> 
<dd>If <b>putty</b> is configured to write to a log file that already exists, discard the existing file.</dd> 
<dt><b>-logappend</b></dt> 
<dd>If <b>putty</b> is configured to write to a log file that already exists, append new log data to the existing file.</dd> 
<dt><b>-cs</b> <i>charset</i></dt> 
<dd>This option specifies the character set in which <b>putty</b> should assume the session is operating. This character set will be used to interpret all the data received from the session, and all input you type or paste into <b>putty</b> will be converted into this character set before being sent to the session.</dd>
</dl> <p>Any character set name which is valid in a MIME header (and supported by <b>putty</b>) should be valid here (examples are `<b>ISO-8859-1</b>', `<b>windows-1252</b>' or `<b>UTF-8</b>'). Also, any character encoding which is valid in an X logical font description should be valid (`<b>ibm-cp437</b>', for example).</p>
<p><b>putty</b>'s default behaviour is to use the same character encoding as its primary font. If you supply a Unicode (<b>iso10646-1</b>) font, it will default to the UTF-8 character set.</p>
<p>Character set names are case-insensitive.</p> <dl> 
<dt><b>-nethack</b></dt> 
<dd>Tells <b>putty</b> to enable NetHack keypad mode, in which the numeric keypad generates the NetHack <b>hjklyubn</b> direction keys. This enables you to play NetHack with the numeric keypad without having to use the NetHack <b>number_pad</b> option (which requires you to press `<b>n</b>' before any repeat count). So you can move with the numeric keypad, and enter repeat counts with the normal number keys.</dd> 
<dt><b>-help</b>, <b>--help</b></dt> 
<dd>Display a message summarizing the available options.</dd> 
<dt><b>-pgpfp</b></dt> 
<dd>Display the fingerprints of the PuTTY PGP Master Keys, to aid in verifying new files released by the PuTTY team.</dd> 
<dt><b>-load</b> <i>session</i></dt> 
<dd>Load a saved session by name. This allows you to run a saved session straight from the command line without having to go through the configuration box first.</dd> 
<dt><b>-ssh</b>, <b>-telnet</b>, <b>-rlogin</b>, <b>-supdup</b>, <b>-raw</b>, <b>-ssh-connection</b>, <b>-serial</b></dt> 
<dd>Select the protocol <b>putty</b> will use to make the connection.</dd> 
<dt><b>-proxycmd</b> <i>command</i></dt> 
<dd>Instead of making a TCP connection, use <i>command</i> as a proxy; network traffic will be redirected to the standard input and output of <i>command</i>. <i>command</i> must be a single word, so is likely to need quoting by the shell.</dd>
</dl> <p>The special strings <b>%host</b> and <b>%port</b> in <i>command</i> will be replaced by the hostname and port number you want to connect to; to get a literal <b>%</b> sign, enter <b>%%</b>.</p>
<p>Backslash escapes are also supported, such as sequences like <b>\n</b> being replaced by a literal newline; to get a literal backslash, enter <b>\\</b>. (Further escaping may be required by the shell.)</p>
<p>(See the main PuTTY manual for full details of the supported <b>%</b>- and backslash-delimited tokens, although most of them are probably not very useful in this context.)</p> <dl> 
<dt><b>-preconnectcommand</b> <i>command</i></dt> 
<dd>Specify an external command to run just before making the main network connection. The syntax of <i>command</i> is similar to that for <b>-proxycmd</b>.</dd> 
<dt><b>-l</b> <i>username</i></dt> 
<dd>Specify the username to use when logging in to the server.</dd> 
<dt><b>-L</b> <b>[</b><i>srcaddr</i><b>:]</b><i>srcport</i><b>:</b><i>desthost</i><b>:</b><i>destport</i></dt> 
<dd>Set up a local port forwarding: listen on <i>srcport</i> (or <i>srcaddr</i>:<i>srcport</i> if specified), and forward any connections over the SSH connection to the destination address <i>desthost</i>:<i>destport</i>. Only works in SSH.</dd> 
<dt><b>-R</b> <b>[</b><i>srcaddr</i><b>:]</b><i>srcport</i><b>:</b><i>desthost</i><b>:</b><i>destport</i></dt> 
<dd>Set up a remote port forwarding: ask the SSH server to listen on <i>srcport</i> (or <i>srcaddr</i>:<i>srcport</i> if specified), and to forward any connections back over the SSH connection where the client will pass them on to the destination address <i>desthost</i>:<i>destport</i>. Only works in SSH.</dd> 
<dt><b>-D</b> [<i>srcaddr</i>:]<i>srcport</i></dt> 
<dd>Set up dynamic port forwarding. The client listens on <i>srcport</i> (or <i>srcaddr</i>:<i>srcport</i> if specified), and implements a SOCKS server. So you can point SOCKS-aware applications at this port and they will automatically use the SSH connection to tunnel all their connections. Only works in SSH.</dd> 
<dt><b>-P</b> <i>port</i></dt> 
<dd>Specify the port to connect to the server on.</dd> 
<dt><b>-A</b>, <b>-a</b></dt> 
<dd>Enable (<b>-A</b>) or disable (<b>-a</b>) SSH agent forwarding. Currently this only works with OpenSSH and SSH-1.</dd> 
<dt><b>-X</b>, <b>-x</b></dt> 
<dd>Enable (<b>-X</b>) or disable (<b>-x</b>) X11 forwarding.</dd> 
<dt><b>-T</b>, <b>-t</b></dt> 
<dd>Enable (<b>-t</b>) or disable (<b>-T</b>) the allocation of a pseudo-terminal at the server end.</dd> 
<dt><b>-C</b></dt> 
<dd>Enable zlib-style compression on the connection.</dd> 
<dt><b>-1</b>, <b>-2</b></dt> 
<dd>Select SSH protocol version 1 or 2.</dd> 
<dt><b>-4</b>, <b>-6</b></dt> 
<dd>Force use of IPv4 or IPv6 for network connections.</dd> 
<dt><b>-i</b> <i>keyfile</i></dt> 
<dd>Private key file for user authentication. For SSH-2 keys, this key file must be in PuTTY's PPK format, not OpenSSH's format or anyone else's.</dd>
</dl> <p>If you are using an authentication agent, you can also specify a <i>public</i> key here (in RFC 4716 or OpenSSH format), to identify which of the agent's keys to use.</p> <dl> 
<dt><b>-noagent</b></dt> 
<dd>Don't try to use an authentication agent for local authentication. (This doesn't affect agent forwarding.)</dd> 
<dt><b>-agent</b></dt> 
<dd>Allow use of an authentication agent. (This option is only necessary to override a setting in a saved session.)</dd> 
<dt><b>-no-trivial-auth</b></dt> 
<dd>Disconnect from any SSH server which accepts authentication without ever having asked for any kind of password or signature or token. (You might want to enable this for a server you always expect to challenge you, for instance to ensure you don't accidentally type your key file's passphrase into a compromised server spoofing PuTTY's passphrase prompt.)</dd> 
<dt><b>-hostkey</b> <i>key</i></dt> 
<dd>Specify an acceptable host public key. This option may be specified multiple times; each key can be either a fingerprint (<b>SHA256:AbCdE...</b>, <b>99:aa:bb:...</b>, etc) or a base64-encoded blob in OpenSSH's one-line format.</dd>
</dl> <p>Specifying this option overrides automated host key management; <i>only</i> the key(s) specified on the command-line will be accepted (unless a saved session also overrides host keys, in which case those will be added to), and the host key cache will not be written.</p> <dl> 
<dt><b>-sercfg</b> <i>configuration-string</i></dt> 
<dd>Specify the configuration parameters for the serial port, in <b>-serial</b> mode. <i>configuration-string</i> should be a comma-separated list of configuration parameters as follows:</dd>
</dl> <dl> 
<dt><b>•</b></dt> 
<dd>Any single digit from 5 to 9 sets the number of data bits.</dd> 
<dt><b>•</b></dt> 
<dd>`<b>1</b>', `<b>1.5</b>' or `<b>2</b>' sets the number of stop bits.</dd> 
<dt><b>•</b></dt> 
<dd>Any other numeric string is interpreted as a baud rate.</dd> 
<dt><b>•</b></dt> 
<dd>A single lower-case letter specifies the parity: `<b>n</b>' for none, `<b>o</b>' for odd, `<b>e</b>' for even, `<b>m</b>' for mark and `<b>s</b>' for space.</dd> 
<dt><b>•</b></dt> 
<dd>A single upper-case letter specifies the flow control: `<b>N</b>' for none, `<b>X</b>' for XON/XOFF, `<b>R</b>' for RTS/CTS and `<b>D</b>' for DSR/DTR.</dd>
</dl> <h2>SAVED SESSIONS</h2>
<p>Saved sessions are stored in a <b>.putty/sessions</b> subdirectory in your home directory.</p> <h2>MORE INFORMATION</h2>
<p>For more information on PuTTY, it's probably best to go and look at the manual on the web page:</p>
<p><b>https://www.chiark.greenend.org.uk/~sgtatham/putty/</b></p> <h2>BUGS</h2>
<p>This man page isn't terribly complete.</p>
