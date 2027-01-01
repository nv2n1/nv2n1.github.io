---

title: "abduco(1)"
name: "abduco"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abduco/"
description: "abduco – terminal session manager"
---

<p>abduco – terminal session manager</p> <h2>SYNOPSIS</h2>
<pre><code>abduco [-e detachkey] [-r] [-f] -c name command [args ...]
abduco [-e detachkey] [-r] [-f] -n name command [args ...]
abduco [-e detachkey] [-r] [-f] [-l] -A name command [args ...]
abduco [-e detachkey] [-r] [-l] -a name</code></pre><h2>DESCRIPTION</h2>
<p><b>abduco</b> provides a way to disconnect a given application from its controlling terminal, thus it provides roughly the same session attach/detach support as <b><a href="/docs/linux/man/1-screen/">screen</a>(1)</b>,<b> <a href="/docs/linux/man/1-tmux/">tmux</a>(1)</b> or<b> dtach(1)</b>.</p>
<p>If the <b>command</b> to execute is not specified, the environment variable <b>$ABDUCO_CMD</b> is examined, if it is not set <b>dvtm(1)</b> is executed.</p>
<p>All session related information is stored in the following directories (first to succeed is used):</p> <pre><b>$ABDUCO_SOCKET_DIR/abduco</b>
<b>$HOME/.abduco</b>
<b>$TMPDIR/abduco/$USER</b>
<b>/tmp/abduco/$USER</b></pre> <p>However if a given session name represents either a relative or absolute path it is used unmodified.</p>
<p>If for some reason the <b><a href="/docs/linux/man/7-unix/">unix</a>(7)</b> domain socket representing a session is deleted, sending <b>SIGUSR1</b> to the server process will recreate it.</p> <h2>OPTIONS</h2>
<p>If no command line arguments are given all currently active sessions are printed sorted by their respective creation date. Lines starting with an asterik <b>*</b> indicate that at least one client is connected. A plus sign <b>+</b> indicates that the command terminated while no client was connected, attach to get its exit status.</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print version information to standard output and exit.</dd> 
<dt><b>-r</b></dt> 
<dd>Readonly session, i.e. user input is ignored.</dd> 
<dt><b>-e <i>detachkey</i></b></dt> 
<dd>Set the key to detach which by default is set to CTRL+\ i.e. ^\ to detachkey.</dd> 
<dt><b>-f</b></dt> 
<dd>Force creation of session when there is an already terminated session of the same name, after showing its exit status.</dd> 
<dt><b>-c</b></dt> 
<dd>Create a new session and attach immediately to it.</dd> 
<dt><b>-n</b></dt> 
<dd>Create a new session but do not attach to it.</dd> 
<dt><b>-A</b></dt> 
<dd>Try to connect to an existing session, upon failure create said session and attach immediately to it.</dd> 
<dt><b>-a</b></dt> 
<dd>Attach to an existing session.</dd> 
<dt><b>-l</b></dt> 
<dd>Attach with the lowest priority, meaning this client will be the last to control the size.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Start a new session (assuming <b>dvtm(1)</b> is in <b>$PATH</b>) with</p>
<pre><b>abduco -c my-session</b>
</pre>
<p>do some work, then detach by pressing <b>CTRL+\</b> and later reattach with</p>
<pre><b>abduco -a my-session</b>
</pre> <h2>AUTHOR</h2>
<p>abduco is written by Marc André Tanner &lt;mat at brain-dump.org&gt;</p>
