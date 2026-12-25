---
title: "weechat-curses(1)"
name: "weechat-curses"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weechat-curses/"
description: "weechat – the extensible chat client"
---

<p>weechat – the extensible chat client</p> <h2>SYNOPSIS</h2>
<pre><code>weechat [-a|--no-connect] [-d|--dir &lt;path&gt;] [-t|--temp-dir] [-p|--no-plugin] [-P|--plugins &lt;plugins&gt;] [-r|--run-command &lt;command&gt;] [-s|--no-script] [--upgrade] [debug-option...] [plugin:option...]
weechat [-c|--colors]
weechat [-h|--help]
weechat [-l|--license]
weechat [-v|--version]</code></pre><h2>DESCRIPTION</h2>
<p>WeeChat (Wee Enhanced Environment for Chat) is a free chat client, fast and light, designed for many operating systems. It is highly customizable and extensible with scripts.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--no-connect</b></p>
<p>Disable auto-connect to servers when WeeChat is starting.</p>
<p><b>-c</b>, <b>--colors</b></p>
<p>Display default colors in terminal.</p>
<p><b>--daemon</b></p>
<p>Run WeeChat in background, as a daemon (works only with the command <b>weechat-headless</b>).</p>
<p><b>--stdout</b></p>
<p>Display log messages on standard output instead of writing them in log file (works only with the command <b>weechat-headless</b>, not compatible with option &quot;--daemon&quot;).</p>
<p><b>-d</b>, <b>--dir</b> <i>&lt;path&gt;</i></p>
<p>Force a single directory for all WeeChat files (directory is created if not found). Four directories can be given, separated by colons (in this order: config, data, cache, runtime). If this option is not given, the environment variable WEECHAT_HOME is used (if not empty).</p>
<p><b>-t</b>, <b>--temp-dir</b></p>
<p>Create a temporary WeeChat home directory and delete it on exit (incompatible with option &quot;-d&quot;).
<br/>
The name of the directory is automatically built by WeeChat, with this template: &quot;weechat_temp_XXXXXX&quot; (where &quot;XXXXXX&quot; is random). It it created in the first available directory in this list: environment variable &quot;TMPDIR&quot;, &quot;/tmp&quot; (may be different according to the operating system), environment variable &quot;HOME&quot;, current directory.
<br/>
The temporary home directory has permissions 0700 (only owner can read, write and execute).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help.</p>
<p><b>-i</b>, <b>--build-info</b></p>
<p>Display build information and exit.</p>
<p><b>-l</b>, <b>--license</b></p>
<p>Display WeeChat license.</p>
<p><b>-p</b>, <b>--no-plugin</b></p>
<p>Disable plugins auto-load.</p>
<p><b>-P</b>, <b>--plugins</b> <i>&lt;plugins&gt;</i></p>
<p>Load only these plugins at startup (see /help weechat.plugin.autoload). If this option is given, the option weechat.plugin.autoload is not used.</p>
<p><b>-r</b>, <b>--run-command</b> <i>&lt;command&gt;</i></p>
<p>Run command(s) after startup; many commands can be separated by semicolons, this option can be given multiple times.</p>
<p><b>-s</b>, <b>--no-script</b></p>
<p>Disable scripts auto-load.</p>
<p><b>--upgrade</b></p>
<p>Upgrade WeeChat using session files generated with command /upgrade -quit.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Display WeeChat version.</p>
<p><b>plugin:option</b></p>
<p>Option for a plugin.</p> <h2>DEBUG OPTIONS</h2>
<p><b>WARNING:</b> these options are for debug purposes only, <b>DO NOT USE IN PRODUCTION!</b></p>
<p><b>--no-dlclose</b></p>
<p>Do not call the function dlclose after plugins are unloaded. This is useful with tools like Valgrind to display stack for unloaded plugins.</p>
<p><b>--no-gnutls</b></p>
<p>Do not call the init and deinit functions of GnuTLS library. This is useful with tools like Valgrind and electric-fence, to prevent GnuTLS memory errors.</p>
<p><b>--no-gcrypt</b></p>
<p>Do not call the init and deinit functions of Gcrypt library. This is useful with tools like Valgrind, to prevent Gcrypt memory errors.</p> <h2>PLUGIN OPTIONS</h2>
<p>For complete doc on plugin options, please look at plugins documentation in <i>WeeChat user’s guide</i> &lt;https://weechat.org/doc/&gt;.</p>
<p>With irc plugin, you can connect to a server with an URL like:</p>
 <pre>irc[6][s]://[[nickname][:password]@]server[:port][/#channel1[,#channel2...]]</pre> <p>To join WeeChat IRC channel support with nick &quot;mynick&quot;:</p>
 <pre>irc://mynick@irc.libera.chat/#weechat</pre> <p>IPv6 address can be enclosed in brackets to add a port after address, for example:</p>
 <pre>irc://mynick@[2001:db8:0:85a3::ac1f:8001]:6668/#test</pre> <h2>FILES</h2>
<p>$HOME/.config/weechat/weechat.conf</p>
<p>main WeeChat configuration file</p>
<p>$HOME/.config/weechat/plugins.conf</p>
<p>plugins configuration file</p>
<p>$HOME/.config/weechat/sec.conf</p>
<p>configuration file with secured data</p>
<p>$HOME/.config/weechat/alias.conf</p>
<p>configuration file for <i>alias</i> plugin</p>
<p>$HOME/.config/weechat/buflist.conf</p>
<p>configuration file for <i>buflist</i> plugin</p>
<p>$HOME/.config/weechat/charset.conf</p>
<p>configuration file for <i>charset</i> plugin</p>
<p>$HOME/.config/weechat/exec.conf</p>
<p>configuration file for <i>exec</i> plugin</p>
<p>$HOME/.config/weechat/fifo.conf</p>
<p>configuration file for <i>fifo</i> plugin</p>
<p>$HOME/.config/weechat/fset.conf</p>
<p>configuration file for <i>fset</i> plugin</p>
<p>$HOME/.config/weechat/guile.conf</p>
<p>configuration file for <i>guile</i> plugin</p>
<p>$HOME/.config/weechat/irc.conf</p>
<p>configuration file for <i>irc</i> plugin</p>
<p>$HOME/.config/weechat/javascript.conf</p>
<p>configuration file for <i>javascript</i> plugin</p>
<p>$HOME/.config/weechat/logger.conf</p>
<p>configuration file for <i>logger</i> plugin</p>
<p>$HOME/.config/weechat/lua.conf</p>
<p>configuration file for <i>lua</i> plugin</p>
<p>$HOME/.config/weechat/perl.conf</p>
<p>configuration file for <i>perl</i> plugin</p>
<p>$HOME/.config/weechat/php.conf</p>
<p>configuration file for <i>php</i> plugin</p>
<p>$HOME/.config/weechat/python.conf</p>
<p>configuration file for <i>python</i> plugin</p>
<p>$HOME/.config/weechat/relay.conf</p>
<p>configuration file for <i>relay</i> plugin</p>
<p>$HOME/.config/weechat/ruby.conf</p>
<p>configuration file for <i>ruby</i> plugin</p>
<p>$HOME/.config/weechat/script.conf</p>
<p>configuration file for <i>script</i> plugin</p>
<p>$HOME/.config/weechat/spell.conf</p>
<p>configuration file for <i>spell</i> plugin</p>
<p>$HOME/.config/weechat/tcl.conf</p>
<p>configuration file for <i>tcl</i> plugin</p>
<p>$HOME/.config/weechat/trigger.conf</p>
<p>configuration file for <i>trigger</i> plugin</p>
<p>$HOME/.config/weechat/typing.conf</p>
<p>configuration file for <i>typing</i> plugin</p>
<p>$HOME/.config/weechat/xfer.conf</p>
<p>configuration file for <i>xfer</i> plugin</p>
<p>$HOME/.local/share/weechat/weechat.log</p>
<p>WeeChat log file</p> <h2>SEE ALSO</h2>
<p><b>weechat-headless</b>(1)</p> <h2>AUTHORS</h2>
<p>This manpage was written by Sébastien Helleu.</p> <h2>COPYRIGHT</h2>
<p>WeeChat is written by Sébastien Helleu and contributors (complete list is in the AUTHORS.md file).</p>
<p>Copyright © 2003-2026 Sébastien Helleu</p>
<p>WeeChat is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>Please read the COPYING file for more information.</p>
<p>Web: <i></i> &lt;https://weechat.org/&gt;</p> <h2>SUPPORT / REPORTING BUGS</h2>
<p>For help or a bug report: <i></i> &lt;https://weechat.org/about/support/&gt;</p> <h2>AUTHOR</h2>
<p>Sébastien Helleu</p>
