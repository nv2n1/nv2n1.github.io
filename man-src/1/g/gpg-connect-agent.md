---

title: "gpg-connect-agent(1)"
name: "gpg-connect-agent"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-connect-agent/"
description: "gpg-connect-agent – Communicate with a running agent"
---

<p><b>gpg-connect-agent</b> - Communicate with a running agent</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-connect-agent [options][commands]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpg-connect-agent</b> is a utility to communicate with a running <b>gpg-agent</b>. It is useful to check out the commands <b>gpg-agent</b> provides using the Assuan interface. It might also be useful for scripting simple applications. Input is expected at stdin and output gets printed to stdout.</p>
<p>It is very similar to running <b>gpg-agent</b> in server mode; but here we connect to a running instance.</p>

<p>The following options may be used:</p>

<dl> 
<dt><b>--dirmngr</b></dt> 
<dd>Connect to a running directory manager (keyserver client) instead of to the gpg-agent. If a dirmngr is not running, start it.  </dd> 
<dt><b>--keyboxd</b></dt> 
<dd>Connect to a running keybox daemon instead of to the gpg-agent. If a keyboxd is not running, start it.  </dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--raw-socket <i>name</i></b></dt> 
<dd>Connect to socket <i>name</i> assuming this is an Assuan style server. Do not run any special initializations or environment checks. This may be used to directly connect to any Assuan style socket server.  </dd> 
<dt><b>-E</b></dt> 
 
<dt><b>--exec</b></dt> 
<dd>Take the rest of the command line as a program and it's arguments and execute it as an Assuan server. Here is how you would run <b>gpgsm</b>:</dd>
</dl> <pre> gpg-connect-agent --exec gpgsm --server</pre><p>Note that you may not use options on the command line in this case.</p>
<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Output additional information while running.  </dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Try to be as quiet as possible.  </dd> 
<dt><b>--homedir <i>dir</i></b></dt> 
<dd>Set the name of the home directory to <i>dir</i>. If this option is not used, the home directory defaults to ‘<i>~/.gnupg</i>’. It is only recognized when given on the command line. It also overrides any home directory stated through the environment variable ‘<i>GNUPGHOME</i>’ or (on Windows systems) by means of the Registry entry <i>HKCU\Software\GNU\GnuPG:HomeDir</i>. <p>On Windows systems it is possible to install GnuPG as a portable application. In this case only this command line option is considered, all other ways to set a home directory are ignored.</p>  </dd> 
<dt><b>--chuid <i>uid</i></b></dt> 
<dd>Change the current user to <i>uid</i> which may either be a number or a name. This can be used from the root account to run gpg-connect-agent for another user. If <i>uid</i> is not the current UID a standard PATH is set and the envvar GNUPGHOME is unset. To override the latter the option <b>--homedir</b> can be used. This option has only an effect when used on the command line. This option has currently no effect at all on Windows.  </dd> 
<dt><b>--no-ext-connect</b></dt> 
<dd>When using <b>-S</b> or <b>--exec</b>, <b>gpg-connect-agent</b> connects to the Assuan server in extended mode to allow descriptor passing. This option makes it use the old mode.  </dd> 
<dt><b>--no-autostart</b></dt> 
<dd>Do not start the gpg-agent or the dirmngr if it has not yet been started.  </dd> 
<dt><b>--no-history</b></dt> 
<dd>In interactive mode the command line history is usually saved and restored to and from a file below the GnuPG home directory. This option inhibits the use of that file.  </dd> 
<dt><b>--agent-program <i>file</i></b></dt> 
<dd>Specify the agent program to be started if none is running. The default value is determined by running <b>gpgconf</b> with the option <b>--list-dirs</b>. Note that the pipe symbol (<b>|</b>) is used for a regression test suite hack and may thus not be used in the file name.  </dd> 
<dt><b>--dirmngr-program <i>file</i></b></dt> 
<dd>Specify the directory manager (keyserver client) program to be started if none is running. This has only an effect if used together with the option <b>--dirmngr</b>.  </dd> 
<dt><b>--keyboxd-program <i>file</i></b></dt> 
<dd>Specify the keybox daemon program to be started if none is running. This has only an effect if used together with the option <b>--keyboxd</b>.  </dd> 
<dt><b>-r <i>file</i></b></dt> 
 
<dt><b>--run <i>file</i></b></dt> 
<dd>Run the commands from <i>file</i> at startup and then continue with the regular input method. Note, that commands given on the command line are executed after this file.  </dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--subst</b></dt> 
<dd>Run the command <b>/subst</b> at startup.  </dd> 
<dt><b>--hex</b></dt> 
<dd>Print data lines in a hex format and the ASCII representation of non-control characters.  </dd> 
<dt><b>--decode</b></dt> 
<dd>Decode data lines. That is to remove percent escapes but make sure that a new line always starts with a D and a space.  </dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--unbuffered</b></dt> 
<dd>Set stdin and stdout into unbuffered I/O mode. This this sometimes useful for scripting.   </dd>
</dl> <h2>CONTROL COMMANDS</h2>
<p>While reading Assuan commands, gpg-agent also allows a few special commands to control its operation. These control commands all start with a slash (<b>/</b>).</p>

<dl> 
<dt><b>/echo <i>args</i></b></dt> 
<dd>Just print <i>args</i>.  </dd> 
<dt><b>/let <i>name</i> <i>value</i></b></dt> 
<dd>Set the variable <i>name</i> to <i>value</i>. Variables are only substituted on the input if the <b>/subst</b> has been used. Variables are referenced by prefixing the name with a dollar sign and optionally include the name in curly braces. The rules for a valid name are identically to those of the standard bourne shell. This is not yet enforced but may be in the future. When used with curly braces no leading or trailing white space is allowed. <p>If a variable is not found, it is searched in the environment and if found copied to the table of variables.</p> <p>Variable functions are available: The name of the function must be followed by at least one space and the at least one argument. The following functions are available:</p>  </dd>
</dl> <dl> 
<dt><b>get</b></dt> 
<dd>Return a value described by the argument. Available arguments are:  </dd>
</dl> <dl> 
<dt><b>cwd</b></dt> 
<dd>The current working directory.</dd> 
<dt><b>homedir</b></dt> 
<dd>The gnupg homedir.</dd> 
<dt><b>sysconfdir</b></dt> 
<dd>GnuPG's system configuration directory.</dd> 
<dt><b>bindir</b></dt> 
<dd>GnuPG's binary directory.</dd> 
<dt><b>libdir</b></dt> 
<dd>GnuPG's library directory.</dd> 
<dt><b>libexecdir</b></dt> 
<dd>GnuPG's library directory for executable files.</dd> 
<dt><b>datadir</b></dt> 
<dd>GnuPG's data directory.</dd> 
<dt><b>serverpid</b></dt> 
<dd>The PID of the current server. Command <b>/serverpid</b> must have been given to return a useful value.</dd>
</dl> 
<dl> 
<dt><b>unescape <i>args</i></b></dt> 
<dd>Remove C-style escapes from <i>args</i>. Note that <b>\0</b> and <b>\x00</b> terminate the returned string implicitly. The string to be converted are the entire arguments right behind the delimiting space of the function name.  </dd> 
<dt><b>unpercent <i>args</i></b></dt> 
 
<dt><b>unpercent+ <i>args</i></b></dt> 
<dd>Remove percent style escaping from <i>args</i>. Note that <b>%00</b> terminates the string implicitly. The string to be converted are the entire arguments right behind the delimiting space of the function name. <b>unpercent+</b> also maps plus signs to a spaces.  </dd> 
<dt><b>percent <i>args</i></b></dt> 
 
<dt><b>percent+ <i>args</i></b></dt> 
<dd>Escape the <i>args</i> using percent style escaping. Tabs, formfeeds, linefeeds, carriage returns and colons are escaped. <b>percent+</b> also maps spaces to plus signs.  </dd> 
<dt><b>errcode <i>arg</i></b></dt> 
 
<dt><b>errsource <i>arg</i></b></dt> 
 
<dt><b>errstring <i>arg</i></b></dt> 
<dd>Assume <i>arg</i> is an integer and evaluate it using <b>strtol</b>. Return the gpg-error error code, error source or a formatted string with the error code and error source.   </dd> 
<dt><b>+</b></dt> 
 
<dt><b>-</b></dt> 
 
<dt><b>*</b></dt> 
 
<dt><b>/</b></dt> 
 
<dt><b>%</b></dt> 
<dd>Evaluate all arguments as long integers using <b>strtol</b> and apply this operator. A division by zero yields an empty string.  </dd> 
<dt><b>!</b></dt> 
 
<dt><b>|</b></dt> 
 
<dt><b>&amp;</b></dt> 
<dd>Evaluate all arguments as long integers using <b>strtol</b> and apply the logical operators NOT, OR or AND. The NOT operator works on the last argument only.   </dd>
</dl> 

<dl> 
<dt><b>/definq <i>name</i> <i>var</i></b></dt> 
<dd>Use content of the variable <i>var</i> for inquiries with <i>name</i>. <i>name</i> may be an asterisk (<b>*</b>) to match any inquiry.   </dd> 
<dt><b>/definqfile <i>name</i> <i>file</i></b></dt> 
<dd>Use content of <i>file</i> for inquiries with <i>name</i>. <i>name</i> may be an asterisk (<b>*</b>) to match any inquiry.  </dd> 
<dt><b>/definqprog <i>name</i> <i>prog</i></b></dt> 
<dd>Run <i>prog</i> for inquiries matching <i>name</i> and pass the entire line to it as command line arguments.  </dd> 
<dt><b>/datafile <i>name</i></b></dt> 
<dd>Write all data lines from the server to the file <i>name</i>. The file is opened for writing and created if it does not exists. An existing file is first truncated to 0. The data written to the file fully decoded. Using a single dash for <i>name</i> writes to stdout. The file is kept open until a new file is set using this command or this command is used without an argument.  </dd> 
<dt><b>/showdef</b></dt> 
<dd>Print all definitions  </dd> 
<dt><b>/cleardef</b></dt> 
<dd>Delete all definitions  </dd> 
<dt><b>/sendfd <i>file</i> <i>mode</i></b></dt> 
<dd>Open <i>file</i> in <i>mode</i> (which needs to be a valid <b>fopen</b> mode string) and send the file descriptor to the server. This is usually followed by a command like <b>INPUT FD</b> to set the input source for other commands.  </dd> 
<dt><b>/recvfd</b></dt> 
<dd>Not yet implemented.  </dd> 
<dt><b>/open <i>var</i> <i>file</i> [<i>mode</i>]</b></dt> 
<dd>Open <i>file</i> and assign the file descriptor to <i>var</i>. Warning: This command is experimental and might change in future versions.  </dd> 
<dt><b>/close <i>fd</i></b></dt> 
<dd>Close the file descriptor <i>fd</i>. Warning: This command is experimental and might change in future versions.  </dd> 
<dt><b>/showopen</b></dt> 
<dd>Show a list of open files.  </dd> 
<dt><b>/serverpid</b></dt> 
<dd>Send the Assuan command <b>GETINFO pid</b> to the server and store the returned PID for internal purposes.  </dd> 
<dt><b>/sleep</b></dt> 
<dd>Sleep for a second.  </dd> 
<dt><b>/hex</b></dt> 
 
<dt><b>/nohex</b></dt> 
<dd>Same as the command line option <b>--hex</b>.  </dd> 
<dt><b>/decode</b></dt> 
 
<dt><b>/nodecode</b></dt> 
<dd>Same as the command line option <b>--decode</b>.  </dd> 
<dt><b>/subst</b></dt> 
 
<dt><b>/nosubst</b></dt> 
<dd>Enable and disable variable substitution. It defaults to disabled unless the command line option <b>--subst</b> has been used. If /subst as been enabled once, leading whitespace is removed from input lines which makes scripts easier to read.  </dd> 
<dt><b>/while <i>condition</i></b></dt> 
 
<dt><b>/end</b></dt> 
<dd>These commands provide a way for executing loops. All lines between the <b>while</b> and the corresponding <b>end</b> are executed as long as the evaluation of <i>condition</i> yields a non-zero value or is the string <b>true</b> or <b>yes</b>. The evaluation is done by passing <i>condition</i> to the <b>strtol</b> function. Example:  </dd>
</dl> <pre>  /subst
  /let i 3
  /while $i
    /echo loop counter is $i
    /let i ${- $i 1}
  /end</pre> 
<dl> 
<dt><b>/if <i>condition</i></b></dt> 
 
<dt><b>/end</b></dt> 
<dd>These commands provide a way for conditional execution. All lines between the <b>if</b> and the corresponding <b>end</b> are executed only if the evaluation of <i>condition</i> yields a non-zero value or is the string <b>true</b> or <b>yes</b>. The evaluation is done by passing <i>condition</i> to the <b>strtol</b> function.  </dd> 
<dt><b>/run <i>file</i></b></dt> 
<dd>Run commands from <i>file</i>.  </dd> 
<dt><b>/history --clear</b></dt> 
<dd>Clear the command history.  </dd> 
<dt><b>/bye</b></dt> 
<dd>Terminate the connection and the program.  </dd> 
<dt><b>/help</b></dt> 
<dd>Print a list of available control commands.  </dd>
</dl>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1), <b><a href="/docs/linux/man/1-scdaemon/">scdaemon</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
