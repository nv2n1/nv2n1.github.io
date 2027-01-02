---
title: "ztelnet(1)"
name: "ztelnet"
section: "1"
letter: "z"
url: "/docs/linux/man/1-ztelnet/"
description: "zssh – interactive file transfer wrapper for ssh"
---

<p>zssh – interactive file transfer wrapper for ssh</p>
 <h2>SYNOPSIS</h2>
<pre><code>zssh [zssh options] [--] [ssh options]
ztelnet [zssh options] [--] [telnet options]</code></pre><h2>DESCRIPTION</h2>
<p><b>zssh</b> (Zmodem SSH) is a program for interactively transferring files to a remote machine while using the secure shell ( <b>ssh</b> ). It is intended to be a convenient alternative to <b>scp</b> , allowing to transfer files without having to open another session and re-authenticate oneself.</p>
<p>zssh is an interactive wrapper for ssh used to switch the ssh connection between the remote shell and file transfers. This is achieved by using another tty/pty pair between the user and the local ssh process to plug either the user's tty (remote shell mode) or another process (file transfer mode) on the ssh connection.</p>
<p>ztelnet behaves similarly to zssh, except telnet is used instead of ssh. It is equivalent to 'zssh -s &quot;telnet -8 -E&quot;'</p>
<p>Files are transferred through the <i>zmodem</i> protocol, using the <b>rz</b> and <b>sz</b> commands.</p>
<p>zssh behaves as an usual ssh session until the escape sequence is depressed ( default is <b>^@</b> which can be produced by pressing C-space, or C-2, or C-` ), which enables file transfer mode. A new prompt is then displayed, and commands can be executed locally to initiate file transfers (among other things). It roughly behaves as a local shell featuring line edition, history and completion (thanks to libreadline), globbing, and escape characters ( &quot; ' and \ ).</p>
<p>The following builtins are handled by zssh itself: <b>?</b> , <b>cd</b> , <b>disconnect</b> , <b>escape</b> , <b>exit</b> , <b>help</b> , <b>hook</b> , <b>quit</b> , <b>repeat</b> , <b>rz</b> , <b>suspend</b> , <b>sz</b> , <b>version</b></p>

<dl> 
<dt><b>cd &lt;dir&gt;</b></dt> 
<dd>change current directory  </dd> 
<dt><b>disconnect</b></dt> 
<dd>disconnect and exit  </dd> 
<dt><b>escape [^X]</b></dt> 
<dd>Change escape key to ^X. Without argument, print current escape key  </dd> 
<dt><b>exit</b></dt> 
<dd>exit file transfer mode. ^D may also be used for this purpose.  </dd> 
<dt><b>help</b></dt> 
<dd>print help and tips</dd> 
<dt><b>?</b></dt> 
 
<dt><b>hook prg [args]</b></dt> 
<dd>Hook program 'prg' on the the pty. Its standard input and output will go through the ssh channel. <br/> typing 'sz'/'rz' is in fact equivalent to 'hook sz'/'hook rz' <br/> A weird imagination is most useful to gain full advantage of this feature.  </dd> 
<dt><b>quit</b></dt> 
<dd>same as exit.  </dd> 
<dt><b>repeat</b></dt> 
<dd>repeats cmd forever (^C to interrupt). Useful for example if you use a remote script invoking &quot;sz&quot; and you don't want to be typing &quot;rz&quot; each time... Remember however that several files can be transferred by a single sz/rz pair so this is not usually necessary to use repeat.  </dd> 
<dt><b>rz</b></dt> 
<dd>Receive files from the remote machine. runs rz and plugs the process on the ssh connection. running sz on the REMOTE machine is required :</dd> 
<dt><b>                    1)</b></dt> 
<dd>run `sz &lt;remote_file&gt; ...' from the remote machine shell</dd> 
<dt><b>                    2)</b></dt> 
<dd>press the escape sequence (C-space) to enter file transfer mode</dd> 
<dt><b>                    3)</b></dt> 
<dd>run the `rz' builtin  </dd> 
<dt><b>suspend</b></dt> 
<dd>suspend zssh (back to the local machine shell)  </dd> 
<dt><b>sz &lt;file&gt; ...</b></dt> 
<dd>Send files to the remote machine. runs sz and plugs the process on the ssh connection. There is no need to manually run rz on the remote side.  </dd> 
<dt><b>version</b></dt> 
<dd>print version information   </dd>
</dl>
<p>builtins <b>rz</b> , <b>sz</b> , <b>hook</b> and <b>exit</b> return to shell mode after completion.</p>
 <h2>OPTIONS</h2>

<dl> 
<dt><b>-f</b></dt> 
 
<dt><b>--force</b></dt> 
<dd>Do not ask user any question</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>show basic help</dd> 
<dt><b>-s cmd</b></dt> 
 
<dt><b>--shell cmd</b></dt> 
<dd>run cmd as remote shell instead of the default &quot;ssh -e none&quot; (zssh) or &quot;telnet -8 -E&quot; (ztelnet) <br/> ex: zssh -s &quot;rsh -x&quot;</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>show version</dd> 
<dt><b>-z ^X</b></dt> 
 
<dt><b>--zssh-escape ^X</b></dt> 
<dd>set escape sequence to ^X  </dd>
</dl>
<p><b>--</b> may be used to separate zssh options from ssh ones <br/> Other arguments are passed verbatim to ssh/telnet/whatever.</p>
 <h2>ENVIRONMENT</h2>

<dl> 
<dt><b>ZSSHESCAPE</b></dt> 
<dd>Setting the ZSSHESCAPE environment variable allows one to override the default escape sequence. ZSSHESCAPE should contain only two characters of the form `^X', meaning that ^X is to be the new escape sequence.  </dd>
</dl> <h2>REQUIREMENTS</h2>
<p>the following binaries need to be properly installed for zssh to work :</p>
<dl> 
<dt><b>ssh/telnet/...</b></dt> 
<dd>the remote shell to be executed (local machine)</dd> 
<dt><b>sz rz</b></dt> 
<dd>zmodem send and receive programs. Should be both on local and remote machine, and (hopefully) of compatible versions.</dd>
</dl> <h2>TIPS</h2>
<p>If file transfer is initiated but never completes <br/> ( ie a line like : <br/> Bytes Sent: 38144/4610624 BPS:3424 ETA 22:15 <br/> or <br/> Bytes Sent: 0/ 513 BPS:0 ETA 00:00 Retry 0: Got ZCAN <br/> can be seen, but transfer never completes <br/> ) <br/> Chances are the pty/tty on one of the systems are not 8-bit clean. (Linux is 8-bit clean, NetBSD is not). <br/> Using the -e (escape) option of rz should solve this problem.</p>
<p>Transfers can be interrupted with ^C (somewhat experimental =)</p>
<p>If you get stuck in rz/sz (for example you've just ran rz, but you then decided not to transmit anything), hit a dozen ^X (Ctrl-X, not the zssh escape!) to stop it</p>
<p>Use `sz -y &lt;files&gt;' to overwrite files on the other side</p>

 <h2>BUGS / LIMITATIONS</h2>
<p>You may sometimes have to hit return 2 or 3 times after file transfer completion in order get back to the shell. Some digits are usually displayed; don't worry it won't harm (you or your term) ...</p>
<p>the tty may (sometimes) be somewhat upset after an interrupted transfer ( using ^C ). typing `reset' in this case should help.</p>
<p>no pipe, redirection (and other stuff) support in shell ... but after all there are already wonderful shells around =)</p>
 <h2>CREDITS</h2>
<p>ttssh's author - Robert O'Callahan - for the original idea</p>
<p>The sourceforge team.</p>
 <h2>AUTHOR</h2>
<p>Matthieu Lucotte &lt;gounter@users.sourceforge.net&gt;</p>
<p>zssh homepage: http://zssh.sourceforge.net</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1), <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1), <b><a href="/docs/linux/man/1-sz/">sz</a></b>(1), <b><a href="/docs/linux/man/1-rz/">rz</a></b>(1), <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3),</p>
