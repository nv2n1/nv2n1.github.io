---

title: "yaws(1)"
name: "yaws"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaws/"
description: "yaws – yet another webserver"
---

<p>yaws – yet another webserver</p> <h2>SYNOPSIS</h2>
<pre><code>yaws [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Yaws is fast lightweight webserver. It can run as daemon or in interactive mode where it is possible to directly interact with the webserver. Yaws is particularly good at generating dynamic content. See the user docs for more information on that topic.</p>
 <h2>DAEMON/SERVER options</h2>
<dl> 
<dt><b>-i | --interactive</b></dt> 
<dd>Interactive mode. This will start yaws in interactive mode with an erlang prompt. All error_logger messages will be written to the tty as well in this mode. Use this when developing yaws code.</dd> 
<dt><b>-w | --winteractive</b></dt> 
<dd>Cygwin inteactive mode (werl)</dd> 
<dt><b>-D | --daemon</b></dt> 
<dd>Daemon mode. This will start yaws as a daemon.</dd> 
<dt><b>--heart</b></dt> 
<dd>This will cause the yaws system to be automatically restarted in case it should crash. This switch also requires the <i>--daemon</i> switch to be present.</dd> 
<dt><b>--heart-restart=C,T</b></dt> 
<dd>This controls the number of restarts in a given time period that heart tolerates before refusing to restart Yaws. By default, heart allows up to 5 restarts within a 60 second period before refusing to restart Yaws again. This option allows up to <i>C</i> restarts in <i>T</i> seconds instead. To allow infinite restarts, set both <i>C</i> and <i>T</i> to 0. This switch automatically enables the <i>--heart</i> switch.</dd> 
<dt><b>--debug</b></dt> 
<dd>Debug mode. This will produce some auxiliary error output for some error conditions. It will also start the otp sasl lib for additional error printouts.</dd> 
<dt><b>--nodebug</b></dt> 
<dd>Non-debug mode. This is useful for running interactively via the -i option but without incurring the performance penalties of debug mode.  </dd> 
<dt><b>--conf file</b></dt> 
<dd>Use a different configuration file than the default. If the configuration parameter <i>config</i> is set, yaws use it as default configuration file. Else, The default configuration file when running as root is /etc/yaws/yaws.conf. When running as a non priviliged user, yaws will search for its configuration file in the following order. First in $HOME/yaws.conf, then in ./yaws.conf and finally in /etc/yaws/yaws.conf.</dd> 
<dt><b>--runmod module</b></dt> 
<dd>Tells yaws to call <i>module:start/0</i> at startup. This makes it possible to startup user specific applications together with yaws.  </dd> 
<dt><b>--pa path</b></dt> 
<dd>Add path to the yaws system search path  </dd> 
<dt><b>--tracetraf</b></dt> 
<dd>Traffic trace mode. All traffic will be written to a trace file called trace.traffic in the log directory.  </dd> 
<dt><b>--tracehttp</b></dt> 
<dd>HTTP trace mode. All HTTP messages will be written to a trace file called trace.http in the log directory.  </dd> 
<dt><b>--traceout</b></dt> 
<dd>When yaws is put into trace mode using either --tracetraf or --tracehttp, traces are written to files. If we provide the --traceout flag, the trace will also be written to stdout.  </dd> 
<dt><b>--trace</b></dt> 
<dd>Sames as --tracetraf --traceout. I.e. trace everything and write to stdout.  </dd> 
<dt><b>--mnesiadir dir</b></dt> 
<dd>Start Mnesia in directory &lt;dir&gt;  </dd> 
<dt><b>--sname xxx</b></dt> 
<dd>Start yaws as a distributed erlang node with name &lt;xxx&gt; using the unqualified hostname as nodename postfix  </dd> 
<dt><b>--disable-kpoll</b></dt> 
<dd>By default, yaws starts erlang with <i>+K true</i>. This flag reverses that.  </dd> 
<dt><b>--name xxx</b></dt> 
<dd>Start yaws as a distributed erlang node with name &lt;xxx&gt; using the fully qualified hostname as nodename postfix  </dd> 
<dt><b>--proto_dist Mod</b></dt> 
<dd>Use module Mod for erlang distribution. This is typically only used when we want to run erlang distribution over SSL.  </dd> 
<dt><b>--erlarg STRING</b></dt> 
<dd>Pass STRING as an additional argument to the &quot;erl&quot; program. If STRING comprises multiple words, you must quote it so that your shell passes it to yaws as a single argument. If STRING contains any single quote characters, you must quote each of them as well. For example, to pass the option <i>-env NAME O'Keeffe</i> to &quot;erl&quot; from a Bourne-compatible shell:</dd>
</dl>

<pre>--erlarg &quot;-env NAME O\'Keeffe&quot;
</pre>
<dl> 
<dt><b>--id ID</b></dt> 
<dd>This flag sets the id. If we're starting a daemon (or an interactive system) it gives the Yaws server the identity ID. This means that the server will write all internal files into the directory $HOME/.yaws/yaws/ID. <p>Yaws also creates a file called $HOME/.yaws/yaws/ID/CTL which contains the portnumber the daemon is listening on for control request by the control command such as &quot;yaws --hup&quot; etc.</p> <p>If we're invoking a control command which should perform some control function on the daemon, we may have to give the --id flag also to the control command. If we don't do this the control command may interact with the wrong daemon due to finding the wrong &quot;ctl&quot; file.</p> <p>The daemon may also optionally specify the &quot;id&quot; in the yaws.conf configuration file.</p>  </dd> 
<dt><b>--umask MASK</b></dt> 
<dd>Set the umask for the daemon to MASK.  </dd> 
<dt><b>--encoding latin|unicode</b></dt> 
<dd>Set the config file encoding (default: latin1).  </dd>
</dl> <h2>CONTROL OPTIONS</h2>
<p>The following list of options are are used to control the daemon from the &quot;outside&quot; while it is running.</p>

<dl> 
<dt><b>--hup [--id ID]</b></dt> 
<dd>HUP the daemon. This forces the daemon to reread the configuration file. It also makes the daemon empty all its internal content caches. Hence when updating the doc root, HUPing the daemon is the fastest way to see the content updates.</dd> 
<dt><b>--stop [--id id]</b></dt> 
<dd>Stop the daemon (called id)</dd> 
<dt><b>--ls </b></dt> 
<dd>Lists current ids and status of all yaws servers on localhost. In practice this amounts to a listdir in $HOME/.yaws/yaws - and check whether the different systems who has created files there are alive.</dd> 
<dt><b>--status [--id id]</b></dt> 
<dd>Query a running yaws daemon for its status, and print it.</dd> 
<dt><b>--stats [--id id]</b></dt> 
<dd>Query a running yaws daemon for its statistics, and print it.</dd> 
<dt><b>--running-config [--id id]</b></dt> 
<dd>Query a running yaws daemon for its current configuration, and print it. This can be useful when attempting to figure out how to set config in embedded mode. Configure yaws to you liking in non-embedded mode, run this command and use the output to populate the embedded mode records.</dd> 
<dt><b>--load Modules [--id id]</b></dt> 
<dd>Try to (re)load erlang modules into a running daemon. This is useful after modifying appmods or modules used by scripts.  </dd> 
<dt><b>--debug-dump [--id id]</b></dt> 
<dd>Produce a debug dump on stdout. In particular this code lists what we refer to as suspicious processes. I.e. processes that might be hanging or processes that are &quot;large&quot; - hardcoded to 40k words.  </dd> 
<dt><b>--ctltrace [--id ID] http | traffic | off</b></dt> 
<dd>Control the trace capabilities of a running yaws daemon. If the http or traffic option is given, the daemon will write a log for debug purposes into the logdir.  </dd> 
<dt><b>--wait-started[=T] [--id ID] </b></dt> 
<dd>Waits at most 30 seconds for the server to start. Exits with 0 if server is running, 1 otherwise. Typically useful in test scripts. The default 30 seconds can be modified by appending <i>=T</i> to the option, where <i>T</i> is the desired number of seconds to wait for the server to start.  </dd>
</dl> <h2>MISC OPTIONS</h2>
<dl> 
<dt><b>--check YawsFile [IncDirs ....]</b></dt> 
<dd>Test compile a `.yaws' file. Useful in Makefiles when we want to ensure that all .yaws files are syntactically correct</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Is used to determine where we write the temporary files. By default all tmp files end up in $HOME/.yaws. This includes the JIT files that are the result of processed .yaws files and also the so called control file that is used by the daemon to write the port number to which it is listening for control commands such as &quot;yaws --status&quot; <p>Thus HOME is the handle we use in the control commands to find the control file so that we know where to connect to.</p>  </dd> 
<dt><b>YAWSHOME</b></dt> 
<dd>Can be used to override the HOME variable. This is useful when we for example are running yaws under port binding programs such as authpriv. <p>It's useful by distros that don't want Yaws to write any files ever in the HOME directory of root.</p>    </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Claes Wikstrom</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-yaws-conf/">yaws.conf</a></b>(5) <b><a href="/docs/linux/man/1-erl/">erl</a></b>(1)</p>
