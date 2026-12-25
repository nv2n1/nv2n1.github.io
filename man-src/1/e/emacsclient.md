---

title: "emacsclient(1)"
name: "emacsclient"
section: "1"
letter: "e"
url: "/docs/linux/man/1-emacsclient/"
description: "emacsclient – tells a running Emacs to visit a file"
---

<p>emacsclient – tells a running Emacs to visit a file</p> <h2>SYNOPSIS</h2>
<pre><code>emacsclient [options] files ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>emacsclient</b> command. Full documentation is available in the GNU Info format; see below.</p>
<p><b>emacsclient</b> works in conjunction with the built-in Emacs server.</p>
<p>You can either call <b>emacsclient</b> directly or let other programs run it for you when necessary. On GNU and Unix systems many programs consult the environment variable EDITOR (sometimes also VISUAL) to obtain the command used for editing. Thus, setting this environment variable to 'emacsclient' will allow these programs to use an already running Emacs for editing. Other operating systems might have their own methods for defining the default editor.</p>
<p>For <b>emacsclient</b> to work, you need an already running Emacs with a server. Within Emacs, call the functions &quot;server-start&quot; or &quot;server-mode&quot;. (Your &quot;.emacs&quot; file can do this automatically if you add either &quot;(server-start)&quot; or &quot;(server-mode 1)&quot; to it.)</p>
<p>When you've finished editing the buffer, type &quot;C-x #&quot; (&quot;server-edit&quot;). This saves the file and sends a message back to the <b>emacsclient</b> program telling it to exit. The programs that use EDITOR wait for the &quot;editor&quot; (actually, <b>emacsclient</b>) to exit. &quot;C-x #&quot; also checks for other pending external requests to edit various files, and selects the next such file.</p>
<p>If you set the variable &quot;server-window&quot; to a window or a frame, &quot;C-x #&quot; displays the server buffer in that window or in that frame.</p>
 <h2>OPTIONS</h2>
<p>Most options follow the usual GNU command line syntax, with long options starting with two dashes (&quot;-&quot;).</p>
<dl> 
<dt><b>+</b><i>line[<b>:</b>column]</i></dt> 
<dd>Go to the specified <i>line</i> and <i>column</i>. A missing <i>column</i> is treated as column 1. This option applies only to the next file specified.</dd> 
<dt><b>-a, --alternate-editor=COMMAND</b></dt> 
<dd>If the Emacs server is not running, run the specified shell command instead. If the empty string is specified, run &quot;emacs --daemon&quot; to start Emacs in daemon mode, and try to connect to it. <p>See also the ALTERNATE_EDITOR environment variable, over which this option takes precedence.</p> </dd> 
<dt><b>-c, --create-frame</b></dt> 
<dd>Create a new frame instead of trying to use the current Emacs frame.</dd> 
<dt><b>-r --reuse-frame</b></dt> 
<dd>Reuse an existing frame if one exists, otherwise create a new frame.</dd> 
<dt><b>-F, --frame-parameters=ALIST</b></dt> 
<dd>Set the parameters of a newly-created frame.</dd> 
<dt><b>-d, --display=DISPLAY</b></dt> 
<dd>Tell the server to display the files on the given display.</dd> 
<dt><b>-e, --eval</b></dt> 
<dd>Do not visit files but instead evaluate the arguments as Emacs Lisp expressions.</dd> 
<dt><b>-f, --server-file=FILENAME</b></dt> 
<dd>Use TCP configuration file FILENAME for communication. Relative filenames are relative to &quot;~/.emacs.d/server/&quot; or &quot;$XDG_CONFIG_HOME/emacs/server/&quot;, and the default is &quot;server&quot;. <p>See also the EMACS_SERVER_FILE environment variable, over which this option takes precedence.</p> </dd> 
<dt><b>-n, --no-wait</b></dt> 
<dd>Return immediately without waiting for you to &quot;finish&quot; the buffer in Emacs. If combined with --eval, this option is ignored.</dd> 
<dt><b>-w, --timeout=N</b></dt> 
<dd>How long to wait, in seconds, for Emacs to respond before giving up. The default is 0, which means to wait forever.</dd> 
<dt><b>--parent-id=ID</b></dt> 
<dd>Open an <b>emacsclient</b> frame as a client frame in the parent X window with id ID.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Do not let <b>emacsclient</b> display messages about waiting for Emacs or connecting to remote server sockets.</dd> 
<dt><b>-u, --suppress-output</b></dt> 
<dd>Do not let <b>emacsclient</b> display results returned from the server. Mostly useful in combination with --eval when the evaluation performed is for side-effect rather than result.</dd> 
<dt><b>-s, --socket-name=FILENAME</b></dt> 
<dd>Use socket named FILENAME for communication. Relative filenames are relative to &quot;$XDG_RUNTIME_DIR/emacs/&quot; or &quot;$TMPDIR/&quot;. <p>See also the EMACS_SOCKET_NAME environment variable, over which this option takes precedence.</p> </dd> 
<dt><b>-nw, -t, --tty, --no-window-system</b></dt> 
<dd>Open a new Emacs frame on the current terminal.</dd> 
<dt><b>-T, --tramp=PREFIX</b></dt> 
<dd>Set PREFIX to add to filenames for Emacs to locate files on remote machines using TRAMP. This is mostly useful in combination with using the Emacs server on a remote host (either using TCP with --server-file, or a socket forwarded over SSH). <p>See also the EMACSCLIENT_TRAMP environment variable, over which this option takes precedence.</p> </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-H, --help</b></dt> 
<dd>Print this usage information message and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Normally, the exit status is 0. If emacsclient shuts down due to Emacs signaling an error, the exit status is 1.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ALTERNATE_EDITOR</b></dt> 
<dd>If the Emacs server is not running, run the shell command in this environment variable instead. If set to the empty string, run &quot;emacs --daemon&quot; to start Emacs in daemon mode, and try to connect to it. Will be overridden by the <b>--alternate-editor</b> option, if present.</dd> 
<dt><b>EMACSCLIENT_TRAMP</b></dt> 
<dd>A prefix to add to filenames, intended to allow Emacs to locate files on remote machines using TRAMP. Will be overridden by the <b>--tramp</b> option, if present.</dd> 
<dt><b>EMACS_SERVER_FILE</b></dt> 
<dd>Look in this file to discover where to find a TCP Emacs server. Relative filenames are relative to &quot;~/.emacs.d/server/&quot; or &quot;$XDG_CONFIG_HOME/emacs/server/&quot;, and the default is &quot;server&quot;. Will be overridden by the <b>--server-file</b> option, if present.</dd> 
<dt><b>EMACS_SOCKET_NAME</b></dt> 
<dd>The filename of the socket to use for communication with the Emacs server. Relative filenames are relative to &quot;$XDG_RUNTIME_DIR/emacs/&quot; or &quot;$TMPDIR/&quot;. Will be overridden by the <b>--socket-name</b> option, if present.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The program is documented fully in <i>Using Emacs as a Server</i> available via the Info system.</p>
<p>The XDG_ environment variables are described in detail in the <a href="https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html">XDG Base Directory Specification</a>.</p>
 <h2>AUTHOR</h2>
<p>This manual page was originally written by Stephane Bortzmeyer &lt;bortzmeyer@debian.org&gt;, for the Debian GNU/Linux system, but is not specific to that system.</p> <h2>COPYING</h2>
<p>This manual page is in the public domain.</p>
