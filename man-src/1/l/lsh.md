---
title: "lsh(1)"
name: "lsh"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsh/"
description: "lsh – secsh (SSH2) client"
---

<p>lsh – secsh (SSH2) client</p> <h2>SYNOPSIS</h2>
<pre><code>lsh [OPTION...] HOST [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p><b>CAUTION! The information in this manpage may be invalid or outdated. For authorative</b> <b>information on lsh, please see it's Texinfo manual (see the</b> <i>SEE ALSO</i> <b>section).</b></p>
<p>Connects to the the remote machine HOST, and perform one or more actions, i.e. command execution, various forwarding services. The default action is to start a remote interactive shell or execute a given command on the remote machine.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--capture-to</b>=<i>File</i></dt> 
<dd>When a new hostkey is received, append an ACL expressing trust in the key. In sloppy mode, the default is ~/.lsh/captured_keys.</dd> 
<dt><b>--dh-keyexchange</b></dt> 
<dd>Enable DH support (default, unless SRP is being used).</dd> 
<dt><b>--host-db</b>=<i>Filename</i></dt> 
<dd>By default, ~/.lsh/host-acls</dd> 
<dt><b>-i</b>, <b>--identity</b>=<i>Identity</i> key</dt> 
<dd>Use this key to authenticate.</dd> 
<dt><b>--no-dh-keyexchange</b></dt> 
<dd>Disable DH support.</dd> 
<dt><b>--no-publickey</b></dt> 
<dd>Don't try publickey user authentication.</dd> 
<dt><b>--no-srp-keyexchange</b></dt> 
<dd>Disable experimental SRP support (default).</dd> 
<dt><b>--publickey</b></dt> 
<dd>Try publickey user authentication (default).</dd> 
<dt><b>--sloppy-host-authentication</b></dt> 
<dd>Allow untrusted hostkeys.</dd> 
<dt><b>--srp-keyexchange</b></dt> 
<dd>Enable experimental SRP support.</dd> 
<dt><b>--strict-host-authentication</b></dt> 
<dd>Never, never, ever trust an unknown hostkey. (default)</dd> 
<dt><b>--debug</b></dt> 
<dd>Print huge amounts of debug information</dd> 
<dt><b>--log-file</b>=<i>File</i> name</dt> 
<dd>Append messages to this file.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress all warnings and diagnostic messages</dd> 
<dt><b>--trace</b></dt> 
<dd>Detailed trace</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose diagnostic messages</dd> 
<dt>Algorithm selection:</dt> 

</dl>
<p><b>-c</b>, <b>--crypto</b>=<i>Algorithm</i></p>
<p><b>--hostkey-algorithm</b>=<i>Algorithm</i></p>
<dl> 
<dt><b>--list-algorithms</b></dt> 
<dd>List supported algorithms.</dd>
</dl>
<p><b>-m</b>, <b>--mac</b>=<i>Algorithm</i></p>
<dl> 
<dt><b>-z</b>, <b>--compression</b>[=<i>Algorithm</i>]</dt> 
<dd>Default is zlib.</dd> 
<dt><b>--askpass</b>=<i>Program</i></dt> 
<dd>Program to use for reading passwords. Should be an absolute filename.</dd> 
<dt><b>-l</b>, <b>--user</b>=<i>User</i> name</dt> 
<dd>Login as this user.</dd> 
<dt><b>-p</b>, <b>--port</b>=<i>Port</i></dt> 
<dd>Connect to this port.</dd> 
<dt>Actions:</dt> 
 
<dt><b>-B</b>, <b>--background</b></dt> 
<dd>Put process into the background. Implies <b>-N</b>.</dd>
</dl>
<p><b>-D</b>, <b>--forward-socks</b>[=<i>port</i>] Enable socks dynamic forwarding</p>
<dl> 
<dt><b>-E</b>, <b>--execute</b>=<i>command</i></dt> 
<dd>Execute a command on the remote machine</dd>
</dl>
<p><b>-L</b>, <b>--forward-local-port</b>=<i>local-port</i>:target-host:target-port</p>
<dl> 
<dt><b>-N</b>, <b>--nop</b></dt> 
<dd>No operation (suppresses the default action, which is to spawn a remote shell)</dd> 
<dt><b>--subsystem</b>=<i>subsystem-name</i></dt> 
<dd>Connect to given subsystem. Implies <b>--no-pty</b>.</dd> 
<dt><b>-S</b>, <b>--shell</b>=<i>command</i></dt> 
<dd>Spawn a remote shell</dd> 
<dt>Universal not:</dt> 
 
<dt><b>-n</b>, <b>--no</b></dt> 
<dd>Inverts the effect of the next modifier</dd> 
<dt>Modifiers that apply to port forwarding:</dt> 
 
<dt><b>-g</b>, <b>--remote-peers</b></dt> 
<dd>Allow remote access to forwarded ports</dd> 
<dt><b>--no-remote-peers</b></dt> 
<dd>Disallow remote access to forwarded ports (default).</dd> 
<dt>Modifiers that apply to remote execution:</dt> 
 
<dt><b>--detach</b></dt> 
<dd>Detach from terminal at session end.</dd> 
<dt><b>--no-detach</b></dt> 
<dd>Do not detach session at end, wait for all open channels (default).</dd> 
<dt><b>--no-pty</b></dt> 
<dd>Don't request a remote pty.</dd> 
<dt><b>--no-stderr</b></dt> 
<dd>Redirect stderr to /dev/null</dd> 
<dt><b>--no-stdin</b></dt> 
<dd>Redirect stdin from /dev/null</dd> 
<dt><b>--no-stdout</b></dt> 
<dd>Redirect stdout to /dev/null</dd> 
<dt><b>--stderr</b>=<i>Filename</i></dt> 
<dd>Redirect stderr</dd> 
<dt><b>--stdin</b>=<i>Filename</i></dt> 
<dd>Redirect stdin</dd> 
<dt><b>--stdout</b>=<i>Filename</i></dt> 
<dd>Redirect stdout</dd> 
<dt><b>-t</b>, <b>--pty</b></dt> 
<dd>Request a remote pty (default).</dd> 
<dt>Miscellaneous options:</dt> 
 
<dt><b>-e</b>, <b>--escape-char</b>=<i>Character</i></dt> 
<dd>Escape char. `none' means disable. Default is to use `~' if we have a tty, otherwise none.</dd> 
<dt><b>--write-pid</b></dt> 
<dd>Make <b>-B</b> write the pid of the backgrounded process to stdout.</dd> 
<dt><b>-G</b>, <b>--gateway</b></dt> 
<dd>Setup a local gateway</dd>
</dl>
<p><b>-R</b>, <b>--forward-remote-port</b>=<i>remote-port</i>:target-host:target-port</p>
<dl> 
<dt><b>--no-x11-forward</b></dt> 
<dd>Disable X11 forwarding (default).</dd> 
<dt><b>-x</b>, <b>--x11-forward</b></dt> 
<dd>Enable X11 forwarding.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version   </dd>
</dl> <h2>FILES</h2>
<p>$HOME/.lsh/captured_keys</p>
<p>is the default file used for storing keys captured when connecting to hosts with keys not previously accepted (see the --capture-to option).</p>
<p>$HOME/.lsh/host_acls</p>
<p>is the default file containing accepted keys (see the --host-db option).</p>
<p>$HOME/.lsh/identity</p>
<p>is the key file lsh attempts to use by default (see the --identity option).</p>
 <h2>DIAGNOSTICS</h2>
<p>See the <b>--verbose</b> , <b>--trace</b> and <b>--debug</b> options.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-lsh@gnu.org&gt;.</p>

 <h2>ENVIRONMENT</h2>
<p><b>LSH_YARROW_SEED_FILE</b> may be used to specify the random seed file.</p>
<p><b>LSHFLAGS</b> may be used for passing additional parameters. The parsing order is undefined.</p>
 <h2>COPYING</h2>
<p>The lsh suite of programs is distributed under the GNU General Public License; see the COPYING and AUTHORS files in the source distribution for details.</p> <h2>AUTHOR</h2>
<p>The lsh program suite is written mainly by Niels Möller &lt;nisse@lysator.liu.se&gt;.</p>
<p>This man-page was originally written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;. It was modified and updated for lsh 2.0 by Pontus Freyhult &lt;pont_lsh@soua.net&gt;</p> <h2>SEE ALSO</h2>
<p><b>lsftp</b>(1), <b>lshg</b>(1), <b>lsh-authorize</b>(1), <b>lsh-keygen</b>(1), <b>lsh-make-seed</b>(1), <b>lsh-upgrade</b>(1), <b>lsh-upgrade-key</b>(1), <b>lsh-writekey</b>(1), <b>lshd</b>(8), <b>ssh-conv</b>(1)</p>
<p>The full documentation for <b>lsh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lsh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lsh</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
