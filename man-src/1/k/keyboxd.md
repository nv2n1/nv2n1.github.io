---
title: "keyboxd(1)"
name: "keyboxd"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keyboxd/"
description: "keyboxd – Public key management for GnuPG"
---

<p>keyboxd – Public key management for GnuPG</p>
 <h2>SYNOPSIS</h2>
<pre><code>keyboxd [OPTIONS] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>keyboxd is a public key management service for GnuPG.</p>
 <h2>COMMANDS</h2>
<p>Commands are not distinguished from options except for the fact that only one command is allowed.</p>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and licensing information.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a usage message summarizing the most useful command-line options.</dd> 
<dt><b>--server</b></dt> 
<dd>Run in server mode and wait for commands on the <b>stdin</b>. The default mode is to create a socket and listen for commands there. This is only used for testing.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Run in background daemon mode and listen for commands on a socket. This is the way <b>keyboxd</b> is started on demand by the other GnuPG components. To force starting <b>keyboxd</b> it is in general best to use <b>gpgconf --launch keyboxd</b>.</dd> 
<dt><b>--supervised</b></dt> 
<dd>Run in the foreground, sending logs to stderr, and listening on file descriptor 3, which must already be bound to a listening socket. This is useful when running under systemd or other similar process supervision schemes. This option is not supported on Windows.   </dd>
</dl> <h2>OPTIONS</h2>
<p>Note that all long options with the exception of <b>--options</b> and <b>--homedir</b> may also be given in the configuration file after stripping off the two leading dashes.</p>

<dl> 
<dt><b>--options <i>file</i></b></dt> 
<dd>Reads configuration from <i>file</i> instead of from the default per-user configuration file. The default configuration file is named ‘<i>keyboxd.conf</i>’ and expected in the home directory.  </dd> 
<dt><b>--homedir <i>dir</i></b></dt> 
<dd>Set the name of the home directory to <i>dir</i>. This option is only effective when used on the command line. The default is the directory named ‘<i>.gnupg</i>’ directly below the home directory of the user unless the environment variable <b>GNUPGHOME</b> has been set in which case its value will be used. Many kinds of data are stored within this directory.   </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Outputs additional information while running. You can increase the verbosity by giving several verbose commands to <b>keyboxd</b>, such as <b>-vv</b>.   </dd> 
<dt><b>--log-file <i>file</i></b></dt> 
<dd>Append all logging output to <i>file</i>. This is very helpful in seeing what the agent actually does. Use ‘<i>socket://</i>’ to log to socket.  </dd> 
<dt><b>--debug-level <i>level</i></b></dt> 
<dd>Select the debug level for investigating problems. <i>level</i> may be a numeric value or by a keyword:  </dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No debugging at all. A value of less than 1 may be used instead of the keyword.</dd> 
<dt><b>basic</b></dt> 
<dd>Some basic debug messages. A value between 1 and 2 may be used instead of the keyword.</dd> 
<dt><b>advanced</b></dt> 
<dd>More verbose debug messages. A value between 3 and 5 may be used instead of the keyword.</dd> 
<dt><b>expert</b></dt> 
<dd>Even more detailed messages. A value between 6 and 8 may be used instead of the keyword.</dd> 
<dt><b>guru</b></dt> 
<dd>All of the debug messages you can get. A value greater than 8 may be used instead of the keyword. The creation of hash tracing files is only enabled if the keyword is used.</dd>
</dl> <p>How these messages are mapped to the actual debugging flags is not specified and may change with newer releases of this program. They are however carefully selected to best aid in debugging.</p>

<dl> 
<dt><b>--debug <i>flags</i></b></dt> 
<dd>Set debugging flags. This option is only useful for debugging and its behavior may change with a new release. All flags are or-ed and may be given in C syntax (e.g. 0x0042) or as a comma separated list of flag names. To get a list of all supported flags the single word &quot;help&quot; can be used.  </dd> 
<dt><b>--debug-all</b></dt> 
<dd>Same as <b>--debug=0xffffffff</b>  </dd>
</dl> <h2>FILES</h2>
<p>Keyboxd uses a configuration file which controls the operation of keyboxd. By default they may all be found in the current home directory (see: [option --homedir]).</p>

<dl> 
<dt><b>keyboxd.conf</b></dt> 
<dd>This is the standard configuration file read by <b>keyboxd</b> on startup. It may contain any valid long option; the leading two dashes may not be entered and the option may not be abbreviated. This file is also read after a <b>SIGHUP</b> however not all options will actually have an effect. This default name may be changed on the command line (see: [option --options]). You should backup this file.  </dd> 
<dt><b>pubring.db</b></dt> 
<dd>This file is a database in SQLite format, for public key material. You should backup this file.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to &lt;https://dev.gnupg.org&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>This manpage was generated by <b>NIIBE Yutaka</b> for the Debian distribution (but may be used by others), using man page of dirmngr.</p>
