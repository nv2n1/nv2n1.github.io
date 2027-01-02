---
title: "swirc(1)"
name: "swirc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swirc/"
description: "swirc – curses icb and irc client"
---

<p><code>swirc</code> – curses icb and irc client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>swirc</code></td> <td>[<code>-46?CPRSXdipv</code>] [<code>-W</code> <var>password</var>] [<code>-c</code> <var>server[:port]</var>] [<code>-h</code> <var>hostname</var>] [<code>-j</code> <var>join</var>] [<code>-n</code> <var>nickname</var>] [<code>-r</code> <var>rl name</var>] [<code>-u</code> <var>username</var>] [<code>-x</code> <var>config</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>swirc</code> is a BSD licensed, console based and lightweight ICB and IRC client written in C/C++, whose goals are to be portable and secure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-4</code></dt> 
<dd>Use IPv4 addresses only</dd> 
<dt><code>-6</code></dt> 
<dd>Use IPv6 addresses only</dd> 
<dt><code>-</code>?</dt> 
<dd>Output help</dd> 
<dt><code>-C</code></dt> 
<dd>Do not change color definitions. If the terminal used to run <code>swirc</code> supports &gt;= 256 colors and <a href="/docs/linux/man/3-can_change_color/">can_change_color</a>(3) is true <code>swirc</code> uses <a href="/docs/linux/man/3-init_color/">init_color</a>(3) to initialize the extended IRC color palette. Which may or may not already be set correctly by the terminal. This option is useful in case the terminal look strange after exit, which is possible to fix by simply restarting it.</dd> 
<dt><code>-P</code></dt> 
<dd>Permanently disable SASL authentication. If specified, the effect is <i>final</i> (i.e. it overrides any config file value.)</dd> 
<dt><code>-R</code></dt> 
<dd>Disable TLS/SSL peer verification</dd> 
<dt><code>-S</code></dt> 
<dd>Force TLS (Transport Layer Security)</dd> 
<dt><code>-W</code> <var>password</var></dt> 
<dd>Equal effect as flag <code>-p</code> but operates in a non-interactive manner. Be careful if you are using this option on a public computer with multiple other users because the password will then be visible to them in the output of <a href="/docs/linux/man/1-ps/">ps</a>(1).</dd> 
<dt><code>-X</code></dt> 
<dd>Disable all IRCv3 extensions. If you are connecting to an unmodern IRC server this flag is useful. Because if the IRC server sees too many unknown commands during the connection process it may result in a connection failure.</dd> 
<dt><code>-c</code> <var>server[:port]</var></dt> 
<dd>Connect to given server. If the port is omitted port 6667 will be chosen. And if the port is 7326 ICB mode is turned on automatically. Further, if the port is 6697 <code>swirc</code> attempts to initiate a TLS/SSL connection.</dd> 
<dt><code>-d</code></dt> 
<dd>Debug logging</dd> 
<dt><code>-h</code> <var>hostname</var></dt> 
<dd>Controls the hostname which <code>swirc</code> will attempt to make connection to the ICB/IRC server from. Can happily be combined with <code>-4</code> and <code>-6</code>.</dd> 
<dt><code>-i</code></dt> 
<dd>Turn on Internet Citizen's Band mode</dd> 
<dt><code>-j</code> <var>join</var></dt> 
<dd>A comma-separated list of channels to join. For example: <pre>-j libera,linux,c,c++</pre> </dd> 
<dt><code>-n</code> <var>nickname</var></dt> 
<dd>Online nickname</dd> 
<dt><code>-p</code></dt> 
<dd>Server password (for private servers). However: InspIRCd has a module called password forward, which means that if a server password is specified by this flag, it will be used to identify to <i>NickServ</i>. If so: connect with a TLS/SSL connection, i.e. an encrypted connection, to prevent your password from being disclosed in clear text. <code>swirc</code> also supports IRCv3 SASL authentication which is probably a better alternative.</dd> 
<dt><code>-r</code> <var>rl name</var></dt> 
<dd>Your real name</dd> 
<dt><code>-u</code> <var>username</var></dt> 
<dd>Your username</dd> 
<dt><code>-v</code></dt> 
<dd>Output <code>swirc</code> version</dd> 
<dt><code>-x</code> <var>config</var></dt> 
<dd>Config file</dd>
</dl> <h2>KEYS</h2>
<dl> 
<dt><code>CTRL+a</code></dt> 
<dd>Move to beginning of line</dd> 
<dt><code>CTRL+e</code></dt> 
<dd>Move to end of line</dd> 
<dt><code>CTRL+b</code></dt> 
<dd>Move cursor backward</dd> 
<dt><code>CTRL+f</code></dt> 
<dd>Move cursor forward</dd> 
<dt><code>CTRL+d</code></dt> 
<dd>Delete</dd> 
<dt><code>CTRL+g</code></dt> 
<dd>Clear readline input. Also useful to trigger terminal resize signal.</dd> 
<dt><code>CTRL+l</code></dt> 
<dd>Per window basis toggle logging on/off and works while IRC connected</dd> 
<dt><code>CTRL+n</code></dt> 
<dd>Next window</dd> 
<dt><code>CTRL+p</code></dt> 
<dd>Previous window</dd> 
<dt><code>PG UP</code></dt> 
<dd>Scroll up</dd> 
<dt><code>PG DOWN</code></dt> 
<dd>Scroll down</dd> 
<dt><code>Up arrow</code></dt> 
<dd>History previous</dd> 
<dt><code>Down arrow</code></dt> 
<dd>History next</dd> 
<dt><code>F2</code></dt> 
<dd>Spell word</dd> 
<dt><code>F3</code></dt> 
<dd>Scroll nicklist up</dd> 
<dt><code>F4</code></dt> 
<dd>Scroll nicklist down</dd> 
<dt><code>F11</code></dt> 
<dd>Close window</dd> 
<dt><code>F12</code></dt> 
<dd>Close all private conversations</dd>
</dl> <h2>INSERTING TEXT-DECORATION</h2>
<dl> 
<dt><code>F5</code></dt> 
<dd>Blink</dd> 
<dt><code>F6</code></dt> 
<dd>Bold</dd> 
<dt><code>F7</code></dt> 
<dd>Color</dd> 
<dt><code>F8</code></dt> 
<dd>Normal</dd> 
<dt><code>F9</code></dt> 
<dd>Reverse</dd> 
<dt><code>F10</code></dt> 
<dd>Underline</dd>
</dl> <h2>MITIGATIONS</h2>
<p>On OpenBSD pledge(2) is used per default in order to force <code>swirc</code> into a restricted-service operating mode. This since version 1.1. Further, as of 2.3, pledge(2) is used in combination with unveil(2).</p> <h2>FILES</h2>
<dl> 
<dt>~/.swirc/swirc.conf</dt> 
<dd><code>swirc</code> configuration file</dd> 
<dt>~/.swirc/default.thm</dt> 
<dd><code>swirc</code> default theme</dd> 
<dt>~/.swirc/log/error.log</dt> 
<dd><code>swirc</code> error log</dd>
</dl> <h2>SEE ALSO</h2>
<p>swirc.conf(5), swirc.theme(5)</p> <h2>HISTORY</h2>
<p>The first version of <code>swirc</code> was released in mid 2016. Starting from Debian 12 (Bookworm) <code>swirc</code> is available for multiple architectures via Debian's official APT repository. And on OpenBSD version 6.7 and greater <code>swirc</code> can be installed by using pkg_add(1).</p> <h2>AUTHORS</h2>
<p><code>swirc</code> was written by Markus Uhlin &lt;<a href="mailto:markus@nifty-networks.net">markus@nifty-networks.net</a>&gt;</p> <h2>BUGS</h2>
<p><a href="https://github.com/uhlin/swirc/issues">https://github.com/uhlin/swirc/issues</a></p>
<p>If many errors regarding &quot;In perform_convert_buffer: characters lost: Illegal byte sequence&quot; are present in the error log, then additional encodings for your locale should be installed. See <a href="/docs/linux/man/1-locale/">locale</a>(1) for supported character encodings. <code>swirc</code> can handle and are looking for:</p>

<ul> <li>UTF-8</li> <li>ISO-8859-1</li> <li>ISO-8859-15</li>
</ul>
<p>Unfortunately some operating systems have decided to only support the UTF-8 character encoding.</p>
