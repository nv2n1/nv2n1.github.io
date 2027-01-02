---
title: "detachtty(1)"
name: "detachtty"
section: "1"
letter: "d"
url: "/docs/linux/man/1-detachtty/"
description: "detachtty, attachtty – run an interactive program with io to a unix-domain socket"
---

<p>detachtty, attachtty – run an interactive program with io to a unix-domain socket</p> <h2>SYNOPSIS</h2>
<pre><code>detachtty [--no-detach] [--dribble-file dribblename] [--log-file name] [--pid-file pidname] socket-path command [arguments-to-command]...
attachtty socket-path [command] [timeout]
attachtty username@host:socket-path [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>detachtty</b> lets you run interactive programs non-interactively, and connect to them (optionally over the network) when you do need to interact with them. <i>command</i> is run on a pseudo-terminal, and data is copied between it and a <a href="/docs/linux/man/7-unix/">unix</a>(7)-domain socket named <i>socket-path</i>. <i>command</i> runs with the current user's permissions and environment variables.</p>
<p><b>attachtty</b> is used to connect to a process running under detachtty. It copies between <i>socket-path</i> and stdin/out. It also catches SIGINT and arranges for it to be forwarded to the <i>command</i>, so the user may use Control-C in the usual fashion.</p>
<p>If you've used screen, it's a similar concept. Compared to screen, detachtty has</p>
<p> <br/> * no capability to swap between different screens (it doesn't co-opt C-a)</p>
<p> <br/> * no tty emulation (you can sanely use it in emacs comint modes)</p>
<p> <br/> * no features (less to go wrong)</p>
<p> <br/> * no configuration file</p>
<p> <br/> * ability to spawn ssh to securely connect across the network</p>

 <h2>OPTIONS</h2>
<p>These programs approximately follow the usual GNU command line syntax, using long options that start with two dashes (`--').</p>

<p>For <b>detachtty</b>, the options are:</p>

<dl> 
<dt><b>--no-detach</b></dt> 
<dd>Don't fork into the background. Useful if you wish to start the program from <b><a href="/docs/linux/man/5-inittab/">inittab</a></b>(5).</dd> 
<dt><b>--dribble-file</b><i>  dribblename</i></dt> 
<dd>All input from and to the program being run is copied into <i>dribblename</i> (if unspecified, it is discarded).</dd> 
<dt><b>--log-file</b><i>  name</i></dt> 
<dd>Status messages (client connects, disconnects, errors) are sent to <i>name</i> (if unspecified, they go to standard error).</dd> 
<dt><b>--pid-file</b><i>  pidname</i></dt> 
<dd>The process ID of detachtty is written to <i>pidname.</i> See <b>SIGNALS</b>.</dd> 
<dt><i>socket-path</i></dt> 
<dd>The unix-domain socket. If access to <i>command</i> should be in any way restricted, so should this socket - i.e. it is recommended that you put it in a mode 700 directory.</dd> 
<dt><i>command arguments</i></dt> 
<dd>The command to run (which is searched for in the normal way). All remaining command line parameters are passed to it as arguments.  </dd>
</dl>
<p>For <b>attachtty</b>, the options are instead:</p>

<dl> 
<dt><i>socket-path</i></dt> 
<dd>This is either the path to <i>socket-path</i>, or a &quot;remote path&quot; of the form <i>username</i>@<i>host</i>:<i>socket-path</i> where <i>username</i>@<i>host</i> is passed to ssh. The latter form is currently an alias for <i>ssh -t</i> <i>username</i>@<i>host</i> <i>attachtty socket-path [text]</i> and lets ssh manage the authentication, i.e. whether to ask for a password or not.</dd> 
<dt><i>text</i></dt> 
<dd>The text to write into the socket. It will be processed by the command executed from detachtty. For local sockets, the same effect can be obtained with <i>(echo -e text´\r´; sleep timeout) | attachtty socket-path</i></dd> 
<dt><i>timeout</i></dt> 
<dd>The maximum timeout in seconds (defaults to 1) to wait for the written text to be processed. This is available only for local connections.  </dd>
</dl>
<p>To detach from the tty without exiting from the server process, send attachtty any signal that it doesn't catch. See the SIGNALS section.</p> <h2>NOTES</h2>
<p>detachtty does not search the user's PATH environment variable for the program to execute, so a full pathname must be provided.</p>
<p>If you get an immediate &quot;Child terminated, exiting&quot; message from detachtty, this usually means that the program you specified was not found or could not be executed (on Linux 2.4, <b>execve</b>(1) succeeds even if it didn't, so to speak).</p>
<p>You will probably go insane a lot more slowly if you use absolute pathnames for all filename arguments.</p> <h2>SIGNALS</h2>
<p>Sending <b>SIGHUP</b> to the process identified by <i>pidname</i> will cause detachtty to close and reopen its log files.</p>
<p>Sending <b>SIGTSTP</b> to an <i>attachtty</i> process (usually from the keyboard with ^Z) will cause it to stop itelf, leaving the server process running. It can be resumed normally with the shell builtin command &quot;fg&quot;.</p>
<p>Sending <b>SIGQUIT</b> to an <i>attachtty</i> process (usually from the keyboard with ^\) will cause it to detach from the tty and quit, leaving the server process running. Sometimes you need to press it twice.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/1-sbcl/">sbcl</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Written by Daniel Barlow &lt;dan@telent.net&gt;, and a cast of units. Modified by Luca Capello &lt;luca@pca.it&gt;. Modified by Mark Huetsch &lt;markhuetsch@gmail.com&gt;. Modified by Massimiliano Ghilardi &lt;massimiliano.ghilardi@gmail.com&gt;.</p>
