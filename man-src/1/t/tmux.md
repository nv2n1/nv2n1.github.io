---

title: "tmux(1)"
name: "tmux"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmux/"
description: "tmux – terminal multiplexer"
---

<p><code>tmux</code> – terminal multiplexer</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tmux</code></td> <td>[<code>-2CDhlNuVv</code>] [<code>-c</code> <var>shell-command</var>] [<code>-f</code> <var>file</var>] [<code>-L</code> <var>socket-name</var>] [<code>-S</code> <var>socket-path</var>] [<code>-T</code> <var>features</var>] [<var>command</var> [<var>flags</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tmux</code> is a terminal multiplexer: it enables a number of terminals to be created, accessed, and controlled from a single screen. <code>tmux</code> may be detached from a screen and continue running in the background, then later reattached.</p>
<p>When <code>tmux</code> is started, it creates a new <i>session</i> with a single <i>window</i> and displays it on screen. A status line at the bottom of the screen shows information on the current session and is used to enter interactive commands.</p>
<p>A session is a single collection of <i>pseudo terminals</i> under the management of <code>tmux</code>. Each session has one or more windows linked to it. A window occupies the entire screen and may be split into rectangular panes, each of which is a separate pseudo terminal (the pty(4) manual page documents the technical details of pseudo terminals). Any number of <code>tmux</code> instances may connect to the same session, and any number of windows may be present in the same session. Once all sessions are killed, <code>tmux</code> exits.</p>
<p>Each session is persistent and will survive accidental disconnection (such as <a href="/docs/linux/man/1-ssh/">ssh</a>(1) connection timeout) or intentional detaching (with the ‘<code>C-b d</code>’ key strokes). <code>tmux</code> may be reattached using:</p>

<p><code>$ tmux attach</code></p>
<p>In <code>tmux</code>, a session is displayed on screen by a <i>client</i> and all sessions are managed by a single <i>server</i>. The server and each client are separate processes which communicate through a socket in /tmp.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-2</code></dt> 
<dd>Force <code>tmux</code> to assume the terminal supports 256 colours. This is equivalent to <code>-T</code> <var>256</var>.</dd> 
<dt><code>-C</code></dt> 
<dd>Start in control mode (see the CONTROL MODE section). Given twice (<code>-CC</code>) disables echo.</dd> 
<dt><code>-c</code> <var>shell-command</var></dt> 
<dd>Execute <var>shell-command</var> using the default shell. If necessary, the <code>tmux</code> server will be started to retrieve the <code>default-shell</code> option. This option is for compatibility with <a href="/docs/linux/man/1-sh/">sh</a>(1) when <code>tmux</code> is used as a login shell.</dd> 
<dt><code>-D</code></dt> 
<dd>Do not start the <code>tmux</code> server as a daemon. This also turns the <code>exit-empty</code> option off. With <code>-D</code>, <var>command</var> may not be specified.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Specify an alternative configuration file. By default, <code>tmux</code> loads the system configuration file from /etc/tmux.conf, if present, then looks for a user configuration file at ~/.tmux.conf or $XDG_CONFIG_HOME/tmux/tmux.conf. <p>The configuration file is a set of <code>tmux</code> commands which are executed in sequence when the server is first started. <code>tmux</code> loads configuration files once when the server process has started. The <code>source-file</code> command may be used to load a file later.</p> <p><code>tmux</code> shows any error messages from commands in configuration files in the first session created, and continues to process the rest of the configuration file.</p> </dd> 
<dt><code>-h</code></dt> 
<dd>Print usage information and exit.</dd> 
<dt><code>-L</code> <var>socket-name</var></dt> 
<dd><code>tmux</code> stores the server socket in a directory under <code>TMUX_TMPDIR</code> or /tmp if it is unset. The default socket is named <i>default</i>. This option allows a different socket name to be specified, allowing several independent <code>tmux</code> servers to be run. Unlike <code>-S</code> a full path is not necessary: the sockets are all created in a directory tmux-UID under the directory given by <code>TMUX_TMPDIR</code> or in /tmp. The tmux-UID directory is created by <code>tmux</code> and must not be world readable, writable or executable. <p>If the socket is accidentally removed, the <code>SIGUSR1</code> signal may be sent to the <code>tmux</code> server process to recreate it (note that this will fail if any parent directories are missing).</p> </dd> 
<dt><code>-l</code></dt> 
<dd>Behave as a login shell. This flag currently has no effect and is for compatibility with other shells when using tmux as a login shell.</dd> 
<dt><code>-N</code></dt> 
<dd>Do not start the server even if the command would normally do so (for example <code>new-session</code> or <code>start-server</code>).</dd> 
<dt><code>-S</code> <var>socket-path</var></dt> 
<dd>Specify a full alternative path to the server socket. If <code>-S</code> is specified, the default socket directory is not used and any <code>-L</code> flag is ignored.</dd> 
<dt><code>-T</code> <var>features</var></dt> 
<dd>Set terminal features for the client. This is a comma-separated list of features. See the <code>terminal-features</code> option.</dd> 
<dt><code>-u</code></dt> 
<dd>Write UTF-8 output to the terminal even if the first environment variable of <code>LC_ALL</code>, <code>LC_CTYPE</code>, or <code>LANG</code> that is set does not contain &quot;UTF-8&quot; or &quot;UTF8&quot;.</dd> 
<dt><code>-V</code></dt> 
<dd>Report the <code>tmux</code> version.</dd> 
<dt><code>-v</code></dt> 
<dd>Request verbose logging. Log messages will be saved into tmux-client-PID.log and tmux-server-PID.log files in the current directory, where <i>PID</i> is the PID of the server or client process. If <code>-v</code> is specified twice, an additional tmux-out-PID.log file is generated with a copy of everything <code>tmux</code> writes to the terminal. <p>The <code>SIGUSR2</code> signal may be sent to the <code>tmux</code> server process to toggle logging between on (as if <code>-v</code> was given) and off.</p> </dd> 
<dt><var>command</var> [<var>flags</var>]</dt> 
<dd>This specifies one of a set of commands used to control <code>tmux</code>, as described in the following sections. If no commands are specified, the command in <code>default-client-command</code> is assumed, which defaults to <code>new-session</code>.</dd>
</dl> <h2>DEFAULT KEY BINDINGS</h2>
<p><code>tmux</code> may be controlled from an attached client by using a key combination of a prefix key, ‘<code>C-b</code>’ (Ctrl-b) by default, followed by a command key.</p>
<p>The default command key bindings are:</p>
 <dl> 
<dt>C-b</dt> 
<dd>Send the prefix key (C-b) through to the application.</dd> 
<dt>C-o</dt> 
<dd>Rotate the panes in the current window forwards.</dd> 
<dt>C-z</dt> 
<dd>Suspend the <code>tmux</code> client.</dd> 
<dt>!</dt> 
<dd>Break the current pane out of the window.</dd> 
<dt>&quot;</dt> 
<dd>Split the current pane into two, top and bottom.</dd> 
<dt>#</dt> 
<dd>List all paste buffers.</dd> 
<dt>$</dt> 
<dd>Rename the current session.</dd> 
<dt>%</dt> 
<dd>Split the current pane into two, left and right.</dd> 
<dt>&amp;</dt> 
<dd>Kill the current window.</dd> 
<dt>'</dt> 
<dd>Prompt for a window index to select.</dd> 
<dt>(</dt> 
<dd>Switch the attached client to the previous session.</dd> 
<dt>)</dt> 
<dd>Switch the attached client to the next session.</dd> 
<dt>*</dt> 
<dd>Create a new floating pane.</dd> 
<dt>,</dt> 
<dd>Rename the current window.</dd> 
<dt>-</dt> 
<dd>Delete the most recently copied buffer of text.</dd> 
<dt>.</dt> 
<dd>Prompt for an index to move the current window.</dd> 
<dt>0 to 9</dt> 
<dd>Select windows 0 to 9.</dd> 
<dt>:</dt> 
<dd>Enter the <code>tmux</code> command prompt.</dd> 
<dt>;</dt> 
<dd>Move to the previously active pane.</dd> 
<dt>=</dt> 
<dd>Choose which buffer to paste interactively from a list.</dd> 
<dt>?</dt> 
<dd>List all key bindings.</dd> 
<dt>D</dt> 
<dd>Choose a client to detach.</dd> 
<dt>L</dt> 
<dd>Switch the attached client back to the last session.</dd> 
<dt>[</dt> 
<dd>Enter copy mode to copy text or view the history.</dd> 
<dt>]</dt> 
<dd>Paste the most recently copied buffer of text.</dd> 
<dt>c</dt> 
<dd>Create a new window.</dd> 
<dt>d</dt> 
<dd>Detach the current client.</dd> 
<dt>f</dt> 
<dd>Prompt to search for text in open windows.</dd> 
<dt>i</dt> 
<dd>Display some information about the current window.</dd> 
<dt>l</dt> 
<dd>Move to the previously selected window.</dd> 
<dt>m</dt> 
<dd>Mark the current pane (see <code>select-pane</code> <code>-m</code>).</dd> 
<dt>M</dt> 
<dd>Clear the marked pane.</dd> 
<dt>n</dt> 
<dd>Change to the next window.</dd> 
<dt>o</dt> 
<dd>Select the next pane in the current window.</dd> 
<dt>p</dt> 
<dd>Change to the previous window.</dd> 
<dt>q</dt> 
<dd>Briefly display pane indexes.</dd> 
<dt>r</dt> 
<dd>Force redraw of the attached client.</dd> 
<dt>s</dt> 
<dd>Select a new session for the attached client interactively.</dd> 
<dt>t</dt> 
<dd>Show the time.</dd> 
<dt>w</dt> 
<dd>Choose the current window interactively.</dd> 
<dt>x</dt> 
<dd>Kill the current pane.</dd> 
<dt>z</dt> 
<dd>Toggle zoom state of the current pane.</dd> 
<dt>{</dt> 
<dd>Swap the current pane with the previous pane.</dd> 
<dt>}</dt> 
<dd>Swap the current pane with the next pane.</dd> 
<dt>~</dt> 
<dd>Show previous messages from <code>tmux</code>, if any.</dd> 
<dt>Page Up</dt> 
<dd>Enter copy mode and scroll one page up.</dd> 
<dt>Up, Down</dt> <dd style="width: auto;"> </dd> 
<dt>Left, Right</dt> 
<dd>Change to the pane above, below, to the left, or to the right of the current pane.</dd> 
<dt>M-1 to M-7</dt> 
<dd>Arrange panes in one of the seven preset layouts: even-horizontal, even-vertical, main-horizontal, main-horizontal-mirrored, main-vertical, main-vertical-mirrored, or tiled.</dd> 
<dt>Space</dt> 
<dd>Arrange the current window in the next preset layout.</dd> 
<dt>M-n</dt> 
<dd>Move to the next window with a bell or activity marker.</dd> 
<dt>M-o</dt> 
<dd>Rotate the panes in the current window backwards.</dd> 
<dt>M-p</dt> 
<dd>Move to the previous window with a bell or activity marker.</dd> 
<dt>C-Up, C-Down</dt> <dd style="width: auto;"> </dd> 
<dt>C-Left, C-Right</dt> 
<dd>Resize the current pane in steps of one cell.</dd> 
<dt>M-Up, M-Down</dt> <dd style="width: auto;"> </dd> 
<dt>M-Left, M-Right</dt> 
<dd>Resize the current pane in steps of five cells.</dd>
</dl> <p>Key bindings may be changed with the <code>bind-key</code> and <code>unbind-key</code> commands.</p> <h2>COMMAND PARSING AND EXECUTION</h2>
<p><code>tmux</code> supports a large number of commands which can be used to control its behaviour. Each command is named and can accept zero or more flags and arguments. They may be bound to a key with the <code>bind-key</code> command or run from the shell prompt, a shell script, a configuration file or the command prompt. For example, the same <code>set-option</code> command run from the shell prompt, from ~/.tmux.conf and bound to a key may look like:</p> <pre>$ tmux set-option -g status-style bg=cyan

set-option -g status-style bg=cyan

bind-key C set-option -g status-style bg=cyan</pre> <p>Here, the command name is ‘<code>set-option</code>’, ‘<code><code>-g</code></code>’ is a flag and ‘<code>status-style</code>’ and ‘<code>bg=cyan</code>’ are arguments.</p>
<p><code>tmux</code> distinguishes between command parsing and execution. In order to execute a command, <code>tmux</code> needs it to be split up into its name and arguments. This is command parsing. If a command is run from the shell, the shell parses it; from inside <code>tmux</code> or from a configuration file, <code>tmux</code> does. Examples of when <code>tmux</code> parses commands are:</p>
<ul> <li>in a configuration file;</li> <li>typed at the command prompt (see <code>command-prompt</code>);</li> <li>given to <code>bind-key</code>;</li> <li>passed as arguments to <code>if-shell</code> or <code>confirm-before</code>.</li>
</ul>
<p>To execute commands, each client has a ‘<code>command queue</code>’. A global command queue not attached to any client is used on startup for configuration files like ~/.tmux.conf. Parsed commands added to the queue are executed in order. Some commands, like <code>if-shell</code> and <code>confirm-before</code>, parse their argument to create a new command which is inserted immediately after themselves. This means that arguments can be parsed twice or more - once when the parent command (such as <code>if-shell</code>) is parsed and again when it parses and executes its command. Commands like <code>if-shell</code>, <code>run-shell</code> and <code>display-panes</code> stop execution of subsequent commands on the queue until something happens - <code>if-shell</code> and <code>run-shell</code> until a shell command finishes and <code>display-panes</code> until a key is pressed. For example, the following commands:</p> <pre>new-session; new-window
if-shell &quot;true&quot; &quot;split-window&quot;
kill-session</pre> <p>Will execute <code>new-session</code>, <code>new-window</code>, <code>if-shell</code>, the shell command <a href="/docs/linux/man/1-true/">true</a>(1), <code>split-window</code> and <code>kill-session</code> in that order.</p>
<p>The COMMANDS section lists the <code>tmux</code> commands and their arguments.</p> <h2>PARSING SYNTAX</h2>
<p>This section describes the syntax of commands parsed by <code>tmux</code>, for example in a configuration file or at the command prompt. Note that when commands are entered into the shell, they are parsed by the shell - see for example ksh(1) or <a href="/docs/linux/man/1-csh/">csh</a>(1).</p>
<p>Each command is terminated by a newline or a semicolon (;). Commands separated by semicolons together form a ‘<code>command sequence</code>’ - if a command in the sequence encounters an error, no subsequent commands are executed.</p>
<p>It is recommended that a semicolon used as a command separator should be written as an individual token, for example from <a href="/docs/linux/man/1-sh/">sh</a>(1):</p> <pre>$ tmux neww \; splitw</pre> <p>Or:</p> <pre>$ tmux neww ';' splitw</pre> <p>Or from the tmux command prompt:</p> <pre>neww ; splitw</pre> <p>However, a trailing semicolon is also interpreted as a command separator, for example in these <a href="/docs/linux/man/1-sh/">sh</a>(1) commands:</p> <pre>$ tmux neww\; splitw</pre> <p>Or:</p> <pre>$ tmux 'neww;' splitw</pre> <p>As in these examples, when running tmux from the shell extra care must be taken to properly quote semicolons:</p>
<ol> <li>Semicolons that should be interpreted as a command separator should be escaped according to the shell conventions. For <a href="/docs/linux/man/1-sh/">sh</a>(1) this typically means quoted (such as ‘<code>neww ';' splitw</code>’) or escaped (such as ‘<code>neww \; splitw</code>’).</li> <li>Individual semicolons or trailing semicolons that should be interpreted as arguments should be escaped twice: once according to the shell conventions and a second time for <code>tmux</code>; for example: <pre>$ tmux neww 'foo\;' bar
$ tmux neww foo\\\; bar</pre> </li> <li>Semicolons that are not individual tokens or trailing another token should only be escaped once according to shell conventions; for example: <pre>$ tmux neww 'foo-;-bar'
$ tmux neww foo-\;-bar</pre> </li>
</ol>
<p>Comments are marked by the unquoted # character - any remaining text after a comment is ignored until the end of the line.</p>
<p>If the last character of a line is \, the line is joined with the following line (the \ and the newline are completely removed). This is called line continuation and applies both inside and outside quoted strings and in comments, but not inside braces.</p>
<p>Command arguments may be specified as strings surrounded by single (') quotes or double quotes (&quot;), or as command lists surrounded by braces ({}). This is required when the argument contains any special character. Single and double quoted strings cannot span multiple lines except with line continuation. Braces can span multiple lines.</p>
<p>Outside of quotes and inside double quotes, these replacements are performed:</p>
<ul> <li>Environment variables preceded by $ are replaced with their value from the global environment (see the GLOBAL AND SESSION ENVIRONMENT section).</li> <li>A leading ~ or ~user is expanded to the home directory of the current or specified user.</li> <li>\uXXXX or \uXXXXXXXX is replaced by the Unicode codepoint corresponding to the given four or eight digit hexadecimal number.</li> <li>When preceded (escaped) by a \, the following characters are replaced: \e by the escape character; \r by a carriage return; \n by a newline; and \t by a tab.</li> <li>\ooo is replaced by a character of the octal value ooo. Three octal digits are required, for example \001. The largest valid character is \377.</li> <li>Any other characters preceded by \ are replaced by themselves (that is, the \ is removed) and are not treated as having any special meaning - so for example \; will not mark a command sequence and \$ will not expand an environment variable.</li>
</ul>
<p>Braces are parsed as a configuration file (so conditions such as ‘<code>%if</code>’ are processed) and then converted into a string. They are designed to avoid the need for additional escaping when passing a group of <code>tmux</code> commands as an argument (for example to <code>if-shell</code>). These two examples produce an identical command - note that no escaping is needed when using {}:</p> <pre>if-shell true {
    display -p 'brace-dollar-foo: }$foo'
}

if-shell true &quot;display -p 'brace-dollar-foo: }\$foo'&quot;</pre> <p>Braces may be enclosed inside braces, for example:</p> <pre>bind x if-shell &quot;true&quot; {
    if-shell &quot;true&quot; {
        display &quot;true!&quot;
    }
}</pre> <p>Environment variables may be set by using the syntax ‘<code>name=value</code>’, for example ‘<code>HOME=/home/user</code>’. Variables set during parsing are added to the global environment. A hidden variable may be set with ‘<code>%hidden</code>’, for example:</p> <pre>%hidden MYVAR=42</pre> <p>Hidden variables are not passed to the environment of processes created by tmux. See the GLOBAL AND SESSION ENVIRONMENT section.</p>
<p>Commands may be parsed conditionally by surrounding them with ‘<code>%if</code>’, ‘<code>%elif</code>’, ‘<code>%else</code>’ and ‘<code>%endif</code>’. The argument to ‘<code>%if</code>’ and ‘<code>%elif</code>’ is expanded as a format (see FORMATS) and if it evaluates to false (zero or empty), subsequent text is ignored until the closing ‘<code>%elif</code>’, ‘<code>%else</code>’ or ‘<code>%endif</code>’. For example:</p> <pre>%if &quot;#{==:#{host},myhost}&quot;
set -g status-style bg=red
%elif &quot;#{==:#{host},myotherhost}&quot;
set -g status-style bg=green
%else
set -g status-style bg=blue
%endif</pre> <p>Will change the status line to red if running on ‘<code>myhost</code>’, green if running on ‘<code>myotherhost</code>’, or blue if running on another host. Conditionals may be given on one line, for example:</p> <pre>%if #{==:#{host},myhost} set -g status-style bg=red %endif</pre> <h2>COMMANDS</h2>
<p>This section describes the commands supported by <code>tmux</code>. Most commands accept the optional <code>-t</code> (and sometimes <code>-s</code>) argument with one of <var>target-client</var>, <var>target-session</var>, <var>target-window</var>, or <var>target-pane</var>. These specify the client, session, window or pane which a command should affect.</p>
<p><var>target-client</var> should be the name of the client, typically the pty(4) file to which the client is connected, for example either of /dev/ttyp1 or ttyp1 for the client attached to /dev/ttyp1. If no client is specified, <code>tmux</code> attempts to work out the client currently in use; if that fails, an error is reported. Clients may be listed with the <code>list-clients</code> command.</p>
<p><var>target-session</var> is tried as, in order:</p>
<ol> <li>A session ID prefixed with a $.</li> <li>An exact name of a session (as listed by the <code>list-sessions</code> command).</li> <li>The start of a session name, for example ‘<code>mysess</code>’ would match a session named ‘<code>mysession</code>’.</li> <li>A <a href="/docs/linux/man/7-glob/">glob</a>(7) pattern which is matched against the session name.</li>
</ol>
<p>If the session name is prefixed with an ‘<code>=</code>’, only an exact match is accepted (so ‘<code>=mysess</code>’ will only match exactly ‘<code>mysess</code>’, not ‘<code>mysession</code>’).</p>
<p>If a single session is found, it is used as the target session; multiple matches produce an error. If a session is omitted, the current session is used if available; if no current session is available, the most recently used is chosen.</p>
<p><var>target-window</var> (or <var>src-window</var> or <var>dst-window</var>) specifies a window in the form <i>session</i>:<i>window</i>. <i>session</i> follows the same rules as for <var>target-session</var>, and <i>window</i> is looked for in order as:</p>
<ol> <li>A special token, listed below.</li> <li>A window index, for example ‘<code>mysession:1</code>’ is window 1 in session ‘<code>mysession</code>’.</li> <li>A window ID, such as @1.</li> <li>An exact window name, such as ‘<code>mysession:mywindow</code>’.</li> <li>The start of a window name, such as ‘<code>mysession:mywin</code>’.</li> <li>As a <a href="/docs/linux/man/7-glob/">glob</a>(7) pattern matched against the window name.</li>
</ol>
<p>Like sessions, a ‘<code>=</code>’ prefix will do an exact match only. An empty window name specifies the next unused index if appropriate (for example the <code>new-window</code> and <code>link-window</code> commands) otherwise the current window in <i>session</i> is chosen.</p>
<p>The following special tokens are available to indicate particular windows. Each has a single-character alternative form.</p>
<table> <tr> <td><b>Token</b></td> <td><b></b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>{start}</code></td> <td>^</td> <td>The lowest-numbered window</td> </tr> <tr> <td><code>{end}</code></td> <td>$</td> <td>The highest-numbered window</td> </tr> <tr> <td><code>{last}</code></td> <td>!</td> <td>The last (previously current) window</td> </tr> <tr> <td><code>{next}</code></td> <td>+</td> <td>The next window by number</td> </tr> <tr> <td><code>{previous}</code></td> <td>-</td> <td>The previous window by number</td> </tr> <tr> <td><code>{current}</code></td> <td>@</td> <td>The current window</td> </tr>
</table>
<p><var>target-pane</var> (or <var>src-pane</var> or <var>dst-pane</var>) may be a pane ID or takes a similar form to <var>target-window</var> but with the optional addition of a period followed by a pane index or pane ID, for example: ‘<code>mysession:mywindow.1</code>’. If the pane index is omitted, the currently active pane in the specified window is used. The following special tokens are available for the pane index:</p>
<table> <tr> <td><b>Token</b></td> <td><b></b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>{last}</code></td> <td>!</td> <td>The last (previously active) pane</td> </tr> <tr> <td><code>{next}</code></td> <td>+</td> <td>The next pane by number</td> </tr> <tr> <td><code>{previous}</code></td> <td>-</td> <td>The previous pane by number</td> </tr> <tr> <td><code>{top}</code></td> <td></td> <td>The top pane</td> </tr> <tr> <td><code>{bottom}</code></td> <td></td> <td>The bottom pane</td> </tr> <tr> <td><code>{left}</code></td> <td></td> <td>The leftmost pane</td> </tr> <tr> <td><code>{right}</code></td> <td></td> <td>The rightmost pane</td> </tr> <tr> <td><code>{top-left}</code></td> <td></td> <td>The top-left pane</td> </tr> <tr> <td><code>{top-right}</code></td> <td></td> <td>The top-right pane</td> </tr> <tr> <td><code>{bottom-left}</code></td> <td></td> <td>The bottom-left pane</td> </tr> <tr> <td><code>{bottom-right}</code></td> <td></td> <td>The bottom-right pane</td> </tr> <tr> <td><code>{up-of}</code></td> <td></td> <td>The pane above the active pane</td> </tr> <tr> <td><code>{down-of}</code></td> <td></td> <td>The pane below the active pane</td> </tr> <tr> <td><code>{left-of}</code></td> <td></td> <td>The pane to the left of the active pane</td> </tr> <tr> <td><code>{right-of}</code></td> <td></td> <td>The pane to the right of the active pane</td> </tr> <tr> <td><code>{active}</code></td> <td>@</td> <td>The active pane</td> </tr>
</table>
<p>The tokens ‘<code>+</code>’ and ‘<code>-</code>’ may be followed by an offset, for example:</p> <pre>select-window -t:+2</pre> <p>In addition, <i>target-session</i>, <i>target-window</i> or <i>target-pane</i> may consist entirely of the token ‘<code>{mouse}</code>’ (alternative form ‘<code>=</code>’) to specify the session, window or pane where the most recent mouse event occurred (see the MOUSE SUPPORT section) or ‘<code>{marked}</code>’ (alternative form ‘<code>~</code>’) to specify the marked pane (see <code>select-pane</code> <code>-m</code>).</p>
<p>Sessions, window and panes are each numbered with a unique ID; session IDs are prefixed with a ‘<code>$</code>’, windows with a ‘<code>@</code>’, and panes with a ‘<code>%</code>’. These are unique and are unchanged for the life of the session, window or pane in the <code>tmux</code> server. The pane ID is passed to the child process of the pane in the <code>TMUX_PANE</code> environment variable. IDs may be displayed using the ‘<code>session_id</code>’, ‘<code>window_id</code>’, or ‘<code>pane_id</code>’ formats (see the FORMATS section) and the <code>display-message</code>, <code>list-sessions</code>, <code>list-windows</code> or <code>list-panes</code> commands.</p>
<p><i>target-session</i>, <i>target-window</i> or <i>target-pane</i> each denote the ‘<code>type</code>’ of target the command needs to work on. If a target is not explicitly qualified using ‘<code>:</code>’ and ‘<code>.</code>’, <code>tmux</code> will pick what seems to be the best choice available. For example, if a <i>target-pane</i> of ‘<code>1</code>’ is used with a current window that has only one pane, <code>tmux</code> knows that the ‘<code>1</code>’ cannot mean a pane, so it will look for the active pane in window 1, or the active pane in the current window in session 1. Only if none of these are present will it report an error. If it is important that a specific pane, window or session always be used, such as from a script, the target should be fully qualified (for example a <i>target-pane</i> of ‘<code>-t:.1</code>’), or pane, window or session IDs should be used.</p>
<p><var>shell-command</var> arguments are <a href="/docs/linux/man/1-sh/">sh</a>(1) commands. This may be a single argument passed to the shell, for example:</p> <pre>new-window 'vi ~/.tmux.conf'</pre> <p>Will run:</p> <pre>/bin/sh -c 'vi ~/.tmux.conf'</pre> <p>Additionally, the <code>new-window</code>, <code>new-session</code>, <code>split-window</code>, <code>respawn-window</code> and <code>respawn-pane</code> commands allow <var>shell-command</var> to be given as multiple arguments and executed directly (without ‘<code>sh -c</code>’). This can avoid issues with shell quoting. For example:</p> <pre>$ tmux new-window vi ~/.tmux.conf</pre> <p>Will run <a href="/docs/linux/man/1-vi/">vi</a>(1) directly without invoking the shell.</p>
<p><var>command</var> [<var>argument ...</var>] refers to a <code>tmux</code> command, either passed with the command and arguments separately, for example:</p> <pre>bind-key F1 set-option status off</pre> <p>Or passed as a single string argument in .tmux.conf, for example:</p> <pre>bind-key F1 { set-option status off }</pre> <p>Example <code>tmux</code> commands include:</p> <pre>refresh-client -t/dev/ttyp2

rename-session -tfirst newname

set-option -wt:0 monitor-activity on

new-window ; split-window -d

bind-key R source-file ~/.tmux.conf \; \
	display-message &quot;source-file done&quot;</pre> <p>Or from <a href="/docs/linux/man/1-sh/">sh</a>(1):</p> <pre>$ tmux kill-window -t :1

$ tmux new-window \; split-window -d

$ tmux new-session -d 'vi ~/.tmux.conf' \; split-window -d \; attach</pre> <h2>CLIENTS AND SESSIONS</h2>
<p>The <code>tmux</code> server manages clients, sessions, windows and panes. Clients are attached to sessions to interact with them, either when they are created with the <code>new-session</code> command, or later with the <code>attach-session</code> command. Each session has one or more windows <i>linked</i> into it. Windows may be linked to multiple sessions and are made up of one or more panes, each of which contains a pseudo terminal. Commands for creating, linking and otherwise manipulating windows are covered in the WINDOWS AND PANES section.</p>
<p>The following commands are available to manage clients and sessions:</p>
<dl> 
<dt><code>attach-session</code> [<code>-dErx</code>] [<code>-c</code> <var>working-directory</var>] [<code>-f</code> <var>flags</var>] [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>attach</code>)</p> If run from outside <code>tmux</code>, attach to <var>target-session</var> in the current terminal. <var>target-session</var> must already exist - to create a new session, see the <code>new-session</code> command (with <code>-A</code> to create or attach). If used from inside, switch the currently attached session to <var>target-session</var>. If <code>-d</code> is specified, any other clients attached to the session are detached. If <code>-x</code> is given, send <code>SIGHUP</code> to the parent process of the client as well as detaching the client, typically causing it to exit. <code>-f</code> sets a comma-separated list of client flags. The flags are: <dl> 
<dt>active-pane</dt> 
<dd>the client has an independent active pane</dd> 
<dt>ignore-size</dt> 
<dd>the client does not affect the size of other clients</dd> 
<dt>no-detach-on-destroy</dt> 
<dd>do not detach the client when the session it is attached to is destroyed if there are any other sessions</dd> 
<dt>no-output</dt> 
<dd>the client does not receive pane output in control mode</dd> 
<dt>pause-after=seconds</dt> 
<dd>output is paused once the pane is <var>seconds</var> behind in control mode</dd> 
<dt>read-only</dt> 
<dd>the client is read-only</dd> 
<dt>wait-exit</dt> 
<dd>wait for an empty line input before exiting in control mode</dd> </dl> <p>A leading ‘<code>!</code>’ turns a flag off if the client is already attached. <code>-r</code> is an alias for <code>-f</code> <var>read-only,ignore-size</var>. When a client is read-only, only keys bound to the <code>detach-client</code> or <code>switch-client</code> commands have any effect. A client with the <var>active-pane</var> flag allows the active pane to be selected independently of the window's active pane used by clients without the flag. This only affects the cursor position and commands issued from the client; other features such as hooks and styles continue to use the window's active pane.</p> <p>If no server is started, <code>attach-session</code> will attempt to start it; this will fail unless sessions are created in the configuration file.</p> <p>The <var>target-session</var> rules for <code>attach-session</code> are slightly adjusted: if <code>tmux</code> needs to select the most recently used session, it will prefer the most recently used <i>unattached</i> session.</p> <p><code>-c</code> will set the session working directory (used for new windows) to <var>working-directory</var>.</p> <p>If <code>-E</code> is used, the <code>update-environment</code> option will not be applied.</p> </dd> 
<dt><code>detach-client</code> [<code>-aP</code>] [<code>-E</code> <var>shell-command</var>] [<code>-s</code> <var>target-session</var>] [<code>-t</code> <var>target-client</var>]</dt> 
<dd> <p>(alias: <code>detach</code>)</p> Detach the current client if bound to a key, the client specified with <code>-t</code>, or all clients currently attached to the session specified by <code>-s</code>. The <code>-a</code> option kills all but the client given with <code>-t</code>. If <code>-P</code> is given, send <code>SIGHUP</code> to the parent process of the client, typically causing it to exit. With <code>-E</code>, run <var>shell-command</var> to replace the client.</dd> 
<dt><code>has-session</code> [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>has</code>)</p> Report an error and exit with 1 if the specified session does not exist. If it does exist, exit with 0.</dd> 
<dt><code>kill-server</code></dt> 
<dd>Kill the <code>tmux</code> server and clients and destroy all sessions.</dd> 
<dt><code>kill-session</code> [<code>-aCg</code>] [<code>-t</code> <var>target-session</var>]</dt> 
<dd>Destroy the given session, closing any windows linked to it and no other sessions, and detaching all clients attached to it. If <code>-a</code> is given, all sessions but the specified one is killed. If <code>-g</code> is given and the session is in a session group, all sessions in the group are killed. The <code>-C</code> flag clears alerts (bell, activity, or silence) in all windows linked to the session.</dd> 
<dt><code>list-clients</code> [<code>-r</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-O</code> <var>sort-order</var>] [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>lsc</code>)</p> List all clients attached to the server. <code>-F</code> specifies the format of each line and <code>-f</code> a filter. Only clients for which the filter is true are shown. See the FORMATS section. <code>-O</code> specifies the sort order: one of ‘<code>name</code>’, ‘<code>size</code>’, ‘<code>creation</code>’ (time), or ‘<code>activity</code>’ (time). <code>-r</code> reverses the sort order. If <var>target-session</var> is specified, list only clients connected to that session.</dd> 
<dt><code>list-commands</code> [<code>-F</code> <var>format</var>] [<var>command</var>]</dt> 
<dd> <p>(alias: <code>lscm</code>)</p> List the syntax of <var>command</var> or - if omitted - of all commands supported by <code>tmux</code>.</dd> 
<dt><code>list-sessions</code> [<code>-r</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-O</code> <var>sort-order</var>]</dt> 
<dd> <p>(alias: <code>ls</code>)</p> List all sessions managed by the server. <code>-F</code> specifies the format of each line and <code>-f</code> a filter. Only sessions for which the filter is true are shown. See the FORMATS section. <code>-O</code> specifies the sort order: one of ‘<code>index</code>’, ‘<code>name</code>’, ‘<code>creation</code>’ (time), or ‘<code>activity</code>’ (time). <code>-r</code> reverses the sort order.</dd> 
<dt><code>lock-client</code> [<code>-t</code> <var>target-client</var>]</dt> 
<dd> <p>(alias: <code>lockc</code>)</p> Lock <var>target-client</var>, see the <code>lock-server</code> command.</dd> 
<dt><code>lock-session</code> [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>locks</code>)</p> Lock all clients attached to <var>target-session</var>.</dd> 
<dt><code>new-session</code> [<code>-AdDEPX</code>] [<code>-c</code> <var>start-directory</var>] [<code>-e</code> <var>environment</var>] [<code>-f</code> <var>flags</var>] [<code>-F</code> <var>format</var>] [<code>-n</code> <var>window-name</var>] [<code>-s</code> <var>session-name</var>] [<code>-t</code> <var>group-name</var>] [<code>-x</code> <var>width</var>] [<code>-y</code> <var>height</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>new</code>)</p> Create a new session with name <var>session-name</var>. <p>The new session is attached to the current terminal unless <code>-d</code> is given. <var>window-name</var> and <var>shell-command</var> are the name of and shell command to execute in the initial window. With <code>-d</code>, the initial size comes from the global <code>default-size</code> option; <code>-x</code> and <code>-y</code> can be used to specify a different size. ‘<code>-</code>’ uses the size of the current client if any. If <code>-x</code> or <code>-y</code> is given, the <code>default-size</code> option is set for the session. <code>-f</code> sets a comma-separated list of client flags (see <code>attach-session</code>).</p> <p>If run from a terminal, any termios(4) special characters are saved and used for new windows in the new session.</p> <p>The <code>-A</code> flag makes <code>new-session</code> behave like <code>attach-session</code> if <var>session-name</var> already exists; if <code>-A</code> is given, <code>-D</code> behaves like <code>-d</code> to <code>attach-session</code>, and <code>-X</code> behaves like <code>-x</code> to <code>attach-session</code>.</p> <p>If <code>-t</code> is given, it specifies a <code>session group</code>. Sessions in the same group share the same set of windows - new windows are linked to all sessions in the group and any windows closed removed from all sessions. The current and previous window and any session options remain independent and any session in a group may be killed without affecting the others. The <var>group-name</var> argument may be:</p> <ol> <li>the name of an existing group, in which case the new session is added to that group;</li> <li>the name of an existing session - the new session is added to the same group as that session, creating a new group if necessary;</li> <li>the name for a new group containing only the new session.</li> </ol> <p><code>-n</code> and <var>shell-command</var> are invalid if <code>-t</code> is used.</p> <p>The <code>-P</code> option prints information about the new session after it has been created. By default, it uses the format ‘<code>#{session_name}:</code>’ but a different format may be specified with <code>-F</code>.</p> <p>If <code>-E</code> is used, the <code>update-environment</code> option will not be applied. <code>-e</code> takes the form ‘<code>VARIABLE=value</code>’ and sets an environment variable for the newly created session; it may be specified multiple times.</p> </dd> 
<dt><code>refresh-client</code> [<code>-cDlLRSU</code>] [<code>-A</code> <var>pane:state</var>] [<code>-B</code> <var>name:what:format</var>] [<code>-C</code> <var>size</var>] [<code>-f</code> <var>flags</var>] [<code>-r</code> <var>pane:report</var>] [<code>-t</code> <var>target-client</var>] [<var>adjustment</var>]</dt> 
<dd> <p>(alias: <code>refresh</code>)</p> Refresh the current client if bound to a key, or a single client if one is given with <code>-t</code>. If <code>-S</code> is specified, only update the client's status line. <p>The <code>-U</code>, <code>-D</code>, <code>-L</code> <code>-R</code>, and <code>-c</code> flags allow the visible portion of a window which is larger than the client to be changed. <code>-U</code> moves the visible part up by <var>adjustment</var> rows and <code>-D</code> down, <code>-L</code> left by <var>adjustment</var> columns and <code>-R</code> right. <code>-c</code> returns to tracking the cursor automatically. If <var>adjustment</var> is omitted, 1 is used. Note that the visible position is a property of the client not of the window, changing the current window in the attached session will reset it.</p> <p><code>-C</code> sets the width and height of a control mode client or of a window for a control mode client, <var>size</var> must be one of ‘<code>widthxheight</code>’ or ‘<code>window ID:widthxheight</code>’, for example ‘<code>80x24</code>’ or ‘<code>@0:80x24</code>’. <code>-A</code> allows a control mode client to trigger actions on a pane. The argument is a pane ID (with leading ‘<code>%</code>’), a colon, then one of ‘<code>on</code>’, ‘<code>off</code>’, ‘<code>continue</code>’ or ‘<code>pause</code>’. If ‘<code>off</code>’, <code>tmux</code> will not send output from the pane to the client and if all clients have turned the pane off, will stop reading from the pane. If ‘<code>continue</code>’, <code>tmux</code> will return to sending output to the pane if it was paused (manually or with the <var>pause-after</var> flag). If ‘<code>pause</code>’, <code>tmux</code> will pause the pane. <code>-A</code> may be given multiple times for different panes.</p> <p><code>-B</code> sets a subscription to a format for a control mode client. The argument is split into three items by colons: <var>name</var> is a name for the subscription; <var>what</var> is a type of item to subscribe to; <var>format</var> is the format. After a subscription is added, changes to the format are reported with the <code>%subscription-changed</code> notification, at most once a second. If only the name is given, the subscription is removed. <var>what</var> may be empty to check the format only for the attached session, or one of: a pane ID such as ‘<code>%0</code>’; ‘<code>%*</code>’ for all panes in the attached session; a window ID such as ‘<code>@0</code>’; or ‘<code>@*</code>’ for all windows in the attached session.</p> <p><code>-f</code> sets a comma-separated list of client flags, see <code>attach-session</code>. <code>-r</code> allows a control mode client to provide information about a pane via a report (such as the response to OSC 10). The argument is a pane ID (with a leading ‘<code>%</code>’), a colon, then a report escape sequence.</p> <p><code>-l</code> requests the clipboard from the client using the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) escape sequence and stores it in a new paste buffer.</p> <p><code>-L</code>, <code>-R</code>, <code>-U</code> and <code>-D</code> move the visible portion of the window left, right, up or down by <var>adjustment</var>, if the window is larger than the client. <code>-c</code> resets so that the position follows the cursor. See the <code>window-size</code> option.</p> </dd> 
<dt><code>rename-session</code> [<code>-t</code> <var>target-session</var>] <var>new-name</var></dt> 
<dd> <p>(alias: <code>rename</code>)</p> Rename the session to <var>new-name</var>.</dd> 
<dt><code>server-access</code> [<code>-adlrw</code>] [<var>user</var>]</dt> 
<dd>Change the access or read/write permission of <var>user</var>. The user running the <code>tmux</code> server (its owner) and the root user cannot be changed and are always permitted access. <p><code>-a</code> and <code>-d</code> are used to give or revoke access for the specified user. If the user is already attached, the <code>-d</code> flag causes their clients to be detached.</p> <p><code>-r</code> and <code>-w</code> change the permissions for <var>user</var>: <code>-r</code> makes their clients read-only and <code>-w</code> writable. <code>-l</code> lists current access permissions.</p> <p>By default, the access list is empty and <code>tmux</code> creates sockets with file system permissions preventing access by any user other than the owner (and root). These permissions must be changed manually. Great care should be taken not to allow access to untrusted users even read-only.</p> </dd> 
<dt><code>show-messages</code> [<code>-JT</code>] [<code>-t</code> <var>target-client</var>]</dt> 
<dd> <p>(alias: <code>showmsgs</code>)</p> Show server messages or information. Messages are stored, up to a maximum of the limit set by the <var>message-limit</var> server option. <code>-J</code> and <code>-T</code> show debugging information about jobs and terminals.</dd> 
<dt><code>source-file</code> [<code>-Fnqv</code>] [<code>-t</code> <var>target-pane</var>] <var>path ...</var></dt> 
<dd> <p>(alias: <code>source</code>)</p> Execute commands from one or more files specified by <var>path</var> (which may be <a href="/docs/linux/man/7-glob/">glob</a>(7) patterns). If <code>-F</code> is present, then <var>path</var> is expanded as a format. If <code>-q</code> is given, no error will be returned if <var>path</var> does not exist. With <code>-n</code>, the file is parsed but no commands are executed. <code>-v</code> shows the parsed commands and line numbers if possible.</dd> 
<dt><code>start-server</code></dt> 
<dd> <p>(alias: <code>start</code>)</p> Start the <code>tmux</code> server, if not already running, without creating any sessions. <p>Note that as by default the <code>tmux</code> server will exit with no sessions, this is only useful if a session is created in ~/.tmux.conf, <code>exit-empty</code> is turned off, or another command is run as part of the same command sequence. For example:</p> <pre>$ tmux start \; show -g</pre> </dd> 
<dt><code>suspend-client</code> [<code>-t</code> <var>target-client</var>]</dt> 
<dd> <p>(alias: <code>suspendc</code>)</p> Suspend a client by sending <code>SIGTSTP</code> (tty stop).</dd> 
<dt><code>switch-client</code> [<code>-ElnprZ</code>] [<code>-c</code> <var>target-client</var>] [<code>-O</code> <var>sort-order</var>] [<code>-t</code> <var>target-session</var>] [<code>-T</code> <var>key-table</var>]</dt> 
<dd> <p>(alias: <code>switchc</code>)</p> Switch the current session for client <var>target-client</var> to <var>target-session</var>. As a special case, <code>-t</code> may refer to a pane (a target that contains ‘<code>:</code>’, ‘<code>.</code>’ or ‘<code>%</code>’), to change session, window and pane. In that case, <code>-Z</code> keeps the window zoomed if it was zoomed. If <code>-l</code>, <code>-n</code> or <code>-p</code> is used, the client is moved to the last, next or previous session respectively. <code>-O</code> may be used with <code>-n</code> and <code>-p</code> to specify the field to sort on: one of ‘<code>name</code>’, ‘<code>size</code>’, ‘<code>creation</code>’ (time), or ‘<code>activity</code>’ (time). <code>-r</code> toggles the client <code>read-only</code> and <code>ignore-size</code> flags (see the <code>attach-session</code> command). <p>If <code>-E</code> is used, <code>update-environment</code> option will not be applied.</p> <p><code>-T</code> sets the client's key table; the next key will be looked up using <var>key-table</var>. After that key, the client is returned to its default key table (normally <i>root</i>). This may be used to configure multiple prefix keys, or to bind commands to sequences of keys. For example, to make typing ‘<code>abc</code>’ run the <code>list-keys</code> command:</p> <pre>bind-key -Ttable2 c list-keys
bind-key -Ttable1 b switch-client -Ttable2
bind-key -Troot   a switch-client -Ttable1</pre> </dd>
</dl> <h2>WINDOWS AND PANES</h2>
<p>Each window displayed by <code>tmux</code> may be split into one or more <i>panes</i>; each pane takes up a certain area of the display and is a separate terminal. A window may be split into panes using the <code>split-window</code> command. Windows may be split horizontally (with the <code>-h</code> flag) or vertically. Panes may be resized with the <code>resize-pane</code> command (bound to ‘<code>C-Up</code>’, ‘<code>C-Down</code>’ ‘<code>C-Left</code>’ and ‘<code>C-Right</code>’ by default), the current pane may be changed with the <code>select-pane</code> command and the <code>rotate-window</code> and <code>swap-pane</code> commands may be used to swap panes without changing their position. Panes are numbered beginning from zero in the order they are created.</p>
<p>By default, a <code>tmux</code> pane permits direct access to the terminal contained in the pane. A pane may also be put into one of several modes:</p>
<ul> <li>Copy mode, which permits a section of a window or its history to be copied to a <i>paste buffer</i> for later insertion into another window. This mode is entered with the <code>copy-mode</code> command, bound to ‘<code>[</code>’ by default. Copied text can be pasted with the <code>paste-buffer</code> command, bound to ‘<code>]</code>’.</li> <li>View mode, which is like copy mode but is entered when a command that produces output, such as <code>list-keys</code>, is executed from a key binding.</li> <li>Choose mode, which allows an item to be chosen from a list. This may be a client, a session or window or pane, or a buffer. This mode is entered with the <code>choose-buffer</code>, <code>choose-client</code> and <code>choose-tree</code> commands.</li>
</ul>
<p>In copy mode an indicator is displayed in the top-right corner of the pane with the current position and the number of lines in the history.</p>
<p>Commands are sent to copy mode using the <code>-X</code> flag to the <code>send-keys</code> command. When a key is pressed, copy mode automatically uses one of two key tables, depending on the <code>mode-keys</code> option: <code>copy-mode</code> for emacs, or <code>copy-mode-vi</code> for vi. Key tables may be viewed with the <code>list-keys</code> command.</p>
<p>The following commands are supported in copy mode:</p>
<dl> 
<dt><code>append-selection</code></dt> 
<dd>Append the selection to the top paste buffer.</dd> 
<dt><code>append-selection-and-cancel</code> (vi: A)</dt> 
<dd>Append the selection to the top paste buffer and exit copy mode.</dd> 
<dt><code>back-to-indentation</code> (vi: ^) (emacs: M-m)</dt> 
<dd>Move the cursor back to the indentation.</dd> 
<dt><code>begin-selection</code> (vi: Space) (emacs: C-Space)</dt> 
<dd>Begin selection.</dd> 
<dt><code>bottom-line</code> (vi: L)</dt> 
<dd>Move to the bottom line.</dd> 
<dt><code>cancel</code> (vi: q) (emacs: Escape)</dt> 
<dd>Exit copy mode.</dd> 
<dt><code>clear-selection</code> (vi: Escape) (emacs: C-g)</dt> 
<dd>Clear the current selection.</dd> 
<dt><code>copy-end-of-line</code> [<code>-CP</code>] [<var>prefix</var>]</dt> 
<dd>Copy from the cursor position to the end of the line. <var>prefix</var> is used to name the new paste buffer.</dd> 
<dt><code>copy-end-of-line-and-cancel</code> [<code>-CP</code>] [<var>prefix</var>]</dt> 
<dd>Copy from the cursor position and exit copy mode.</dd> 
<dt><code>copy-pipe-end-of-line</code> [<code>-CP</code>] [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Copy from the cursor position to the end of the line and pipe the text to <var>command</var>. <var>prefix</var> is used to name the new paste buffer.</dd> 
<dt><code>copy-pipe-end-of-line-and-cancel</code> [<code>-CP</code>] [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Same as <code>copy-pipe-end-of-line</code> but also exit copy mode.</dd> 
<dt><code>copy-line</code> [<code>-CP</code>] [<var>prefix</var>]</dt> 
<dd>Copy the entire line.</dd> 
<dt><code>copy-line-and-cancel</code> [<code>-CP</code>] [<var>prefix</var>]</dt> 
<dd>Copy the entire line and exit copy mode.</dd> 
<dt><code>copy-pipe-line</code> [<code>-CP</code>] [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Copy the entire line and pipe the text to <var>command</var>. <var>prefix</var> is used to name the new paste buffer.</dd> 
<dt><code>copy-pipe-line-and-cancel</code> [<code>-CP</code>] [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Same as <code>copy-pipe-line</code> but also exit copy mode.</dd> 
<dt><code>copy-pipe</code> [<code>-CP</code>] [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Copy the selection, clear it and pipe its text to <var>command</var>. <var>prefix</var> is used to name the new paste buffer.</dd> 
<dt><code>copy-pipe-no-clear</code> [<code>-CP</code>] [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Same as <code>copy-pipe</code> but do not clear the selection.</dd> 
<dt><code>copy-pipe-and-cancel</code> [<code>-CP</code>] [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Same as <code>copy-pipe</code> but also exit copy mode.</dd> 
<dt><code>copy-selection</code> [<code>-CP</code>] [<var>prefix</var>]</dt> 
<dd>Copies the current selection.</dd> 
<dt><code>copy-selection-no-clear</code> [<code>-CP</code>] [<var>prefix</var>]</dt> 
<dd>Same as <code>copy-selection</code> but do not clear the selection.</dd> 
<dt><code>copy-selection-and-cancel</code> [<code>-CP</code>] [<var>prefix</var>] (vi: Enter) (emacs: M-w)</dt> 
<dd>Copy the current selection and exit copy mode.</dd> 
<dt><code>cursor-down</code> (vi: j) (emacs: Down)</dt> 
<dd>Move the cursor down.</dd> 
<dt><code>cursor-down-and-cancel</code></dt> 
<dd>Same as <code>cursor-down</code> but also exit copy mode if reaching the bottom.</dd> 
<dt><code>cursor-left</code> (vi: h) (emacs: Left)</dt> 
<dd>Move the cursor left.</dd> 
<dt><code>cursor-right</code> (vi: l) (emacs: Right)</dt> 
<dd>Move the cursor right.</dd> 
<dt><code>cursor-up</code> (vi: k) (emacs: Up)</dt> 
<dd>Move the cursor up.</dd> 
<dt><code>cursor-centre-vertical</code> (emacs: C-l)</dt> 
<dd>Moves the cursor to the vertical centre of the pane.</dd> 
<dt><code>cursor-centre-horizontal</code> (emacs: M-l)</dt> 
<dd>Moves the cursor to the horizontal centre of the pane.</dd> 
<dt><code>end-of-line</code> (vi: $) (emacs: C-e)</dt> 
<dd>Move the cursor to the end of the line.</dd> 
<dt><code>goto-line</code> <var>line</var> (vi: :) (emacs: g)</dt> 
<dd>Move the cursor to a specific line.</dd> 
<dt><code>halfpage-down</code> (vi: C-d) (emacs: M-Down)</dt> 
<dd>Scroll down by half a page.</dd> 
<dt><code>halfpage-down-and-cancel</code></dt> 
<dd>Same as <code>halfpage-down</code> but also exit copy mode if reaching the bottom.</dd> 
<dt><code>halfpage-up</code> (vi: C-u) (emacs: M-Up)</dt> 
<dd>Scroll up by half a page.</dd> 
<dt><code>history-bottom</code> (vi: G) (emacs: M-&gt;)</dt> 
<dd>Scroll to the bottom of the history.</dd> 
<dt><code>history-top</code> (vi: g) (emacs: M-&lt;)</dt> 
<dd>Scroll to the top of the history.</dd> 
<dt><code>jump-again</code> (vi: ;) (emacs: ;)</dt> 
<dd>Repeat the last jump.</dd> 
<dt><code>jump-backward</code> <var>to</var> (vi: F) (emacs: F)</dt> 
<dd>Jump backwards to the specified text.</dd> 
<dt><code>jump-forward</code> <var>to</var> (vi: f) (emacs: f)</dt> 
<dd>Jump forward to the specified text.</dd> 
<dt><code>jump-reverse</code> (vi: ,) (emacs: ,)</dt> 
<dd>Repeat the last jump in the reverse direction (forward becomes backward and backward becomes forward).</dd> 
<dt><code>jump-to-backward</code> <var>to</var> (vi: T)</dt> 
<dd>Jump backwards, but one character less, placing the cursor on the character after the target.</dd> 
<dt><code>jump-to-forward</code> <var>to</var> (vi: t)</dt> 
<dd>Jump forward, but one character less, placing the cursor on the character before the target.</dd> 
<dt><code>jump-to-mark</code> (vi: M-x) (emacs: M-x)</dt> 
<dd>Jump to the last mark.</dd> 
<dt><code>middle-line</code> (vi: M) (emacs: M-r)</dt> 
<dd>Move to the middle line.</dd> 
<dt><code>next-matching-bracket</code> (vi: %) (emacs: M-C-f)</dt> 
<dd>Move to the next matching bracket.</dd> 
<dt><code>next-paragraph</code> (vi: }) (emacs: M-})</dt> 
<dd>Move to the next paragraph.</dd> 
<dt><code>next-prompt</code> [<code>-o</code>]</dt> 
<dd>Move to the next prompt.</dd> 
<dt><code>next-word</code> (vi: w)</dt> 
<dd>Move to the next word.</dd> 
<dt><code>next-word-end</code> (vi: e) (emacs: M-f)</dt> 
<dd>Move to the end of the next word.</dd> 
<dt><code>next-space</code> (vi: W)</dt> 
<dd>Same as <code>next-word</code> but use a space alone as the word separator.</dd> 
<dt><code>next-space-end</code> (vi: E)</dt> 
<dd>Same as <code>next-word-end</code> but use a space alone as the word separator.</dd> 
<dt><code>other-end</code> (vi: o)</dt> 
<dd>Switch at which end of the selection the cursor sits.</dd> 
<dt><code>page-down</code> (vi: C-f) (emacs: PageDown)</dt> 
<dd>Scroll down by one page.</dd> 
<dt><code>page-down-and-cancel</code></dt> 
<dd>Same as <code>page-down</code> but also exit copy mode if reaching the bottom.</dd> 
<dt><code>page-up</code> (vi: C-b) (emacs: PageUp)</dt> 
<dd>Scroll up by one page.</dd> 
<dt><code>pipe</code> [<var>command</var>]</dt> 
<dd>Pipe the selected text to <var>command</var> and clear the selection.</dd> 
<dt><code>pipe-no-clear</code> [<var>command</var>]</dt> 
<dd>Same as <code>pipe</code> but do not clear the selection.</dd> 
<dt><code>pipe-and-cancel</code> [<var>command</var>] [<var>prefix</var>]</dt> 
<dd>Same as <code>pipe</code> but also exit copy mode.</dd> 
<dt><code>previous-matching-bracket</code> (emacs: M-C-b)</dt> 
<dd>Move to the previous matching bracket.</dd> 
<dt><code>previous-paragraph</code> (vi: {) (emacs: M-{)</dt> 
<dd>Move to the previous paragraph.</dd> 
<dt><code>previous-prompt</code> [<code>-o</code>]</dt> 
<dd>Move to the previous prompt.</dd> 
<dt><code>previous-word</code> (vi: b) (emacs: M-b)</dt> 
<dd>Move to the previous word.</dd> 
<dt><code>previous-space</code> (vi: B)</dt> 
<dd>Same as <code>previous-word</code> but use a space alone as the word separator.</dd> 
<dt><code>rectangle-on</code></dt> 
<dd>Turn on rectangle selection mode.</dd> 
<dt><code>rectangle-off</code></dt> 
<dd>Turn off rectangle selection mode.</dd> 
<dt><code>rectangle-toggle</code> (vi: v) (emacs: R)</dt> 
<dd>Toggle rectangle selection mode.</dd> 
<dt><code>recentre-top-bottom</code> (emacs : C-l)</dt> 
<dd>Cycles the current line between centre, top, and bottom.</dd> 
<dt><code>refresh-from-pane</code> (vi: r) (emacs: r)</dt> 
<dd>Refresh the content from the pane.</dd> 
<dt><code>scroll-bottom</code></dt> 
<dd>Scroll up until the current line is at the bottom while keeping the cursor on that line.</dd> 
<dt><code>scroll-down</code> (vi: C-e) (emacs: C-Down)</dt> 
<dd>Scroll down.</dd> 
<dt><code>scroll-down-and-cancel</code></dt> 
<dd>Same as <code>scroll-down</code> but also exit copy mode if the cursor reaches the bottom.</dd> 
<dt><code>scroll-exit-on</code></dt> 
<dd>Turn on exiting copy mode when scrolling to the end of the buffer.</dd> 
<dt><code>scroll-exit-off</code></dt> 
<dd>Turn off exiting copy mode when scrolling to the end of the buffer.</dd> 
<dt><code>scroll-exit-toggle</code></dt> 
<dd>Toggle exiting copy mode when scrolling to the end of the buffer.</dd> 
<dt><code>scroll-middle</code> (vi: z)</dt> 
<dd>Scroll so that the current line becomes the middle one while keeping the cursor on that line.</dd> 
<dt><code>scroll-to-mouse</code></dt> 
<dd>Scroll pane in copy-mode when bound to a mouse drag event. <code>-e</code> causes copy mode to exit when at the bottom.</dd> 
<dt><code>scroll-top</code></dt> 
<dd>Scroll down until the current line is at the top while keeping the cursor on that line.</dd> 
<dt><code>scroll-up</code> (vi: C-y) (emacs: C-Up)</dt> 
<dd>Scroll up.</dd> 
<dt><code>search-again</code> (vi: n) (emacs: n)</dt> 
<dd>Repeat the last search.</dd> 
<dt><code>search-backward</code> <var>text</var> (vi: ?)</dt> 
<dd>Search backwards for the specified text.</dd> 
<dt><code>search-backward-incremental</code> <var>text</var> (emacs: C-r)</dt> 
<dd>Search backwards incrementally for the specified text. Is expected to be used with the <code>-i</code> flag to the <code>command-prompt</code> command.</dd> 
<dt><code>search-backward-text</code> <var>text</var></dt> 
<dd>Search backwards for the specified plain text.</dd> 
<dt><code>search-forward</code> <var>text</var> (vi: /)</dt> 
<dd>Search forward for the specified text.</dd> 
<dt><code>search-forward-incremental</code> <var>text</var> (emacs: C-s)</dt> 
<dd>Search forward incrementally for the specified text. Is expected to be used with the <code>-i</code> flag to the <code>command-prompt</code> command.</dd> 
<dt><code>search-forward-text</code> <var>text</var></dt> 
<dd>Search forward for the specified plain text.</dd> 
<dt><code>search-reverse</code> (vi: N) (emacs: N)</dt> 
<dd>Repeat the last search in the reverse direction (forward becomes backward and backward becomes forward).</dd> 
<dt><code>select-line</code> (vi: V)</dt> 
<dd>Select the current line.</dd> 
<dt><code>select-word</code></dt> 
<dd>Select the current word.</dd> 
<dt><code>selection-mode</code> [<code>char</code> | <code>word</code> | <code>line</code>]</dt> 
<dd>Change the selection mode.</dd> 
<dt><code>set-mark</code> (vi: X) (emacs: X)</dt> 
<dd>Mark the current line.</dd> 
<dt><code>start-of-line</code> (vi: 0) (emacs: C-a)</dt> 
<dd>Move the cursor to the start of the line.</dd> 
<dt><code>stop-selection</code></dt> 
<dd>Stop selecting without clearing the current selection.</dd> 
<dt><code>toggle-position</code> (vi: P) (emacs: P)</dt> 
<dd>Toggle the visibility of the position indicator in the top right.</dd> 
<dt><code>top-line</code> (vi: H) (emacs: M-R)</dt> 
<dd>Move to the top line.</dd>
</dl>
<p>The search commands come in several varieties: ‘<code>search-forward</code>’ and ‘<code>search-backward</code>’ search for a regular expression; the ‘<code>-text</code>’ variants search for a plain text string rather than a regular expression; ‘<code>-incremental</code>’ perform an incremental search and expect to be used with the <code>-i</code> flag to the <code>command-prompt</code> command. ‘<code>search-again</code>’ repeats the last search and ‘<code>search-reverse</code>’ does the same but reverses the direction (forward becomes backward and backward becomes forward).</p>
<p>The default incremental search key bindings, ‘<code>C-r</code>’ and ‘<code>C-s</code>’, are designed to emulate <a href="/docs/linux/man/1-emacs/">emacs</a>(1). When first pressed they allow a new search term to be entered; if pressed with an empty search term they repeat the previously used search term.</p>
<p>The ‘<code>next-prompt</code>’ and ‘<code>previous-prompt</code>’ move between shell prompts, but require the shell to emit an escape sequence (\033]133;A\033\\) to tell <code>tmux</code> where the prompts are located; if the shell does not do this, these commands will do nothing. The <code>-o</code> flag jumps to the beginning of the command output instead of the shell prompt. Finding the beginning of command output requires the shell to emit an escape sequence (\033]133;C\033\\) to tell tmux where the output begins. If the shell does not send these escape sequences, these commands do nothing.</p>
<p>Copy commands may take an optional buffer prefix argument which is used to generate the buffer name (the default is ‘<code>buffer</code>’ so buffers are named ‘<code>buffer0</code>’, ‘<code>buffer1</code>’ and so on). Pipe commands take a command argument which is the command to which the selected text is piped. ‘<code>copy-pipe</code>’ variants also copy the selection. The ‘<code>-and-cancel</code>’ variants of some commands exit copy mode after they have completed (for copy commands) or when the cursor reaches the bottom (for scrolling commands). ‘<code>-no-clear</code>’ variants do not clear the selection. All the copy commands can take the <code>-C</code> and <code>-P</code> flags. The <code>-C</code> flag suppresses setting the terminal clipboard when copying, while the <code>-P</code> flag suppresses adding a paste buffer with the text.</p>
<p>The next and previous word keys skip over whitespace and treat consecutive runs of either word separators or other letters as words. Word separators can be customized with the <i>word-separators</i> session option. Next word moves to the start of the next word, next word end to the end of the next word and previous word to the start of the previous word. The three next and previous space keys work similarly but use a space alone as the word separator. Setting <i>word-separators</i> to the empty string makes next/previous word equivalent to next/previous space.</p>
<p>The jump commands enable quick movement within a line. For instance, typing ‘<code>f</code>’ followed by ‘<code>/</code>’ will move the cursor to the next ‘<code>/</code>’ character on the current line. A ‘<code>;</code>’ will then jump to the next occurrence.</p>
<p>Commands in copy mode may be prefaced by an optional repeat count. With vi key bindings, a prefix is entered using the number keys; with emacs, the Alt (meta) key and a number begins prefix entry.</p>
<p>The synopsis for the <code>copy-mode</code> command is:</p>
<dl> 
<dt><code>copy-mode</code> [<code>-deHMqSu</code>] [<code>-s</code> <var>src-pane</var>] [<code>-t</code> <var>target-pane</var>]</dt> 
<dd>Enter copy mode. <p><code>-u</code> enters copy mode and scrolls one page up and <code>-d</code> one page down. <code>-H</code> hides the position indicator in the top right. <code>-q</code> cancels copy mode and any other modes.</p> <p><code>-M</code> begins a mouse drag (only valid if bound to a mouse key binding, see MOUSE SUPPORT).</p> <p><code>-S</code> enters copy-mode and scrolls when bound to a mouse drag event; See <code>scroll-to-mouse</code>.</p> <p><code>-s</code> copies from <var>src-pane</var> instead of <var>target-pane</var>.</p> <p><code>-e</code> specifies that scrolling to the bottom of the history (to the visible screen) should exit copy mode. While in copy mode, pressing a key other than those used for scrolling will disable this behaviour. This is intended to allow fast scrolling through a pane's history, for example with:</p> <pre>bind PageUp copy-mode -eu
bind PageDown copy-mode -ed</pre> </dd>
</dl>
<p>A number of preset arrangements of panes are available, these are called layouts. These may be selected with the <code>select-layout</code> command or cycled with <code>next-layout</code> (bound to ‘<code>Space</code>’ by default); once a layout is chosen, panes within it may be moved and resized as normal.</p>
<p>The following layouts are supported:</p>
<dl> 
<dt><code>even-horizontal</code></dt> 
<dd>Panes are spread out evenly from left to right across the window.</dd> 
<dt><code>even-vertical</code></dt> 
<dd>Panes are spread evenly from top to bottom.</dd> 
<dt><code>main-horizontal</code></dt> 
<dd>A large (main) pane is shown at the top of the window and the remaining panes are spread from left to right in the leftover space at the bottom. Use the <i>main-pane-height</i> window option to specify the height of the top pane.</dd> 
<dt><code>main-horizontal-mirrored</code></dt> 
<dd>The same as <code>main-horizontal</code> but mirrored so the main pane is at the bottom of the window.</dd> 
<dt><code>main-vertical</code></dt> 
<dd>A large (main) pane is shown on the left of the window and the remaining panes are spread from top to bottom in the leftover space on the right. Use the <i>main-pane-width</i> window option to specify the width of the left pane.</dd> 
<dt><code>main-vertical-mirrored</code></dt> 
<dd>The same as <code>main-vertical</code> but mirrored so the main pane is on the right of the window.</dd> 
<dt><code>tiled</code></dt> 
<dd>Panes are spread out as evenly as possible over the window in both rows and columns.</dd>
</dl>
<p>In addition, <code>select-layout</code> may be used to apply a previously used layout - the <code>list-windows</code> command displays the layout of each window in a form suitable for use with <code>select-layout</code>. For example:</p> <pre>$ tmux list-windows
0: ksh [159x48]
    layout: bb62,159x48,0,0{79x48,0,0,79x48,80,0}
$ tmux select-layout 'bb62,159x48,0,0{79x48,0,0,79x48,80,0}'</pre> <p><code>tmux</code> automatically adjusts the size of the layout for the current window size. Note that a layout cannot be applied to a window with more panes than that from which the layout was originally defined.</p>
<p>Commands related to windows and panes are as follows:</p>
<dl> 
<dt><code>break-pane</code> [<code>-abdP</code>] [<code>-F</code> <var>format</var>] [<code>-n</code> <var>window-name</var>] [<code>-s</code> <var>src-pane</var>] [<code>-t</code> <var>dst-window</var>]</dt> 
<dd> <p>(alias: <code>breakp</code>)</p> Break <var>src-pane</var> off from its containing window to make it the only pane in <var>dst-window</var>. With <code>-a</code> or <code>-b</code>, the window is moved to the next index after or before (existing windows are moved if necessary). If <code>-d</code> is given, the new window does not become the current window. The <code>-P</code> option prints information about the new window after it has been created. By default, it uses the format ‘<code>#{session_name}:#{window_index}.#{pane_index}</code>’ but a different format may be specified with <code>-F</code>.</dd> 
<dt><code>capture-pane</code> [<code>-aeFHLpPqCJMN</code>] [<code>-b</code> <var>buffer-name</var>] [<code>-E</code> <var>end-line</var>] [<code>-S</code> <var>start-line</var>] [<code>-t</code> <var>target-pane</var>]</dt> 
<dd> <p>(alias: <code>capturep</code>)</p> Capture the contents of a pane. If <code>-p</code> is given, the output goes to stdout, otherwise to the buffer specified with <code>-b</code> or a new buffer if omitted. If <code>-a</code> is given, the alternate screen is used, and the history is not accessible. If no alternate screen exists, an error will be returned unless <code>-q</code> is given. Similarly, if the pane is in a mode, <code>-M</code> uses the screen for the mode. If <code>-e</code> is given, the output includes escape sequences for text and background attributes. <code>-C</code> also escapes non-printable characters as octal \xxx. <code>-T</code> ignores trailing positions that do not contain a character. <code>-N</code> preserves trailing spaces at each line's end and <code>-J</code> preserves trailing spaces and joins any wrapped lines; <code>-J</code> implies <code>-T</code>. <code>-P</code> captures only any output that the pane has received that is the beginning of an as-yet incomplete escape sequence. <code>-L</code> includes the line number at the start of each line and <code>-F</code> includes the flags (where ‘<code>-</code>’ is no flags, ‘<code>D</code>’ is an unused line, ‘<code>O</code>’ is a line marked as output, ‘<code>P</code>’ is a line marked as a prompt, ‘<code>X</code>’ is a line containing extended cells and ‘<code>H</code>’ is a line with hyperlinks). With <code>-H</code>, only hyperlinks in the specified lines are captured. Multiple hyperlinks on the same line are separated by spaces. <p><code>-S</code> and <code>-E</code> specify the starting and ending line numbers, zero is the first line of the visible pane and negative numbers are lines in the history. ‘<code>-</code>’ to <code>-S</code> is the start of the history and to <code>-E</code> the end of the visible pane. The default is to capture only the visible contents of the pane.</p> </dd> 
<dt><code>choose-client</code> [<code>-NryZ</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-K</code> <var>key-format</var>] [<code>-O</code> <var>sort-order</var>] [<code>-t</code> <var>target-pane</var>] [<var>template</var>]</dt> 
<dd>Put a pane into client mode, allowing a client to be selected interactively from a list. Each client is shown on one line. A shortcut key is shown on the left in brackets allowing for immediate choice, or the list may be navigated and an item chosen or otherwise manipulated using the keys below. <code>-Z</code> zooms the pane. <code>-y</code> disables any confirmation prompts. The following keys may be used in client mode: <table> <tr> <td><b>Key</b></td> <td><b>Function</b></td> </tr> <tr> <td><code>Enter</code></td> <td>Choose selected client</td> </tr> <tr> <td><code>Up</code></td> <td>Select previous client</td> </tr> <tr> <td><code>Down</code></td> <td>Select next client</td> </tr> <tr> <td><code>C-s</code></td> <td>Search by name</td> </tr> <tr> <td><code>n</code></td> <td>Repeat last search forwards</td> </tr> <tr> <td><code>N</code></td> <td>Repeat last search backwards</td> </tr> <tr> <td><code>t</code></td> <td>Toggle if client is tagged</td> </tr> <tr> <td><code>T</code></td> <td>Tag no clients</td> </tr> <tr> <td><code>C-t</code></td> <td>Tag all clients</td> </tr> <tr> <td><code>d</code></td> <td>Detach selected client</td> </tr> <tr> <td><code>D</code></td> <td>Detach tagged clients</td> </tr> <tr> <td><code>x</code></td> <td>Detach and HUP selected client</td> </tr> <tr> <td><code>X</code></td> <td>Detach and HUP tagged clients</td> </tr> <tr> <td><code>z</code></td> <td>Suspend selected client</td> </tr> <tr> <td><code>Z</code></td> <td>Suspend tagged clients</td> </tr> <tr> <td><code>f</code></td> <td>Enter a format to filter items</td> </tr> <tr> <td><code>O</code></td> <td>Change sort order</td> </tr> <tr> <td><code>r</code></td> <td>Reverse sort order</td> </tr> <tr> <td><code>v</code></td> <td>Toggle preview</td> </tr> <tr> <td><code>F1 or C-h</code></td> <td>Display help</td> </tr> <tr> <td><code>q</code></td> <td>Exit mode</td> </tr> </table> <p>After a client is chosen, ‘<code>%%</code>’ is replaced by the client name in <var>template</var> and the result executed as a command. If <var>template</var> is not given, &quot;detach-client -t '%%'&quot; is used.</p> <p><code>-O</code> specifies the initial sort order: one of ‘<code>name</code>’, ‘<code>size</code>’, ‘<code>creation</code>’ (time), or ‘<code>activity</code>’ (time). <code>-r</code> reverses the sort order. <code>-f</code> specifies an initial filter: the filter is a format - if it evaluates to zero, the item in the list is not shown, otherwise it is shown. If a filter would lead to an empty list, it is ignored. <code>-F</code> specifies the format for each item in the list and <code>-K</code> a format for each shortcut key; both are evaluated once for each line. <code>-N</code> starts without the preview or if given twice with the larger preview. This command works only if at least one client is attached.</p> </dd> 
<dt><code>choose-tree</code> [<code>-GNrswyZ</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-K</code> <var>key-format</var>] [<code>-O</code> <var>sort-order</var>] [<code>-t</code> <var>target-pane</var>] [<var>template</var>]</dt> 
<dd>Put a pane into tree mode, where a session, window or pane may be chosen interactively from a tree. Each session, window or pane is shown on one line. A shortcut key is shown on the left in brackets allowing for immediate choice, or the tree may be navigated and an item chosen or otherwise manipulated using the keys below. <code>-s</code> starts with sessions collapsed and <code>-w</code> with windows collapsed. <code>-Z</code> zooms the pane. <code>-y</code> disables any confirmation prompts. The following keys may be used in tree mode: <table> <tr> <td><b>Key</b></td> <td><b>Function</b></td> </tr> <tr> <td><code>Enter</code></td> <td>Choose selected item</td> </tr> <tr> <td><code>Up</code></td> <td>Select previous item</td> </tr> <tr> <td><code>Down</code></td> <td>Select next item</td> </tr> <tr> <td><code>S-Up</code></td> <td>Swap the current window with the previous one</td> </tr> <tr> <td><code>S-Down</code></td> <td>Swap the current window with the next one</td> </tr> <tr> <td><code>+</code></td> <td>Expand selected item</td> </tr> <tr> <td><code>-</code></td> <td>Collapse selected item</td> </tr> <tr> <td><code>M-+</code></td> <td>Expand all items</td> </tr> <tr> <td><code>M--</code></td> <td>Collapse all items</td> </tr> <tr> <td><code>x</code></td> <td>Kill selected item</td> </tr> <tr> <td><code>X</code></td> <td>Kill tagged items</td> </tr> <tr> <td><code>&lt;</code></td> <td>Scroll list of previews left</td> </tr> <tr> <td><code>&gt;</code></td> <td>Scroll list of previews right</td> </tr> <tr> <td><code>C-s</code></td> <td>Search by name</td> </tr> <tr> <td><code>m</code></td> <td>Set the marked pane</td> </tr> <tr> <td><code>M</code></td> <td>Clear the marked pane</td> </tr> <tr> <td><code>n</code></td> <td>Repeat last search forwards</td> </tr> <tr> <td><code>N</code></td> <td>Repeat last search backwards</td> </tr> <tr> <td><code>t</code></td> <td>Toggle if item is tagged</td> </tr> <tr> <td><code>T</code></td> <td>Tag no items</td> </tr> <tr> <td><code>C-t</code></td> <td>Tag all items</td> </tr> <tr> <td><code>:</code></td> <td>Run a command for each tagged item</td> </tr> <tr> <td><code>f</code></td> <td>Enter a format to filter items</td> </tr> <tr> <td><code>H</code></td> <td>Jump to the starting pane</td> </tr> <tr> <td><code>O</code></td> <td>Change sort order</td> </tr> <tr> <td><code>r</code></td> <td>Reverse sort order</td> </tr> <tr> <td><code>v</code></td> <td>Toggle preview</td> </tr> <tr> <td><code>F1 or C-h</code></td> <td>Display help</td> </tr> <tr> <td><code>q</code></td> <td>Exit mode</td> </tr> </table> <p>After a session, window or pane is chosen, the first instance of ‘<code>%%</code>’ and all instances of ‘<code>%1</code>’ are replaced by the target in <var>template</var> and the result executed as a command. If <var>template</var> is not given, &quot;switch-client -t '%%'&quot; is used.</p> <p><code>-O</code> specifies the initial sort order: one of ‘<code>index</code>’, ‘<code>name</code>’, ‘<code>activity</code>’ (time) or ‘<code>z</code>’. <code>-r</code> reverses the sort order. <code>-f</code> specifies an initial filter: the filter is a format - if it evaluates to zero, the item in the list is not shown, otherwise it is shown. If a filter would lead to an empty list, it is ignored. <code>-F</code> specifies the format for each item in the tree and <code>-K</code> a format for each shortcut key; both are evaluated once for each line. <code>-N</code> starts without the preview or if given twice with the larger preview. <code>-G</code> includes all sessions in any session groups in the tree rather than only the first. This command works only if at least one client is attached.</p> </dd> 
<dt><code>customize-mode</code> [<code>-NZ</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-t</code> <var>target-pane</var>] [<var>template</var>]</dt> 
<dd>Put a pane into customize mode, where options and key bindings may be browsed and modified from a list. Option values in the list are shown for the active pane in the current window. <code>-Z</code> zooms the pane. The following keys may be used in customize mode: <table> <tr> <td><b>Key</b></td> <td><b>Function</b></td> </tr> <tr> <td><code>Enter</code></td> <td>Set pane, window, session or global option value</td> </tr> <tr> <td><code>Up</code></td> <td>Select previous item</td> </tr> <tr> <td><code>Down</code></td> <td>Select next item</td> </tr> <tr> <td><code>+</code></td> <td>Expand selected item</td> </tr> <tr> <td><code>-</code></td> <td>Collapse selected item</td> </tr> <tr> <td><code>M-+</code></td> <td>Expand all items</td> </tr> <tr> <td><code>M--</code></td> <td>Collapse all items</td> </tr> <tr> <td><code>s</code></td> <td>Set option value or key attribute</td> </tr> <tr> <td><code>S</code></td> <td>Set global option value</td> </tr> <tr> <td><code>w</code></td> <td>Set window option value, if option is for pane and window</td> </tr> <tr> <td><code>d</code></td> <td>Set an option or key to the default</td> </tr> <tr> <td><code>D</code></td> <td>Set tagged options and tagged keys to the default</td> </tr> <tr> <td><code>u</code></td> <td>Unset an option (set to default value if global) or unbind a key</td> </tr> <tr> <td><code>U</code></td> <td>Unset tagged options and unbind tagged keys</td> </tr> <tr> <td><code>C-s</code></td> <td>Search by name</td> </tr> <tr> <td><code>n</code></td> <td>Repeat last search forwards</td> </tr> <tr> <td><code>N</code></td> <td>Repeat last search backwards</td> </tr> <tr> <td><code>t</code></td> <td>Toggle if item is tagged</td> </tr> <tr> <td><code>T</code></td> <td>Tag no items</td> </tr> <tr> <td><code>C-t</code></td> <td>Tag all items</td> </tr> <tr> <td><code>f</code></td> <td>Enter a format to filter items</td> </tr> <tr> <td><code>v</code></td> <td>Toggle option information</td> </tr> <tr> <td><code>F1 or C-h</code></td> <td>Display help</td> </tr> <tr> <td><code>q</code></td> <td>Exit mode</td> </tr> </table> <p><code>-f</code> specifies an initial filter: the filter is a format - if it evaluates to zero, the item in the list is not shown, otherwise it is shown. If a filter would lead to an empty list, it is ignored. <code>-F</code> specifies the format for each item in the tree. <code>-N</code> starts without the option information. This command works only if at least one client is attached.</p> </dd> 
<dt><code>display-panes</code> [<code>-bN</code>] [<code>-d</code> <var>duration</var>] [<code>-t</code> <var>target-client</var>] [<var>template</var>]</dt> 
<dd> <p>(alias: <code>displayp</code>)</p> Display a visible indicator of each pane shown by <var>target-client</var>. See the <code>display-panes-colour</code> and <code>display-panes-active-colour</code> session options. The indicator is closed when a key is pressed (unless <code>-N</code> is given) or <var>duration</var> milliseconds have passed. If <code>-d</code> is not given, <code>display-panes-time</code> is used. A duration of zero means the indicator stays until a key is pressed. While the indicator is on screen, a pane may be chosen with the ‘<code>0</code>’ to ‘<code>9</code>’ keys, which will cause <var>template</var> to be executed as a command with ‘<code>%%</code>’ substituted by the pane ID. The default <var>template</var> is &quot;select-pane -t '%%'&quot;. With <code>-b</code>, other commands are not blocked from running until the indicator is closed.</dd> 
<dt><code>find-window</code> [<code>-iCNrTZ</code>] [<code>-t</code> <var>target-pane</var>] <var>match-string</var></dt> 
<dd> <p>(alias: <code>findw</code>)</p> Search for a <a href="/docs/linux/man/7-glob/">glob</a>(7) pattern or, with <code>-r</code>, regular expression <var>match-string</var> in window names, titles, and visible content (but not history). The flags control matching behavior: <code>-C</code> matches only visible window contents, <code>-N</code> matches only the window name and <code>-T</code> matches only the window title. <code>-i</code> makes the search ignore case. The default is <code>-CNT</code>. <code>-Z</code> zooms the pane. <p>This command works only if at least one client is attached.</p> </dd> 
<dt><code>join-pane</code> [<code>-bdfhv</code>] [<code>-l</code> <var>size</var>] [<code>-s</code> <var>src-pane</var>] [<code>-t</code> <var>dst-pane</var>]</dt> 
<dd> <p>(alias: <code>joinp</code>)</p> Like <code>split-window</code>, but instead of splitting <var>dst-pane</var> and creating a new pane, split it and move <var>src-pane</var> into the space. This can be used to reverse <code>break-pane</code>. The <code>-b</code> option causes <var>src-pane</var> to be joined to left of or above <var>dst-pane</var>. <p>If <code>-s</code> is omitted and a marked pane is present (see <code>select-pane</code> <code>-m</code>), the marked pane is used rather than the current pane.</p> </dd> 
<dt><code>kill-pane</code> [<code>-a</code>] [<code>-t</code> <var>target-pane</var>]</dt> 
<dd> <p>(alias: <code>killp</code>)</p> Destroy the given pane. If no panes remain in the containing window, it is also destroyed. The <code>-a</code> option kills all but the pane given with <code>-t</code>.</dd> 
<dt><code>kill-window</code> [<code>-a</code>] [<code>-t</code> <var>target-window</var>]</dt> 
<dd> <p>(alias: <code>killw</code>)</p> Kill the current window or the window at <var>target-window</var>, removing it from any sessions to which it is linked. The <code>-a</code> option kills all but the window given with <code>-t</code>.</dd> 
<dt><code>last-pane</code> [<code>-deZ</code>] [<code>-t</code> <var>target-window</var>]</dt> 
<dd> <p>(alias: <code>lastp</code>)</p> Select the last (previously selected) pane. <code>-Z</code> keeps the window zoomed if it was zoomed. <code>-e</code> enables or <code>-d</code> disables input to the pane.</dd> 
<dt><code>last-window</code> [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>last</code>)</p> Select the last (previously selected) window. If no <var>target-session</var> is specified, select the last window of the current session.</dd> 
<dt><code>link-window</code> [<code>-abdk</code>] [<code>-s</code> <var>src-window</var>] [<code>-t</code> <var>dst-window</var>]</dt> 
<dd> <p>(alias: <code>linkw</code>)</p> Link the window at <var>src-window</var> to the specified <var>dst-window</var>. If <var>dst-window</var> is specified and no such window exists, the <var>src-window</var> is linked there. With <code>-a</code> or <code>-b</code> the window is moved to the next index after or before <var>dst-window</var> (existing windows are moved if necessary). If <code>-k</code> is given and <var>dst-window</var> exists, it is killed, otherwise an error is generated. If <code>-d</code> is given, the newly linked window is not selected.</dd> 
<dt><code>list-panes</code> [<code>-ars</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-O</code> <var>sort-order</var>] [<code>-t</code> <var>target</var>]</dt> 
<dd> <p>(alias: <code>lsp</code>)</p> If <code>-a</code> is given, <var>target</var> is ignored and all panes on the server are listed. If <code>-s</code> is given, <var>target</var> is a session (or the current session). If neither is given, <var>target</var> is a window (or the current window). <code>-F</code> specifies the format of each line and <code>-f</code> a filter. Only panes for which the filter is true are shown. See the FORMATS section. <code>-O</code> specifies the sort order: one of ‘<code>name</code>’ (title), ‘<code>index</code>’, ‘<code>size</code>’ (area), ‘<code>creation</code>’ (time), or ‘<code>activity</code>’ (time). <code>-r</code> reverses the sort order.</dd> 
<dt><code>list-windows</code> [<code>-ar</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-O</code> <var>sort-order</var>] [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>lsw</code>)</p> If <code>-a</code> is given, list all windows on the server. Otherwise, list windows in the current session or in <var>target-session</var>. <code>-F</code> specifies the format of each line and <code>-f</code> a filter. Only windows for which the filter is true are shown. See the FORMATS section. <code>-O</code> specifies the sort order: one of ‘<code>index</code>’, ‘<code>name</code>’, ‘<code>size</code>’ (area), ‘<code>creation</code>’ (time), or ‘<code>activity</code>’ (time). <code>-r</code> reverses the sort order.</dd> 
<dt><code>move-pane</code> [<code>-bdfhv</code>] [<code>-l</code> <var>size</var>] [<code>-s</code> <var>src-pane</var>] [<code>-t</code> <var>dst-pane</var>]</dt> 
<dd> <p>(alias: <code>movep</code>)</p> Does the same as <code>join-pane</code>.</dd> 
<dt><code>move-window</code> [<code>-abrdk</code>] [<code>-s</code> <var>src-window</var>] [<code>-t</code> <var>dst-window</var>]</dt> 
<dd> <p>(alias: <code>movew</code>)</p> This is similar to <code>link-window</code>, except the window at <var>src-window</var> is moved to <var>dst-window</var>. With <code>-r</code>, all windows in the session are renumbered in sequential order, respecting the <code>base-index</code> option.</dd> 
<dt><code>new-window</code> [<code>-abdkPS</code>] [<code>-c</code> <var>start-directory</var>] [<code>-e</code> <var>environment</var>] [<code>-F</code> <var>format</var>] [<code>-n</code> <var>window-name</var>] [<code>-t</code> <var>target-window</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>neww</code>)</p> Create a new window. With <code>-a</code> or <code>-b</code>, the new window is inserted at the next index after or before the specified <var>target-window</var>, moving windows up if necessary; otherwise <var>target-window</var> is the new window location. <p>If <code>-d</code> is given, the session does not make the new window the current window. <var>target-window</var> represents the window to be created; if the target already exists an error is shown, unless the <code>-k</code> flag is used, in which case it is destroyed. If <code>-S</code> is given and a window named <var>window-name</var> already exists, it is selected (unless <code>-d</code> is also given in which case the command does nothing).</p> <p><var>shell-command</var> is the command to execute. If <var>shell-command</var> is not specified, the value of the <code>default-command</code> option is used. <code>-c</code> specifies the working directory in which the new window is created.</p> <p>When the shell command completes, the window closes. See the <code>remain-on-exit</code> option to change this behaviour.</p> <p><code>-e</code> takes the form ‘<code>VARIABLE=value</code>’ and sets an environment variable for the newly created window; it may be specified multiple times.</p> <p>The <code>TERM</code> environment variable must be set to ‘<code>screen</code>’ or ‘<code>tmux</code>’ for all programs running <i>inside</i> <code>tmux</code>. New windows will automatically have ‘<code>TERM=screen</code>’ added to their environment, but care must be taken not to reset this in shell startup files or by the <code>-e</code> option.</p> <p>The <code>-P</code> option prints information about the new window after it has been created. By default, it uses the format ‘<code>#{session_name}:#{window_index}</code>’ but a different format may be specified with <code>-F</code>.</p> </dd> 
<dt><code>new-pane</code> [<code>-bdefhIkPvZ</code>] [<code>-c</code> <var>start-directory</var>] [<code>-e</code> <var>environment</var>] [<code>-F</code> <var>format</var>] [<code>-l</code> <var>size</var>] [<code>-m</code> <var>message</var>] [<code>-p</code> <var>percentage</var>] [<code>-R</code> <var>inactive-border-style</var>] [<code>-s</code> <var>style</var>] [<code>-S</code> <var>active-border-style</var>] [<code>-t</code> <var>target-pane</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>newp</code>)</p> Create a new pane. The new pane is created by splitting <var>target-pane</var>. If <code>-d</code> is given, the session does not make the new pane the current pane. <code>-Z</code> zooms if the window is not zoomed, or keeps it zoomed if already zoomed. <code>-s</code> sets the style for the pane content. <code>-S</code> sets the border style when the pane is active and <code>-R</code> sets the border style when the pane is inactive (see STYLES). <p><code>-h</code> does a horizontal split and <code>-v</code> a vertical split; if neither is specified, <code>-v</code> is assumed. The <code>-l</code> option specifies the size of the new pane in lines (for vertical split) or in columns (for horizontal split); <var>size</var> may be followed by ‘<code>%</code>’ to specify a percentage of the available space. <code>-p</code> is a shorthand option for this. The <code>-b</code> option causes the new pane to be created to the left of or above <var>target-pane</var>. The <code>-f</code> option creates a new pane spanning the full window height (with <code>-h</code>) or full window width (with <code>-v</code>), instead of splitting the active pane.</p> <p><code>-k</code> keeps the pane open after the optional <var>shell-command</var> exits and waits for a key to be pressed before closing it. The message shown is controlled by the <code>remain-on-exit-format</code> option. <code>-m</code> <var>message</var> is equivalent to <code>-k</code> but also sets the <code>remain-on-exit-format</code> option for this pane to <var>message</var>.</p> <p><code>-E</code>, or an empty <var>shell-command</var>, ('') will create an empty pane with no command running in it; <code>display-message</code> <code>-I</code> can write to an empty pane. The <code>-I</code> flag will create an empty pane and forward any output from stdin to it. For example:</p> <pre>$ make 2&gt;&amp;1|tmux splitw -dI &amp;</pre> <p>All other options have the same meaning as for the <code>new-window</code> command.</p> </dd> 
<dt><code>next-layout</code> [<code>-t</code> <var>target-window</var>]</dt> 
<dd> <p>(alias: <code>nextl</code>)</p> Move a window to the next layout and rearrange the panes to fit.</dd> 
<dt><code>next-window</code> [<code>-a</code>] [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>next</code>)</p> Move to the next window in the session. If <code>-a</code> is used, move to the next window with an alert.</dd> 
<dt><code>pipe-pane</code> [<code>-IOo</code>] [<code>-t</code> <var>target-pane</var>] [<var>shell-command</var>]</dt> 
<dd> <p>(alias: <code>pipep</code>)</p> Pipe output sent by the program in <var>target-pane</var> to a shell command or vice versa. A pane may only be connected to one command at a time, any existing pipe is closed before <var>shell-command</var> is executed. The <var>shell-command</var> string may contain the special character sequences supported by the <code>status-left</code> option. If no <var>shell-command</var> is given, the current pipe (if any) is closed. <p><code>-I</code> and <code>-O</code> specify which of the <var>shell-command</var> output streams are connected to the pane: with <code>-I</code> stdout is connected (so anything <var>shell-command</var> prints is written to the pane as if it were typed); with <code>-O</code> stdin is connected (so any output in the pane is piped to <var>shell-command</var>). Both may be used together and if neither are specified, <code>-O</code> is used.</p> <p>The <code>-o</code> option only opens a new pipe if no previous pipe exists, allowing a pipe to be toggled with a single key, for example:</p> <pre>bind-key C-p pipe-pane -o 'cat &gt;&gt;~/output.#I-#P'</pre> </dd> 
<dt><code>previous-layout</code> [<code>-t</code> <var>target-window</var>]</dt> 
<dd> <p>(alias: <code>prevl</code>)</p> Move to the previous layout in the session.</dd> 
<dt><code>previous-window</code> [<code>-a</code>] [<code>-t</code> <var>target-session</var>]</dt> 
<dd> <p>(alias: <code>prev</code>)</p> Move to the previous window in the session. With <code>-a</code>, move to the previous window with an alert.</dd> 
<dt><code>rename-window</code> [<code>-t</code> <var>target-window</var>] <var>new-name</var></dt> 
<dd> <p>(alias: <code>renamew</code>)</p> Rename the current window, or the window at <var>target-window</var> if specified, to <var>new-name</var>.</dd> 
<dt><code>resize-pane</code> [<code>-DLMRTUZ</code>] [<code>-t</code> <var>target-pane</var>] [<code>-x</code> <var>width</var>] [<code>-y</code> <var>height</var>] [<var>adjustment</var>]</dt> 
<dd> <p>(alias: <code>resizep</code>)</p> Resize a pane, up, down, left or right by <var>adjustment</var> with <code>-U</code>, <code>-D</code>, <code>-L</code> or <code>-R</code>, or to an absolute size with <code>-x</code> or <code>-y</code>. The <var>adjustment</var> is given in lines or columns (the default is 1); <code>-x</code> and <code>-y</code> may be a given as a number of lines or columns or followed by ‘<code>%</code>’ for a percentage of the window size (for example ‘<code>-x 10%</code>’). With <code>-Z</code>, the active pane is toggled between zoomed (occupying the whole of the window) and unzoomed (its normal position in the layout). <p><code>-M</code> begins mouse resizing (only valid if bound to a mouse key binding, see MOUSE SUPPORT).</p> <p><code>-T</code> trims all lines below the current cursor position and moves lines out of the history to replace them.</p> </dd> 
<dt><code>resize-window</code> [<code>-aADLRU</code>] [<code>-t</code> <var>target-window</var>] [<code>-x</code> <var>width</var>] [<code>-y</code> <var>height</var>] [<var>adjustment</var>]</dt> 
<dd> <p>(alias: <code>resizew</code>)</p> Resize a window, up, down, left or right by <var>adjustment</var> with <code>-U</code>, <code>-D</code>, <code>-L</code> or <code>-R</code>, or to an absolute size with <code>-x</code> or <code>-y</code>. The <var>adjustment</var> is given in lines or cells (the default is 1). <code>-A</code> sets the size of the largest session containing the window; <code>-a</code> the size of the smallest. This command will automatically set <code>window-size</code> to manual in the window options.</dd> 
<dt><code>respawn-pane</code> [<code>-k</code>] [<code>-c</code> <var>start-directory</var>] [<code>-e</code> <var>environment</var>] [<code>-t</code> <var>target-pane</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>respawnp</code>)</p> Reactivate a pane in which the command has exited (see the <code>remain-on-exit</code> window option). If <var>shell-command</var> is not given, the command used when the pane was created or last respawned is executed. The pane must be already inactive, unless <code>-k</code> is given, in which case any existing command is killed. <code>-c</code> specifies a new working directory for the pane. The <code>-e</code> option has the same meaning as for the <code>new-window</code> command.</dd> 
<dt><code>respawn-window</code> [<code>-k</code>] [<code>-c</code> <var>start-directory</var>] [<code>-e</code> <var>environment</var>] [<code>-t</code> <var>target-window</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>respawnw</code>)</p> Reactivate a window in which the command has exited (see the <code>remain-on-exit</code> window option). If <var>shell-command</var> is not given, the command used when the window was created or last respawned is executed. The window must be already inactive, unless <code>-k</code> is given, in which case any existing command is killed. <code>-c</code> specifies a new working directory for the window. The <code>-e</code> option has the same meaning as for the <code>new-window</code> command.</dd> 
<dt><code>rotate-window</code> [<code>-DUZ</code>] [<code>-t</code> <var>target-window</var>]</dt> 
<dd> <p>(alias: <code>rotatew</code>)</p> Rotate the positions of the panes within a window, either upward (numerically lower) with <code>-U</code> or downward (numerically higher). <code>-Z</code> keeps the window zoomed if it was zoomed.</dd> 
<dt><code>select-layout</code> [<code>-Enop</code>] [<code>-t</code> <var>target-pane</var>] [<var>layout-name</var>]</dt> 
<dd> <p>(alias: <code>selectl</code>)</p> Choose a specific layout for a window. If <var>layout-name</var> is not given, the last preset layout used (if any) is reapplied. <code>-n</code> and <code>-p</code> are equivalent to the <code>next-layout</code> and <code>previous-layout</code> commands. <code>-o</code> applies the last set layout if possible (undoes the most recent layout change). <code>-E</code> spreads the current pane and any panes next to it out evenly.</dd> 
<dt><code>select-pane</code> [<code>-DdeLlMmRUZ</code>] [<code>-T</code> <var>title</var>] [<code>-t</code> <var>target-pane</var>]</dt> 
<dd> <p>(alias: <code>selectp</code>)</p> Make pane <var>target-pane</var> the active pane in its window. If one of <code>-D</code>, <code>-L</code>, <code>-R</code>, or <code>-U</code> is used, respectively the pane below, to the left, to the right, or above the target pane is used. <code>-Z</code> keeps the window zoomed if it was zoomed. <code>-l</code> is the same as using the <code>last-pane</code> command. <code>-e</code> enables or <code>-d</code> disables input to the pane. <code>-T</code> sets the pane title. <p><code>-m</code> and <code>-M</code> are used to set and clear the <i>marked pane</i>. There is one marked pane at a time, setting a new marked pane clears the last. The marked pane is the default target for <code>-s</code> to <code>join-pane</code>, <code>move-pane</code>, <code>swap-pane</code> and <code>swap-window</code>.</p> </dd> 
<dt><code>select-window</code> [<code>-lnpT</code>] [<code>-t</code> <var>target-window</var>]</dt> 
<dd> <p>(alias: <code>selectw</code>)</p> Select the window at <var>target-window</var>. <code>-l</code>, <code>-n</code> and <code>-p</code> are equivalent to the <code>last-window</code>, <code>next-window</code> and <code>previous-window</code> commands. If <code>-T</code> is given and the selected window is already the current window, the command behaves like <code>last-window</code>.</dd> 
<dt><code>split-window</code> [<code>-bdefhIkPvZ</code>] [<code>-c</code> <var>start-directory</var>] [<code>-e</code> <var>environment</var>] [<code>-F</code> <var>format</var>] [<code>-l</code> <var>size</var>] [<code>-m</code> <var>message</var>] [<code>-p</code> <var>percentage</var>] [<code>-R</code> <var>inactive-border-style</var>] [<code>-s</code> <var>style</var>] [<code>-S</code> <var>active-border-style</var>] [<code>-t</code> <var>target-pane</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>splitw</code>)</p> Creates a new pane by splitting <var>target-pane</var>. Shares behavior with <code>new-pane</code>. <p>See <code>new-pane</code> for more details.</p> </dd> 
<dt><code>swap-pane</code> [<code>-dDUZ</code>] [<code>-s</code> <var>src-pane</var>] [<code>-t</code> <var>dst-pane</var>]</dt> 
<dd> <p>(alias: <code>swapp</code>)</p> Swap two panes. If <code>-U</code> is used and no source pane is specified with <code>-s</code>, <var>dst-pane</var> is swapped with the previous pane (before it numerically); <code>-D</code> swaps with the next pane (after it numerically). <code>-d</code> instructs <code>tmux</code> not to change the active pane and <code>-Z</code> keeps the window zoomed if it was zoomed. <p>If <code>-s</code> is omitted and a marked pane is present (see <code>select-pane</code> <code>-m</code>), the marked pane is used rather than the current pane.</p> </dd> 
<dt><code>swap-window</code> [<code>-d</code>] [<code>-s</code> <var>src-window</var>] [<code>-t</code> <var>dst-window</var>]</dt> 
<dd> <p>(alias: <code>swapw</code>)</p> This is similar to <code>link-window</code>, except the source and destination windows are swapped. It is an error if no window exists at <var>src-window</var>. If <code>-d</code> is given, the new window does not become the current window. <p>If <code>-s</code> is omitted and a marked pane is present (see <code>select-pane</code> <code>-m</code>), the window containing the marked pane is used rather than the current window.</p> </dd> 
<dt><code>unlink-window</code> [<code>-k</code>] [<code>-t</code> <var>target-window</var>]</dt> 
<dd> <p>(alias: <code>unlinkw</code>)</p> Unlink <var>target-window</var>. Unless <code>-k</code> is given, a window may be unlinked only if it is linked to multiple sessions - windows may not be linked to no sessions; if <code>-k</code> is specified and the window is linked to only one session, it is unlinked and destroyed.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p><code>tmux</code> allows a command to be bound to most keys, with or without a prefix key. When specifying keys, most represent themselves (for example ‘<code>A</code>’ to ‘<code>Z</code>’). Ctrl keys may be prefixed with ‘<code>C-</code>’ or ‘<code>^</code>’, Shift keys with ‘<code>S-</code>’ and Alt (meta) with ‘<code>M-</code>’. In addition, the following special key names are accepted: <i>Up</i>, <i>Down</i>, <i>Left</i>, <i>Right</i>, <i>BSpace</i>, <i>BTab</i>, <i>DC</i> (Delete), <i>End</i>, <i>Enter</i>, <i>Escape</i>, <i>F1</i> to <i>F12</i>, <i>Home</i>, <i>IC</i> (Insert), <i>NPage/PageDown/PgDn</i>, <i>PPage/PageUp/PgUp</i>, <i>Space</i>, and <i>Tab</i>. Note that to bind the ‘<code>&quot;</code>’ or ‘<code>'</code>’ keys, quotation marks are necessary, for example:</p> <pre>bind-key '&quot;' split-window
bind-key &quot;'&quot; new-window</pre> <p>A command bound to the <i>Any</i> key will execute for all keys which do not have a more specific binding.</p>
<p>Commands related to key bindings are as follows:</p>
<dl> 
<dt><code>bind-key</code> [<code>-nr</code>] [<code>-N</code> <var>note</var>] [<code>-T</code> <var>key-table</var>] <var>key</var> [<var>command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>bind</code>)</p> Bind key <var>key</var> to <var>command</var>. Keys are bound in a key table. By default (without -T), the key is bound in the <i>prefix</i> key table. This table is used for keys pressed after the prefix key (for example, by default ‘<code>c</code>’ is bound to <code>new-window</code> in the <i>prefix</i> table, so ‘<code>C-b c</code>’ creates a new window). The <i>root</i> table is used for keys pressed without the prefix key: binding ‘<code>c</code>’ to <code>new-window</code> in the <i>root</i> table (not recommended) means a plain ‘<code>c</code>’ will create a new window. <code>-n</code> is an alias for <code>-T</code> <var>root</var>. Keys may also be bound in custom key tables and the <code>switch-client</code> <code>-T</code> command used to switch to them from a key binding. The <code>-r</code> flag indicates this key may repeat, see the <code>initial-repeat-time</code> and <code>repeat-time</code> options. <code>-N</code> attaches a note to the key (shown with <code>list-keys</code> <code>-N</code>), which can be cleared by passing an empty string. The <code>-r</code> and <code>-N</code> flags can be used without <var>command</var> to alter an existing binding. <p>To view the default bindings and possible commands, see the <code>list-keys</code> command.</p> </dd> 
<dt><code>list-keys</code> [<code>-1aNr</code>] [<code>-F</code> <var>format</var>] [<code>-O</code> <var>sort-order</var>] [<code>-P</code> <var>prefix-string</var>] [<code>-T</code> <var>key-table</var>] [<var>key</var>]</dt> 
<dd> <p>(alias: <code>lsk</code>)</p> List key bindings. <code>-F</code> specifies the format of each line. See the FORMATS section. <code>-T</code> specifies a <var>key-table</var> to list from. <code>-1</code> lists only the first matching key. <code>-O</code> specifies the sort order: one of ‘<code>key</code>’, ‘<code>modifier</code>’, ‘<code>name</code>’ (table name). <code>-r</code> reverses the sort order. <p>If no <var>format</var> is given, there are two forms: the default lists keys as <code>bind-key</code> commands; <code>-N</code> lists only keys with attached notes and shows only the key and note for each key.</p> <p>With the default form, all key tables are listed unless specified otherwise.</p> <p>With the <code>-N</code> form, only keys in the <i>root</i> and <i>prefix</i> key tables are listed by default; <code>-T</code> also lists only keys in <var>key-table</var>. <code>-P</code> specifies a prefix to print before each key. <code>-a</code> lists the command for keys that do not have a note rather than skipping them.</p> </dd> 
<dt><code>send-keys</code> [<code>-FHKlMRX</code>] [<code>-c</code> <var>target-client</var>] [<code>-N</code> <var>repeat-count</var>] [<code>-t</code> <var>target-pane</var>] [<var>key ...</var>]</dt> 
<dd> <p>(alias: <code>send</code>)</p> Send a key or keys to a window or client. Each argument <var>key</var> is the name of the key (such as ‘<code>C-a</code>’ or ‘<code>NPage</code>’) to send; if the string is not recognised as a key, it is sent as a series of characters. If <code>-K</code> is given, keys are sent to <var>target-client</var>, so they are looked up in the client's key table, rather than to <var>target-pane</var>. All arguments are sent sequentially from first to last. If no keys are given and the command is bound to a key, then that key is used. <p>The <code>-l</code> flag disables key name lookup and processes the keys as literal UTF-8 characters. The <code>-H</code> flag expects each key to be a hexadecimal number for an ASCII character.</p> <p>The <code>-R</code> flag causes the terminal state to be reset.</p> <p><code>-M</code> passes through a mouse event (only valid if bound to a mouse key binding, see MOUSE SUPPORT).</p> <p><code>-X</code> is used to send a command into copy mode - see the WINDOWS AND PANES section. <code>-N</code> specifies a repeat count and <code>-F</code> expands formats in arguments where appropriate.</p> </dd> 
<dt><code>send-prefix</code> [<code>-2</code>] [<code>-t</code> <var>target-pane</var>]</dt> 
<dd>Send the prefix key, or with <code>-2</code> the secondary prefix key, to a window as if it was pressed.</dd> 
<dt><code>unbind-key</code> [<code>-anq</code>] [<code>-T</code> <var>key-table</var>] <var>key</var></dt> 
<dd> <p>(alias: <code>unbind</code>)</p> Unbind the command bound to <var>key</var>. <code>-n</code> and <code>-T</code> are the same as for <code>bind-key</code>. If <code>-a</code> is present, all key bindings are removed. The <code>-q</code> option prevents errors being returned.</dd>
</dl> <h2>OPTIONS</h2>
<p>The appearance and behaviour of <code>tmux</code> may be modified by changing the value of various options. Each option belongs to one or multiple scopes (<i>server</i>, <i>session</i>, <i>window</i>, and <i>pane</i>) and has a type (<i>string</i>, <i>number</i>, <i>key</i>, <i>colour</i>, <i>flag</i>, <i>choice</i>, or <i>command</i>). Values of <i>flag</i>-type options may be one of: <code>1</code>, <code>on</code>, <code>yes</code>, <code>0</code>, <code>off</code>, or <code>no</code>; for possible <i>choice</i> values, see the respective option; for <i>key</i> options, the KEY BINDINGS section; and for <i>colour</i> options, the STYLES section.</p>
<p>The <code>tmux</code> server has a set of global server options which do not apply to any particular window or session or pane. These are altered with the <code>set-option</code> <code>-s</code> command, or displayed with the <code>show-options</code> <code>-s</code> command.</p>
<p>In addition, each individual session may have a set of session options, and there is a separate set of global session options. Sessions which do not have a particular option configured inherit the value from the global session options. Session options are set or unset with the <code>set-option</code> command and may be listed with the <code>show-options</code> command. The available server and session options are listed under the <code>set-option</code> command.</p>
<p>Similarly, a set of window options is attached to each window and a set of pane options to each pane. Pane options inherit from window options. This means any pane option may be set as a window option to apply the option to all panes in the window without the option set, for example these commands will set the background colour to red for all panes except pane 0:</p> <pre>set -w window-style bg=red
set -pt:.0 window-style bg=blue</pre> <p>There is also a set of global window options from which any unset window or pane options are inherited. Window and pane options are altered with <code>set-option</code> <code>-w</code> and <code>-p</code> commands and displayed with <code>show-option</code> <code>-w</code> and <code>-p</code>.</p>
<p><code>tmux</code> also supports user options which are prefixed with a ‘<code>@</code>’. User options may have any name, so long as they are prefixed with ‘<code>@</code>’, and be set to any string. For example:</p> <pre>$ tmux set -wq @foo &quot;abc123&quot;
$ tmux show -wv @foo
abc123</pre> <p>Options are managed with these commands:</p>
<dl> 
<dt><code>set-option</code> [<code>-aFgopqsuUw</code>] [<code>-t</code> <var>target-pane</var>] <var>option</var> [<var>value</var>]</dt> 
<dd> <p>(alias: <code>set</code>)</p> Set a pane option with <code>-p</code>, a window option with <code>-w</code>, a server option with <code>-s</code>, otherwise a session option. If the option is not a user option, <code>-w</code> or <code>-s</code> may be unnecessary - <code>tmux</code> will infer the scope from the option name, assuming <code>-w</code> for pane options. If <code>-g</code> is given, the global session or window option is set. <p><code>-F</code> expands formats in the option value. The <code>-u</code> flag unsets an option, so a session inherits the option from the global options (or with <code>-g</code>, restores a global option to the default). <code>-U</code> unsets an option (like <code>-u</code>) but if the option is a pane option also unsets the option on any panes in the window. <var>value</var> depends on the option and its type and can be omitted for flag and choice options to toggle its value (choice options toggle between the first two choices).</p> <p>The <code>-o</code> flag prevents setting an option that is already set and the <code>-q</code> flag suppresses errors about unknown or ambiguous options.</p> <p>With <code>-a</code>, and if the option expects a string or a style, <var>value</var> is appended to the existing setting. For example:</p> <pre>set -g status-left &quot;foo&quot;
set -ag status-left &quot;bar&quot;</pre> <p>Will result in ‘<code>foobar</code>’. And:</p> <pre>set -g status-style &quot;bg=red&quot;
set -ag status-style &quot;fg=blue&quot;</pre> <p>Will result in a red background <i>and</i> blue foreground. Without <code>-a</code>, the result would be the default background and a blue foreground.</p> </dd> 
<dt><code>show-options</code> [<code>-AgHpqsvw</code>] [<code>-t</code> <var>target-pane</var>] [<var>option</var>]</dt> 
<dd> <p>(alias: <code>show</code>)</p> Show the pane options (or a single option if <var>option</var> is provided) with <code>-p</code>, the window options with <code>-w</code>, the server options with <code>-s</code>, otherwise the session options. If the option is not a user option, <code>-w</code> or <code>-s</code> may be unnecessary - <code>tmux</code> will infer the scope from the option name, assuming <code>-w</code> for pane options. Global session or window options are listed if <code>-g</code> is used. <code>-v</code> shows only the option value, not the name. If <code>-q</code> is set, no error will be returned if <var>option</var> is unset. <code>-H</code> includes hooks (omitted by default). <code>-A</code> includes options inherited from a parent set of options, such options are marked with an asterisk.</dd>
</dl>
<p>Available server options are:</p>
<dl> 
<dt><code>backspace</code> <var>key</var></dt> 
<dd>Set the key sent by <code>tmux</code> for backspace.</dd> 
<dt><code>buffer-limit</code> <var>number</var></dt> 
<dd>Set the number of buffers; as new buffers are added to the top of the stack, old ones are removed from the bottom if necessary to maintain this maximum length.</dd> 
<dt><code>command-alias[]</code> <var>name=value</var></dt> 
<dd>This is an array of custom aliases for commands. If an unknown command matches <var>name</var>, it is replaced with <var>value</var>. For example, after:  <p><code>set -s command-alias[100] zoom='resize-pane -Z'</code></p> <p>Using:</p>  <p><code>zoom -t:.1</code></p> <p>Is equivalent to:</p>  <p><code>resize-pane -Z -t:.1</code></p> <p>Note that aliases are expanded when a command is parsed rather than when it is executed, so binding an alias with <code>bind-key</code> will bind the expanded form.</p> </dd> 
<dt><code>codepoint-widths[]</code> <var>string</var></dt> 
<dd>An array option allowing widths of Unicode codepoints to be overridden. Note the new width applies to all clients. Each entry is of the form <i>codepoint=width</i>, where codepoint may be a UTF-8 character, an identifier of the form ‘<code>U+number</code>’ where the number is a hexadecimal number, or a range of the form ‘<code>U+number-U+number</code>’.</dd> 
<dt><code>copy-command</code> <var>shell-command</var></dt> 
<dd>Give the command to pipe to if the <code>copy-pipe</code> copy mode command is used without arguments.</dd> 
<dt><code>default-client-command</code> <var>command</var></dt> 
<dd>Set the default command to run when tmux is called without a command. The default is <code>new-session</code>.</dd> 
<dt><code>default-terminal</code> <var>terminal</var></dt> 
<dd>Set the default terminal for new windows created in this session - the default value of the <code>TERM</code> environment variable. For <code>tmux</code> to work correctly, this <i>must</i> be set to ‘<code>screen</code>’, ‘<code>tmux</code>’ or a derivative of them.</dd> 
<dt><code>escape-time</code> <var>time</var></dt> 
<dd>Set the time in milliseconds for which <code>tmux</code> waits after an escape is input to determine if it is part of a function or meta key sequences.</dd> 
<dt><code>editor</code> <var>shell-command</var></dt> 
<dd>Set the command used when <code>tmux</code> runs an editor.</dd> 
<dt><code>exit-empty</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>If enabled (the default), the server will exit when there are no active sessions.</dd> 
<dt><code>exit-unattached</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>If enabled, the server will exit when there are no attached clients.</dd> 
<dt><code>extended-keys</code> [<code>on</code> | <code>off</code> | <code>always</code>]</dt> 
<dd>Controls how modified keys (keys pressed together with Control, Meta, or Shift) are reported. This is the equivalent of the <code>modifyOtherKeys</code> <a href="/docs/linux/man/1-xterm/">xterm</a>(1) resource. <p>When set to <code>on</code>, the program inside the pane can request one of two modes: mode 1 which changes the sequence for only keys which lack an existing well-known representation; or mode 2 which changes the sequence for all keys. When set to <code>always</code>, modes 1 and 2 can still be requested by applications, but mode 1 will be forced instead of the standard mode. When set to <code>off</code>, this feature is disabled and only standard keys are reported.</p> <p><code>tmux</code> will always request extended keys itself if the terminal supports them. See also the <code>extkeys</code> feature for the <code>terminal-features</code> option, the <code>extended-keys-format</code> option and the <code>pane_key_mode</code> variable.</p> </dd> 
<dt><code>extended-keys-format</code> [<code>csi-u</code> | <code>xterm</code>]</dt> 
<dd>Selects one of the two possible formats for reporting modified keys to applications. This is the equivalent of the <code>formatOtherKeys</code> <a href="/docs/linux/man/1-xterm/">xterm</a>(1) resource. For example, C-S-a will be reported as ‘<code>^[[27;6;65~</code>’ when set to <code>xterm</code>, and as ‘<code>^[[65;6u</code>’ when set to <code>csi-u</code>.</dd> 
<dt><code>focus-events</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>When enabled, focus events are requested from the terminal if supported and passed through to applications running in <code>tmux</code>. Attached clients should be detached and attached again after changing this option.</dd> 
<dt><code>focus-follows-mouse</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>When enabled and <code>mouse</code> is on, moving the mouse into a pane selects it.</dd> 
<dt><code>get-clipboard</code> [<code>both</code> | <code>request</code> | <code>buffer</code> | <code>off</code>]</dt> 
<dd>Controls the behaviour when an application requests the clipboard from <code>tmux</code>. <p>If <code>off</code>, the request is ignored; if <code>buffer</code>, <code>tmux</code> responds with the newest paste buffer; <code>request</code> causes <code>tmux</code> to request the clipboard from the most recently used client (if possible) and send the reply (if any) back to the application; <code>both</code> is the same as <code>request</code> but also creates a paste buffer.</p> <p>See also the <code>set-clipboard</code> option.</p> </dd> 
<dt><code>history-file</code> <var>path</var></dt> 
<dd>If not empty, a file to which <code>tmux</code> will write command prompt history on exit and load it from on start.</dd> 
<dt><code>input-buffer-size</code> <var>bytes</var></dt> 
<dd>Maximum of bytes allowed to read in escape and control sequences. Once reached, the sequence will be discarded.</dd> 
<dt><code>message-limit</code> <var>number</var></dt> 
<dd>Set the number of error or information messages to save in the message log for each client.</dd> 
<dt><code>prompt-history-limit</code> <var>number</var></dt> 
<dd>Set the number of history items to save in the history file for each type of command prompt.</dd> 
<dt><code>set-clipboard</code> [<code>on</code> | <code>external</code> | <code>off</code>]</dt> 
<dd>Attempt to set the terminal clipboard content using the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) escape sequence, if there is an <i>Ms</i> entry in the <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) description (see the TERMINFO EXTENSIONS section). <p>If set to <code>on</code>, <code>tmux</code> will both accept the escape sequence to create a buffer and attempt to set the terminal clipboard. If set to <code>external</code>, <code>tmux</code> will attempt to set the terminal clipboard but ignore attempts by applications to set <code>tmux</code> buffers. If <code>off</code>, <code>tmux</code> will neither accept the clipboard escape sequence nor attempt to set the clipboard.</p> <p>Note that this feature needs to be enabled in <a href="/docs/linux/man/1-xterm/">xterm</a>(1) by setting the resource:</p> <pre>disallowedWindowOps: 20,21,SetXprop</pre> <p>Or changing this property from the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) interactive menu when required.</p> </dd> 
<dt><code>terminal-features[]</code> <var>string</var></dt> 
<dd>Set terminal features for terminal types read from <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5). <code>tmux</code> has a set of named terminal features. Each will apply appropriate changes to the <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) entry in use. <p><code>tmux</code> can detect features for a few common terminals; this option can be used to easily tell tmux about features supported by terminals it cannot detect. The <code>terminal-overrides</code> option allows individual <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capabilities to be set instead, <code>terminal-features</code> is intended for classes of functionality supported in a standard way but not reported by <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5). Care must be taken to configure this only with features the terminal actually supports.</p> <p>This is an array option where each entry is a colon-separated string made up of a terminal type pattern (matched using <a href="/docs/linux/man/7-glob/">glob</a>(7) patterns) followed by a list of terminal features. The available features are:</p> <dl> 
<dt>256</dt> 
<dd>Supports 256 colours with the SGR escape sequences.</dd> 
<dt>clipboard</dt> 
<dd>Allows setting the system clipboard.</dd> 
<dt>ccolour</dt> 
<dd>Allows setting the cursor colour.</dd> 
<dt>cstyle</dt> 
<dd>Allows setting the cursor style.</dd> 
<dt>extkeys</dt> 
<dd>Supports extended keys.</dd> 
<dt>focus</dt> 
<dd>Supports focus reporting.</dd> 
<dt>hyperlinks</dt> 
<dd>Supports OSC 8 hyperlinks.</dd> 
<dt>ignorefkeys</dt> 
<dd>Ignore function keys from <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) and use the <code>tmux</code> internal set only.</dd> 
<dt>margins</dt> 
<dd>Supports DECSLRM margins.</dd> 
<dt>mouse</dt> 
<dd>Supports <a href="/docs/linux/man/1-xterm/">xterm</a>(1) mouse sequences.</dd> 
<dt>osc7</dt> 
<dd>Supports the OSC 7 working directory extension.</dd> 
<dt>overline</dt> 
<dd>Supports the overline SGR attribute.</dd> 
<dt>progressbar</dt> 
<dd>Supports the OSC 9;4 progress bar extension.</dd> 
<dt>rectfill</dt> 
<dd>Supports the DECFRA rectangle fill escape sequence.</dd> 
<dt>RGB</dt> 
<dd>Supports RGB colour with the SGR escape sequences.</dd> 
<dt>sixel</dt> 
<dd>Supports SIXEL graphics.</dd> 
<dt>strikethrough</dt> 
<dd>Supports the strikethrough SGR escape sequence.</dd> 
<dt>sync</dt> 
<dd>Supports synchronized updates.</dd> 
<dt>title</dt> 
<dd>Supports <a href="/docs/linux/man/1-xterm/">xterm</a>(1) title setting.</dd> 
<dt>usstyle</dt> 
<dd>Allows underscore style and colour to be set.</dd> </dl> </dd> 
<dt><code>terminal-overrides[]</code> <var>string</var></dt> 
<dd>Allow terminal descriptions read using <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) to be overridden. Each entry is a colon-separated string made up of a terminal type pattern (matched using <a href="/docs/linux/man/7-glob/">glob</a>(7) patterns) and a set of <i>name=value</i> entries. <p>For example, to set the ‘<code>clear</code>’ <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) entry to ‘<code>\e[H\e[2J</code>’ for all terminal types matching ‘<code>rxvt*</code>’:</p>  <p><code>rxvt*:clear=\e[H\e[2J</code></p> <p>The terminal entry value is passed through strunvis(3) before interpretation.</p> </dd> 
<dt><code>user-keys[]</code> <var>key</var></dt> 
<dd>Set list of user-defined key escape sequences. Each item is associated with a key named ‘<code>User0</code>’, ‘<code>User1</code>’, and so on. <p>For example:</p> <pre>set -s user-keys[0] &quot;\e[5;30012~&quot;
bind User0 resize-pane -L 3</pre> </dd> 
<dt><code>variation-selector-always-wide</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Always treat Unicode variation selector 16 as marking a wide character. This is a feature of some terminals as part of their Unicode 14 support.</dd>
</dl>
<p>Available session options are:</p>
<dl> 
<dt><code>activity-action</code> [<code>any</code> | <code>none</code> | <code>current</code> | <code>other</code>]</dt> 
<dd>Set action on window activity when <code>monitor-activity</code> is on. <code>any</code> means activity in any window linked to a session causes a bell or message (depending on <code>visual-activity</code>) in the current window of that session, <code>none</code> means all activity is ignored (equivalent to <code>monitor-activity</code> being off), <code>current</code> means only activity in windows other than the current window are ignored and <code>other</code> means activity in the current window is ignored but not those in other windows.</dd> 
<dt><code>assume-paste-time</code> <var>milliseconds</var></dt> 
<dd>If keys are entered faster than one in <var>milliseconds</var>, they are assumed to have been pasted rather than typed and <code>tmux</code> key bindings are not processed. The default is one millisecond and zero disables.</dd> 
<dt><code>base-index</code> <var>index</var></dt> 
<dd>Set the base index from which an unused index should be searched when a new window is created. The default is zero.</dd> 
<dt><code>bell-action</code> [<code>any</code> | <code>none</code> | <code>current</code> | <code>other</code>]</dt> 
<dd>Set action on a bell in a window when <code>monitor-bell</code> is on. The values are the same as those for <code>activity-action</code>.</dd> 
<dt><code>default-command</code> <var>shell-command</var></dt> 
<dd>Set the command used for new windows (if not specified when the window is created) to <var>shell-command</var>, which may be any <a href="/docs/linux/man/1-sh/">sh</a>(1) command. The default is an empty string, which instructs <code>tmux</code> to create a login shell using the value of the <code>default-shell</code> option.</dd> 
<dt><code>default-shell</code> <var>path</var></dt> 
<dd>Specify the default shell. This is used as the login shell for new windows when the <code>default-command</code> option is set to empty, and must be the full path of the executable. When started <code>tmux</code> tries to set a default value from the first suitable of the <code>SHELL</code> environment variable, the shell returned by <a href="/docs/linux/man/3-getpwuid/">getpwuid</a>(3), or /bin/sh. This option should be configured when <code>tmux</code> is used as a login shell.</dd> 
<dt><code>default-size</code> <var>XxY</var></dt> 
<dd>Set the default size of new windows when the <code>window-size</code> option is set to manual or when a session is created with <code>new-session</code> <code>-d</code>. The value is the width and height separated by an ‘<code>x</code>’ character. The default is 80x24.</dd> 
<dt><code>destroy-unattached</code> [<code>off</code> | <code>on</code> | <code>keep-last</code> | <code>keep-group</code>]</dt> 
<dd>If <code>on</code>, destroy the session after the last client has detached. If <code>off</code> (the default), leave the session orphaned. If <code>keep-last</code>, destroy the session only if it is in a group and has other sessions in that group. If <code>keep-group</code>, destroy the session unless it is in a group and is the only session in that group.</dd> 
<dt><code>detach-on-destroy</code> [<code>off</code> | <code>on</code> | <code>no-detached</code> | <code>previous</code> | <code>next</code>]</dt> 
<dd>If <code>on</code> (the default), the client is detached when the session it is attached to is destroyed. If <code>off</code>, the client is switched to the most recently active of the remaining sessions. If <code>no-detached</code>, the client is detached only if there are no detached sessions; if detached sessions exist, the client is switched to the most recently active. If <code>previous</code> or <code>next</code>, the client is switched to the previous or next session in alphabetical order.</dd> 
<dt><code>display-panes-active-colour</code> <var>colour</var></dt> 
<dd>Set the colour used by the <code>display-panes</code> command to show the indicator for the active pane.</dd> 
<dt><code>display-panes-colour</code> <var>colour</var></dt> 
<dd>Set the colour used by the <code>display-panes</code> command to show the indicators for inactive panes.</dd> 
<dt><code>display-panes-time</code> <var>time</var></dt> 
<dd>Set the time in milliseconds for which the indicators shown by the <code>display-panes</code> command appear.</dd> 
<dt><code>display-time</code> <var>time</var></dt> 
<dd>Set the amount of time for which status line messages and other on-screen indicators are displayed. If set to 0, messages and indicators are displayed until a key is pressed. <var>time</var> is in milliseconds.</dd> 
<dt><code>history-limit</code> <var>lines</var></dt> 
<dd>Set the maximum number of lines held in pane history.</dd> 
<dt><code>initial-repeat-time</code> <var>time</var></dt> 
<dd>Set the time in milliseconds for the initial repeat when a key is bound with the <code>-r</code> flag. This allows multiple commands to be entered without pressing the prefix key again. See also the <code>repeat-time</code> option. If <code>initial-repeat-time</code> is zero, <code>repeat-time</code> is used for the first key press.</dd> 
<dt><code>key-table</code> <var>key-table</var></dt> 
<dd>Set the default key table to <var>key-table</var> instead of <i>root</i>.</dd> 
<dt><code>lock-after-time</code> <var>number</var></dt> 
<dd>Lock the session (like the <code>lock-session</code> command) after <var>number</var> seconds of inactivity. The default is not to lock (set to 0).</dd> 
<dt><code>lock-command</code> <var>shell-command</var></dt> 
<dd>Command to run when locking each client. The default is to run lock(1) with <code>-np</code>.</dd> 
<dt><code>menu-style</code> <var>style</var></dt> 
<dd>Set the menu style. See the STYLES section on how to specify <var>style</var>.</dd> 
<dt><code>menu-selected-style</code> <var>style</var></dt> 
<dd>Set the selected menu item style. See the STYLES section on how to specify <var>style</var>.</dd> 
<dt><code>menu-border-style</code> <var>style</var></dt> 
<dd>Set the menu border style. See the STYLES section on how to specify <var>style</var>.</dd> 
<dt><code>menu-border-lines</code> <var>type</var></dt> 
<dd>Set the type of characters used for drawing menu borders. See <code>popup-border-lines</code> for possible values for <var>border-lines</var>.</dd> 
<dt><code>message-command-style</code> <var>style</var></dt> 
<dd>Set status line message command style. This is used for the command prompt with <a href="/docs/linux/man/1-vi/">vi</a>(1) keys when in command mode. For how to specify <var>style</var>, see the STYLES section.</dd> 
<dt><code>message-format</code> <var>string</var></dt> 
<dd>Set the format string for the prompt and message area. The special placeholder ‘<code>#{message}</code>’ expands to the interactive prompt or message text and ‘<code>#{command_prompt}</code>’ is set to 1 when the prompt is in command mode (vi). Style directives like <code>fill</code>, <code>align</code>, and <code>width</code> may be used in the format string. The default uses a conditional to select between <code>message-style</code> and <code>message-command-style</code>.</dd> 
<dt><code>message-line</code> [<code>0</code> | <code>1</code> | <code>2</code> | <code>3</code> | <code>4</code>]</dt> 
<dd>Set line on which status line messages and the command prompt are shown.</dd> 
<dt><code>message-style</code> <var>style</var></dt> 
<dd>Set status line message style. This is used for messages and for the command prompt. The message is drawn on top of the existing status line. A <code>width</code> attribute (a fixed number of columns or a percentage such as ‘<code>50%</code>’) constrains the prompt area width and an <code>align</code> attribute (<code>left</code>, <code>centre</code>, <code>right</code>) sets its horizontal position. When the width is less than the full terminal width, the normal status bar content remains visible around the prompt area. The <code>fill</code> attribute is used by the default <code>message-format</code> to clear the background. For how to specify <var>style</var>, see the STYLES section.</dd> 
<dt><code>mouse</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>If on, <code>tmux</code> captures the mouse and allows mouse events to be bound as key bindings. See the MOUSE SUPPORT section for details.</dd> 
<dt><code>prefix</code> <var>key</var></dt> 
<dd>Set the key accepted as a prefix key. In addition to the standard keys described under KEY BINDINGS, <code>prefix</code> can be set to the special key ‘<code>None</code>’ to set no prefix.</dd> 
<dt><code>prefix2</code> <var>key</var></dt> 
<dd>Set a secondary key accepted as a prefix key. Like <code>prefix</code>, <code>prefix2</code> can be set to ‘<code>None</code>’.</dd> 
<dt><code>prefix-timeout</code> <var>time</var></dt> 
<dd>Set the time in milliseconds for which <code>tmux</code> waits after <code>prefix</code> is input before dismissing it. Can be set to zero to disable any timeout.</dd> 
<dt><code>prompt-cursor-colour</code> <var>colour</var></dt> 
<dd>Set the colour of the cursor in the command prompt.</dd> 
<dt><code>prompt-cursor-style</code> <var>style</var></dt> 
<dd>Set the style of the cursor in the command prompt. See the <code>cursor-style</code> options for available styles.</dd> 
<dt><code>prompt-command-cursor-style</code> <var>style</var></dt> 
<dd>Set the style of the cursor in the command prompt when vi keys are enabled and the prompt is in command mode. See the <code>cursor-style</code> options for available styles.</dd> 
<dt><code>renumber-windows</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>If on, when a window is closed in a session, automatically renumber the other windows in numerical order. This respects the <code>base-index</code> option if it has been set. If off, do not renumber the windows.</dd> 
<dt><code>repeat-time</code> <var>time</var></dt> 
<dd>Allow multiple commands to be entered without pressing the prefix key again in the specified <var>time</var> milliseconds (the default is 500). Whether a key repeats may be set when it is bound using the <code>-r</code> flag to <code>bind-key</code>. Repeat is enabled for the default keys bound to the <code>resize-pane</code> command. See also the <code>initial-repeat-time</code> option.</dd> 
<dt><code>set-titles</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Attempt to set the client terminal title using the <i>tsl</i> and <i>fsl</i> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) entries if they exist. <code>tmux</code> automatically sets these to the \e]0;...\007 sequence if the terminal appears to be <a href="/docs/linux/man/1-xterm/">xterm</a>(1). This option is off by default.</dd> 
<dt><code>set-titles-string</code> <var>string</var></dt> 
<dd>String used to set the client terminal title if <code>set-titles</code> is on. Formats are expanded, see the FORMATS section.</dd> 
<dt><code>silence-action</code> [<code>any</code> | <code>none</code> | <code>current</code> | <code>other</code>]</dt> 
<dd>Set action on window silence when <code>monitor-silence</code> is on. The values are the same as those for <code>activity-action</code>.</dd> 
<dt><code>status</code> [<code>off</code> | <code>on</code> | <code>2</code> | <code>3</code> | <code>4</code> | <code>5</code>]</dt> 
<dd>Show or hide the status line or specify its size. Using <code>on</code> gives a status line one row in height; <code>2</code>, <code>3</code>, <code>4</code> or <code>5</code> more rows.</dd> 
<dt><code>status-format[]</code> <var>format</var></dt> 
<dd>Specify the format to be used for each line of the status line. The default builds the top status line from the various individual status options below.</dd> 
<dt><code>status-interval</code> <var>interval</var></dt> 
<dd>Update the status line every <var>interval</var> seconds. By default, updates will occur every 15 seconds. A setting of zero disables redrawing at interval.</dd> 
<dt><code>status-justify</code> [<code>left</code> | <code>centre</code> | <code>right</code> | <code>absolute-centre</code>]</dt> 
<dd>Set the position of the window list in the status line: left, centre or right. centre puts the window list in the relative centre of the available free space; absolute-centre uses the centre of the entire horizontal space.</dd> 
<dt><code>status-keys</code> [<code>vi</code> | <code>emacs</code>]</dt> 
<dd>Use vi or emacs-style key bindings in the status line, for example at the command prompt. The default is emacs, unless the <code>VISUAL</code> or <code>EDITOR</code> environment variables are set and contain the string ‘<code>vi</code>’.</dd> 
<dt><code>status-left</code> <var>string</var></dt> 
<dd>Display <var>string</var> (by default the session name) to the left of the status line. <var>string</var> will be passed through <a href="/docs/linux/man/3-strftime/">strftime</a>(3). Also see the FORMATS and STYLES sections. <p>For details on how the names and titles can be set see the NAMES AND TITLES section.</p> <p>Examples are:</p> <pre>#(sysctl vm.loadavg)
#[fg=yellow,bold]#(apm -l)%%#[default] [#S]</pre> <p>The default is ‘<code>[#S] </code>’.</p> </dd> 
<dt><code>status-left-length</code> <var>length</var></dt> 
<dd>Set the maximum <var>length</var> of the left component of the status line. The default is 10.</dd> 
<dt><code>status-left-style</code> <var>style</var></dt> 
<dd>Set the style of the left part of the status line. For how to specify <var>style</var>, see the STYLES section.</dd> 
<dt><code>status-position</code> [<code>top</code> | <code>bottom</code>]</dt> 
<dd>Set the position of the status line.</dd> 
<dt><code>status-right</code> <var>string</var></dt> 
<dd>Display <var>string</var> to the right of the status line. By default, the current pane title in double quotes, the date and the time are shown. As with <code>status-left</code>, <var>string</var> will be passed to <a href="/docs/linux/man/3-strftime/">strftime</a>(3) and character pairs are replaced.</dd> 
<dt><code>status-right-length</code> <var>length</var></dt> 
<dd>Set the maximum <var>length</var> of the right component of the status line. The default is 40.</dd> 
<dt><code>status-right-style</code> <var>style</var></dt> 
<dd>Set the style of the right part of the status line. For how to specify <var>style</var>, see the STYLES section.</dd> 
<dt><code>status-style</code> <var>style</var></dt> 
<dd>Set status line style. For how to specify <var>style</var>, see the STYLES section.</dd> 
<dt><code>update-environment[]</code> <var>variable</var></dt> 
<dd>Set list of environment variables to be copied into the session environment when a new session is created or an existing session is attached. Any variables that do not exist in the source environment are set to be removed from the session environment (as if <code>-r</code> was given to the <code>set-environment</code> command).</dd> 
<dt><code>visual-activity</code> [<code>on</code> | <code>off</code> | <code>both</code>]</dt> 
<dd>If on, display a message instead of sending a bell when activity occurs in a window for which the <code>monitor-activity</code> window option is enabled. If set to both, a bell and a message are produced.</dd> 
<dt><code>visual-bell</code> [<code>on</code> | <code>off</code> | <code>both</code>]</dt> 
<dd>If on, a message is shown on a bell in a window for which the <code>monitor-bell</code> window option is enabled instead of it being passed through to the terminal (which normally makes a sound). If set to both, a bell and a message are produced. Also see the <code>bell-action</code> option.</dd> 
<dt><code>visual-silence</code> [<code>on</code> | <code>off</code> | <code>both</code>]</dt> 
<dd>If <code>monitor-silence</code> is enabled, prints a message after the interval has expired on a given window instead of sending a bell. If set to both, a bell and a message are produced.</dd> 
<dt><code>word-separators</code> <var>string</var></dt> 
<dd>Sets the session's conception of what characters are considered word separators, for the purposes of the next and previous word commands in copy mode.</dd>
</dl>
<p>Available window options are:</p>

<dl> 
<dt><code>aggressive-resize</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Aggressively resize the chosen window. This means that <code>tmux</code> will resize the window to the size of the smallest or largest session (see the <code>window-size</code> option) for which it is the current window, rather than the session to which it is attached. The window may resize when the current window is changed on another session; this option is good for full-screen programs which support <code>SIGWINCH</code> and poor for interactive programs such as shells.  </dd> 
<dt><code>automatic-rename</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Control automatic window renaming. When this setting is enabled, <code>tmux</code> will rename the window automatically using the format specified by <code>automatic-rename-format</code>. This flag is automatically disabled for an individual window when a name is specified at creation with <code>new-window</code> or <code>new-session</code>, or later with <code>rename-window</code>, or with a terminal escape sequence. It may be switched off globally with: <pre>set-option -wg automatic-rename off</pre>  </dd> 
<dt><code>automatic-rename-format</code> <var>format</var></dt> 
<dd>The format (see FORMATS) used when the <code>automatic-rename</code> option is enabled.  </dd> 
<dt><code>clock-mode-colour</code> <var>colour</var></dt> 
<dd>Set clock colour.  </dd> 
<dt><code>clock-mode-style</code> [<code>12</code> | <code>24</code> | <code>12-with-seconds</code> | <code>24-with-seconds</code>]</dt> 
<dd>Set clock hour format.  </dd> 
<dt><code>fill-character</code> <var>character</var></dt> 
<dd>Set the character used to fill areas of the terminal unused by a window.  </dd> 
<dt><code>main-pane-height</code> <var>height</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>main-pane-width</code> <var>width</var></dt> 
<dd>Set the width or height of the main (left or top) pane in the <code>main-horizontal</code>, <code>main-horizontal-mirrored</code>, <code>main-vertical</code>, or <code>main-vertical-mirrored</code> layouts. If suffixed by ‘<code>%</code>’, this is a percentage of the window size.  </dd> 
<dt><code>copy-mode-match-style</code> <var>style</var></dt> 
<dd>Set the style of search matches in copy mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>copy-mode-mark-style</code> <var>style</var></dt> 
<dd>Set the style of the line containing the mark in copy mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>copy-mode-current-match-style</code> <var>style</var></dt> 
<dd>Set the style of the current search match in copy mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>copy-mode-position-format</code> <var>format</var></dt> 
<dd>Format of the position indicator in copy mode.  </dd> 
<dt><code>copy-mode-position-style</code> <var>style</var></dt> 
<dd>Set the style of the position indicator in copy mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>copy-mode-selection-style</code> <var>style</var></dt> 
<dd>Set the style of the selection in copy mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>copy-mode-current-line-number-style</code> <var>style</var></dt> 
<dd>Set style of current line number in copy mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>copy-mode-line-number-style</code> <var>style</var></dt> 
<dd>Set style of line numbers in copy mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>copy-mode-line-numbers</code> [<code>off</code> | <code>default</code> | <code>absolute</code> | <code>relative</code> | <code>hybrid</code>]</dt> 
<dd>Show line numbers in copy mode. <code>off</code> hides line numbers, <code>default</code> shows line numbers matching the copy mode position indicator and <code>goto-line</code>, <code>absolute</code> shows absolute line numbers, <code>relative</code> shows line numbers relative to the cursor, and <code>hybrid</code> shows the current line number as absolute and other line numbers as relative. With <code>off</code> or <code>default</code>, the position indicator and <code>goto-line</code> use the same numbering; with <code>absolute</code>, <code>relative</code> and <code>hybrid</code>, they use absolute line numbers.  </dd> 
<dt><code>mode-keys</code> [<code>vi</code> | <code>emacs</code>]</dt> 
<dd>Use vi or emacs-style key bindings in copy mode. The default is emacs, unless <code>VISUAL</code> or <code>EDITOR</code> contains ‘<code>vi</code>’.  </dd> 
<dt><code>mode-style</code> <var>style</var></dt> 
<dd>Set window modes style. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>monitor-activity</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Monitor for activity in the window. Windows with activity are highlighted in the status line.  </dd> 
<dt><code>monitor-bell</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Monitor for a bell in the window. Windows with a bell are highlighted in the status line.  </dd> 
<dt><code>monitor-silence</code> [<code>interval</code>]</dt> 
<dd>Monitor for silence (no activity) in the window within <code>interval</code> seconds. Windows that have been silent for the interval are highlighted in the status line. An interval of zero disables the monitoring.  </dd> 
<dt><code>other-pane-height</code> <var>height</var></dt> 
<dd>Set the height of the other panes (not the main pane) in the <code>main-horizontal</code> and <code>main-horizontal-mirrored</code> layouts. If this option is set to 0 (the default), it will have no effect. If both the <code>main-pane-height</code> and <code>other-pane-height</code> options are set, the main pane will grow taller to make the other panes the specified height, but will never shrink to do so. If suffixed by ‘<code>%</code>’, this is a percentage of the window size.  </dd> 
<dt><code>other-pane-width</code> <var>width</var></dt> 
<dd>Like <code>other-pane-height</code>, but set the width of other panes in the <code>main-vertical</code> and <code>main-vertical-mirrored</code> layouts.  </dd> 
<dt><code>pane-active-border-style</code> <var>style</var></dt> 
<dd>Set the pane border style for the currently active pane. For how to specify <var>style</var>, see the STYLES section. Attributes are ignored.  </dd> 
<dt><code>pane-base-index</code> <var>index</var></dt> 
<dd>Like <code>base-index</code>, but set the starting index for pane numbers.  </dd> 
<dt><code>pane-border-format</code> <var>format</var></dt> 
<dd>Set the text shown in pane border status lines.  </dd> 
<dt><code>pane-border-indicators</code> [<code>off</code> | <code>colour</code> | <code>arrows</code> | <code>both</code>]</dt> 
<dd>Indicate active pane by colouring only half of the border in windows with exactly two panes, by displaying arrow markers, by drawing both or neither.  </dd> 
<dt><code>pane-border-lines</code> <var>type</var></dt> 
<dd>Set the type of characters used for drawing pane borders. <var>type</var> may be one of: <dl> 
<dt>single</dt> 
<dd>single lines using ACS or UTF-8 characters</dd> 
<dt>double</dt> 
<dd>double lines using UTF-8 characters</dd> 
<dt>heavy</dt> 
<dd>heavy lines using UTF-8 characters</dd> 
<dt>simple</dt> 
<dd>simple ASCII characters</dd> 
<dt>number</dt> 
<dd>the pane number</dd> 
<dt>spaces</dt> 
<dd>space characters</dd> </dl> <p>‘<code>double</code>’ and ‘<code>heavy</code>’ will fall back to standard ACS line drawing when UTF-8 is not supported.</p>  </dd> 
<dt><code>pane-border-status</code> [<code>off</code> | <code>top</code> | <code>bottom</code>]</dt> 
<dd>Turn pane border status lines off or set their position.  </dd> 
<dt><code>pane-border-style</code> <var>style</var></dt> 
<dd>Set the pane border style for panes aside from the active pane. For how to specify <var>style</var>, see the STYLES section. Attributes are ignored.  </dd> 
<dt><code>popup-style</code> <var>style</var></dt> 
<dd>Set the popup style. See the STYLES section on how to specify <var>style</var>. Attributes are ignored.  </dd> 
<dt><code>popup-border-style</code> <var>style</var></dt> 
<dd>Set the popup border style. See the STYLES section on how to specify <var>style</var>. Attributes are ignored.  </dd> 
<dt><code>popup-border-lines</code> <var>type</var></dt> 
<dd>Set the type of characters used for drawing popup borders. <var>type</var> may be one of: <dl> 
<dt>single</dt> 
<dd>single lines using ACS or UTF-8 characters (default)</dd> 
<dt>rounded</dt> 
<dd>variation of single with rounded corners using UTF-8 characters</dd> 
<dt>double</dt> 
<dd>double lines using UTF-8 characters</dd> 
<dt>heavy</dt> 
<dd>heavy lines using UTF-8 characters</dd> 
<dt>simple</dt> 
<dd>simple ASCII characters</dd> 
<dt>padded</dt> 
<dd>simple ASCII space character</dd> 
<dt>none</dt> 
<dd>no border</dd> </dl> <p>‘<code>double</code>’ and ‘<code>heavy</code>’ will fall back to standard ACS line drawing when UTF-8 is not supported.</p>  </dd> 
<dt><code>pane-scrollbars</code> [<code>off</code> | <code>modal</code> | <code>on</code>]</dt> 
<dd>When enabled, a character based scrollbar appears on the left or right of each pane. A filled section of the scrollbar, known as the ‘<code>slider</code>’, represents the position and size of the visible part of the pane content. <p>If set to <code>on</code> the scrollbar is visible all the time. If set to <code>modal</code> the scrollbar only appears when the pane is in copy mode or view mode. When the scrollbar is visible, the pane is narrowed by the width of the scrollbar and the text in the pane is reflowed. If set to <code>modal</code>, the pane is narrowed only when the scrollbar is visible.</p> <p>See also <code>pane-scrollbars-style</code>.</p>  </dd> 
<dt><code>pane-scrollbars-style</code> <var>style</var></dt> 
<dd>Set the scrollbars style. For how to specify <var>style</var>, see the STYLES section. The foreground colour is used for the slider, the background for the rest of the scrollbar. The <var>width</var> attribute sets the width of the scrollbar and the <var>pad</var> attribute the padding between the scrollbar and the pane. Other attributes are ignored.  </dd> 
<dt><code>pane-scrollbars-position</code> [<code>left</code> | <code>right</code>]</dt> 
<dd>Sets which side of the pane to display pane scrollbars on.  </dd> 
<dt><code>pane-status-current-style</code> <var>style</var></dt> 
<dd>Set status line style for the currently active pane. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>pane-status-style</code> <var>style</var></dt> 
<dd>Set status line style for a single pane. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>session-status-current-style</code> <var>style</var></dt> 
<dd>Set status line style for the currently active session. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>session-status-style</code> <var>style</var></dt> 
<dd>Set status line style for a single session. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>tiled-layout-max-columns</code> <var>number</var></dt> 
<dd>Set the maximum number of columns in the <code>tiled</code> layout. A value of 0 (the default) means no limit. When a limit is set, panes are arranged to not exceed this number of columns, with additional panes stacked in extra rows.  </dd> 
<dt><code>tree-mode-preview-format</code> <var>format</var></dt> 
<dd>Format of the preview indicator in tree mode.  </dd> 
<dt><code>tree-mode-preview-style</code> <var>style</var></dt> 
<dd>Set the style of the preview indicator in tree mode. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-status-activity-style</code> <var>style</var></dt> 
<dd>Set status line style for windows with an activity alert. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-status-bell-style</code> <var>style</var></dt> 
<dd>Set status line style for windows with a bell alert. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-status-current-format</code> <var>string</var></dt> 
<dd>Like <var>window-status-format</var>, but is the format used when the window is the current window.  </dd> 
<dt><code>window-status-current-style</code> <var>style</var></dt> 
<dd>Set status line style for the currently active window. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-status-format</code> <var>string</var></dt> 
<dd>Set the format in which the window is displayed in the status line window list. See the FORMATS and STYLES sections.  </dd> 
<dt><code>window-status-last-style</code> <var>style</var></dt> 
<dd>Set status line style for the last active window. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-status-separator</code> <var>string</var></dt> 
<dd>Sets the separator drawn between windows in the status line. The default is a single space character.  </dd> 
<dt><code>window-status-style</code> <var>style</var></dt> 
<dd>Set status line style for a single window. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-size</code> <var>largest</var> | <var>smallest</var> | <var>manual</var> | <var>latest</var></dt> 
<dd>Configure how <code>tmux</code> determines the window size. If set to <var>largest</var>, the size of the largest attached session is used; if <var>smallest</var>, the size of the smallest. If <var>manual</var>, the size of a new window is set from the <code>default-size</code> option and windows are resized automatically. With <var>latest</var>, <code>tmux</code> uses the size of the client that had the most recent activity. See also the <code>resize-window</code> command and the <code>aggressive-resize</code> option.  </dd> 
<dt><code>wrap-search</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>If this option is set, searches will wrap around the end of the pane contents. The default is on.</dd>
</dl>
<p>Available pane options are:</p>

<dl> 
<dt><code>allow-passthrough</code> [<code>on</code> | <code>off</code> | <code>all</code>]</dt> 
<dd>Allow programs in the pane to bypass <code>tmux</code> using a terminal escape sequence (\ePtmux;...\e\\). If set to <code>on</code>, passthrough sequences will be allowed only if the pane is visible. If set to <code>all</code>, they will be allowed even if the pane is invisible.  </dd> 
<dt><code>allow-rename</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Allow programs in the pane to change the window name using a terminal escape sequence (\ek...\e\\).  </dd> 
<dt><code>allow-set-title</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Allow programs in the pane to change the title using the terminal escape sequences (\e]2;...\e\\ or \e]0;...\e\\).  </dd> 
<dt><code>alternate-screen</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>This option configures whether programs running inside the pane may use the terminal alternate screen feature, which allows the <i>smcup</i> and <i>rmcup</i> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capabilities. The alternate screen feature preserves the contents of the window when an interactive application starts and restores it on exit, so that any output visible before the application starts reappears unchanged after it exits.  </dd> 
<dt><code>cursor-colour</code> <var>colour</var></dt> 
<dd>Set the colour of the cursor.  </dd> 
<dt><code>cursor-style</code> <var>style</var></dt> 
<dd>Set the style of the cursor. Available styles are: <code>default</code>, <code>blinking-block</code>, <code>block</code>, <code>blinking-underline</code>, <code>underline</code>, <code>blinking-bar</code>, <code>bar</code>.  </dd> 
<dt><code>pane-colours[]</code> <var>colour</var></dt> 
<dd>The default colour palette. Each entry in the array defines the colour <code>tmux</code> uses when the colour with that index is requested. The index may be from zero to 255.  </dd> 
<dt><code>remain-on-exit</code> [<code>on</code> | <code>off</code> | <code>failed</code> | <code>key</code>]</dt> 
<dd>A pane with this flag set is not destroyed when the program running in it exits. If set to <code>failed</code>, then only when the program exit status is not zero. If set to <code>key</code>, the pane stays open and closes when a key is pressed. The pane may be reactivated with the <code>respawn-pane</code> command.  </dd> 
<dt><code>remain-on-exit-format</code> <var>string</var></dt> 
<dd>Set the text shown at the bottom of exited panes when <code>remain-on-exit</code> is enabled.  </dd> 
<dt><code>scroll-on-clear</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>When the entire screen is cleared and this option is on, scroll the contents of the screen into history before clearing it.  </dd> 
<dt><code>synchronize-panes</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Duplicate input to all other panes in the same window where this option is also on (only for panes that are not in any mode).  </dd> 
<dt><code>window-active-style</code> <var>style</var></dt> 
<dd>Set the pane style when it is the active pane. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-style</code> <var>style</var></dt> 
<dd>Set the pane style. For how to specify <var>style</var>, see the STYLES section.  </dd> 
<dt><code>window-pane-status-format</code> <var>string</var></dt> 
<dd>Set the format in which the window pane is displayed in the status line window pane list. See the FORMATS and STYLES sections.  </dd> 
<dt><code>window-pane-current-status-format</code> <var>string</var></dt> 
<dd>Like <var>window-status-format</var>, but is the format used when the window is the current window.</dd>
</dl> <h2>HOOKS</h2>
<p><code>tmux</code> allows commands to run on various triggers, called <i>hooks</i>. Most <code>tmux</code> commands have an <i>after</i> hook and there are a number of hooks not associated with commands.</p>
<p>Hooks are stored as array options, members of the array are executed in order when the hook is triggered. Like options different hooks may be global or belong to a session, window or pane. Hooks may be configured with the <code>set-hook</code> or <code>set-option</code> commands and displayed with <code>show-hooks</code> or <code>show-options</code> <code>-H</code>. The following two commands are equivalent:</p> <pre>set-hook -g pane-mode-changed[42] 'set -g status-left-style bg=red'
set-option -g pane-mode-changed[42] 'set -g status-left-style bg=red'</pre> <p>Setting a hook without specifying an array index clears the hook and sets the first member of the array.</p>
<p>A command's after hook is run after it completes, except when the command is run as part of a hook itself. They are named with an ‘<code>after-</code>’ prefix. For example, the following command adds a hook to select the even-vertical layout after every <code>split-window</code>:</p> <pre>set-hook -g after-split-window &quot;selectl even-vertical&quot;</pre> <p>If a command fails, the ‘<code>command-error</code>’ hook will be fired. For example, this could be used to write to a log file:</p> <pre>set-hook -g command-error &quot;run-shell \&quot;echo 'a tmux command failed' &gt;&gt;/tmp/log\&quot;&quot;</pre> <p>All the notifications listed in the CONTROL MODE section are hooks (without any arguments), except <code>%exit</code>. The following additional hooks are available:</p>
<dl> 
<dt>alert-activity</dt> 
<dd>Run when a window has activity. See <code>monitor-activity</code>.</dd> 
<dt>alert-bell</dt> 
<dd>Run when a window has received a bell. See <code>monitor-bell</code>.</dd> 
<dt>alert-silence</dt> 
<dd>Run when a window has been silent. See <code>monitor-silence</code>.</dd> 
<dt>client-active</dt> 
<dd>Run when a client becomes the latest active client of its session.</dd> 
<dt>client-attached</dt> 
<dd>Run when a client is attached.</dd> 
<dt>client-detached</dt> 
<dd>Run when a client is detached</dd> 
<dt>client-focus-in</dt> 
<dd>Run when focus enters a client</dd> 
<dt>client-focus-out</dt> 
<dd>Run when focus exits a client</dd> 
<dt>client-resized</dt> 
<dd>Run when a client is resized.</dd> 
<dt>client-session-changed</dt> 
<dd>Run when a client's attached session is changed.</dd> 
<dt>client-light-theme</dt> 
<dd>Run when a client switches to a light theme.</dd> 
<dt>client-dark-theme</dt> 
<dd>Run when a client switches to a dark theme.</dd> 
<dt>command-error</dt> 
<dd>Run when a command fails.</dd> 
<dt>pane-died</dt> 
<dd>Run when the program running in a pane exits, but <code>remain-on-exit</code> is on so the pane has not closed.</dd> 
<dt>pane-exited</dt> 
<dd>Run when the program running in a pane exits.</dd> 
<dt>pane-focus-in</dt> 
<dd>Run when the focus enters a pane, if the <code>focus-events</code> option is on.</dd> 
<dt>pane-focus-out</dt> 
<dd>Run when the focus exits a pane, if the <code>focus-events</code> option is on.</dd> 
<dt>pane-set-clipboard</dt> 
<dd>Run when the terminal clipboard is set using the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) escape sequence.</dd> 
<dt>session-created</dt> 
<dd>Run when a new session created.</dd> 
<dt>session-closed</dt> 
<dd>Run when a session closed.</dd> 
<dt>session-renamed</dt> 
<dd>Run when a session is renamed.</dd> 
<dt>window-layout-changed</dt> 
<dd>Run when a window layout is changed.</dd> 
<dt>window-linked</dt> 
<dd>Run when a window is linked into a session.</dd> 
<dt>window-renamed</dt> 
<dd>Run when a window is renamed.</dd> 
<dt>window-resized</dt> 
<dd>Run when a window is resized. This may be after the <var>client-resized</var> hook is run.</dd> 
<dt>window-unlinked</dt> 
<dd>Run when a window is unlinked from a session.</dd>
</dl>
<p>Hooks are managed with these commands:</p>
<dl> 
<dt><code>set-hook</code> [<code>-agpRuw</code>] [<code>-t</code> <var>target-pane</var>] <var>hook-name</var> [<var>command</var>]</dt> 
<dd>Without <code>-R</code>, sets (or with <code>-u</code> unsets) hook <var>hook-name</var> to <var>command</var>. The flags are the same as for <code>set-option</code>. <p>With <code>-R</code>, run <var>hook-name</var> immediately.</p> </dd> 
<dt><code>show-hooks</code> [<code>-gpw</code>] [<code>-t</code> <var>target-pane</var>] [<var>hook</var>]</dt> 
<dd>Shows hooks. The flags are the same as for <code>show-options</code>.</dd>
</dl> <h2>MOUSE SUPPORT</h2>
<p>If the <code>mouse</code> option is on (the default is off), <code>tmux</code> allows mouse events to be bound as keys. The name of each key is made up of a mouse event (such as ‘<code>MouseUp1</code>’) and a location suffix, one of the following:</p>
<table> <tr> <td><code>Pane</code></td> <td>the contents of a pane</td> </tr> <tr> <td><code>Border</code></td> <td>a pane border</td> </tr> <tr> <td><code>Status</code></td> <td>the status line window list</td> </tr> <tr> <td><code>StatusLeft</code></td> <td>the left part of the status line</td> </tr> <tr> <td><code>StatusRight</code></td> <td>the right part of the status line</td> </tr> <tr> <td><code>StatusDefault</code></td> <td>any other part of the status line</td> </tr> <tr> <td><code>ScrollbarSlider</code></td> <td>the scrollbar slider</td> </tr> <tr> <td><code>ScrollbarUp</code></td> <td>above the scrollbar slider</td> </tr> <tr> <td><code>ScrollbarDown</code></td> <td>below the scrollbar slider</td> </tr> <tr> <td><code>ControlN</code></td> <td>on control range N</td> </tr>
</table>
<p>See the STYLES section for information on control ranges.</p>
<p>The following mouse events are available:</p>
<table> <tr> <td><code>WheelUp</code></td> <td>WheelDown</td> <td></td> </tr> <tr> <td><code>MouseDown1</code></td> <td>MouseUp1</td> <td>MouseDrag1</td> <td>MouseDragEnd1</td> </tr> <tr> <td><code>MouseDown2</code></td> <td>MouseUp2</td> <td>MouseDrag2</td> <td>MouseDragEnd2</td> </tr> <tr> <td><code>MouseDown3</code></td> <td>MouseUp3</td> <td>MouseDrag3</td> <td>MouseDragEnd3</td> </tr> <tr> <td><code>SecondClick1</code></td> <td>SecondClick2</td> <td>SecondClick3</td> </tr> <tr> <td><code>DoubleClick1</code></td> <td>DoubleClick2</td> <td>DoubleClick3</td> </tr> <tr> <td><code>TripleClick1</code></td> <td>TripleClick2</td> <td>TripleClick3</td> </tr>
</table>
<p>The ‘<code>SecondClick</code>’ events are fired for the second click of a double click, even if there may be a third click which will fire ‘<code>TripleClick</code>’ instead of ‘<code>DoubleClick</code>’.</p>
<p>Each should be suffixed with a location, for example ‘<code>MouseDown1Status</code>’.</p>
<p>The special token ‘<code>{mouse}</code>’ or ‘<code>=</code>’ may be used as <var>target-window</var> or <var>target-pane</var> in commands bound to mouse key bindings. It resolves to the window or pane over which the mouse event took place (for example, the window in the status line over which button 1 was released for a ‘<code>MouseUp1Status</code>’ binding, or the pane over which the wheel was scrolled for a ‘<code>WheelDownPane</code>’ binding).</p>
<p>The <code>send-keys</code> <code>-M</code> flag may be used to forward a mouse event to a pane.</p>
<p>The default key bindings allow the mouse to be used to select and resize panes, to copy text and to change window using the status line. These take effect if the <code>mouse</code> option is turned on.</p> <h2>FORMATS</h2>
<p>Certain commands accept the <code>-F</code> flag with a <var>format</var> argument. This is a string which controls the output format of the command. Format variables are enclosed in ‘<code>#{</code>’ and ‘<code>}</code>’, for example ‘<code>#{session_name}</code>’. The possible variables are listed in the table below, or the name of a <code>tmux</code> option may be used for an option's value, or the name of an environment variable. Some variables have a shorter alias such as ‘<code>#S</code>’; ‘<code>##</code>’ is replaced by a single ‘<code>#</code>’, ‘<code>#,</code>’ by a ‘<code>,</code>’ and ‘<code>#}</code>’ by a ‘<code>}</code>’.</p>
<p>Conditionals are available by prefixing with ‘<code>?</code>’. For each pair of two arguments, if the variable in the first of the pair exists and is not zero, the second of the pair is chosen, otherwise it continues. If no condition from paired arguments matches, the default value is chosen. If there's an unpaired final argument, that is the default. If not, the default is the empty string. For example ‘<code>#{?session_attached,attached,not attached}</code>’ will include the string ‘<code>attached</code>’ if the session is attached and the string ‘<code>not attached</code>’ if it is unattached, or ‘<code>#{?automatic-rename,yes,no}</code>’ will include ‘<code>yes</code>’ if <code>automatic-rename</code> is enabled, or ‘<code>no</code>’ if not. ‘<code>#{?#{n:window_name},#{window_name} - }</code>’ will include the window name with a dash separator if there is a window name, or the empty string if the window name is empty. ‘<code>#{?session_format,format1,window_format,format2,format3}</code>’ will include format1 for a session format, format2 for a window format, or format3 for neither a session nor a window format. Conditionals can be nested arbitrarily. Inside a conditional, ‘<code>,</code>’ and ‘<code>}</code>’ must be escaped as ‘<code>#,</code>’ and ‘<code>#}</code>’, unless they are part of a ‘<code>#{...}</code>’ replacement. For example:</p> <pre>#{?pane_in_mode,#[fg=white#,bg=red],#[fg=red#,bg=white]}#W</pre> <p>String comparisons may be expressed by prefixing two comma-separated alternatives by ‘<code>==</code>’, ‘<code>!=</code>’, ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>&lt;=</code>’ or ‘<code>&gt;=</code>’ and a colon. For example ‘<code>#{==:#{host},myhost}</code>’ will be replaced by ‘<code>1</code>’ if running on ‘<code>myhost</code>’, otherwise by ‘<code>0</code>’. ‘<code>||</code>’ and ‘<code>&amp;&amp;</code>’ evaluate to true if any or all of the comma-separated alternatives are true, for example ‘<code>#{||:#{pane_in_mode},#{alternate_on}}</code>’. ‘<code>!</code>’ evaluates to true if the value is false and vice versa, for example ‘<code>#{!:#{pane_in_mode}}</code>’. ‘<code>!!</code>’ converts a value to a canonical boolean form, 1 for true and 0 for false, for example ‘<code>#{!!:non-empty string}</code>’ evaluates to 1.</p>
<p>An ‘<code>m</code>’ specifies a <a href="/docs/linux/man/7-glob/">glob</a>(7) pattern or regular expression comparison. The first argument is the pattern and the second the string to compare. An optional argument specifies flags: ‘<code>r</code>’ means the pattern is a regular expression instead of the default <a href="/docs/linux/man/7-glob/">glob</a>(7) pattern, and ‘<code>i</code>’ means to ignore case. For example: ‘<code>#{m:*foo*,#{host}}</code>’ or ‘<code>#{m/ri:^A,MYVAR}</code>’. A ‘<code>C</code>’ performs a search for a <a href="/docs/linux/man/7-glob/">glob</a>(7) pattern or regular expression in the pane content and evaluates to zero if not found, or a line number if found. Like ‘<code>m</code>’, an ‘<code>r</code>’ flag means search for a regular expression and ‘<code>i</code>’ ignores case. For example: ‘<code>#{C/r:^Start}</code>’</p>
<p>Numeric operators may be performed by prefixing two comma-separated alternatives with an ‘<code>e</code>’ and an operator. An optional ‘<code>f</code>’ flag may be given after the operator to use floating point numbers, otherwise integers are used. This may be followed by a number giving the number of decimal places to use for the result. The available operators are: addition ‘<code>+</code>’, subtraction ‘<code>-</code>’, multiplication ‘<code>*</code>’, division ‘<code>/</code>’, modulus ‘<code>m</code>’ or ‘<code>%</code>’ (note that ‘<code>%</code>’ must be escaped as ‘<code>%%</code>’ in formats which are also expanded by <a href="/docs/linux/man/3-strftime/">strftime</a>(3)) and numeric comparison operators ‘<code>==</code>’, ‘<code>!=</code>’, ‘<code>&lt;</code>’, ‘<code>&lt;=</code>’, ‘<code>&gt;</code>’ and ‘<code>&gt;=</code>’. For example, ‘<code>#{e|*|f|4:5.5,3}</code>’ multiplies 5.5 by 3 for a result with four decimal places and ‘<code>#{e|%%:7,3}</code>’ returns the modulus of 7 and 3. ‘<code>a</code>’ replaces a numeric argument by its ASCII equivalent, so ‘<code>#{a:98}</code>’ results in ‘<code>b</code>’. ‘<code>c</code>’ replaces a <code>tmux</code> colour by its six-digit hexadecimal RGB value.</p>
<p>A limit may be placed on the length of the resultant string by prefixing it by an ‘<code>=</code>’, a number and a colon. Positive numbers count from the start of the string and negative from the end, so ‘<code>#{=5:pane_title}</code>’ will include at most the first five characters of the pane title, or ‘<code>#{=-5:pane_title}</code>’ the last five characters. A suffix or prefix may be given as a second argument - if provided then it is appended or prepended to the string if the length has been trimmed, for example ‘<code>#{=/5/...:pane_title}</code>’ will append ‘<code>...</code>’ if the pane title is more than five characters. Similarly, ‘<code>p</code>’ pads the string to a given width, for example ‘<code>#{p10:pane_title}</code>’ will result in a width of at least 10 characters. A positive width pads on the left, a negative on the right. ‘<code>n</code>’ expands to the length of the variable and ‘<code>w</code>’ to its width when displayed, for example ‘<code>#{n:window_name}</code>’. ‘<code>R</code>’ repeats the first argument by a number of times given by the second argument, so ‘<code>#{R:a,3}</code>’ will result in ‘<code>aaa</code>’.</p>
<p>Prefixing a time variable with ‘<code>t:</code>’ will convert it to a string, so if ‘<code>#{window_activity}</code>’ gives ‘<code>1445765102</code>’, ‘<code>#{t:window_activity}</code>’ gives ‘<code>Sun Oct 25 09:25:02 2015</code>’. Adding ‘<code>p (</code>’ ‘<code>`t/p`</code>’) will use shorter but less accurate time format for times in the past. A custom format may be given using an ‘<code>f</code>’ suffix (note that ‘<code>%</code>’ must be escaped as ‘<code>%%</code>’ if the format is separately being passed through <a href="/docs/linux/man/3-strftime/">strftime</a>(3), for example in the <code>status-left</code> option): ‘<code>#{t/f/%%H#:%%M:window_activity}</code>’, see <a href="/docs/linux/man/3-strftime/">strftime</a>(3).</p>
<p>The ‘<code>b:</code>’ and ‘<code>d:</code>’ prefixes are <a href="/docs/linux/man/3-basename/">basename</a>(3) and <a href="/docs/linux/man/3-dirname/">dirname</a>(3) of the variable respectively. ‘<code>q:</code>’ will escape <a href="/docs/linux/man/1-sh/">sh</a>(1) special characters; with a ‘<code>h</code>’ suffix, escape hash characters (so ‘<code>#</code>’ becomes ‘<code>##</code>’); or with ‘<code>a</code>’ escape <code>tmux</code> command arguments. ‘<code>E:</code>’ will expand the format twice, for example ‘<code>#{E:status-left}</code>’ is the result of expanding the content of the <code>status-left</code> option rather than the option itself. ‘<code>T:</code>’ is like ‘<code>E:</code>’ but also expands <a href="/docs/linux/man/3-strftime/">strftime</a>(3) specifiers. ‘<code>S:</code>’, ‘<code>W:</code>’, ‘<code>P:</code>’ or ‘<code>L:</code>’ will loop over each session, window, pane or client and insert the format once for each. ‘<code>L:</code>’, ‘<code>S:</code>’ and ‘<code>W:</code>’ can take an optional sort argument ‘<code>/i</code>’, ‘<code>/n</code>’, ‘<code>/t</code>’ to sort by index, name, or last activity time; additionally ‘<code>/r</code>’ to sort in reverse order. ‘<code>/r</code>’ can also be used with ‘<code>P:</code>’ to reverse the sort order by pane index. For example, ‘<code>S/nr:</code>’ to sort sessions by name in reverse order. For each, two comma-separated formats may be given: the second is used for the current window, active pane, or active session. For example, to get a list of windows formatted like the status line:</p> <pre>#{W:#{E:window-status-format} ,#{E:window-status-current-format} }</pre> <p>Within the ‘<code>W:</code>’ loop, user options (‘<code>@name</code>’) from neighboring windows are available with a ‘<code>next_</code>’ or ‘<code>prev_</code>’ prefix, for example a user option ‘<code>@color</code>’ on the next window is available as ‘<code>next_@color</code>’.</p>
<p>‘<code>N:</code>’ checks if a window (without any suffix or with the ‘<code>w</code>’ suffix) or a session (with the ‘<code>s</code>’ suffix) name exists, for example ‘<code>`N/w:foo`</code>’ is replaced with 1 if a window named ‘<code>foo</code>’ exists.</p>
<p>A prefix of the form ‘<code>s/foo/bar/:</code>’ will substitute ‘<code>foo</code>’ with ‘<code>bar</code>’ throughout. The first argument may be an extended regular expression and a final argument may be ‘<code>i</code>’ to ignore case, for example ‘<code>s/a(.)/\1x/i:</code>’ would change ‘<code>abABab</code>’ into ‘<code>bxBxbx</code>’. A different delimiter character may also be used, to avoid collisions with literal slashes in the pattern. For example, ‘<code>s|foo/|bar/|:</code>’ will substitute ‘<code>foo/</code>’ with ‘<code>bar/</code>’ throughout.</p>
<p>Multiple modifiers may be separated with a semicolon (;) as in ‘<code>#{T;=10:status-left}</code>’, which limits the resulting <a href="/docs/linux/man/3-strftime/">strftime</a>(3) -expanded string to at most 10 characters.</p>
<p>In addition, the last line of a shell command's output may be inserted using ‘<code>#()</code>’. For example, ‘<code>#(uptime)</code>’ will insert the system's uptime. When constructing formats, <code>tmux</code> does not wait for ‘<code>#()</code>’ commands to finish; instead, the previous result from running the same command is used, or a placeholder if the command has not been run before. If the command hasn't exited, the most recent line of output will be used, but the status line will not be updated more than once a second. Commands are executed using /bin/sh and with the <code>tmux</code> global environment set (see the GLOBAL AND SESSION ENVIRONMENT section).</p>
<p>An ‘<code>l</code>’ specifies that a string should be interpreted literally and not expanded. For example ‘<code>#{l:#{?pane_in_mode,yes,no}}</code>’ will be replaced by ‘<code>#{?pane_in_mode,yes,no}</code>’.</p>
<p>The following variables are available, where appropriate:</p>
<table> <tr> <td><b>Variable name</b></td> <td><b>Alias</b></td> <td><b>Replaced with</b></td> </tr> <tr> <td><code>active_window_index</code></td> <td></td> <td>Index of active window in session</td> </tr> <tr> <td><code>alternate_on</code></td> <td></td> <td>1 if pane is in alternate screen</td> </tr> <tr> <td><code>alternate_saved_x</code></td> <td></td> <td>Saved cursor X in alternate screen</td> </tr> <tr> <td><code>alternate_saved_y</code></td> <td></td> <td>Saved cursor Y in alternate screen</td> </tr> <tr> <td><code>bracket_paste_flag</code></td> <td></td> <td>Pane bracketed paste flag</td> </tr> <tr> <td><code>buffer_created</code></td> <td></td> <td>Time buffer created</td> </tr> <tr> <td><code>buffer_full</code></td> <td></td> <td>Full buffer content</td> </tr> <tr> <td><code>buffer_name</code></td> <td></td> <td>Name of buffer</td> </tr> <tr> <td><code>buffer_sample</code></td> <td></td> <td>Sample of start of buffer</td> </tr> <tr> <td><code>buffer_size</code></td> <td></td> <td>Size of the specified buffer in bytes</td> </tr> <tr> <td><code>client_activity</code></td> <td></td> <td>Time client last had activity</td> </tr> <tr> <td><code>client_cell_height</code></td> <td></td> <td>Height of each client cell in pixels</td> </tr> <tr> <td><code>client_cell_width</code></td> <td></td> <td>Width of each client cell in pixels</td> </tr> <tr> <td><code>client_control_mode</code></td> <td></td> <td>1 if client is in control mode</td> </tr> <tr> <td><code>client_created</code></td> <td></td> <td>Time client created</td> </tr> <tr> <td><code>client_discarded</code></td> <td></td> <td>Bytes discarded when client behind</td> </tr> <tr> <td><code>client_flags</code></td> <td></td> <td>List of client flags</td> </tr> <tr> <td><code>client_height</code></td> <td></td> <td>Height of client</td> </tr> <tr> <td><code>client_key_table</code></td> <td></td> <td>Current key table</td> </tr> <tr> <td><code>client_last_session</code></td> <td></td> <td>Name of the client's last session</td> </tr> <tr> <td><code>client_name</code></td> <td></td> <td>Name of client</td> </tr> <tr> <td><code>client_pid</code></td> <td></td> <td>PID of client process</td> </tr> <tr> <td><code>client_prefix</code></td> <td></td> <td>1 if prefix key has been pressed</td> </tr> <tr> <td><code>client_readonly</code></td> <td></td> <td>1 if client is read-only</td> </tr> <tr> <td><code>client_session</code></td> <td></td> <td>Name of the client's session</td> </tr> <tr> <td><code>client_termfeatures</code></td> <td></td> <td>Terminal features of client, if any</td> </tr> <tr> <td><code>client_termname</code></td> <td></td> <td>Terminal name of client</td> </tr> <tr> <td><code>client_termtype</code></td> <td></td> <td>Terminal type of client, if available</td> </tr> <tr> <td><code>client_tty</code></td> <td></td> <td>Pseudo terminal of client</td> </tr> <tr> <td><code>client_uid</code></td> <td></td> <td>UID of client process</td> </tr> <tr> <td><code>client_user</code></td> <td></td> <td>User of client process</td> </tr> <tr> <td><code>client_utf8</code></td> <td></td> <td>1 if client supports UTF-8</td> </tr> <tr> <td><code>client_width</code></td> <td></td> <td>Width of client</td> </tr> <tr> <td><code>client_written</code></td> <td></td> <td>Bytes written to client</td> </tr> <tr> <td><code>command</code></td> <td></td> <td>Name of command in use, if any</td> </tr> <tr> <td><code>command_list_alias</code></td> <td></td> <td>Command alias if listing commands</td> </tr> <tr> <td><code>command_list_name</code></td> <td></td> <td>Command name if listing commands</td> </tr> <tr> <td><code>command_list_usage</code></td> <td></td> <td>Command usage if listing commands</td> </tr> <tr> <td><code>config_files</code></td> <td></td> <td>List of configuration files loaded</td> </tr> <tr> <td><code>cursor_blinking</code></td> <td></td> <td>1 if the cursor is blinking</td> </tr> <tr> <td><code>copy_cursor_hyperlink</code></td> <td></td> <td>Hyperlink under cursor in copy mode</td> </tr> <tr> <td><code>copy_cursor_line</code></td> <td></td> <td>Line the cursor is on in copy mode</td> </tr> <tr> <td><code>copy_cursor_word</code></td> <td></td> <td>Word under cursor in copy mode</td> </tr> <tr> <td><code>copy_cursor_x</code></td> <td></td> <td>Cursor X position in copy mode</td> </tr> <tr> <td><code>copy_cursor_y</code></td> <td></td> <td>Cursor Y position in copy mode</td> </tr> <tr> <td><code>copy_position</code></td> <td></td> <td>Position shown in the copy mode indicator</td> </tr> <tr> <td><code>copy_position_limit</code></td> <td></td> <td>Limit shown in the copy mode indicator</td> </tr> <tr> <td><code>current_file</code></td> <td></td> <td>Current configuration file</td> </tr> <tr> <td><code>cursor_character</code></td> <td></td> <td>Character at cursor in pane</td> </tr> <tr> <td><code>cursor_colour</code></td> <td></td> <td>Cursor colour in pane</td> </tr> <tr> <td><code>cursor_flag</code></td> <td></td> <td>Pane cursor flag</td> </tr> <tr> <td><code>cursor_shape</code></td> <td></td> <td>Cursor shape in pane</td> </tr> <tr> <td><code>cursor_very_visible</code></td> <td></td> <td>1 if the cursor is in very visible mode</td> </tr> <tr> <td><code>cursor_x</code></td> <td></td> <td>Cursor X position in pane</td> </tr> <tr> <td><code>cursor_y</code></td> <td></td> <td>Cursor Y position in pane</td> </tr> <tr> <td><code>history_bytes</code></td> <td></td> <td>Number of bytes in window history</td> </tr> <tr> <td><code>history_limit</code></td> <td></td> <td>Maximum window history lines</td> </tr> <tr> <td><code>history_size</code></td> <td></td> <td>Size of history in lines</td> </tr> <tr> <td><code>hook</code></td> <td></td> <td>Name of running hook, if any</td> </tr> <tr> <td><code>hook_client</code></td> <td></td> <td>Name of client where hook was run, if any</td> </tr> <tr> <td><code>hook_pane</code></td> <td></td> <td>ID of pane where hook was run, if any</td> </tr> <tr> <td><code>hook_session</code></td> <td></td> <td>ID of session where hook was run, if any</td> </tr> <tr> <td><code>hook_session_name</code></td> <td></td> <td>Name of session where hook was run, if any</td> </tr> <tr> <td><code>hook_window</code></td> <td></td> <td>ID of window where hook was run, if any</td> </tr> <tr> <td><code>hook_window_name</code></td> <td></td> <td>Name of window where hook was run, if any</td> </tr> <tr> <td><code>host</code></td> <td>#H</td> <td>Hostname of local host</td> </tr> <tr> <td><code>host_short</code></td> <td>#h</td> <td>Hostname of local host (no domain name)</td> </tr> <tr> <td><code>insert_flag</code></td> <td></td> <td>Pane insert flag</td> </tr> <tr> <td><code>key_string</code></td> <td></td> <td>String representation of the key binding</td> </tr> <tr> <td><code>key_repeat</code></td> <td></td> <td>1 if key binding is repeatable</td> </tr> <tr> <td><code>key_note</code></td> <td></td> <td>Note of the key binding</td> </tr> <tr> <td><code>key_prefix</code></td> <td></td> <td>Global key prefix</td> </tr> <tr> <td><code>key_table</code></td> <td></td> <td>Table name of the key binding</td> </tr> <tr> <td><code>key_command</code></td> <td></td> <td>Command of the key binding</td> </tr> <tr> <td><code>key_has_repeat</code></td> <td></td> <td>1 if list contain a repeatable key</td> </tr> <tr> <td><code>key_string_width</code></td> <td></td> <td>Maximum key_string width in list</td> </tr> <tr> <td><code>key_table_width</code></td> <td></td> <td>Maximum key_table width in list</td> </tr> <tr> <td><code>keypad_cursor_flag</code></td> <td></td> <td>Pane keypad cursor flag</td> </tr> <tr> <td><code>keypad_flag</code></td> <td></td> <td>Pane keypad flag</td> </tr> <tr> <td><code>last_window_index</code></td> <td></td> <td>Index of last window in session</td> </tr> <tr> <td><code>line</code></td> <td></td> <td>Line number in the list</td> </tr> <tr> <td><code>loop_last_flag</code></td> <td></td> <td>1 if last window, pane, session, client in the W:, P:, S:, or L: loop</td> </tr> <tr> <td><code>mouse_all_flag</code></td> <td></td> <td>Pane mouse all flag</td> </tr> <tr> <td><code>mouse_any_flag</code></td> <td></td> <td>Pane mouse any flag</td> </tr> <tr> <td><code>mouse_button_flag</code></td> <td></td> <td>Pane mouse button flag</td> </tr> <tr> <td><code>mouse_hyperlink</code></td> <td></td> <td>Hyperlink under mouse, if any</td> </tr> <tr> <td><code>mouse_line</code></td> <td></td> <td>Line under mouse, if any</td> </tr> <tr> <td><code>mouse_sgr_flag</code></td> <td></td> <td>Pane mouse SGR flag</td> </tr> <tr> <td><code>mouse_standard_flag</code></td> <td></td> <td>Pane mouse standard flag</td> </tr> <tr> <td><code>mouse_status_line</code></td> <td></td> <td>Status line on which mouse event took place</td> </tr> <tr> <td><code>mouse_status_range</code></td> <td></td> <td>Range type or argument of mouse event on status line</td> </tr> <tr> <td><code>mouse_utf8_flag</code></td> <td></td> <td>Pane mouse UTF-8 flag</td> </tr> <tr> <td><code>mouse_word</code></td> <td></td> <td>Word under mouse, if any</td> </tr> <tr> <td><code>mouse_x</code></td> <td></td> <td>Mouse X position, if any</td> </tr> <tr> <td><code>mouse_y</code></td> <td></td> <td>Mouse Y position, if any</td> </tr> <tr> <td><code>next_session_id</code></td> <td></td> <td>Unique session ID for next new session</td> </tr> <tr> <td><code>next_window_active</code></td> <td></td> <td>1 if next window in W: loop is active</td> </tr> <tr> <td><code>next_window_index</code></td> <td></td> <td>Index of next window in W: loop</td> </tr> <tr> <td><code>origin_flag</code></td> <td></td> <td>Pane origin flag</td> </tr> <tr> <td><code>pane_active</code></td> <td></td> <td>1 if active pane</td> </tr> <tr> <td><code>pane_at_bottom</code></td> <td></td> <td>1 if pane is at the bottom of window</td> </tr> <tr> <td><code>pane_at_left</code></td> <td></td> <td>1 if pane is at the left of window</td> </tr> <tr> <td><code>pane_at_right</code></td> <td></td> <td>1 if pane is at the right of window</td> </tr> <tr> <td><code>pane_at_top</code></td> <td></td> <td>1 if pane is at the top of window</td> </tr> <tr> <td><code>pane_bg</code></td> <td></td> <td>Pane background colour</td> </tr> <tr> <td><code>pane_bottom</code></td> <td></td> <td>Bottom of pane</td> </tr> <tr> <td><code>pane_current_command</code></td> <td></td> <td>Current command if available</td> </tr> <tr> <td><code>pane_current_path</code></td> <td></td> <td>Current path if available</td> </tr> <tr> <td><code>pane_dead</code></td> <td></td> <td>1 if pane is dead</td> </tr> <tr> <td><code>pane_dead_signal</code></td> <td></td> <td>Exit signal of process in dead pane</td> </tr> <tr> <td><code>pane_dead_status</code></td> <td></td> <td>Exit status of process in dead pane</td> </tr> <tr> <td><code>pane_dead_time</code></td> <td></td> <td>Exit time of process in dead pane</td> </tr> <tr> <td><code>pane_fg</code></td> <td></td> <td>Pane foreground colour</td> </tr> <tr> <td><code>pane_flags</code></td> <td></td> <td>Pane flags</td> </tr> <tr> <td><code>pane_floating_flag</code></td> <td></td> <td>1 if pane is floating</td> </tr> <tr> <td><code>pane_format</code></td> <td></td> <td>1 if format is for a pane</td> </tr> <tr> <td><code>pane_height</code></td> <td></td> <td>Height of pane</td> </tr> <tr> <td><code>pane_id</code></td> <td>#D</td> <td>Unique pane ID</td> </tr> <tr> <td><code>pane_in_mode</code></td> <td></td> <td>Number of modes pane is in</td> </tr> <tr> <td><code>pane_index</code></td> <td>#P</td> <td>Index of pane</td> </tr> <tr> <td><code>pane_input_off</code></td> <td></td> <td>1 if input to pane is disabled</td> </tr> <tr> <td><code>pane_key_mode</code></td> <td></td> <td>Extended key reporting mode in this pane</td> </tr> <tr> <td><code>pane_last</code></td> <td></td> <td>1 if last pane</td> </tr> <tr> <td><code>pane_left</code></td> <td></td> <td>Left of pane</td> </tr> <tr> <td><code>pane_marked</code></td> <td></td> <td>1 if this is the marked pane</td> </tr> <tr> <td><code>pane_marked_set</code></td> <td></td> <td>1 if a marked pane is set</td> </tr> <tr> <td><code>pane_mode</code></td> <td></td> <td>Name of pane mode, if any</td> </tr> <tr> <td><code>pane_path</code></td> <td></td> <td>Path of pane (can be set by application)</td> </tr> <tr> <td><code>pane_pid</code></td> <td></td> <td>PID of first process in pane</td> </tr> <tr> <td><code>pane_pipe</code></td> <td></td> <td>1 if pane is being piped</td> </tr> <tr> <td><code>pane_pipe_pid</code></td> <td></td> <td>PID of pipe process, if any</td> </tr> <tr> <td><code>pane_pb_state</code></td> <td></td> <td>Pane progress bar state, one of hidden, normal, error, indeterminate, paused (can be set by application)</td> </tr> <tr> <td><code>pane_pb_progress</code></td> <td></td> <td>Pane progress bar progress percentage (can be set by application)</td> </tr> <tr> <td><code>pane_right</code></td> <td></td> <td>Right of pane</td> </tr> <tr> <td><code>pane_search_string</code></td> <td></td> <td>Last search string in copy mode</td> </tr> <tr> <td><code>pane_start_command</code></td> <td></td> <td>Command pane started with</td> </tr> <tr> <td><code>pane_start_path</code></td> <td></td> <td>Path pane started with</td> </tr> <tr> <td><code>pane_synchronized</code></td> <td></td> <td>1 if pane is synchronized</td> </tr> <tr> <td><code>pane_tabs</code></td> <td></td> <td>Pane tab positions</td> </tr> <tr> <td><code>pane_title</code></td> <td>#T</td> <td>Title of pane (can be set by application)</td> </tr> <tr> <td><code>pane_top</code></td> <td></td> <td>Top of pane</td> </tr> <tr> <td><code>pane_tty</code></td> <td></td> <td>Pseudo terminal of pane</td> </tr> <tr> <td><code>pane_unseen_changes</code></td> <td></td> <td>1 if there were changes in pane while in mode</td> </tr> <tr> <td><code>pane_width</code></td> <td></td> <td>Width of pane</td> </tr> <tr> <td><code>pane_x</code></td> <td></td> <td>X position of pane</td> </tr> <tr> <td><code>pane_y</code></td> <td></td> <td>Y position of pane</td> </tr> <tr> <td><code>pane_z</code></td> <td></td> <td>Z position of pane</td> </tr> <tr> <td><code>pane_zoomed_flag</code></td> <td></td> <td>1 if pane is zoomed</td> </tr> <tr> <td><code>pid</code></td> <td></td> <td>Server PID</td> </tr> <tr> <td><code>prev_window_active</code></td> <td></td> <td>1 if previous window in W: loop is active</td> </tr> <tr> <td><code>prev_window_index</code></td> <td></td> <td>Index of previous window in W: loop</td> </tr> <tr> <td><code>rectangle_toggle</code></td> <td></td> <td>1 if rectangle selection is activated</td> </tr> <tr> <td><code>scroll_position</code></td> <td></td> <td>Scroll position in copy mode</td> </tr> <tr> <td><code>scroll_region_lower</code></td> <td></td> <td>Bottom of scroll region in pane</td> </tr> <tr> <td><code>scroll_region_upper</code></td> <td></td> <td>Top of scroll region in pane</td> </tr> <tr> <td><code>search_count</code></td> <td></td> <td>Count of search results</td> </tr> <tr> <td><code>search_count_partial</code></td> <td></td> <td>1 if search count is partial count</td> </tr> <tr> <td><code>search_match</code></td> <td></td> <td>Search match if any</td> </tr> <tr> <td><code>search_present</code></td> <td></td> <td>1 if search started in copy mode</td> </tr> <tr> <td><code>selection_active</code></td> <td></td> <td>1 if selection started and changes with the cursor in copy mode</td> </tr> <tr> <td><code>selection_end_x</code></td> <td></td> <td>X position of the end of the selection</td> </tr> <tr> <td><code>selection_end_y</code></td> <td></td> <td>Y position of the end of the selection</td> </tr> <tr> <td><code>selection_mode</code></td> <td></td> <td>Selection mode</td> </tr> <tr> <td><code>selection_present</code></td> <td></td> <td>1 if selection started in copy mode</td> </tr> <tr> <td><code>selection_start_x</code></td> <td></td> <td>X position of the start of the selection</td> </tr> <tr> <td><code>selection_start_y</code></td> <td></td> <td>Y position of the start of the selection</td> </tr> <tr> <td><code>server_sessions</code></td> <td></td> <td>Number of sessions</td> </tr> <tr> <td><code>session_active</code></td> <td></td> <td>1 if session active</td> </tr> <tr> <td><code>session_activity</code></td> <td></td> <td>Time of session last activity</td> </tr> <tr> <td><code>session_activity_flag</code></td> <td></td> <td>1 if any window in session has activity</td> </tr> <tr> <td><code>session_alerts</code></td> <td></td> <td>List of window indexes with alerts</td> </tr> <tr> <td><code>session_attached</code></td> <td></td> <td>Number of clients session is attached to</td> </tr> <tr> <td><code>session_attached_list</code></td> <td></td> <td>List of clients session is attached to</td> </tr> <tr> <td><code>session_bell_flag</code></td> <td></td> <td>1 if any window in session has bell</td> </tr> <tr> <td><code>session_created</code></td> <td></td> <td>Time session created</td> </tr> <tr> <td><code>session_format</code></td> <td></td> <td>1 if format is for a session</td> </tr> <tr> <td><code>session_group</code></td> <td></td> <td>Name of session group</td> </tr> <tr> <td><code>session_group_attached</code></td> <td></td> <td>Number of clients sessions in group are attached to</td> </tr> <tr> <td><code>session_group_attached_list</code></td> <td></td> <td>List of clients sessions in group are attached to</td> </tr> <tr> <td><code>session_group_list</code></td> <td></td> <td>List of sessions in group</td> </tr> <tr> <td><code>session_group_many_attached</code></td> <td></td> <td>1 if multiple clients attached to sessions in group</td> </tr> <tr> <td><code>session_group_size</code></td> <td></td> <td>Size of session group</td> </tr> <tr> <td><code>session_grouped</code></td> <td></td> <td>1 if session in a group</td> </tr> <tr> <td><code>session_id</code></td> <td></td> <td>Unique session ID</td> </tr> <tr> <td><code>session_last_attached</code></td> <td></td> <td>Time session last attached</td> </tr> <tr> <td><code>session_many_attached</code></td> <td></td> <td>1 if multiple clients attached</td> </tr> <tr> <td><code>session_marked</code></td> <td></td> <td>1 if this session contains the marked pane</td> </tr> <tr> <td><code>session_name</code></td> <td>#S</td> <td>Name of session</td> </tr> <tr> <td><code>session_path</code></td> <td></td> <td>Working directory of session</td> </tr> <tr> <td><code>session_silence_flag</code></td> <td></td> <td>1 if any window in session has silence alert</td> </tr> <tr> <td><code>session_stack</code></td> <td></td> <td>Window indexes in most recent order</td> </tr> <tr> <td><code>session_windows</code></td> <td></td> <td>Number of windows in session</td> </tr> <tr> <td><code>socket_path</code></td> <td></td> <td>Server socket path</td> </tr> <tr> <td><code>sixel_support</code></td> <td></td> <td>1 if server has support for SIXEL</td> </tr> <tr> <td><code>start_time</code></td> <td></td> <td>Server start time</td> </tr> <tr> <td><code>synchronized_output_flag</code></td> <td></td> <td>1 if pane has synchronized output enabled</td> </tr> <tr> <td><code>uid</code></td> <td></td> <td>Server UID</td> </tr> <tr> <td><code>user</code></td> <td></td> <td>Server user</td> </tr> <tr> <td><code>version</code></td> <td></td> <td>Server version</td> </tr> <tr> <td><code>window_active</code></td> <td></td> <td>1 if window active</td> </tr> <tr> <td><code>window_active_clients</code></td> <td></td> <td>Number of clients viewing this window</td> </tr> <tr> <td><code>window_active_clients_list</code></td> <td></td> <td>List of clients viewing this window</td> </tr> <tr> <td><code>window_active_sessions</code></td> <td></td> <td>Number of sessions on which this window is active</td> </tr> <tr> <td><code>window_active_sessions_list</code></td> <td></td> <td>List of sessions on which this window is active</td> </tr> <tr> <td><code>window_activity</code></td> <td></td> <td>Time of window last activity</td> </tr> <tr> <td><code>window_activity_flag</code></td> <td></td> <td>1 if window has activity</td> </tr> <tr> <td><code>window_bell_flag</code></td> <td></td> <td>1 if window has bell</td> </tr> <tr> <td><code>window_bigger</code></td> <td></td> <td>1 if window is larger than client</td> </tr> <tr> <td><code>window_cell_height</code></td> <td></td> <td>Height of each cell in pixels</td> </tr> <tr> <td><code>window_cell_width</code></td> <td></td> <td>Width of each cell in pixels</td> </tr> <tr> <td><code>window_end_flag</code></td> <td></td> <td>1 if window has the highest index</td> </tr> <tr> <td><code>window_flags</code></td> <td>#F</td> <td>Window flags with # escaped as ##</td> </tr> <tr> <td><code>window_format</code></td> <td></td> <td>1 if format is for a window</td> </tr> <tr> <td><code>window_height</code></td> <td></td> <td>Height of window</td> </tr> <tr> <td><code>window_id</code></td> <td></td> <td>Unique window ID</td> </tr> <tr> <td><code>window_index</code></td> <td>#I</td> <td>Index of window</td> </tr> <tr> <td><code>window_last_flag</code></td> <td></td> <td>1 if window is the last used</td> </tr> <tr> <td><code>window_layout</code></td> <td></td> <td>Window layout description, ignoring zoomed window panes</td> </tr> <tr> <td><code>window_linked</code></td> <td></td> <td>1 if window is linked across sessions</td> </tr> <tr> <td><code>window_linked_sessions</code></td> <td></td> <td>Number of sessions this window is linked to</td> </tr> <tr> <td><code>window_linked_sessions_list</code></td> <td></td> <td>List of sessions this window is linked to</td> </tr> <tr> <td><code>window_marked_flag</code></td> <td></td> <td>1 if window contains the marked pane</td> </tr> <tr> <td><code>window_name</code></td> <td>#W</td> <td>Name of window</td> </tr> <tr> <td><code>window_offset_x</code></td> <td></td> <td>X offset into window if larger than client</td> </tr> <tr> <td><code>window_offset_y</code></td> <td></td> <td>Y offset into window if larger than client</td> </tr> <tr> <td><code>window_panes</code></td> <td></td> <td>Number of panes in window</td> </tr> <tr> <td><code>window_raw_flags</code></td> <td></td> <td>Window flags with nothing escaped</td> </tr> <tr> <td><code>window_silence_flag</code></td> <td></td> <td>1 if window has silence alert</td> </tr> <tr> <td><code>window_stack_index</code></td> <td></td> <td>Index in session most recent stack</td> </tr> <tr> <td><code>window_start_flag</code></td> <td></td> <td>1 if window has the lowest index</td> </tr> <tr> <td><code>window_visible_layout</code></td> <td></td> <td>Window layout description, respecting zoomed window panes</td> </tr> <tr> <td><code>window_width</code></td> <td></td> <td>Width of window</td> </tr> <tr> <td><code>window_zoomed_flag</code></td> <td></td> <td>1 if window is zoomed</td> </tr> <tr> <td><code>wrap_flag</code></td> <td></td> <td>Pane wrap flag</td> </tr>
</table> <h2>STYLES</h2>
<p><code>tmux</code> offers various options to specify the colour and attributes of aspects of the interface, for example <code>status-style</code> for the status line. In addition, embedded styles may be specified in format options, such as <code>status-left</code>, by enclosing them in ‘<code>#[</code>’ and ‘<code>]</code>’.</p>
<p>A style may be the single term ‘<code>default</code>’ to specify the default style (which may come from an option, for example <code>status-style</code> in the status line) or a space or comma separated list of the following:</p>
<dl> 
<dt><code>fg=colour</code></dt> 
<dd>Set the foreground colour. The colour is one of: <code>black</code>, <code>red</code>, <code>green</code>, <code>yellow</code>, <code>blue</code>, <code>magenta</code>, <code>cyan</code>, <code>white</code>; if supported the bright variants <code>brightblack</code>, <code>brightred</code>, ...; <code>colour0</code> to <code>colour255</code> from the 256-colour set; <code>default</code> for the default colour; <code>terminal</code> for the terminal default colour; or a hexadecimal RGB string such as ‘<code>#ffffff</code>’.</dd> 
<dt><code>bg=colour</code></dt> 
<dd>Set the background colour.</dd> 
<dt><code>us=colour</code></dt> 
<dd>Set the underscore colour.</dd> 
<dt><code>none</code></dt> 
<dd>Set no attributes (turn off any active attributes).</dd> 
<dt><code>acs</code>, <code>bright</code> (or <code>bold</code>), <code>dim</code>, <code>underscore</code>, <code>blink</code>, <code>reverse</code>, <code>hidden</code>, <code>italics</code>, <code>overline</code>, <code>strikethrough</code>, <code>double-underscore</code>, <code>curly-underscore</code>, <code>dotted-underscore</code>, <code>dashed-underscore</code></dt> 
<dd>Set an attribute. Any of the attributes may be prefixed with ‘<code>no</code>’ to unset. <code>acs</code> is the terminal alternate character set.</dd> 
<dt><code>align=left</code> (or <code>noalign</code>), <code>align=centre</code>, <code>align=right</code></dt> 
<dd>Align text to the left, centre or right of the available space if appropriate.</dd> 
<dt><code>fill=colour</code></dt> 
<dd>Fill the available space with a background colour if appropriate.</dd> 
<dt><code>width=N</code></dt> 
<dd>Set the width of the styled area. <var>N</var> may be a column count or a percentage (for example ‘<code>50%</code>’).</dd> 
<dt><code>list=on</code>, <code>list=focus</code>, <code>list=left-marker</code>, <code>list=right-marker</code>, <code>nolist</code></dt> 
<dd>Mark the position of the various window list components in the <code>status-format</code> option: <code>list=on</code> marks the start of the list; <code>list=focus</code> is the part of the list that should be kept in focus if the entire list won't fit in the available space (typically the current window); <code>list=left-marker</code> and <code>list=right-marker</code> mark the text to be used to mark that text has been trimmed from the left or right of the list if there is not enough space.</dd> 
<dt><code>noattr</code></dt> 
<dd>Do not copy attributes from the default style.</dd> 
<dt><code>push-default</code>, <code>pop-default</code></dt> 
<dd>Store the current colours and attributes as the default or reset to the previous default. A <code>push-default</code> affects any subsequent use of the <code>default</code> term until a <code>pop-default</code>. Only one default may be pushed (each <code>push-default</code> replaces the previous saved default).</dd> 
<dt><code>range=left</code>, <code>range=right</code>, <code>range=session|X</code>, <code>range=window|X</code>, <code>range=pane|X</code>, <code>range=user|X</code>, <code>range=control|N</code>, <code>norange</code></dt> 
<dd>Mark a range for mouse events in the <code>status-format</code> option. When a mouse event occurs in the <code>range=left</code> or <code>range=right</code> range, the ‘<code>StatusLeft</code>’ and ‘<code>StatusRight</code>’ key bindings are triggered. <p><code>range=session|X</code>, <code>range=window|X</code> and <code>range=pane|X</code> are ranges for a session, window or pane. These trigger the ‘<code>Status</code>’ mouse key with the target session, window or pane given by the ‘<code>X</code>’ argument. ‘<code>X</code>’ is a session ID, window index in the current session or a pane ID. For these, the <code>mouse_status_range</code> format variable will be set to ‘<code>session</code>’, ‘<code>window</code>’ or ‘<code>pane</code>’.</p> <p><code>range=user|X</code> is a user-defined range; it triggers the ‘<code>Status</code>’ mouse key. The argument ‘<code>X</code>’ will be available in the <code>mouse_status_range</code> format variable. ‘<code>X</code>’ must be at most 15 bytes in length.</p> <p><code>range=control|N</code> is a set of ranges for users to define custom behavior. ‘<code>N</code>’ can be 0 through 9. When a mouse event occurs in the <code>range=control|N</code> range, the ‘<code>ControlN</code>’ key binding is triggered. See MOUSE SUPPORT for details.</p> </dd> 
<dt><code>set-default</code></dt> 
<dd>Set the current colours and attributes as the default, overwriting any previous default. The previous default cannot be restored.</dd>
</dl>
<p>Examples are:</p> <pre>fg=yellow bold underscore blink
bg=black,fg=default,noreverse</pre> <h2>NAMES AND TITLES</h2>
<p><code>tmux</code> distinguishes between names and titles. Windows and sessions have names, which may be used to specify them in targets and are displayed in the status line and various lists: the name is the <code>tmux</code> identifier for a window or session. Only panes have titles. A pane's title is typically set by the program running inside the pane using an escape sequence (like it would set the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) window title in <a href="/docs/linux/man/7-x/">X</a>(7)). Windows themselves do not have titles - a window's title is the title of its active pane. <code>tmux</code> itself may set the title of the terminal in which the client is running, see the <code>set-titles</code> option.</p>
<p>A session's name is set with the <code>new-session</code> and <code>rename-session</code> commands. A window's name is set with one of:</p>
<ol> <li>A command argument (such as <code>-n</code> for <code>new-window</code> or <code>new-session</code>).</li> <li>An escape sequence (if the <code>allow-rename</code> option is turned on): <pre>$ printf '\033kWINDOW_NAME\033\\'</pre> </li> <li>Automatic renaming, which sets the name to the active command in the window's active pane. See the <code>automatic-rename</code> option.</li>
</ol>
<p>When a pane is first created, its title is the hostname. A pane's title can be set via the title setting escape sequence, for example:</p> <pre>$ printf '\033]2;My Title\033\\'</pre> <p>It can also be modified with the <code>select-pane</code> <code>-T</code> command.</p> <h2>GLOBAL AND SESSION ENVIRONMENT</h2>
<p>When the server is started, <code>tmux</code> copies the environment into the <i>global environment</i>; in addition, each session has a <i>session environment</i>. When a window is created, the session and global environments are merged. If a variable exists in both, the value from the session environment is used. The result is the initial environment passed to the new process.</p>
<p>The <code>update-environment</code> session option may be used to update the session environment from the client when a new session is created or an old reattached. <code>tmux</code> also initialises the <code>TMUX</code> variable with some internal information to allow commands to be executed from inside, and the <code>TERM</code> variable with the correct terminal setting of ‘<code>screen</code>’.</p>
<p>Variables in both session and global environments may be marked as hidden. Hidden variables are not passed into the environment of new processes and instead can only be used by tmux itself (for example in formats, see the FORMATS section).</p>
<p>Commands to alter and view the environment are:</p>
<dl> 
<dt><code>set-environment</code> [<code>-Fhgru</code>] [<code>-t</code> <var>target-session</var>] <var>variable</var> [<var>value</var>]</dt> 
<dd> <p>(alias: <code>setenv</code>)</p> Set or unset an environment variable. If <code>-g</code> is used, the change is made in the global environment; otherwise, it is applied to the session environment for <var>target-session</var>. If <code>-F</code> is present, then <var>value</var> is expanded as a format. The <code>-u</code> flag unsets a variable. <code>-r</code> indicates the variable is to be removed from the environment before starting a new process. <code>-h</code> marks the variable as hidden.</dd> 
<dt><code>show-environment</code> [<code>-hgs</code>] [<code>-t</code> <var>target-session</var>] [<var>variable</var>]</dt> 
<dd> <p>(alias: <code>showenv</code>)</p> Display the environment for <var>target-session</var> or the global environment with <code>-g</code>. If <var>variable</var> is omitted, all variables are shown. Variables removed from the environment are prefixed with ‘<code>-</code>’. If <code>-s</code> is used, the output is formatted as a set of Bourne shell commands. <code>-h</code> shows hidden variables (omitted by default).</dd>
</dl> <h2>STATUS LINE</h2>
<p><code>tmux</code> includes an optional status line which is displayed in the bottom line of each terminal.</p>
<p>By default, the status line is enabled and one line in height (it may be disabled or made multiple lines with the <code>status</code> session option) and contains, from left-to-right: the name of the current session in square brackets; the window list; the title of the active pane in double quotes; and the time and date.</p>
<p>Each line of the status line is configured with the <code>status-format</code> option. The default is made of three parts: configurable left and right sections (which may contain dynamic content such as the time or output from a shell command, see the <code>status-left</code>, <code>status-left-length</code>, <code>status-right</code>, and <code>status-right-length</code> options below), and a central window list. By default, the window list shows the index, name and (if any) flag of the windows present in the current session in ascending numerical order. It may be customised with the <var>window-status-format</var> and <var>window-status-current-format</var> options. The flag is one of the following symbols appended to the window name:</p>
<table> <tr> <td><b>Symbol</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>*</code></td> <td>Denotes the current window.</td> </tr> <tr> <td><code>-</code></td> <td>Marks the last window (previously selected).</td> </tr> <tr> <td><code>#</code></td> <td>Window activity is monitored and activity has been detected.</td> </tr> <tr> <td><code>!</code></td> <td>Window bells are monitored and a bell has occurred in the window.</td> </tr> <tr> <td><code>~</code></td> <td>The window has been silent for the <code>monitor-silence</code> interval.</td> </tr> <tr> <td><code>M</code></td> <td>The window contains the marked pane.</td> </tr> <tr> <td><code>Z</code></td> <td>The window's active pane is zoomed.</td> </tr>
</table>
<p>The # symbol relates to the <code>monitor-activity</code> window option. The window name is printed in inverted colours if an alert (bell, activity or silence) is present.</p>
<p>The colour and attributes of the status line may be configured, the entire status line using the <code>status-style</code> session option and individual windows using the <code>window-status-style</code> window option.</p>
<p>The status line is automatically refreshed at interval if it has changed, the interval may be controlled with the <code>status-interval</code> session option.</p>
<p>Commands related to the status line are as follows:</p>
<dl> 
<dt><code>clear-prompt-history</code> [<code>-T</code> <var>prompt-type</var>]</dt> 
<dd> <p>(alias: <code>clearphist</code>)</p> Clear status prompt history for prompt type <var>prompt-type</var>. If <code>-T</code> is omitted, then clear history for all types. See <code>command-prompt</code> for possible values for <var>prompt-type</var>.</dd> 
<dt><code>command-prompt</code> [<code>-1bCeFiklN</code>] [<code>-I</code> <var>inputs</var>] [<code>-p</code> <var>prompts</var>] [<code>-t</code> <var>target-client</var>] [<code>-T</code> <var>prompt-type</var>] [<var>template</var>]</dt> 
<dd>Open the command prompt in a client. This may be used from inside <code>tmux</code> to execute commands interactively. <p>If <var>template</var> is specified, it is used as the command. With <code>-F</code>, <var>template</var> is expanded as a format.</p> <p>If <code>-I</code> is present, <var>inputs</var> is a comma-separated list of the initial text for each prompt. If <code>-p</code> is given, <var>prompts</var> is a comma-separated list of prompts which are displayed in order; otherwise a single prompt is displayed, constructed from <var>template</var> if it is present, or ‘<code>:</code>’ if not. <code>-l</code> disables splitting of <var>inputs</var> and <var>prompts</var> at commas and treats them literally.</p> <p>Before the command is executed, the first occurrence of the string ‘<code>%%</code>’ and all occurrences of ‘<code>%1</code>’ are replaced by the response to the first prompt, all ‘<code>%2</code>’ are replaced with the response to the second prompt, and so on for further prompts. Up to nine prompt responses may be replaced (‘<code>%1</code>’ to ‘<code>%9</code>’). ‘<code>%%%</code>’ is like ‘<code>%%</code>’ but any quotation marks are escaped.</p> <p><code>-1</code> makes the prompt only accept one key press, in this case the resulting input is a single character. <code>-k</code> is like <code>-1</code> but the key press is translated to a key name. <code>-N</code> makes the prompt only accept numeric key presses. If <code>-C</code> given, panes will continue to be updated while the prompt is displayed. <code>-i</code> executes the command every time the prompt input changes instead of when the user exits the command prompt. <code>-e</code> makes <i>BSpace</i> cancel an empty prompt.</p> <p><code>-T</code> tells <code>tmux</code> the prompt type. This affects what completions are offered when <i>Tab</i> is pressed. Available types are: ‘<code>command</code>’, ‘<code>search</code>’, ‘<code>target</code>’ and ‘<code>window-target</code>’.</p> <p>The following keys have a special meaning in the command prompt, depending on the value of the <code>status-keys</code> option:</p> <table> <tr> <td><b>Function</b></td> <td><b>vi</b></td> <td><b>emacs</b></td> </tr> <tr> <td><code>Cancel command prompt</code></td> <td>q</td> <td>Escape</td> </tr> <tr> <td><code>Delete from cursor to start of word</code></td> <td></td> <td>C-w</td> </tr> <tr> <td><code>Delete entire command</code></td> <td>d</td> <td>C-u</td> </tr> <tr> <td><code>Delete from cursor to end</code></td> <td>D</td> <td>C-k</td> </tr> <tr> <td><code>Execute command</code></td> <td>Enter</td> <td>Enter</td> </tr> <tr> <td><code>Get next command from history</code></td> <td></td> <td>Down</td> </tr> <tr> <td><code>Get previous command from history</code></td> <td></td> <td>Up</td> </tr> <tr> <td><code>Insert top paste buffer</code></td> <td>p</td> <td>C-y</td> </tr> <tr> <td><code>Look for completions</code></td> <td>Tab</td> <td>Tab</td> </tr> <tr> <td><code>Move cursor left</code></td> <td>h</td> <td>Left</td> </tr> <tr> <td><code>Move cursor right</code></td> <td>l</td> <td>Right</td> </tr> <tr> <td><code>Move cursor to end</code></td> <td>$</td> <td>C-e</td> </tr> <tr> <td><code>Move cursor to next word</code></td> <td>w</td> <td>M-f</td> </tr> <tr> <td><code>Move cursor to previous word</code></td> <td>b</td> <td>M-b</td> </tr> <tr> <td><code>Move cursor to start</code></td> <td>0</td> <td>C-a</td> </tr> <tr> <td><code>Transpose characters</code></td> <td></td> <td>C-t</td> </tr> </table> <p>With <code>-b</code>, the prompt is shown in the background and the invoking client does not exit until it is dismissed.</p> </dd> 
<dt><code>confirm-before</code> [<code>-by</code>] [<code>-c</code> <var>confirm-key</var>] [<code>-p</code> <var>prompt</var>] [<code>-t</code> <var>target-client</var>] <var>command</var></dt> 
<dd> <p>(alias: <code>confirm</code>)</p> Ask for confirmation before executing <var>command</var>. If <code>-p</code> is given, <var>prompt</var> is the prompt to display; otherwise a prompt is constructed from <var>command</var>. It may contain the special character sequences supported by the <code>status-left</code> option. With <code>-b</code>, the prompt is shown in the background and the invoking client does not exit until it is dismissed. <code>-y</code> changes the default behaviour (if Enter alone is pressed) of the prompt to run the command. <code>-c</code> changes the confirmation key to <var>confirm-key</var>; the default is ‘<code>y</code>’.</dd> 
<dt><code>display-menu</code> [<code>-OM</code>] [<code>-b</code> <var>border-lines</var>] [<code>-c</code> <var>target-client</var>] [<code>-C</code> <var>starting-choice</var>] [<code>-H</code> <var>selected-style</var>] [<code>-s</code> <var>style</var>] [<code>-S</code> <var>border-style</var>] [<code>-t</code> <var>target-pane</var>] [<code>-T</code> <var>title</var>] [<code>-x</code> <var>position</var>] [<code>-y</code> <var>position</var>] <var>name</var> <var>key</var> <var>command</var> [<var>name key command ...</var>]</dt> 
<dd> <p>(alias: <code>menu</code>)</p> Display a menu on <var>target-client</var>. <var>target-pane</var> gives the target for any commands run from the menu. <p>A menu is passed as a series of arguments: first the menu item name, second the key shortcut (or empty for none) and third the command to run when the menu item is chosen. The name and command are formats, see the FORMATS and STYLES sections. If the name begins with a hyphen (-), then the item is disabled (shown dim) and may not be chosen. The name may be empty for a separator line, in which case both the key and command should be omitted.</p> <p><code>-b</code> sets the type of characters used for drawing menu borders. See <code>popup-border-lines</code> for possible values for <var>border-lines</var>.</p> <p><code>-H</code> sets the style for the selected menu item (see STYLES).</p> <p><code>-s</code> sets the style for the menu and <code>-S</code> sets the style for the menu border (see STYLES).</p> <p><code>-T</code> is a format for the menu title (see FORMATS).</p> <p><code>-C</code> sets the menu item selected by default, if the menu is not bound to a mouse key binding.</p> <p><code>-x</code> and <code>-y</code> give the position of the menu. Both may be a row or column number, or one of the following special values:</p> <table> <tr> <td><b>Value</b></td> <td><b>Flag</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>C</code></td> <td>Both</td> <td>The centre of the terminal</td> </tr> <tr> <td><code>R</code></td> <td><code>-x</code></td> <td>The right side of the terminal</td> </tr> <tr> <td><code>P</code></td> <td>Both</td> <td>The bottom left of the pane</td> </tr> <tr> <td><code>M</code></td> <td>Both</td> <td>The mouse position</td> </tr> <tr> <td><code>W</code></td> <td>Both</td> <td>The window position on the status line</td> </tr> <tr> <td><code>S</code></td> <td><code>-y</code></td> <td>The line above or below the status line</td> </tr> </table> <p>Or a format, which is expanded including the following additional variables:</p> <table> <tr> <td><b>Variable name</b></td> <td><b>Replaced with</b></td> </tr> <tr> <td><code>popup_centre_x</code></td> <td>Centered in the client</td> </tr> <tr> <td><code>popup_centre_y</code></td> <td>Centered in the client</td> </tr> <tr> <td><code>popup_height</code></td> <td>Height of menu or popup</td> </tr> <tr> <td><code>popup_mouse_bottom</code></td> <td>Bottom of at the mouse</td> </tr> <tr> <td><code>popup_mouse_centre_x</code></td> <td>Horizontal centre at the mouse</td> </tr> <tr> <td><code>popup_mouse_centre_y</code></td> <td>Vertical centre at the mouse</td> </tr> <tr> <td><code>popup_mouse_top</code></td> <td>Top at the mouse</td> </tr> <tr> <td><code>popup_mouse_x</code></td> <td>Mouse X position</td> </tr> <tr> <td><code>popup_mouse_y</code></td> <td>Mouse Y position</td> </tr> <tr> <td><code>popup_pane_bottom</code></td> <td>Bottom of the pane</td> </tr> <tr> <td><code>popup_pane_left</code></td> <td>Left of the pane</td> </tr> <tr> <td><code>popup_pane_right</code></td> <td>Right of the pane</td> </tr> <tr> <td><code>popup_pane_top</code></td> <td>Top of the pane</td> </tr> <tr> <td><code>popup_status_line_y</code></td> <td>Above or below the status line</td> </tr> <tr> <td><code>popup_width</code></td> <td>Width of menu or popup</td> </tr> <tr> <td><code>popup_window_status_line_x</code></td> <td>At the window position in status line</td> </tr> <tr> <td><code>popup_window_status_line_y</code></td> <td>At the status line showing the window</td> </tr> </table> <p>Each menu consists of items followed by a key shortcut shown in brackets. If the menu is too large to fit on the terminal, it is not displayed. Pressing the key shortcut chooses the corresponding item. If the mouse is enabled and the menu is opened from a mouse key binding, releasing the mouse button with an item selected chooses that item and releasing the mouse button without an item selected closes the menu. <code>-O</code> changes this behaviour so that the menu does not close when the mouse button is released without an item selected the menu is not closed and a mouse button must be clicked to choose an item.</p> <p><code>-M</code> tells <code>tmux</code> the menu should handle mouse events; by default only menus opened from mouse key bindings do so.</p> <p>The following keys are available in menus:</p> <table> <tr> <td><b>Key</b></td> <td><b>Function</b></td> </tr> <tr> <td><code>Enter</code></td> <td>Choose selected item</td> </tr> <tr> <td><code>Up</code></td> <td>Select previous item</td> </tr> <tr> <td><code>Down</code></td> <td>Select next item</td> </tr> <tr> <td><code>q</code></td> <td>Exit menu</td> </tr> </table> </dd> 
<dt><code>display-message</code> [<code>-aCIlNpv</code>] [<code>-c</code> <var>target-client</var>] [<code>-d</code> <var>delay</var>] [<code>-t</code> <var>target-pane</var>] [<var>message</var>]</dt> 
<dd> <p>(alias: <code>display</code>)</p> Display a message. If <code>-p</code> is given, the output is printed to stdout, otherwise it is displayed in the <var>target-client</var> status line for up to <var>delay</var> milliseconds. If <var>delay</var> is not given, the <code>display-time</code> option is used; a delay of zero waits for a key press. <code>-N</code> ignores key presses and closes only after the delay expires. If <code>-C</code> is given, the pane will continue to be updated while the message is displayed. If <code>-l</code> is given, <var>message</var> is printed unchanged. Otherwise, the format of <var>message</var> is described in the FORMATS section; information is taken from <var>target-pane</var> if <code>-t</code> is given, otherwise the active pane. <p><code>-v</code> prints verbose logging as the format is parsed and <code>-a</code> lists the format variables and their values.</p> <p><code>-I</code> forwards any input read from stdin to the empty pane given by <var>target-pane</var>.</p> </dd> 
<dt><code>display-popup</code> [<code>-BCEkN</code>] [<code>-b</code> <var>border-lines</var>] [<code>-c</code> <var>target-client</var>] [<code>-d</code> <var>start-directory</var>] [<code>-e</code> <var>environment</var>] [<code>-h</code> <var>height</var>] [<code>-s</code> <var>style</var>] [<code>-S</code> <var>border-style</var>] [<code>-t</code> <var>target-pane</var>] [<code>-T</code> <var>title</var>] [<code>-w</code> <var>width</var>] [<code>-x</code> <var>position</var>] [<code>-y</code> <var>position</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>popup</code>)</p> Display a popup running <var>shell-command</var> (or <var>default-command</var> when omitted) on <var>target-client</var>. A popup is a rectangular box drawn over the top of any panes. If the command is run inside an existing popup, that popup is modified. Only the <code>-b</code>, <code>-B</code>, <code>-C</code>, <code>-E</code>, <code>-EE</code>, <code>-K</code>, <code>-N</code>, <code>-s</code>, and <code>-S</code> options are accepted in this case; all others are ignored. <p><code>-E</code> closes the popup automatically when <var>shell-command</var> exits. Two <code>-E</code> closes the popup only if <var>shell-command</var> exited with success. <code>-k</code> allows any key to dismiss the popup instead of only ‘<code>Escape</code>’ or ‘<code>C-c</code>’.</p> <p><code>-x</code> and <code>-y</code> give the position of the popup, they have the same meaning as for the <code>display-menu</code> command. <code>-w</code> and <code>-h</code> give the width and height - both may be a percentage (followed by ‘<code>%</code>’). If omitted, half of the terminal size is used.</p> <p><code>-B</code> does not surround the popup by a border.</p> <p><code>-b</code> sets the type of characters used for drawing popup borders. When <code>-B</code> is specified, the <code>-b</code> option is ignored. See <code>popup-border-lines</code> for possible values for <var>border-lines</var>.</p> <p><code>-s</code> sets the style for the popup and <code>-S</code> sets the style for the popup border (see STYLES).</p> <p><code>-e</code> takes the form ‘<code>VARIABLE=value</code>’ and sets an environment variable for the popup; it may be specified multiple times.</p> <p><code>-T</code> is a format for the popup title (see FORMATS).</p> <p>The <code>-C</code> flag closes any popup on the client.</p> <p><code>-N</code> disables any previously specified <code>-E</code>, <code>-EE</code>, or <code>-k</code> option.</p> </dd> 
<dt><code>show-prompt-history</code> [<code>-T</code> <var>prompt-type</var>]</dt> 
<dd> <p>(alias: <code>showphist</code>)</p> Display status prompt history for prompt type <var>prompt-type</var>. If <code>-T</code> is omitted, then show history for all types. See <code>command-prompt</code> for possible values for <var>prompt-type</var>.</dd>
</dl> <h2>BUFFERS</h2>
<p><code>tmux</code> maintains a set of named <i>paste buffers</i>. Each buffer may be either explicitly or automatically named. Explicitly named buffers are named when created with the <code>set-buffer</code> or <code>load-buffer</code> commands, or by renaming an automatically named buffer with <code>set-buffer</code> <code>-n</code>. Automatically named buffers are given a name such as ‘<code>buffer0001</code>’, ‘<code>buffer0002</code>’ and so on. When the <code>buffer-limit</code> option is reached, the oldest automatically named buffer is deleted. Explicitly named buffers are not subject to <code>buffer-limit</code> and may be deleted with the <code>delete-buffer</code> command.</p>
<p>Buffers may be added using <code>copy-mode</code> or the <code>set-buffer</code> and <code>load-buffer</code> commands, and pasted into a window using the <code>paste-buffer</code> command. If a buffer command is used and no buffer is specified, the most recently added automatically named buffer is assumed.</p>
<p>A configurable history buffer is also maintained for each window. By default, up to 2000 lines are kept; this can be altered with the <code>history-limit</code> option (see the <code>set-option</code> command above).</p>
<p>The buffer commands are as follows:</p>
<dl> 
<dt><code>choose-buffer</code> [<code>-NryZ</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-K</code> <var>key-format</var>] [<code>-O</code> <var>sort-order</var>] [<code>-t</code> <var>target-pane</var>] [<var>template</var>]</dt> 
<dd>Put a pane into buffer mode, where a buffer may be chosen interactively from a list. Each buffer is shown on one line. A shortcut key is shown on the left in brackets allowing for immediate choice, or the list may be navigated and an item chosen or otherwise manipulated using the keys below. <code>-Z</code> zooms the pane. <code>-y</code> disables any confirmation prompts. The following keys may be used in buffer mode: <table> <tr> <td><b>Key</b></td> <td><b>Function</b></td> </tr> <tr> <td><code>Enter</code></td> <td>Paste selected buffer</td> </tr> <tr> <td><code>Up</code></td> <td>Select previous buffer</td> </tr> <tr> <td><code>Down</code></td> <td>Select next buffer</td> </tr> <tr> <td><code>C-s</code></td> <td>Search by name or content</td> </tr> <tr> <td><code>n</code></td> <td>Repeat last search forwards</td> </tr> <tr> <td><code>N</code></td> <td>Repeat last search backwards</td> </tr> <tr> <td><code>t</code></td> <td>Toggle if buffer is tagged</td> </tr> <tr> <td><code>T</code></td> <td>Tag no buffers</td> </tr> <tr> <td><code>C-t</code></td> <td>Tag all buffers</td> </tr> <tr> <td><code>p</code></td> <td>Paste selected buffer</td> </tr> <tr> <td><code>P</code></td> <td>Paste tagged buffers</td> </tr> <tr> <td><code>d</code></td> <td>Delete selected buffer</td> </tr> <tr> <td><code>D</code></td> <td>Delete tagged buffers</td> </tr> <tr> <td><code>e</code></td> <td>Open the buffer in an editor</td> </tr> <tr> <td><code>f</code></td> <td>Enter a format to filter items</td> </tr> <tr> <td><code>O</code></td> <td>Change sort order</td> </tr> <tr> <td><code>r</code></td> <td>Reverse sort order</td> </tr> <tr> <td><code>v</code></td> <td>Toggle preview</td> </tr> <tr> <td><code>F1 or C-h</code></td> <td>Display help</td> </tr> <tr> <td><code>q</code></td> <td>Exit mode</td> </tr> </table> <p>After a buffer is chosen, ‘<code>%%</code>’ is replaced by the buffer name in <var>template</var> and the result executed as a command. If <var>template</var> is not given, &quot;paste-buffer -p -b '%%'&quot; is used.</p> <p><code>-O</code> specifies the initial sort order: one of ‘<code>creation</code>’ (time), ‘<code>name</code>’, or ‘<code>size</code>’. <code>-r</code> reverses the sort order. <code>-f</code> specifies an initial filter: the filter is a format - if it evaluates to zero, the item in the list is not shown, otherwise it is shown. If a filter would lead to an empty list, it is ignored. <code>-F</code> specifies the format for each item in the list and <code>-K</code> a format for each shortcut key; both are evaluated once for each line. <code>-N</code> starts without the preview. This command works only if at least one client is attached.</p> </dd> 
<dt><code>clear-history</code> [<code>-H</code>] [<code>-t</code> <var>target-pane</var>]</dt> 
<dd> <p>(alias: <code>clearhist</code>)</p> Remove and free the history for the specified pane. <code>-H</code> also removes all hyperlinks.</dd> 
<dt><code>delete-buffer</code> [<code>-b</code> <var>buffer-name</var>]</dt> 
<dd> <p>(alias: <code>deleteb</code>)</p> Delete the buffer named <var>buffer-name</var>, or the most recently added automatically named buffer if not specified.</dd> 
<dt><code>list-buffers</code> [<code>-r</code>] [<code>-F</code> <var>format</var>] [<code>-f</code> <var>filter</var>] [<code>-O</code> <var>sort-order</var>]</dt> 
<dd> <p>(alias: <code>lsb</code>)</p> List the global buffers. <code>-F</code> specifies the format of each line and <code>-f</code> a filter. Only buffers for which the filter is true are shown. See the FORMATS section. <code>-O</code> specifies the sort order: one of ‘<code>name</code>’, ‘<code>size</code>’, or ‘<code>creation</code>’ (time). <code>-r</code> reverses the sort order.</dd> 
<dt><code>load-buffer</code> [<code>-w</code>] [<code>-b</code> <var>buffer-name</var>] [<code>-t</code> <var>target-client</var>] <var>path</var></dt> 
<dd> <p>(alias: <code>loadb</code>)</p> Load the contents of the specified paste buffer from <var>path</var>. If <code>-w</code> is given, the buffer is also sent to the clipboard for <var>target-client</var> using the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) escape sequence, if possible. If <var>path</var> is ‘<code>-</code>’, the contents are read from stdin.</dd> 
<dt><code>paste-buffer</code> [<code>-dprS</code>] [<code>-b</code> <var>buffer-name</var>] [<code>-s</code> <var>separator</var>] [<code>-t</code> <var>target-pane</var>]</dt> 
<dd> <p>(alias: <code>pasteb</code>)</p> Insert the contents of a paste buffer into the specified pane. If not specified, paste into the current one. By default, control characters are sanitized with <a href="/docs/linux/man/3-vis/">vis</a>(3); <code>-S</code> disables this. With <code>-d</code>, also delete the paste buffer. <p>When output, any linefeed (LF) characters in the paste buffer are replaced with a separator, by default carriage return (CR). A custom separator may be specified using the <code>-s</code> flag. The <code>-r</code> flag means to do no replacement (equivalent to a separator of LF). If <code>-p</code> is specified, paste bracket control codes are inserted around the buffer if the application has requested bracketed paste mode.</p> </dd> 
<dt><code>save-buffer</code> [<code>-a</code>] [<code>-b</code> <var>buffer-name</var>] <var>path</var></dt> 
<dd> <p>(alias: <code>saveb</code>)</p> Save the contents of the specified paste buffer to <var>path</var>. The <code>-a</code> option appends to rather than overwriting the file. If <var>path</var> is ‘<code>-</code>’, the contents are written to stdout.</dd> 
<dt><code>set-buffer</code> [<code>-aw</code>] [<code>-b</code> <var>buffer-name</var>] [<code>-t</code> <var>target-client</var>] [<code>-n</code> <var>new-buffer-name</var>] <var>data</var></dt> 
<dd> <p>(alias: <code>setb</code>)</p> Set the contents of the specified buffer to <var>data</var>. If <code>-w</code> is given, the buffer is also sent to the clipboard for <var>target-client</var> using the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) escape sequence, if possible. The <code>-a</code> option appends to rather than overwriting the buffer. The <code>-n</code> option renames the buffer to <var>new-buffer-name</var>.</dd> 
<dt><code>show-buffer</code> [<code>-b</code> <var>buffer-name</var>]</dt> 
<dd> <p>(alias: <code>showb</code>)</p> Display the contents of the specified buffer.</dd>
</dl> <h2>MISCELLANEOUS</h2>
<p>Miscellaneous commands are as follows:</p>
<dl> 
<dt><code>clock-mode</code> [<code>-t</code> <var>target-pane</var>]</dt> 
<dd>Display a large clock.</dd> 
<dt><code>if-shell</code> [<code>-bF</code>] [<code>-t</code> <var>target-pane</var>] <var>shell-command command</var> [<var>command</var>]</dt> 
<dd> <p>(alias: <code>if</code>)</p> Execute the first <var>command</var> if <var>shell-command</var> (run with /bin/sh) returns success or the second <var>command</var> otherwise. Before being executed, <var>shell-command</var> is expanded using the rules specified in the FORMATS section, including those relevant to <var>target-pane</var>. With <code>-b</code>, <var>shell-command</var> is run in the background. <p>If <code>-F</code> is given, <var>shell-command</var> is not executed but considered success if neither empty nor zero (after formats are expanded).</p> </dd> 
<dt><code>lock-server</code></dt> 
<dd> <p>(alias: <code>lock</code>)</p> Lock each client individually by running the command specified by the <code>lock-command</code> option.</dd> 
<dt><code>run-shell</code> [<code>-bCE</code>] [<code>-c</code> <var>start-directory</var>] [<code>-d</code> <var>delay</var>] [<code>-t</code> <var>target-pane</var>] [<var>shell-command</var> [<var>argument ...</var>]]</dt> 
<dd> <p>(alias: <code>run</code>)</p> Execute <var>shell-command</var> using /bin/sh or (with <code>-C</code>) a <code>tmux</code> command in the background without creating a window. Before being executed, <var>shell-command</var> is expanded using the rules specified in the FORMATS section. If <var>argument</var> values are given, they are available as ‘<code>#{1}</code>’, ‘<code>#{2}</code>’ and so on. For example: <pre>run-shell 'myscript.sh #1 #2' foo bar</pre> <p>With <code>-b</code>, the command is run in the background. <code>-d</code> waits for <var>delay</var> seconds before starting the command. <code>-E</code> redirects the command's stderr to stdout instead of ignoring it. If <code>-c</code> is given, the current working directory is set to <var>start-directory</var>. If <code>-C</code> is not given, any output to stdout is displayed in view mode (in the pane specified by <code>-t</code> or the current pane if omitted) after the command finishes. If the command fails, the exit status is also displayed.</p> </dd> 
<dt><code>wait-for</code> [<code>-L</code> | <code>-S</code> | <code>-U</code>] <var>channel</var></dt> 
<dd> <p>(alias: <code>wait</code>)</p> When used without options, prevents the client from exiting until woken using <code>wait-for</code> <code>-S</code> with the same channel. When <code>-L</code> is used, the channel is locked and any clients that try to lock the same channel are made to wait until the channel is unlocked with <code>wait-for</code> <code>-U</code>.</dd>
</dl> <h2>EXIT MESSAGES</h2>
<p>When a <code>tmux</code> client detaches, it prints a message. This may be one of:</p>
<dl> 
<dt>detached (from session ...)</dt> 
<dd>The client was detached normally.</dd> 
<dt>detached and SIGHUP</dt> 
<dd>The client was detached and its parent sent the <code>SIGHUP</code> signal (for example with <code>detach-client</code> <code>-P</code>).</dd> 
<dt>lost tty</dt> 
<dd>The client's <a href="/docs/linux/man/4-tty/">tty</a>(4) or pty(4) was unexpectedly destroyed.</dd> 
<dt>terminated</dt> 
<dd>The client was killed with <code>SIGTERM</code>.</dd> 
<dt>too far behind</dt> 
<dd>The client is in control mode and became unable to keep up with the data from <code>tmux</code>.</dd> 
<dt>exited</dt> 
<dd>The server exited when it had no sessions.</dd> 
<dt>server exited</dt> 
<dd>The server exited when it received <code>SIGTERM</code>.</dd> 
<dt>server exited unexpectedly</dt> 
<dd>The server crashed or otherwise exited without telling the client the reason.</dd>
</dl> <h2>TERMINFO EXTENSIONS</h2>
<p><code>tmux</code> understands some unofficial extensions to <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5). It is not normally necessary to set these manually, instead the <code>terminal-features</code> option should be used.</p>
<dl> 
<dt><i>AX</i></dt> 
<dd>An existing extension that tells <code>tmux</code> the terminal supports default colours.</dd> 
<dt><i>Bidi</i></dt> 
<dd>Tell <code>tmux</code> that the terminal supports the VTE bidirectional text extensions.</dd> 
<dt><i>Cs</i>, <i>Cr</i></dt> 
<dd>Set the cursor colour. The first takes a single string argument and is used to set the colour; the second takes no arguments and restores the default cursor colour. If set, a sequence such as this may be used to change the cursor colour from inside <code>tmux</code>: <pre>$ printf '\033]12;red\033\\'</pre> <p>The colour is an <a href="/docs/linux/man/7-x/">X</a>(7) colour, see <a href="/docs/linux/man/3-xparsecolor/">XParseColor</a>(3).</p> </dd> 
<dt><i>Cmg, Clmg, Dsmg</i>, <i>Enmg</i></dt> 
<dd>Set, clear, disable or enable DECSLRM margins. These are set automatically if the terminal reports it is <i>VT420</i> compatible.</dd> 
<dt><i>Dsbp</i>, <i>Enbp</i></dt> 
<dd>Disable and enable bracketed paste. These are set automatically if the <i>XT</i> capability is present.</dd> 
<dt><i>Dseks</i>, <i>Eneks</i></dt> 
<dd>Disable and enable extended keys.</dd> 
<dt><i>Dsfcs</i>, <i>Enfcs</i></dt> 
<dd>Disable and enable focus reporting. These are set automatically if the <i>XT</i> capability is present.</dd> 
<dt><i>Hls</i></dt> 
<dd>Set or clear a hyperlink annotation.</dd> 
<dt><i>Nobr</i></dt> 
<dd>Tell <code>tmux</code> that the terminal does not use bright colors for bold display.</dd> 
<dt><i>Rect</i></dt> 
<dd>Tell <code>tmux</code> that the terminal supports rectangle operations.</dd> 
<dt><i>Smol</i></dt> 
<dd>Enable the overline attribute.</dd> 
<dt><i>Smulx</i></dt> 
<dd>Set a styled underscore. The single parameter is one of: 0 for no underscore, 1 for normal underscore, 2 for double underscore, 3 for curly underscore, 4 for dotted underscore and 5 for dashed underscore.</dd> 
<dt><i>Setulc</i>, <i>Setulc1, ol</i></dt> 
<dd>Set the underscore colour or reset to the default. <i>Setulc</i> is for RGB colours and <i>Setulc1</i> for ANSI or 256 colours. The <i>Setulc</i> argument is (red * 65536) + (green * 256) + blue where each is between 0 and 255.</dd> 
<dt><i>Ss</i>, <i>Se</i></dt> 
<dd>Set or reset the cursor style. If set, a sequence such as this may be used to change the cursor to an underline: <pre>$ printf '\033[4 q'</pre> <p>If <i>Se</i> is not set, Ss with argument 0 will be used to reset the cursor style instead.</p> </dd> 
<dt><i>Spb</i></dt> 
<dd>Set the state and progress for the OSC9;4 progress bar.</dd> 
<dt><i>Swd</i></dt> 
<dd>Set the opening sequence for the working directory notification. The sequence is terminated using the standard <i>fsl</i> capability.</dd> 
<dt><i>Sxl</i></dt> 
<dd>Indicates that the terminal supports SIXEL.</dd> 
<dt><i>Sync</i></dt> 
<dd>Start (parameter is 1) or end (parameter is 2) a synchronized update.</dd> 
<dt><i>Tc</i></dt> 
<dd>Indicate that the terminal supports the ‘<code>direct colour</code>’ RGB escape sequence (for example, \e[38;2;255;255;255m). <p>If supported, this is used for the initialize colour escape sequence (which may be enabled by adding the ‘<code>initc</code>’ and ‘<code>ccc</code>’ capabilities to the <code>tmux</code> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) entry).</p> <p>This is equivalent to the <i>RGB</i> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capability.</p> </dd> 
<dt><i>Ms</i></dt> 
<dd>Store the current buffer in the host terminal's selection (clipboard). See the <i>set-clipboard</i> option above and the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) man page.</dd> 
<dt><i>XT</i></dt> 
<dd>This is an existing extension capability that tmux uses to mean that the terminal supports the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) title set sequences and to automatically set some of the capabilities above.</dd>
</dl> <h2>CONTROL MODE</h2>
<p><code>tmux</code> offers a textual interface called <i>control mode</i>. This allows applications to communicate with <code>tmux</code> using a simple text-only protocol.</p>
<p>In control mode, a client sends <code>tmux</code> commands or command sequences terminated by newlines on standard input. Each command will produce one block of output on standard output. An output block consists of a <i>%begin</i> line followed by the output (which may be empty). The output block ends with a <i>%end</i> or <i>%error</i>. <i>%begin</i> and matching <i>%end</i> or <i>%error</i> have three arguments: an integer time (as seconds from epoch), command number and flags (currently not used). For example:</p> <pre>%begin 1363006971 2 1
0: ksh* (1 panes) [80x24] [layout b25f,80x24,0,0,2] @2 (active)
%end 1363006971 2 1</pre> <p>The <code>refresh-client</code> <code>-C</code> command may be used to set the size of a client in control mode.</p>
<p>In control mode, <code>tmux</code> outputs notifications. A notification will never occur inside an output block.</p>
<p>The following notifications are defined:</p>
<dl> 
<dt><code>%client-detached</code> <var>client</var></dt> 
<dd>The client has detached.</dd> 
<dt><code>%client-session-changed</code> <var>client session-id name</var></dt> 
<dd>The client is now attached to the session with ID <var>session-id</var>, which is named <var>name</var>.</dd> 
<dt><code>%config-error</code> <var>error</var></dt> 
<dd>An error has happened in a configuration file.</dd> 
<dt><code>%continue</code> <var>pane-id</var></dt> 
<dd>The pane has been continued after being paused (if the <var>pause-after</var> flag is set, see <code>refresh-client</code> <code>-A</code>).</dd> 
<dt><code>%exit</code> [<var>reason</var>]</dt> 
<dd>The <code>tmux</code> client is exiting immediately, either because it is not attached to any session or an error occurred. If present, <var>reason</var> describes why the client exited.</dd> 
<dt><code>%extended-output</code> <var>pane-id</var> <var>age</var> <var>... </var>: <var>value</var></dt> 
<dd>New form of <code>%output</code> sent when the <var>pause-after</var> flag is set. <var>age</var> is the time in milliseconds for which tmux had buffered the output before it was sent. Any subsequent arguments up until a single ‘<code>:</code>’ are for future use and should be ignored.</dd> 
<dt><code>%layout-change</code> <var>window-id</var> <var>window-layout</var> <var>window-visible-layout</var> <var>window-flags</var></dt> 
<dd>The layout of a window with ID <var>window-id</var> changed. The new layout is <var>window-layout</var>. The window's visible layout is <var>window-visible-layout</var> and the window flags are <var>window-flags</var>.</dd> 
<dt><code>%message</code> <var>message</var></dt> 
<dd>A message sent with the <code>display-message</code> command.</dd> 
<dt><code>%output</code> <var>pane-id</var> <var>value</var></dt> 
<dd>A window pane produced output. <var>value</var> escapes non-printable characters and backslash as octal \xxx.</dd> 
<dt><code>%pane-mode-changed</code> <var>pane-id</var></dt> 
<dd>The pane with ID <var>pane-id</var> has changed mode.</dd> 
<dt><code>%paste-buffer-changed</code> <var>name</var></dt> 
<dd>Paste buffer <var>name</var> has been changed.</dd> 
<dt><code>%paste-buffer-deleted</code> <var>name</var></dt> 
<dd>Paste buffer <var>name</var> has been deleted.</dd> 
<dt><code>%pause</code> <var>pane-id</var></dt> 
<dd>The pane has been paused (if the <var>pause-after</var> flag is set).</dd> 
<dt><code>%session-changed</code> <var>session-id</var> <var>name</var></dt> 
<dd>The client is now attached to the session with ID <var>session-id</var>, which is named <var>name</var>.</dd> 
<dt><code>%session-renamed</code> <var>name</var></dt> 
<dd>The current session was renamed to <var>name</var>.</dd> 
<dt><code>%session-window-changed</code> <var>session-id</var> <var>window-id</var></dt> 
<dd>The session with ID <var>session-id</var> changed its active window to the window with ID <var>window-id</var>.</dd> 
<dt><code>%sessions-changed</code></dt> 
<dd>A session was created or destroyed.</dd> 
<dt><code>%subscription-changed</code> <var>name</var> <var>session-id</var> <var>window-id</var> <var>window-index</var> <var>pane-id ... </var>: <var>value</var></dt> 
<dd>The value of the format associated with subscription <var>name</var> has changed to <var>value</var>. See <code>refresh-client</code> <code>-B</code>. Any arguments after <var>pane-id</var> up until a single ‘<code>:</code>’ are for future use and should be ignored.</dd> 
<dt><code>%unlinked-window-add</code> <var>window-id</var></dt> 
<dd>The window with ID <var>window-id</var> was created but is not linked to the current session.</dd> 
<dt><code>%unlinked-window-close</code> <var>window-id</var></dt> 
<dd>The window with ID <var>window-id</var>, which is not linked to the current session, was closed.</dd> 
<dt><code>%unlinked-window-renamed</code> <var>window-id</var> <var>new-name</var></dt> 
<dd>The window with ID <var>window-id</var>, which is not linked to the current session, was renamed.</dd> 
<dt><code>%window-add</code> <var>window-id</var></dt> 
<dd>The window with ID <var>window-id</var> was linked to the current session.</dd> 
<dt><code>%window-close</code> <var>window-id</var></dt> 
<dd>The window with ID <var>window-id</var> closed.</dd> 
<dt><code>%window-pane-changed</code> <var>window-id</var> <var>pane-id</var></dt> 
<dd>The active pane in the window with ID <var>window-id</var> changed to the pane with ID <var>pane-id</var>.</dd> 
<dt><code>%window-renamed</code> <var>window-id</var> <var>name</var></dt> 
<dd>The window with ID <var>window-id</var> was renamed to <var>name</var>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>When <code>tmux</code> is started, it inspects the following environment variables:</p>
<dl> 
<dt><code>EDITOR</code></dt> 
<dd>If the command specified in this variable contains the string ‘<code>vi</code>’ and <code>VISUAL</code> is unset, use vi-style key bindings. Overridden by the <code>mode-keys</code> and <code>status-keys</code> options.</dd> 
<dt><code>HOME</code></dt> 
<dd>The user's login directory. If unset, the <a href="/docs/linux/man/5-passwd/">passwd</a>(5) database is consulted.</dd> 
<dt><code>LC_CTYPE</code></dt> 
<dd>The character encoding <a href="/docs/linux/man/1-locale/">locale</a>(1). It is used for two separate purposes. For output to the terminal, UTF-8 is used if the <code>-u</code> option is given or if <code>LC_CTYPE</code> contains &quot;UTF-8&quot; or &quot;UTF8&quot;. Otherwise, only ASCII characters are written and non-ASCII characters are replaced with underscores (‘<code>_</code>’). For input, <code>tmux</code> always runs with a UTF-8 locale. If en_US.UTF-8 is provided by the operating system, it is used and <code>LC_CTYPE</code> is ignored for input. Otherwise, <code>LC_CTYPE</code> tells <code>tmux</code> what the UTF-8 locale is called on the current system. If the locale specified by <code>LC_CTYPE</code> is not available or is not a UTF-8 locale, <code>tmux</code> exits with an error message.</dd> 
<dt><code>LC_TIME</code></dt> 
<dd>The date and time format <a href="/docs/linux/man/1-locale/">locale</a>(1). It is used for locale-dependent <a href="/docs/linux/man/3-strftime/">strftime</a>(3) format specifiers.</dd> 
<dt><code>PWD</code></dt> 
<dd>The current working directory to be set in the global environment. This may be useful if it contains symbolic links. If the value of the variable does not match the current working directory, the variable is ignored and the result of <a href="/docs/linux/man/3-getcwd/">getcwd</a>(3) is used instead.</dd> 
<dt><code>SHELL</code></dt> 
<dd>The absolute path to the default shell for new windows. See the <code>default-shell</code> option for details.</dd> 
<dt><code>TMUX_TMPDIR</code></dt> 
<dd>The parent directory of the directory containing the server sockets. See the <code>-L</code> option for details.</dd> 
<dt><code>VISUAL</code></dt> 
<dd>If the command specified in this variable contains the string ‘<code>vi</code>’, use vi-style key bindings. Overridden by the <code>mode-keys</code> and <code>status-keys</code> options.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.tmux.conf</dt> <dd style="width: auto;"> </dd> 
<dt>$XDG_CONFIG_HOME/tmux/tmux.conf</dt> <dd style="width: auto;"> </dd> 
<dt>~/.config/tmux/tmux.conf</dt> 
<dd>Default <code>tmux</code> configuration file.</dd> 
<dt>/etc/tmux.conf</dt> 
<dd>System-wide configuration file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a new <code>tmux</code> session running <a href="/docs/linux/man/1-vi/">vi</a>(1):</p>

<p><code>$ tmux new-session vi</code></p>
<p>Most commands have a shorter form, known as an alias. For <code>new-session</code>, this is <code>new</code>:</p>

<p><code>$ tmux new vi</code></p>
<p>Alternatively, the shortest unambiguous form of a command is accepted. If there are several options, they are listed:</p> <pre>$ tmux n
ambiguous command: n, could be: new-session, new-window, next-window</pre> <p>Within an active session, a new window may be created by typing ‘<code>C-b c</code>’ (Ctrl followed by the ‘<code>b</code>’ key followed by the ‘<code>c</code>’ key).</p>
<p>Windows may be navigated with: ‘<code>C-b 0</code>’ (to select window 0), ‘<code>C-b 1</code>’ (to select window 1), and so on; ‘<code>C-b n</code>’ to select the next window; and ‘<code>C-b p</code>’ to select the previous window.</p>
<p>A session may be detached using ‘<code>C-b d</code>’ (or by an external event such as <a href="/docs/linux/man/1-ssh/">ssh</a>(1) disconnection) and reattached with:</p>

<p><code>$ tmux attach-session</code></p>
<p>Typing ‘<code>C-b ?</code>’ lists the current key bindings in the current window; up and down may be used to navigate the list or ‘<code>q</code>’ to exit from it.</p>
<p>Commands to be run when the <code>tmux</code> server is started may be placed in the ~/.tmux.conf configuration file. Common examples include:</p>
<p>Changing the default prefix key:</p> <pre>set-option -g prefix C-a
unbind-key C-b
bind-key C-a send-prefix</pre> <p>Turning the status line off, or changing its colour:</p> <pre>set-option -g status off
set-option -g status-style bg=blue</pre> <p>Setting other options, such as the default command, or locking after 30 minutes of inactivity:</p> <pre>set-option -g default-command &quot;exec /bin/ksh&quot;
set-option -g lock-after-time 1800</pre> <p>Creating new key bindings:</p> <pre>bind-key b set-option status
bind-key / command-prompt &quot;split-window 'exec man %%'&quot;
bind-key S command-prompt &quot;new-window -n %1 'ssh %1'&quot;</pre> <h2>SEE ALSO</h2>
<p>pty(4)</p> <h2>AUTHORS</h2>
<p>Nicholas Marriott &lt;<a href="mailto:nicholas.marriott@gmail.com">nicholas.marriott@gmail.com</a>&gt;</p>
