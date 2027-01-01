---

title: "lyxclient(1)"
name: "lyxclient"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lyxclient/"
description: "lyxclient – send commands to a running LyX editor"
---

<p>lyxclient – send commands to a running LyX editor</p> <h2>SYNOPSIS</h2>
<pre><code>lyxclient [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>When LyX starts, it creates a unique, per-process local socket in the temporary directory through which commands can be sent. That is, it can act like a server, accepting connections from clients. <b>lyxclient</b> can be used as such client. <b>lyxclient</b> will take care of all connection and communication protocol details, leaving you (or your app) free to concentrate on what you want to send to LyX.</p> <h2>SERVER IDENTIFICATION OPTIONS</h2>
<p><b>lyxclient</b> must first identify to which server (i.e. a running LyX) commands are to be sent. The following options are used to specify the server.</p>
<dl> 
<dt><b>-p</b><i> pid</i></dt> 
<dd>specify the <i>pid</i> of the running LyX process to which <b>lyxclient</b> should send commands.</dd> 
<dt><b>-a</b><i> socket_address</i></dt> 
<dd>specify explicitly which socket special file should be used. These special files are located inside lyx_tmpdir&lt;lyx_pid&gt;&lt;hash&gt;, in the temporary directory. There is one per running LyX process.</dd> 
<dt><b>-t</b><i> tmp_dir</i></dt> 
<dd>if LyX is configured to use a temporary directory other than /tmp, you must inform <b>lyxclient</b> of this.</dd>
</dl>
<p>If neither <b>-a</b> nor <b>-p</b> are invoked, <b>lyxclient</b> will search for sockets in /tmp (or <i>tmp_dir</i> if the <b>-t</b> option is used) and use the first socket to which it can connect. This is safe if you are running only one LyX process at any one time.</p> <h2>COMMAND MODE OPTIONS</h2>
<p><b>lyxclient</b> can send commands to LyX from both the command-line and from standard input. LyX commands documentation can be found in LyX Help menu.</p>
<dl> 
<dt><b>-c</b><i> command</i></dt> 
<dd>send a single <i>command</i>, print LyX information to standard output and exit. LYXCMD prefix is needed in the given command.</dd> 
<dt><b>-g</b><i> file line</i></dt> 
<dd>this is simply a wrapper for the command 'command-sequence server-goto-file-row <i>file</i> <i>line</i>; lyx-activate'. It is used by the PDF and DVI previewer to elicit inverse search and focus the LyX window.</dd>
</dl>
<p>If neither <b>-c</b> nor <b>-g</b> are used, <b>lyxclient</b> will regard any standard input as commands to be sent to LyX, printing LyX's responses to standard output. Commands are separated by newlines (the '\n' character). To finish communication and terminate the <b>lyxclient</b> process, send the command 'BYE:'.</p> <h2>MISCELLANEOUS OPTIONS</h2>
<dl> 
<dt><b>-n</b><i> name</i></dt> 
<dd>when starting communication, <b>lyxclient</b> sends an identifier string to LyX. By default, this string is &quot;PPID&gt;PID&quot;, where PPID is <b>lyxclient</b>'s parent pid and pid is <b>lyxclient</b>'s pid. Use this option to override this default.</dd> 
<dt><b>-h</b></dt> 
<dd>print the <b>lyxclient</b> version and summarize its usage.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LYXSOCKET</b></dt> 
<dd>can be used to specify the socket special file that must be used. LyX sets this variable. It is overridden by the <b>-a</b> option.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-lyx/">lyx</a>(1), <a href="/docs/linux/man/1-xdvi/">xdvi</a>(1), LFUNs.lyx.</p> <h2>AUTHORS</h2>
<p>João Luis M. Assirati &lt;assirati@fma.if.usp.br&gt; is the principal author of lyxclient.</p>
