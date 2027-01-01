---

title: "xvfb-run(1)"
name: "xvfb-run"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xvfb-run/"
description: "xvfb-run – run specified X client or command in a virtual X server environment"
---

<p>xvfb-run – run specified X client or command in a virtual X server environment</p> <h2>SYNOPSIS</h2>
<pre><code>xvfb-run [ options ] command</code></pre><h2>DESCRIPTION</h2>
<p><b>xvfb-run</b> is a wrapper for the <b><a href="/docs/linux/man/1-xvfb/">Xvfb</a></b>(1x) command which simplifies the task of running commands (typically an X client, or a script containing a list of clients to be run) within a virtual X server environment.</p>
<p><b>xvfb-run</b> sets up an X authority file (or uses an existing user-specified one), writes a cookie to it (see <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1x)) and then starts the <b>Xvfb</b> X server as a background process. The process ID of <b>Xvfb</b> is stored for later use. The specified <i>command</i> is then run using the X display corresponding to the <b>Xvfb</b> server just started and the X authority file created earlier.</p>
<p>When the <i>command</i> exits, its status is saved, the <b>Xvfb</b> server is killed (using the process ID stored earlier), the X authority cookie removed, and the authority file deleted (if the user did not specify one to use). <b>xvfb-run</b> then exits with the exit status of <i>command</i>, except in error conditions (see <small><b>EXIT STATUS</b></small> below).</p>
<p><b>xvfb-run</b> requires the <b>xauth</b> command to function.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a,<b> --auto-servernum</b></b></dt> 
<dd>Try to get a free server number, starting at 99, or the argument to <b>--server-num</b>.</dd> 
<dt><b>-e </b><i>file</i><b>,<b> --error-file=</b></b><i><b>file</b></i></dt> 
<dd>Store output from <b>xauth</b> and <b>Xvfb</b> in <i>file</i>. The default is <i>/dev/null</i>. As a special case, specifying <b>/proc/self/fd/2</b> or <b>/dev/stderr</b> writes to standard error (without actually reopening the file descriptor), while <b>/proc/self/fd/1</b> or <b>/dev/stdout</b> writes to standard output.</dd> 
<dt><b>-f </b><i>file</i><b>,<b> --auth-file=</b></b><i><b>file</b></i></dt> 
<dd>Store X authentication data in <i>file</i>. By default, a temporary directory called <i>xvfb-run.</i>PID (where PID is the process ID of <b>xvfb-run</b> itself) is created in the directory specified by the environment variable <b>TMPDIR</b> (or <i>/tmp</i> if that variable is null or unset), and the <b><a href="/docs/linux/man/1-tempfile/">tempfile</a></b>(1) command is used to create a file in that temporary directory called <i>Xauthority</i>.</dd> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>Display a usage message and exit.</dd> 
<dt><b>-n </b><i>servernumber</i><b>,<b> --server-num=</b></b><i><b>servernumber</b></i></dt> 
<dd>Use <i>servernumber</i> as the server number (but see the <b>-a,<b> --auto-servernum</b></b> <b>option above).</b> <b>The default is 99.</b></dd> 
<dt><b>-l,<b> --listen-tcp</b></b></dt> 
<dd>Enable TCP port listening in the X server. For security reasons (to avoid denial-of-service attacks or exploits), TCP port listening is disabled by default.</dd> 
<dt><b>-p </b><i>protocolname</i><b>,<b> --xauth-protocol=</b></b><i><b>protocolname</b></i></dt> 
<dd>Use <i>protocolname</i> as the X authority protocol to use. The default is ‘.’, which <b>xauth</b> interprets as its own default protocol, which is MIT-MAGIC-COOKIE-1.</dd> 
<dt><b>-s </b><i>arguments</i><b>,<b> --server-args=</b></b><i><b>arguments</b></i></dt> 
<dd>Pass <i>arguments</i> to the <b>Xvfb</b> server. Be careful to quote any whitespace characters that may occur within <i>arguments</i> to prevent them from regarded as separators for <b>xvfb-run</b>'s own arguments. Also, note that specification of ‘-nolisten tcp’ in <i>arguments</i> may override the function of <b>xvfb-run</b>'s own <b>-l,<b> --listen-tcp</b></b> <b>option, and that specification of the server number (e.g., ‘:1’) may</b> <b>be ignored because of the way the X server parses its argument list.</b> <b>Use the</b> <b>xvfb-run</b> option <b>-n </b><i>servernumber</i><b>,<b> --server-num=</b></b><i><b>servernumber</b></i> <b>to achieve the latter function.</b> <b>The default is ‘-screen 0 1280x1024x24’.</b></dd> 
<dt><b>-w </b><i>delay</i><b>,<b> --wait=</b></b><i><b>delay</b></i></dt> 
<dd>Ignored for compatibility with earlier versions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>COLUMNS</b></dt> 
<dd>indicates the width of the terminal device in character cells. This value is used for formatting diagnostic messages. If not set, the terminal is queried using <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1) to determine its width. If that fails, a value of ‘80’ is assumed.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>specifies the directory in which to place <b>xvfb-run</b>'s temporary directory for storage of the X authority file; only used if the <b>-f</b> or <b>--auth-file</b> options are not specified.</dd>
</dl> <h2>OUTPUT FILES</h2>
<p>Unless the <b>-f</b> or <b>--auth-file</b> options are specified, a temporary directory and file within it are created (and deleted) to store the X authority cookies used by the <b>Xvfb</b> server and client(s) run under it. See <b><a href="/docs/linux/man/1-tempfile/">tempfile</a></b>(1). If -f or --auth-file are used, then the specified X authority file is only written to, not created or deleted (though <b>xauth</b> creates an authority file itself if told to use use that does not already exist).</p>
<p>An error file with a user-specified name is also created if the <b>-e</b> or <b>--error-file</b> options are specified; see above.</p> <h2>EXIT STATUS</h2>
<p><b>xvfb-run</b> uses its exit status as well as output to standard error to communicate diagnostics.</p>
<dl> 
<dt>0</dt> 
<dd><b>xvfb-run</b> only uses this exit status if the <b>-h,<b> --help</b></b> <b>option is given.</b> <b>In all other situations, this may be interpreted as success of the specified</b> <b>command.</b></dd> 
<dt>1</dt> 
<dd><b>Xvfb</b> did not start correctly.</dd> 
<dt>2</dt> 
<dd>No command to run was specified.</dd> 
<dt>3</dt> 
<dd>The <b>xauth</b> command is not available.</dd> 
<dt>4</dt> 
<dd>The temporary directory that was going to be used already exists; since <b>xvfb-run</b> produces a uniquely named directory, this may indicate an attempt by another process on the system to exploit a temporary file race condition.</dd> 
<dt>5</dt> 
<dd>A problem was encountered while cleaning up the temporary directory.</dd> 
<dt>6</dt> 
<dd>A problem was encountered while using <b><a href="/docs/linux/man/1-getopt/">getopt</a></b>(1) to parse the command-line arguments.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>xvfb-run --auto-servernum --server-num=1 xlogo</b></dt> 
<dd>runs the <b><a href="/docs/linux/man/1-xlogo/">xlogo</a></b>(1x) demonstration client inside the <b>Xvfb</b> X server on the first available server number greater than or equal to 1.</dd> 
<dt><b>xvfb-run --server-args=&quot;-screen 0 1024x768x24&quot; ico -faces</b></dt> 
<dd>runs the <b><a href="/docs/linux/man/1-ico/">ico</a></b>(1x) demonstration client (and passes it the <b>-faces</b> argument) inside the <b>Xvfb</b> X server, configured with a root window of 1024 by 768 pixels and a color depth of 24 bits.</dd>
</dl>
<p>Note that the demo X clients used in the above examples will not exit on their own, so they will have to be killed before <b>xvfb-run</b> will exit.</p> <h2>BUGS</h2>
<p>See the Debian Bug Tracking System ⟨URL: https://bugs.debian.org/xvfb ⟩. If you wish to report a bug in <b>xvfb-run</b>, please use the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p><b>xvfb-run</b> was written by Branden Robinson and Jeff Licquia with sponsorship from Progeny Linux Systems.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xvfb/">Xvfb</a></b>(1x), <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1x)</p>
