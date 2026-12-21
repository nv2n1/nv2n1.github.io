---

title: "watch(1)"
name: "watch"
section: "1"
letter: "w"
url: "/docs/linux/man/1-watch/"
description: "watch – execute a program periodically, showing output fullscreen"
---

<p>watch – execute a program periodically, showing output fullscreen</p> <h2>SYNOPSIS</h2>
<pre><code>watch [option ...] command</code></pre><h2>DESCRIPTION</h2>
<p><b>watch</b> runs <i>command</i> repeatedly, displaying its output and errors (the first screenful). This allows you to watch the program output change over time. By default, <i>command</i> is run every 2 seconds and <b>watch</b> will run until interrupted. A header informs of the start and running time of <i>command</i> as well as its exit code.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--beep</b></dt> 
<dd>Beep if <i>command</i> has a non-zero exit.</dd> 
<dt><b>-c</b>, <b>--color</b></dt> 
<dd>Interpret ANSI color and style sequences.</dd> 
<dt><b>-C</b>, <b>--no-color</b></dt> 
<dd>Do not interpret ANSI color and style sequences.</dd> 
<dt><b>-d</b>, <b>--differences</b>[=<i>permanent</i>]</dt> 
<dd>Highlight the differences between successive updates. If the optional <i>permanent</i> argument is specified then <b>watch</b> will show all changes since the first iteration. The <i>permanent</i> argument needs to be linked to the option, such as <b>-d1</b> or <b>--differences=1</b>.</dd> 
<dt><b>-e</b>, <b>--errexit</b></dt> 
<dd>Freeze updates on <i>command</i> error, and exit after a key press. The exit code of <b>watch</b> will be the code <i>command</i> exits with. If signal <b>n</b> is the cause of <i>command</i> termination, the exit code will be 128 + <b>n</b>.</dd> 
<dt><b>-f</b>, <b>--follow</b></dt> 
<dd>Instead of clearing the screen at each update, <b>watch</b> will scroll the output similiar to how <i>tail -f</i> works. This option is not compatible with any option tracking the output of the screen, such as the <b>--differences</b>, <b>--chgexit</b> and <b>--eqexit</b> options.</dd> 
<dt><b>-g</b>, <b>--chgexit</b></dt> 
<dd>Exit when the visible output of <i>command</i> changes. Changes that are off the screen due to small screen size or large output will not cause <b>watch</b> to exit.</dd> 
<dt><b>-n</b>, <b>--interval</b> <i>seconds</i></dt> 
<dd>Specify update interval. Values smaller than 0.1 and larger than 2678400 (31 days) are converted into these respective bounds. Both '.' and ',' work for any locale. The <b>WATCH_INTERVAL</b> environment variable can be used to persistently set a non-default interval (following the same rules and formatting).</dd> 
<dt><b>-p</b>, <b>--precise</b></dt> 
<dd>Execute <i>command</i> <b>--interval</b> seconds after its previous run started, instead of <b>--interval</b> seconds after its previous run finished. If it's taking longer than <b>--interval</b> seconds for <i>command</i> to complete, it is waited for in either case.</dd> 
<dt><b>-q</b>, <b>--equexit</b> &lt;cycles&gt;</dt> 
<dd>Exit when output of <i>command</i> does not change for the given number of cycles.</dd> 
<dt><b>-r</b>, <b>--no-rerun</b></dt> 
<dd>Do not run the program on terminal resize, the output of the program will re-appear at the next regular run time.</dd> 
<dt><b>-s</b>, <b>--shotsdir</b></dt> 
<dd>Directory to save screenshots into.</dd> 
<dt><b>-t</b>, <b>--no-title</b></dt> 
<dd>Turn off the header normally shown at the top of the screen.</dd> 
<dt><b>-w</b>, <b>--no-wrap</b></dt> 
<dd>Turn off line wrapping. Long lines will be truncated instead of wrapped to the next line.</dd> 
<dt><b>-x</b>, <b>--exec</b></dt> 
<dd>Pass <i>command</i> to an <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) call instead of <b>sh -c</b>. The program will start a bit quicker. Shell features (environment setup, variable and pathname expansion, etc.) will be unavailable.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help text and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>KEY CONTROL</h2>
<dl> 
<dt><b>spacebar</b></dt> 
<dd>Issue <i>command</i> immediately. If it's running at the moment, it is not interrupted and its next round will start without delay.</dd> 
<dt><b>q</b></dt> 
<dd>Quit <b>watch</b>. It currently does not interrupt a running <i>command</i> (as opposed to terminating signals, such as the SIGKILL following Ctrl+C).</dd> 
<dt><b>s</b></dt> 
<dd>Take a screenshot. It will be saved in the working directory, unless specified otherwise by <b>--shotsdir</b>. If <i>command</i> is running at the moment, the screenshot will be taken as soon as it finishes.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success. Does not represent <i>command</i> exit code.</dd> 
<dt><b>1</b></dt> 
<dd>Errors unrelated to <i>command</i> operation.</dd> 
<dt><b>2</b></dt> 
<dd>Errors related to <i>command</i> execution and management (not its exit code).</dd> 
<dt><b>any non-zero (--errexit)</b></dt> 
<dd>With <b>--errexit</b> the last exit code of <i>command</i> is returned.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The behavior of <b>watch</b> is affected by the following environment variables.</p>
<dl> 
<dt><b>WATCH_INTERVAL</b></dt> 
<dd>Update interval, follows the same rules as the <b>--interval</b> command line option.</dd> 
<dt><b>COLUMNS</b></dt> 
<dd>Terminal screen character width. Set to override autodetection.</dd> 
<dt><b>LINES</b></dt> 
<dd>Terminal screen character height. Set to override autodetection.</dd>
</dl> <h2>NOTES</h2>
<p>POSIX option processing is used (i.e., option processing stops at the first non-option argument). This means that flags after <i>command</i> don't get interpreted by <b>watch</b> itself.</p>
<p>Non-printing characters are stripped from program output. Use <b>cat -v</b> as part of the command pipeline if you want to see them.</p> <h2>EXAMPLES</h2>
<p>To watch the contents of a directory change, you could use</p>
<dl> 
 
<dd>watch -d ls -l</dd>
</dl>
<p>If you have CPUs with a dynamic frequency and want to observe it change, try the following. The command is passed to the shell, which allows you to make the pipeline. The quotes are a feature of the shell too.</p>
<dl> 
 
<dd>watch -n1 'grep &quot;^cpu MHz&quot; /proc/cpuinfo | sort -nrk4'</dd>
</dl>
<p>To monitor the up status of your servers, saving a copy of the output of each run to a file, you may use this. The <b>-p</b> makes the command execute every 10 seconds regardless of how long it took to complete the previous run.</p>
<dl> 
 
<dd>watch -n10 -p -d '{ date; for i in 10.0.0.31 10.0.0.32 10.0.0.33; do R=OK; ping -c2 -W2 &quot;$i&quot; &amp;&gt;/dev/null || R=FAIL; echo &quot;$i: $R&quot;; done } | tee -a ~/log'</dd>
</dl>
<p>You can watch for your administrator to install the latest kernel with</p>
<dl> 
 
<dd>watch uname -r</dd>
</dl> <h2>BUGS</h2>
<p>When the terminal dimensions change, its contents changes are not registered on the next <i>command</i> run. <b>--chgexit</b> will not trigger that turn and the counter of <b>--equexit</b> will not restart even if <i>command</i> output changes meanwhile. <b>--differences</b> highlighting is reset.</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
