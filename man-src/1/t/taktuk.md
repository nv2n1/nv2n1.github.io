---
title: "taktuk(1)"
name: "taktuk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-taktuk/"
description: "TakTuk – a tool for large scale remote execution deployment"
---

<p>TakTuk – a tool for large scale remote execution deployment</p> <h2>SYNOPSIS</h2>
<pre><code>taktuk [-behinsvzMP] [-c connector] [-d limit] [-f filename] [-g duration] [-l login] [-m hostname [-[ args ... -]]] [-o stream=template] [-t timeout] [-u limit] [-w size] [-B parameter=expression] [-C separators] [-E character] [-F filename] [-G hostname [-[ args ... -]]] [-L hostname] [-I interpreter] [-O separators] [-R stream=filename] [-S files] [-T command] [-V path ] [-W scheme] [commands ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>TakTuk</b> is a tool for broadcasting the remote execution of one ore more commands to a set of one or more distant machines. <b>TakTuk</b> combines local parallelization (using concurrent deployment processes) and work distribution (using an adaptive work-stealing algorithm) to achieve both <b>scalability</b> and <b>efficiency</b>.</p>
<p><b>TakTuk</b> is especially suited to interactive tasks involving several distant machines and parallel remote executions. This is the case of clusters administration and parallel program debugging.</p>
<p><b>TakTuk</b> also provides a basic communication layer to programs it executes. This communication layer uses the communication infrastructure set up by <b>TakTuk</b> during its deployment. It is available both for the Perl and the C langages and is described in TakTuk(3) and taktukcomm(3) respectively.</p> <h2>OPTIONS</h2>
<p>Caution, in <b>TakTuk</b> options are parsed in the order given on the command line. This means that <b>TakTuk</b> is not POSIX compliant regarding options order. This is important as some of the options change the behavior of following ones (and only these ones - e.g. <b>-l</b> applies to following <b>-m</b> options). The defaults settings of <b>TakTuk</b> can be obtained by using the &quot;--print-defaults&quot; option. The following options are given by category in alphabetical order.</p> <h2>DEPLOYMENT OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
 
<dt><b>--begin-group</b></dt> 
<dd>begins a new deployment group. A deployment group acts both as a context for most options (options set within a group have no effect outside the group) and as an isolation for deployment tasks scheduling (deployment tasks within a group cannot be stolen by nodes deployed in other groups).</dd> 
<dt><b>-c</b> connector</dt> 
 
<dt><b>--connector</b> connector</dt> 
<dd>defines the connector command used to contact the following remote machines.</dd> 
<dt><b>-d</b> limit</dt> 
 
<dt><b>--dynamic</b> limit</dt> 
<dd>turns dynamic mode (work stealing) on or off for the deployment of all the following remote machines specifications. If &quot;limit&quot; is positive or null, <b>TakTuk</b> uses the dynamic mode with its value as a maximal arity (0 = no maximal arity). A negative value for &quot;limit&quot; turns dynamic mode off. <b>Warning</b>, currently it is a bad idea to use several -d options with positive values on the same command line.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--end-group</b></dt> 
<dd>ends a deployment group.</dd> 
<dt><b>-f</b> filename</dt> 
 
<dt><b>--machines-file</b> filename</dt> 
<dd>&quot;filename&quot; is the name of a file that contains remote machines names (equivalent to several &quot;-m&quot; options). In each line of this file, the first word is considered as a machine name and the remaining as comments.</dd> 
<dt><b>-l</b> login</dt> 
 
<dt><b>--login</b> login</dt> 
<dd>sets the login name for the following hosts. This assumes that the connector command accepts &quot;-l&quot; option (this is the case for ssh, the default).</dd> 
<dt><b>-m</b> hostname</dt> 
 
<dt><b>--machine</b> hostname</dt> 
<dd>&quot;hostname&quot; is the name of a remote machine on which <b>TakTuk</b> has to be deployed. &quot;hostname&quot; might contain list of values specified inside brackets and exclusion lists (see &quot;HOSTNAMES SPECIFICATION&quot;). In such case, the depolyment will be performed on all the matching hosts. This option can be followed by any number of arguments enclosed between &quot;-[&quot; and &quot;-]&quot; which will be transmitted as arguments of the remote <b>TakTuk</b> that will execute on all the target hosts.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--self-propagate</b></dt> 
<dd>propagates the <b>TakTuk</b> executable through the following connectors and thus eliminates the need for a <b>TakTuk</b> installation on remote machines.</dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--dont-self-propagate</b></dt> 
<dd>cancels a preceding <b>-s</b> option.</dd> 
<dt><b>-F</b> filename</dt> 
 
<dt><b>--args-file</b> filename</dt> 
<dd>&quot;filename&quot; is the name of a file that contains additional options for <b>TakTuk</b>. The parsing of the file is done when encountering this option.</dd> 
<dt><b>-G</b> hostname</dt> 
 
<dt><b>--gateway</b> hostname</dt> 
<dd>same as <b>-m</b> hostname, except that the deployed node(s) are considered as forward-only nodes: they will not be numbered and will not be targeted by subsequent diffusion commands. As an exception, execution of <b>TakTuk</b> commands on those nodes is still possible by giving them as deployment arguments of the <b>-G</b> option.</dd> 
<dt><b>-I</b> command</dt> 
 
<dt><b>--perl-interpreter</b> command</dt> 
<dd>&quot;command&quot; is the name of the command to use as a Perl interpreter when auto propagating or when using the &quot;taktuk_perl&quot; command.</dd> 
<dt><b>-L</b> hostname</dt> 
 
<dt><b>--localhost</b> hostname</dt> 
<dd>changes the name of localhost as viewed by <b>TakTuk</b>.</dd> 
<dt><b>-S</b> files</dt> 
 
<dt><b>--send-files</b> files</dt> 
<dd>gives to <b>TakTuk</b> a list of files to be sent upon successful remote connection. Use with caution as it will slow down deployment (the files are transferred before the end of the deployment). The intended use is NOT to transfer application data files (rather use the &quot;put&quot; command to transfer such files). This option should be used to transfer files that are necessary to perform further connections from the remote node. &quot;files&quot; is a comma separated list of pairs &quot;local_file:remote_file&quot;. Regarding the transfer itself, it behaves as the &quot;put&quot; command.</dd> 
<dt><b>-T</b> command</dt> 
 
<dt><b>--taktuk-command</b> command</dt> 
<dd>&quot;command&quot; is the name of the <b>TakTuk</b> command (default is $0, the name used to launch <b>TakTuk</b>). This is the command used once connected to initiate the remote <b>TakTuk</b> engine. Note that the effect of this switch is void when using the &quot;-s&quot; option.</dd> 
<dt><b>-V</b> list</dt> 
 
<dt><b>--path-value</b> list</dt> 
<dd>set the PATH environment variable to the given list (as usual, a colon separated directories list) on remote hosts to which <b>TakTuk</b> connects. This is performed very early and is taken into account even for &quot;taktuk&quot; or &quot;perl&quot; invocations at connection time.</dd>
</dl> <h2>COMMAND LINE PARSING OPTIONS</h2>
<dl> 
<dt><b>-C</b> separators set</dt> 
 
<dt><b>--command-separator</b> separators set</dt> 
<dd>replaces the default set of characters that separates successive <b>TakTuk</b> commands.</dd> 
<dt><b>-E</b> character</dt> 
 
<dt><b>--escape-character</b> character</dt> 
<dd>defines an escape character that can be used to protect any following character from <b>TakTuk</b> interpretation. This protection applies nearly to the whole <b>TakTuk</b> command line.</dd> 
<dt><b>-O</b> separators set</dt> 
 
<dt><b>--option-separator</b> separators set</dt> 
<dd>replaces the default set of characters that separates successive words when reading options and commands from a file (using the &quot;-F&quot; switch).</dd>
</dl> <h2>I/O OPTIONS</h2>
<dl> 
<dt><b>-o</b> stream=template</dt> 
 
<dt><b>--output-template</b> stream=template</dt> 
<dd>sets an output template specification for one of output streams designed by the given name. When giving only a stream name (without template) this disables the stream. Available streams include :</dd>
</dl> <dl> 
<dt>&quot;connector&quot; (errors from the connector command)</dt> 
<dd>this stream contains in $line information outputed to stderr by a connector command. Relevant fields include $host, $peer and others listed below.</dd> 
<dt>&quot;error&quot;, &quot;output&quot; (error and output of remotely executed commands)</dt> 
<dd>these streams contain in $line information outputed by executed command to stdout or stderr (respectively). Relevant fields include $host, $command, $pid and others listed below.</dd> 
<dt>&quot;info&quot; (general information such as help summary or version)</dt> 
<dd>this stream contains in $line information outputed by taktuk in response to commands such as &quot;help&quot; or &quot;version&quot;.</dd> 
<dt>&quot;message&quot; (messages from running processes)</dt> 
<dd>each output of this stream contains in $line a message sent with target &quot;output&quot; (through <b>TakTuk</b> out-of-band communications facilities) by some processus started using <b>TakTuk</b> commands. Relevant fields for this stream include $from and $to and others listed below.</dd> 
<dt>&quot;state&quot; (internal state of TakTuk instance)</dt> 
<dd>this stream contains in $line the state change code matching some <b>TakTuk</b> events. Codes are the following:  <pre>  0 - TakTuk is ready
  1 - TakTuk is numbered
  2 - TakTuk terminated
  3 - connection failed
  4 - connection initialized
  5 - connection lost
  6 - command started
  7 - command failed
  8 - command terminated
  9 - numbering update failed
 10 - pipe input started
 11 - pipe input failed
 12 - pipe input terminated
 13 - file reception started
 14 - file reception failed
 15 - file reception terminated
 16 - file send failed
 17 - Invalid target
 18 - No target
 19 - Message delivered
 20 - Invalid destination
 21 - Destination not available anymore
 22 - Wait complete
 23 - Wait reduce complete
    </pre> <p>The function event_msg($) can be used in the template to translate this code into a string that describes the event. Relevant fields include $host, $position, $rank, $count and others listed below.</p> </dd> 
<dt>&quot;status&quot; (commands exit status)</dt> 
<dd>this stream contains in $line the return code of executed commands. Relevant fields include $host, $pid and others listed below.</dd> 
<dt>&quot;taktuk&quot; (internal messages, warnings and errors)</dt> 
<dd>this stream contains in $line error, warning and debug messages outputed by <b>TakTuk</b> itself. Relevant fields include $line_number, $package and others listed below.</dd>
</dl> <p>a template is a Perl expression that should evaluate to the string eventually displayed. Within a specification, some variables might be used depending on the concerned stream:</p>
<dl> 
<dt>$command (not for &quot;taktuk&quot; nor &quot;info&quot;)</dt> 
<dd>the command line execution that generated output.</dd> 
<dt>$count</dt> 
<dd>the total number of <b>TakTuk</b> instances.</dd> 
<dt>$eol</dt> 
<dd>an empty string or a newline depending on what character ended command output.</dd> 
<dt>$filename (&quot;taktuk&quot; only)</dt> 
<dd>the file in which a <b>TakTuk</b> diagnostic function has been called.</dd> 
<dt>$from (&quot;message&quot; only)</dt> 
<dd>the logical number of the <b>TakTuk</b> instance from which the message has been sent.</dd> 
<dt>$host</dt> 
<dd>the name of the host executing the current <b>TakTuk</b> instance</dd> 
<dt>$init_date (&quot;connector&quot; and &quot;state&quot; only)</dt> 
<dd>the time in seconds since Jan. 1, 1970 at which the remote <b>TakTuk</b> instance completed its initialization (including ssh connection time and self propagation if any).</dd> 
<dt>$level (&quot;taktuk&quot; only)</dt> 
<dd>the level of the diagnostic function called.</dd> 
<dt>$level_name (&quot;taktuk&quot; only)</dt> 
<dd>the name associated with the level of the diagnostic function called.</dd> 
<dt>$line</dt> 
<dd>the raw data outputed by a command or passed to a diagnostic function, any trailing newline removed (see $eol).</dd> 
<dt>$line_number (&quot;taktuk&quot; only)</dt> 
<dd>the line number at which a <b>TakTuk</b> diagnostic function has been called.</dd> 
<dt>$package (&quot;taktuk&quot; only)</dt> 
<dd>the package in which a <b>TakTuk</b> diagnostic function has been called.</dd> 
<dt>$peer (&quot;connector&quot; and &quot;state&quot; only)</dt> 
<dd>the remote machine for which a connector command outputed information.</dd> 
<dt>$peer_position (&quot;connector&quot; and &quot;state&quot; only)</dt> 
<dd>position on the command line of the remote host. This position is expressed as a path in the hierarchy of hosts expressed on the command line (dot separated position number at each level of imbrication).</dd> 
<dt>$peers_given (&quot;state&quot; only)</dt> 
<dd>a space separated list of remote nodes that has been given to the remote peer for deployment (whatever their deployment state). Each remote node is specified as a colon separated couple made of its hostname and its position on the command line. This variable has only a meaningful value when the event outputed to the stream &quot;state&quot; is a connection loss (event number 5).</dd> 
<dt>$pid (not for &quot;taktuk&quot; nor &quot;info&quot;)</dt> 
<dd>the pid of the command line executed (that produced output).</dd> 
<dt>$position</dt> 
<dd>position on the command line of the current host. This position is expressed as a path in the hierarchy of hosts expressed on the command line (dot separated position number at each level of imbrication).</dd> 
<dt>$rank</dt> 
<dd>the logical number of <b>TakTuk</b> instance in which output is collected.</dd> 
<dt>$reply_date (&quot;connector&quot; and &quot;state&quot; only)</dt> 
<dd>the time in seconds since Jan. 1, 1970 at which the connector command replied to the local <b>TakTuk</b> instance (note that this does not include the initialization exange occurring before the remote <b>TakTuk</b> is considered as functional).</dd> 
<dt>$start_date (&quot;output&quot;, &quot;error&quot;, &quot;connector&quot; and &quot;status&quot;)</dt> 
<dd>the time in seconds since Jan. 1, 1970 at which the command started (taken just after the call to <b>fork()</b>).</dd> 
<dt>$init_date (&quot;connector&quot; and &quot;state&quot; only)</dt> 
<dd>the time in seconds since Jan. 1, 1970 at which the remote <b>TakTuk</b> completed its initialization.</dd> 
<dt>$stop_date (&quot;connector&quot; and &quot;status&quot; only)</dt> 
<dd>the time in seconds since Jan. 1, 1970 at which the command terminated (after the closing of its stdout).</dd> 
<dt>$to (&quot;message&quot; only)</dt> 
<dd>the logical number (or set of such numbers) of the <b>TakTuk</b> instance to which the message has been sent.</dd> 
<dt>$type</dt> 
<dd>the name of the output stream (connector, error, output, ...).</dd> 
<dt>$user_scalar</dt> 
<dd>a scalar, global to the package, initially initialized to undef, that the user is free to use for any purpose.</dd>
</dl> <p>at the end of the day, the specification is evaluated for each line of the concerned stream and the result printed on the root node. Note that the newline has to be added explicitly as &quot;\n&quot; in the template if needed.</p>
<p>WARNING: take care of your specification, if the Perl syntax is not correct lots of awfull compilation error messages will be displayed and <b>TakTuk</b> execution will fail.</p> <dl> 
<dt><b>-R</b> stream=filename</dt> 
 
<dt><b>--output-redirect</b> stream=filename</dt> 
<dd>redirect a given stream output to a given file (located at the root node). Notice that the given filename comply with Perl open syntax: for instance, one might redirect to a file descriptor X using the name &quot;&gt;&amp;=X&quot;. See &quot;-o&quot; option for more details about streams output.</dd>
</dl> <h2>PERFORMANCE TUNING OPTIONS</h2>
<dl> 
<dt><b>-B</b> parameter=expression</dt> 
 
<dt><b>--worksteal-behavior</b> parameter=expression</dt> 
<dd>caution: this feature should be considered as experimental and could be removed from future releases. Tunes finely the behavior of the work-stealing algorithm by setting some its parameters to Perl expressions. These Perl expressions can use the variables $last_given and $available which are respectively equal to the number of tasks given to a stealer last time it stole and to the total number of remaining deployment tasks. Available parameters are :</dd>
</dl> <dl> 
<dt>initial</dt> 
<dd>the number of tasks given to a remote <b>TakTuk</b> instance the first time it send a steal request to the local host.</dd> 
<dt>growth</dt> 
<dd>the number of tasks given to a remote <b>TakTuk</b> instance each time it performs a steal to the local host after the first time.</dd> 
<dt>limit</dt> 
<dd>an upper bound to the value resulting from the evaluation of &quot;growth&quot;.</dd>
</dl> 
<dl> 
<dt><b>-g</b> duration</dt> 
 
<dt><b>--time-granularity</b> duration</dt> 
<dd>sets to &quot;duration&quot; (in seconds) the maximal interval between timeouts checks (usually checks are made more often: at each message received a timeouts check is made).</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--no-numbering</b></dt> 
<dd>disables <b>TakTuk</b> logical numbering and the variables &quot;TAKTUK_COUNT&quot; and &quot;TAKTUK_RANK&quot; are not defined in executed commands. This has the advantage of removing the global synchronization occurring at the end of the deployment and making the deployment more efficient. <p>WARNING: use this option only before any remote node specification (&quot;-m&quot; or &quot;-f&quot;) otherwise you might get serious synchronization issues in <b>TakTuk</b>. Using <b>TakTuk</b> point-to-point communication along with this option will fail and produce <b>TakTuk</b> warnings.</p> </dd> 
<dt><b>-t</b> timeout</dt> 
 
<dt><b>--timeout</b> timeout</dt> 
<dd>sets the timeout (in seconds) for following connectors (0 = no timeout). Notice that this option override the timeout of the connector command (&quot;ssh&quot; for instance). When the delay expires, the connector command is simply killed.</dd> 
<dt><b>-u</b> limit</dt> 
 
<dt><b>--cache-limit</b> limit</dt> 
<dd>limits a number of memory bytes <b>TakTuk</b> might use as an internal write buffer. For most users, setting such a limit is a bad idea : in some rare situations it might result in a deadlock in <b>TakTuk</b> (caused by parallel blocking writes between an application and <b>TakTuk</b> itself). Setting this option to a negative value disables the limit (default). <p>Nevertheless, if you use <b>TakTuk</b> to transfer large files, because of I/O bandwidth disparities in various parts of a system, <b>TakTuk</b> memory use might grow too large and performance can be severely degraded when the system starts swapping. In such situations, limiting the size of the internal cache will keep <b>TakTuk</b> in main memory and preserve the performance.</p> </dd> 
<dt><b>-w</b> size</dt> 
 
<dt><b>--window</b> size</dt> 
<dd>sets initial window to the given size (= pipeline width).</dd> 
<dt><b>-W</b> scheme</dt> 
 
<dt><b>--window-adaptation</b> scheme</dt> 
<dd>sets the windows adaptation scheme to number (default is 0, 0: no adaptation, 1: implementation in progress).</dd>
</dl> <h2>MISCELLANEOUS OPTIONS</h2>
<dl> 
<dt><b>-M</b></dt> 
 
<dt><b>--my</b></dt> 
<dd>makes the next option local (not inherited). This means that the next option is set only for the local host and not propagated to children <b>TakTuk</b> instances. Has no effect if the next option is already a local one.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>prints a short description of <b>TakTuk</b> on the screen.</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--interactive</b></dt> 
<dd>forces <b>TakTuk</b> interactive mode even after some batch commands given on the command line.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>prints the <b>TakTuk</b> version.</dd> 
<dt><b>-P</b></dt> 
 
<dt><b>--print-defaults</b></dt> 
<dd>prints the defaults settings used by <b>TakTuk</b> (environment variables taken into account).</dd>
</dl> <h2>INTERNAL OPTIONS</h2>
<p>These option are not useful for most users. They are used either internally by <b>TakTuk</b> itself or for development purposes.</p>
<dl> 
<dt><b>-p</b> packagename</dt> 
 
<dt><b>--print-package</b> packagename</dt> 
<dd>prints the content of package &quot;packagename&quot; extracted from the taktuk code in execution.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--not-root</b></dt> 
<dd>current <b>TakTuk</b> instance is not the root node. This is an internal switch used by spawned <b>TakTuk</b> instances. This is usually not useful for most users.</dd> 
<dt><b>-D</b> scope=level</dt> 
 
<dt><b>--debug</b> scope=level</dt> 
<dd>sets debugging level (1..4) for &quot;scope&quot;. The &quot;scope&quot; might be a <b>TakTuk</b> package name or &quot;default&quot; and the lowest the level the more verbose the output.</dd>
</dl> <h2>COMMANDS</h2>
<p>After the options parsing, <b>TakTuk</b> expects some commands either on the remaining of the command line (batch mode) or on the standard input (interactive mode). These commands are actions to be performed by <b>TakTuk</b> using the logical network infrastructure set up during the deployment. By default, commands might be separated by ; or newlines. For all the commands, any non ambiguous prefix can be used instead of their full name. In interactive mode, <b>TakTuk</b> has support for &quot;readline&quot; (history, command line editing) if installed on your system.</p>
<p>When <b>TakTuk</b> commands accept arguments, they should be enclosed into matching delimiters (indicated by * below). In other words, * might be replaced either by any non alphanumeric character or by a pair of matching braces, brackets or parenthesis. These delimiters must be separated from their content (using the options separator). If the argument contains a closing delimiter preceded by a separator, then it is probably a good idea to escape it (see <b>-E</b> option) or to protect the whole arguments string if given on the command line.</p>
<p>Taktuk understands the following commands:</p>
<dl> 
<dt><b>[ set specification ]</b> command</dt> 
<dd>Sends the execution of command to all the peers belonging to the given set. For more details about the set specification, see section &quot;SET AND TARGETS SPECIFICATION&quot;.</dd> 
<dt><b>broadcast</b> command</dt> 
<dd>Broadcasts the execution of command on all the remote peers (not including the node initiating the broadcast).</dd> 
<dt><b>downcast</b> command</dt> 
<dd>Spreads the execution of command on all the children of the node initiating the downcast (not including itself).</dd> 
<dt><b>exec</b> parameters * command line *</dt> 
<dd>Executes the &quot;command line&quot; on the local machine. Inputs/outputs of the execution are multiplexed and forwarded to the <b>TakTuk</b> root. This command accepts optional parameters that enable the attachment of callbacks triggered by timeouts to the execution of the command. See section &quot;EXEC PARAMETERS&quot; for more details.</dd> 
<dt><b>get</b> * src * * dest *</dt> 
<dd>Copies (a) remote source(s) (present on the remote node(s)) to a destination on the node executing this command. The type of source and destination is quite similar to those accepted by the &quot;cp -r&quot; command (that is file or directories). This command also performs some kind of magic with its parameters: shell environment variables present in the source or destination names are replaced by their respective value on the remote and local nodes. In addition, the variables $host, $rank and $position of the remote node (which are the same as in <b>-o</b> option) can also be used in both names.</dd> 
<dt><b>help</b></dt> 
<dd>Prints a very concise <b>TakTuk</b> help.</dd> 
<dt><b>input</b> <b>[ target</b> target <b>]</b> * data *</dt> 
 
<dt><b>input</b> <b>[ target</b> target <b>]</b> <b>data</b> * data *</dt> 
<dd>Sends the given data as input to commands in execution on the local machine as specified by the given target. If no target is given, the data is sent to all commands. For more details about targets, see &quot;SET AND TARGETS SPECIFICATION&quot;</dd> 
<dt><b>input</b> <b>[ target</b> target <b>]</b> <b>close</b></dt> 
<dd>Closes the inputs descriptor of executing commands on the local machine as specified by the given target. If no target is given, the inputs of all commands are closed.</dd> 
<dt><b>input</b> <b>[ target</b> target <b>]</b> <b>file</b> * filename *</dt> 
<dd>Sends the content of a file (which must be local to the node executing the input file) as input to commands in execution on the local machine as specified by the given target. If no target is given, the data is sent to all commands. <p>WARNING: this command is not atomic. If you manage somehow to initiate a input file command from two different <b>TakTuk</b> instances, data will probably be interleaved. In this case you should synchronize the two instances. This is not required when spreading files only from the root node.</p> </dd> 
<dt><b>input</b> <b>[ target</b> target <b>]</b> <b>line</b> * data *</dt> 
<dd>Sends the given data with an additional newline as input to commands in execution on the local machine as specified by the given target. If no target is given, the data is sent to all commands.</dd> 
<dt><b>input</b> <b>[ target</b> target <b>]</b> <b>pipe</b> * filename *</dt> 
<dd>Treat the parameter as a file (which must be local to the node executing the input pipe) which behavior is the same as a pipe: data can arrive continuously. <b>TakTuk</b> add it as one of its input channels and send data as input to commands when available. If given, the target specifies to which command the data are to be sent, otherwise it is sent to all commands.</dd> 
<dt><b>kill</b> <b>[ target</b> target <b>]</b> &lt;signal&gt;</dt> 
<dd>Sends the given signal to local commands processes groups. If no signal is given, sends a TERM signal (signal 15). If given, the target specifies to which command the signal is to be sent, otherwise it is sent to all commands. For more details about targets, see &quot;SET AND TARGETS SPECIFICATION&quot;</dd> 
<dt><b>message</b> <b>[ target</b> target <b>]</b> * data *</dt> 
 
<dt><b>message</b> <b>[ target</b> target <b>]</b> <b>data</b> * data *</dt> 
<dd>Sends the given data as a message to commands in execution on the local machine as specified by the given target (see TakTuk(3) and taktukcomm(3) for more details about messages). If no target is given, the data is sent to the first command peforming a receive and not already targeted by another message. For more details about targets, see &quot;SET AND TARGETS SPECIFICATION&quot;</dd> 
<dt><b>message</b> <b>[ target</b> target <b>]</b> <b>file</b> * filename *</dt> 
<dd>Sends the content of a file (which must be local to the node executing the message file) as a message to commands in execution on the local machine as specified by the given target (see TakTuk(3) and taktukcomm(3) for more details about messages). If no target is given, the data is sent to the first command peforming a receive and not already targeted by another message. <p>WARNING: this command is not atomic. If you manage somehow to initiate a message file command from two different <b>TakTuk</b> instances, data will probably be interleaved. In this case you should synchronize the two instances. This is not required when spreading files only from the root node.</p> </dd> 
<dt><b>message</b> <b>[ target</b> target <b>]</b> <b>line</b> * data *</dt> 
<dd>Sends the given data with an additional newline as a message to commands in execution on the local machine as specified by the given target (see TakTuk(3) and taktukcomm(3) for more details about messages). If no target is given, the data is sent to the first command peforming a receive and not already targeted by another message.</dd> 
<dt><b>message</b> <b>[ target</b> target <b>]</b> <b>pipe</b> * data *</dt> 
<dd>Treat the parameter as a filename (which must be local to the node executing the input pipe) which behavior is the same as a pipe: data can arrive continuously. <b>TakTuk</b> add it as one of its input channels and send data as a message to commands when available (see TakTuk(3) and taktukcomm(3) for more details about messages). If given, the target specifies to which command the data are to be sent, otherwise it is sent to the first command peforming a receive and not already targeted by another message.</dd> 
<dt><b>network</b></dt> 
 
<dt><b>network state</b></dt> 
<dd>Prints the current <b>TakTuk</b> deployment tree. Numbers in parenthesis match the peer rank in the logical <b>TakTuk</b> numbering and the peer ready state. If the deployment is not complete, the printed tree will display &quot;connecting ...&quot; leaves.</dd> 
<dt><b>network cancel</b></dt> 
<dd>Cancels all ongoing connections. Consequently, this causes immediate starting of the possible numbering of <b>TakTuk</b> instances and the execution of <b>TakTuk</b> commands.</dd> 
<dt><b>network renumber</b></dt> 
<dd>Completely recomputes the logical numbering of <b>TakTuk</b> instances. This is especially useful when adding new nodes to the deployed network after initial numbering.</dd> 
<dt><b>network update</b></dt> 
<dd>Updates the logical numbering of <b>TakTuk</b> instances without changing already existing numbers. Does not always succeed as <b>TakTuk</b> uses a depth first scheme for numbering. Sends an event 9 in the stream 'state' for each node of the tree that cannot be updated while keeping <b>TakTuk</b> numbering scheme. This is especially useful when adding new nodes to the deployed network after initial numbering.</dd> 
<dt><b>option</b> name * value *</dt> 
 
<dt><b>option</b> * line *</dt> 
<dd>Either changes a single option which name is given (first form) or parses an additional options line (second form) on the node(s) executing this command. See <b>TakTuk</b> options for more details, name can be either short or long in the first form. <p>WARNING: new nodes added to <b>TakTuk</b> network using this command are not numbered. Further use of network renumbering or update is necessary to get <b>TakTuk</b> logical numbering.</p> </dd> 
<dt><b>put</b> * src * * dest *</dt> 
<dd>Copies a local source (present on the node executing this command) to a destination on all the remote nodes given as prefix of the command. The type of source and destination is quite similar to those accepted by the &quot;cp -r&quot; command (that is file or directories). This command also performs some kind of magic with its parameters: shell environment variables present in the source or destination names are replaced by their respective value on the local and remote nodes. In addition, the variables $host, $rank and $position of the local node (which are the same as in <b>-o</b> option) can also be used in both names.</dd> 
<dt><b>synchronize</b> command</dt> 
<dd>Forces the given command to wait for the completion of deployment, nodes numbering and previous commands before executing. This is useful for global commands like &quot;broadcast&quot; which does not wait for nodes numbering. In contrary, multicast commands (those that use a set specification as a prefix) wait for the nodes numbering and the completion of previous commands. If in doubt, always use &quot;synchronize&quot; before a &quot;broadcast&quot;, &quot;downcast&quot; or &quot;wait reduce&quot;.</dd> 
<dt><b>taktuk_perl</b> * arguments *</dt> 
<dd>Forks a perl interpreter on the local node just as if the command &quot;exec perl arguments&quot; has been used. The difference is that this interpreter is previously fetched with the &quot;taktuk&quot; package that contains point-to-point communication routines (&quot;TakTuk::send&quot; and &quot;TakTuk::recv&quot;, see taktukcomm(3)). WARNING: due to the limitations of the parser that analyses the arguments of this command, you have to give arguments (even if empty) and to use '--' if you give any option to the perl interpreter (and even if you give it only options).</dd> 
<dt><b>version</b></dt> 
<dd>prints <b>TakTuk</b> version.</dd> 
<dt><b>quit</b></dt> 
<dd>Quit the <b>TakTuk</b> engine and shut down the logical communication network established during the deployment.</dd> 
<dt><b>wait</b> <b>target</b> target</dt> 
<dd>Waits (suspends the execution of following commands) in the local <b>TakTuk</b> instance for the completion of some local process depending on the given target. This target might be any target specification except &quot;output&quot;. For more details about targets, see &quot;SET AND TARGETS SPECIFICATION&quot;.</dd> 
<dt><b>wait</b> <b>reduce</b> <b>target</b> target</dt> 
<dd>Can only be used in the root node. Waits (suspends the execution of following commands) for the completion of some processes in all the deployed <b>TakTuk</b> instances depending on the given target. This target might be any target specification except &quot;output&quot;. Notice that, contrary to simple &quot;wait&quot; commands, this command is synchronized the same way as &quot;broadcast&quot;. Thus, it should be explicitly synchronized if mixed with non broadcasted commands (otherwise it will be executed before them).</dd>
</dl> <h2>EXEC PARAMETERS</h2>
<p>The <b>TakTuk</b> command &quot;exec&quot; accepts optional parameters. These parameters are used to specify a target id for the command, or to attach actions triggered by timeouts to commands execution. An &quot;exec&quot; command accepts any number of parameters. These parameters are interpreted from left to right using the following syntax:</p>
<dl> 
<dt><b>target</b> value</dt> 
<dd>Attach the (numerical) value as the target id of the executed command. This target id will be used by any subsequent command that make use of targets (such as &quot;input&quot;, &quot;message&quot;, &quot;kill&quot; or &quot;wait&quot;). <p>Caution: this value overwrite any target id that could have been automatically assigned by TakTuk. Therefore, it is not recommended to mix the use of explicitly assigned target ids with the use of automatically assigned target ids.</p> </dd> 
<dt><b>timeout</b> value</dt> 
<dd>Creates a new timeout specification. At the end of the duration expressed by the given value, it will trigger its attached callbacks. If it has no attached callback, it will send a TERM signal to the command. If the command execution terminates before the end of the timeout duration, the timeout is canceled.</dd> 
<dt><b>kill</b> value</dt> 
<dd>Attach a callback to the last defined timeout. This callback send a signal, which number is the given value, to the timeouted command.</dd> 
<dt><b>action</b> command</dt> 
<dd>Attach a callback to the last defined timeout. This callback executes the given <b>TakTuk</b> command. If it executes some other command, it can use the environment variable &quot;TAKTUK_PID&quot; that contains the pid of the timeouted command. The given <b>TakTuk</b> command can be any valid <b>TakTuk</b> command (without command separator).</dd>
</dl>
<p>Notice that each timeout can have any number of attached callbacks. They will be processed in the order they are given as parameters.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>Variables that change TakTuk default behavior</b></dt> 
<dd>Some of <b>TakTuk</b> defaults settings can be changed on some host using environment variables. These settings are propagated as are other options. They are overridden by propagated settings and command line options. <p>To change some default setting use the variable <b>TAKTUK_NAME</b> where <b>NAME</b> is the name of the according long option in upper case and with dashes replaced by underscores. For option taking complex value (such as &quot;--debug&quot;) just add an underscore and the field you want to change in upper case at the end of the name. Using &quot;taktuk --print-defaults&quot; will give you examples of names used to change default settings. Note that defining in the environment a default setting not used by <b>TakTuk</b> has no effect.</p> <p>You can also change some <b>TakTuk</b> default settings locally without propagating the change in the deployment tree. To do this, use the variable <b>TAKTUK_MY_NAME</b> where name is defined as above. As before, these local settings are overridden by propagated settings and command line options.</p> </dd> 
<dt><b>Variables set by TakTuk in remotely executed commands</b></dt> 
<dd>Taktuk sets the following environment variables for all the commands it executes :</dd>
</dl> <dl> 
<dt>TAKTUK_CONTROL_READ, TAKTUK_CONTROL_WRITE</dt> 
<dd>File descriptors, used internally by <b>TakTuk</b>.</dd> 
<dt>TAKTUK_COUNT</dt> 
<dd>The total number of successfully deployed <b>TakTuk</b> instances</dd> 
<dt>TAKTUK_HOSTNAME</dt> 
<dd>Local node hostname as given to <b>TakTuk</b> (on the command line)</dd> 
<dt>TAKTUK_PIDS</dt> 
<dd>List of pids (separated by spaces) of commands executed by the local <b>TakTuk</b> instance.</dd> 
<dt>TAKTUK_TARGET</dt> 
<dd>Target number of the currently executing process (see &quot;SET AND TARGETS SPECIFICATION&quot; for more details).</dd> 
<dt>TAKTUK_POSITION</dt> 
<dd>Host position on the command line.</dd> 
<dt>TAKTUK_RANK</dt> 
<dd>The logical rank of the local instance.</dd> 
<dt>TAKTUK_FATHER</dt> 
<dd>The logical rank of the taktuk instance that spawned this one.</dd> 
<dt>TAKTUK_CHILD_MIN</dt> 
<dd>The logical rank of the lowest numbered descendent from the current taktuk instance (-1 if the local TakTuk instance has no children).</dd> 
<dt>TAKTUK_CHILD_MAX</dt> 
<dd>The logical rank of the highest numbered descendent from the current taktuk instance (-1 if the local TakTuk instance has no children).</dd>
</dl>  <h2>HOSTNAMES SPECIFICATION</h2>
<p>Hostnames given to <b>TakTuk</b> might be simple machine name or complex hosts lists specifications. In its general form, an hostname is made of an host set and an optional exclusion set separated by a slash. Each of those sets is a comma separated list of host templates. Each of these templates is made of constant part (characters outside brackets) and optional range parts (characters inside brackets). Each range part is a comma separated list of intervals or single values. Each interval is made of two single values separated by a dash. This is true for all hostnames given to <b>TakTuk</b> (both with <b>-m</b> or <b>-f</b> options).</p>
<p>In other words, the following expressions are valid host specifications: <br/> node1 <br/> node[19] <br/> node[1-3] <br/> node[1-3],otherhost/node2 <br/> node[1-3,5]part[a-b]/node[3-5]parta,node1partb</p>
<p>they respectively expand to: <br/> node1 <br/> node19 <br/> node1 node2 node3 <br/> node1 node3 otherhost <br/> node1parta node2parta node2partb node3partb node5partb</p>
<p>Notice that these list of values are not regular expressions (&quot;node[19]&quot; is &quot;node19&quot; and not &quot;node1, node2, ...., node9&quot;). Intervals are implemented using the perl magical auto increment feature, thus you can use alphanumeric values as interval bounds (see perl documentation, operator ++ for limitations of this auto increment).</p> <h2>SET AND TARGETS SPECIFICATION</h2>
<p>The <b>TakTuk</b> command line and the &quot;TakTuk::send&quot; routine accept a set specification as destination host(s). A set specification is made of interval specifications separated by slashes. An interval specification is either made of a single number, two numbers separated by a dash or a single number followed by a plus symbol (this last case match the interval that goes from the number to the highest numbered <b>TakTuk</b> destination). Of course the two numbers specifying an interval must be given in increasing order.</p>
<p>The remote peers included in a set specification are all the peer which logical number belong to at least one interval of the set. Here are some exemples of set specifications :</p>

<pre>    1
the peer numbered 1
    2-7
the peers numbered 2,3,4,5,6 and 7
    2-4/1/10
the peers numbered 1,2,3,4 an 10
    3+
the peers from 3 to the highest numbered
    5+/1
the peers from 5 to the highest numbered and the peer 1
</pre>
<p>The target number is a number assigned by <b>TakTuk</b> to all processes it executes (successfully started or not using &quot;exec&quot; or &quot;taktuk_perl&quot; commands). By default, this number starts from 0 and goes to the total number of processes that have been executed since TakTuk launch minus one. Target processes of a &quot;TakTuk::send&quot; or a <b>TakTuk</b> command can be expressed with the same syntax as in the case of sets.</p>
<p>Furthermore, <b>TakTuk</b> understands several special targets. The special target &quot;all&quot; targets all processes: this means that the command is applied to all executing local processes (message or input data are duplicated and sent to all of them), this is the default for the &quot;input&quot; and &quot;kill&quot; commands. The special target &quot;any&quot; targets the first eligible process. In the case of a message this is the first process that issues a &quot;TakTuk::recv&quot; and that is not already the target of another message, this is the default for the &quot;message&quot; command. Finally, the special target &quot;output&quot; targets the output stream &quot;message&quot; rather than a process.</p> <h2>EXAMPLES</h2>
<p>The following examples illustrate the basic use of <b>TakTuk</b> on a few machines and the use of developer options. Notice that <b>TakTuk</b> is designed to scale to much more peers than the number involved in these examples.</p> <h3>Basic usage</h3>
<dl> 
<dt><b>simple deployment</b></dt> 
<dd>the simplest way to use <b>TakTuk</b> is to make it selfpropagate with option &quot;-s&quot;. In this case, the basic remote execution of &quot;hostname&quot; on the host &quot;toto.nowhere.com&quot; can be written :  <pre>    taktuk -s -m toto.nowhere.com broadcast exec [ hostname ]
    </pre> <p>In this example, &quot;-s&quot; asks <b>TakTuk</b> to propagate its own code on remote hosts. It can be removed by installing the &quot;taktuk&quot; executable on &quot;toto.nowhere.com&quot;. By the following we will assume that <b>TakTuk</b> is installed on all the remote hosts.</p> <p>The &quot;-m toto.nowhere.com&quot; describe the set of remote hosts to be contacted by <b>TakTuk</b> and &quot;broadcast exec [ hostname ]&quot; is a command that will be executed by the <b>TakTuk</b> interpreter.</p> <p>This example can be written in many other ways. In interactive mode, the same execution might become:</p>  <pre>    taktuk -m toto.nowhere.com
    </pre> <p>here <b>TakTuk</b> is blocked waiting for commands from stdin. Thus, we just have to type:</p>  <pre>    broadcast exec { hostname }
    Ctrl-D
    </pre> <p>here you can notice that parameters to the &quot;exec&quot; <b>TakTuk</b> command (as all commands parameters) can be enclosed in any reasonable pair of delimiters. We might also write the list of hosts involved in the command in a file &quot;machine&quot; that contains:</p>  <pre>    toto.nowhere.com
    </pre> <p>and the <b>TakTuk</b> command becomes:</p>  <pre>    taktuk -f machine broadcast exec - hostname -
    </pre> <p>We could also use another file &quot;options&quot; that contains:</p>  <pre>    -f machine
    </pre> <p>and use it as the options line given to <b>TakTuk</b>:</p>  <pre>    taktuk -F options broadcast exec \( hostname \)
    </pre> <p>Finally, everything could be stored in a last file &quot;command_line&quot; that contains:</p>  <pre>    -f machine broadcast exec = hostname =
    </pre> <p>and the following command achieve the same result:</p>  <pre>    taktuk -F command_line
    </pre> <p>All of these variants have the same effect: they execute &quot;hostname&quot; on &quot;toto.nowhere.com&quot; and the output of the program is forwarded to the localhost. In this case:</p>  <pre>    toto.nowhere.com: hostname: somepid: output &gt; toto.nowhere.com
    </pre> </dd> 
<dt><b>parameters braces</b></dt> 
<dd>notice that braces for command parameters must be separated from their content. Thus, they can contain other braces as long as no single closing brace is part of the content:  <pre>    taktuk -m localhost broadcast exec [ 'if [ $RANDOM -gt 10000 ];then echo greater;else echo lower;fi' ]
    </pre> <p>In this example, quotes are necessary to prevent the shell from interpreting the &quot;$&quot; and &quot;;&quot; characters and to prevent the closing brace for &quot;if&quot; toe be considered as closing the &quot;exec&quot; command. In this case the variable will be interpolated only on remote hosts. This same example can also be expressed using shortcuts and intercative mode:</p>  <pre>    taktuk -m localhost -E%
    </pre> <p>then type:</p>  <pre>    b e [ if [ $RANDOM -gt 10000 %];then echo greater;else echo lower;fi ]
    Ctrl-D
    </pre> <p>Notice the closing bracket used in the test that should not be interpreted as the closing bracket for &quot;exec&quot; arguments. In such case, a simpler solution is probably to use another kind of braces</p>  <pre>    taktuk -m localhost
    </pre> <p>and then: <br/> b e { if [ $RANDOM -gt 10000 ];then echo greater;else echo lower;fi } <br/> Ctrl-D</p> <p>Usually, if you want to be safe, you can quote all commands parameters. Nevertheless, notice that parameters should not be quoted in interactive mode as input lines are not interpreted by the shell.</p> </dd> 
<dt><b>exec parameters</b></dt> 
<dd>commands executed by <b>TakTuk</b> can be timeouted using &quot;exec&quot; parameters. For instance if you want to execute some command and send it a TERM signal after two seconds, just type:  <pre>    taktuk -m localhost broadcast exec timeout 2 [ sleep 10 ]
    </pre> <p>the callback executed when a timeout occurs can also be something else than a TERM signal. This can be another signal (KILL for instance):</p>  <pre>    taktuk -m localhost broadcast exec timeout 2 kill 9 [ sleep 10 ]
    </pre> <p>or any valid <b>TakTuk</b> command:</p>  <pre>    taktuk -m localhost broadcast exec timeout 2 action broadcast exec [ echo hello ] [ sleep 10 ]
    </pre> <p>or even several timeouts and several callbacks:</p>  <pre>    taktuk -m localhost b e t 2 a e [ echo hello ] k 30 t 10 k 9 [ sleep 5 ]
    </pre> <p>in this last example, the command &quot;sleep 5&quot; is executed by <b>TakTuk</b>. After 2 seconds, the first timeout will be triggered, it will execute the command &quot;echo hello&quot; and send a USR1 signal to the first command (&quot;sleep 5&quot;). The second timeout is set to 10 seconds. Thus, it will never occur as the &quot;sleep 5&quot; command will be terminated before its expiration.</p> </dd> 
<dt><b>topology</b></dt> 
<dd>Usually, <b>TakTuk</b> deploys itself using a relatively flat tree because its default window size is quite large (10 simultaneous ongoing connections). Using a smaller window size will result in a deeper tree although it also depends on the local load of the deployment nodes. You can use the <b>TakTuk</b> &quot;network state&quot; command to print the tree constructed by <b>TakTuk</b>. <p>Notice that it is usually a bad idea to use a too large window as it results in too much local load and bad distribution of work (something like 10 is often sufficient).</p> <p>You can also force <b>TakTuk</b> to use more specific topologies. For instance, to execute &quot;echo $$&quot; using a flat-tree as deployment topology, just disable work-stealing in <b>TakTuk</b>:</p>  <pre>    taktuk -d -1 -m host1 -m host2 -m host3 broadcast exec [ 'echo $$' ]
    </pre> <p>and to use a chain-like topology, either encode the topology in arguments structure:</p>  <pre>    taktuk -m host1 -[ -m host2 -[ -m host3 -] -] broadcast exec [ 'echo $$' ]
    </pre> <p>or limits the arity of the dynamic tree to 1:</p>  <pre>    taktuk -d 1 -m host1 -m host2 -m host3 broadcast exec [ 'echo $$' ]
    </pre> <p>Finally, the default will use a dynamically constructed topology:</p>  <pre>    taktuk -d 0 -m host1 -m host2 -m host3 broadcast exec [ 'echo $$' ]
    </pre> </dd> 
<dt><b>lightweight grid deployment</b></dt> 
<dd>On a lightweight grid, because of locality issues (ldap cache, network topology, ...) it seems interesting to separate the deployment of each subcluster. To do this, it is possible to enclose the nodes of each cluster into a separate deployment group:  <pre>    taktuk -b -m node1.cluster1 -m node2.cluster1 -m node3.cluster1 -m node4.cluster1 -e -b -m node1.cluster2 -m node2.cluster2 -m node3.cluster2 -m node4.cluster2 -e broadcast exec [ hostname ]
    </pre> <p>This command has the effect of deploying <b>TakTuk</b> on two clusters (cluster 1 and 2) made of four nodes (node 1 to 4), preventing deployed nodes from one cluster to be used to deploy nodes from the other cluster. Finally, once the deployment is complete, it executes the command &quot;hostname&quot; on all these nodes.</p> </dd> 
<dt><b>executing a distinct command on each host</b></dt> 
<dd>each distinct host can be given its own command using arguments:  <pre>    ./taktuk -m host1 -[ exec [ hostname ] -] -m host2 -[ exec [ id ] -] -m host3 -[ exec [ 'echo $TAKTUK_RANK; ls' ] -] quit
    </pre> <p>but this could also be given using set specification (in this case logical number are used for hosts):</p>  <pre>    ./taktuk -m host1 -m host3 -m host8 1 exec [ hostname ], 2 exec [ id ], 3 exec [ 'echo $TAKTUK_RANK; ls' ]
    </pre> <p>or in interactive mode:</p>  <pre>    ./taktuk -m host1 -m host3 -m host8
    1 exec [ hostname ]
    2 exec [ id ]
    3 exec [ echo $TAKTUK_RANK; ls ]
    Ctrl-D
    </pre> <p>Nevertheless keep in mind that in general these logical numbers do not match the position of hosts on the command line.</p> </dd> 
<dt><b>script diffusion</b></dt> 
<dd>spreading and executing a perl script named &quot;essai.pl&quot; on three hosts, knowing that &quot;taktuk&quot; and &quot;essai.pl&quot; are only present on the root node is straightforward with <b>TakTuk</b>:  <pre>    taktuk -s -m host1 -m host2 -m host3
    broadcast exec [ perl -- - ]
    broadcast input file [ essai.pl ]
    broadcast input close
    Ctrl-D
    </pre> </dd> 
<dt><b>files diffusion and collection</b></dt> 
<dd>since version 3.4, files transfer is supported directly by TakTuk. Notice that this transfer uses the <b>TakTuk</b> network (usually a tree composed of ssh connections by default). This network is not efficient for the transfer of large files (both topologically and from a protocol point of view), so keep this in mind when using this feature. <p>copying a file named &quot;message.txt&quot; to the &quot;/tmp&quot; directory of each remote host is thus as easy as:</p>  <pre>    taktuk -s -m host1 -m host2 -m host3
    broadcast put [ message.txt ] [ /tmp ]
    Ctrl-D
    </pre> <p>but the older method still works (and does almost the same as the previous command):</p>  <pre>    taktuk -s -m host1 -m host2 -m host3
    broadcast exec [ cat - &gt;/tmp/message.txt ]
    broadcast input file [ message.txt ]
    broadcast input close
    Ctrl-D
    </pre> <p>although it requires to be more careful about shell interpretation when typing everything directly on the command line:</p>  <pre>    taktuk -s -m host1 -m host2 -m host3  broadcast exec [ 'cat - &gt;/tmp/message.txt' ]\;broadcast input file [ message.txt ]
    </pre> <p>notice in this latter command that the &quot;input close&quot; is not necessary as <b>TakTuk</b> closes inputs of all spawned commands when quitting.</p> <p>the &quot;get&quot; command also makes possible things that were previously very difficult in <b>TakTuk</b>, files collecting. The following command gets the file &quot;/tmp/message.txt&quot; from each remote host and copies it locally to &quot;message-number.txt&quot; where &quot;number&quot; is the logical rank of the source node:</p>  <pre>    taktuk -s -m host1 -m host2 -m host3
    broadcast get [ /tmp/message.txt ] [ message-$rank.txt ]
    Ctrl-D
    </pre> <p>finally, it seems important to mention that &quot;put/get&quot; commands can copy directories and keep files permissions unchanged.</p> </dd> 
<dt><b>communication</b></dt> 
<dd><b>TakTuk</b> can also be used to establish a point-to-point communication. Assume the file &quot;communication.pl&quot; contains the following Perl script:  <pre>    my $rank = TakTuk::get('rank');
    my $count = TakTuk::get('count');
    if ($rank == 1)
      {
        print &quot;I'm process 1\n&quot;;
        if ($count &gt; 1)
          {
            TakTuk::send(to=&gt;2, body=&gt;&quot;Hello world&quot;);
          }
      }
    elsif ($rank == 2)
      {
        print &quot;I'm process 2\n&quot;;
        my ($from, $message) = TakTuk::recv();
        print &quot;Process $to received $message from $from\n&quot;;
      }
    </pre> <p>then the execution of the following command:</p>  <pre>    taktuk -m localhost -m localhost broadcast taktuk_perl [ - ]\;broadcast input file [ communication.pl ]
    </pre> <p>would produce an output similar to:</p>  <pre>    Astaroth.local: taktuk_perl: 3523: output &gt; I'm process 2
    Astaroth.local: taktuk_perl: 3523: output &gt; Process 2 received Hello world from 1
    Astaroth.local: taktuk_perl: 3523: status &gt; 0
    Astaroth.local: taktuk_perl: 3524: output &gt; I'm process 1
    Astaroth.local: taktuk_perl: 3524: status &gt; 0
    </pre> <p>if the file &quot;communication.pl&quot; was placed in the login directory of the user, this could have also been executed by the more simple:</p>  <pre>    taktuk -m localhost -m localhost broadcast taktuk_perl [ communication.pl ]
    </pre> </dd> 
<dt><b>output templates and redirections</b></dt> 
<dd><b>TakTuk</b> is also capable of making each site echo its rank without command status information:  <pre>    taktuk -o status -m host1 -m host2 broadcast exec [ 'echo $TAKTUK_RANK' ]
    </pre> <p>or removing the prompt before each line of output from commands:</p>  <pre>    taktuk -o output='&quot;$line\n&quot;' -m host1 -m host2 broadcast exec [ 'echo $TAKTUK_RANK' ]
    </pre> <p>or even changing the prompt to make it display only the stream type:</p>  <pre>    taktuk -o default='&quot;$type &gt; $line\n&quot;' -m host1 -m host2 broadcast exec [ 'echo $TAKTUK_RANK' ]
    </pre> <p>and it also possible to redirect the status to file descriptor 2 only for the second host:</p>  <pre>    taktuk -m host1 -R status=2 -m host2 broadcast exec [ 'echo $TAKTUK_RANK' ]
    </pre> <p>and so on...</p> </dd>
</dl> <h3>Developer usage</h3>
<dl> 
<dt><b>debugging TakTuk</b></dt> 
<dd>debugging in <b>TakTuk</b> is made using &quot;debug&quot;, &quot;warning&quot; and &quot;error&quot; functions of the package &quot;diagnostic&quot;. These routines, depending on the debugging level of the package in which they are called, produce an output that is propagated up to the root node and printed on screen. <p>By default the debugging level of packages is set to 2 (everything is printed out except &quot;debug&quot; messages). It might be changed for each package using the <b>-D</b> option. For instance the following code executes &quot;true&quot; on &quot;toto.nowhere.com&quot; and prints out every bit of internal messaging:</p>  <pre>    taktuk -D default=1 -m toto.nowhere.com broadcast exec [ true ]
    </pre> <p>but one could have executed the same command keeping only messages from the &quot;scheduler&quot; package:</p>  <pre>    taktuk -D scheduler=1 -m toto.nowhere.com broadcast exec [ true ]
    </pre> <p>or ensuring an execution exempted of any warning or error messages:</p>  <pre>    taktuk -D default=4 -m toto.nowhere.com broadcast exec [ true ]
    </pre> </dd> 
<dt><b>internal messages server</b></dt> 
<dd>the internal message server used in <b>TakTuk</b> for the management of logical network construction, commands execution and I/O forwarding can be exposed using the <b>-r</b> option:  <pre>    taktuk -r
    </pre> <p>Notice that in this mode the behavior of <b>TakTuk</b> can seem very cryptic. This is not intended for ordinary users.</p> </dd>
</dl> <h2>BUGS</h2>
<p>The development of <b>TakTuk</b> is still in progress, so there are propably numbers of bugs. For now, the following characteristics (some of them are not really bugs) have been identified :</p>
<dl> 
<dt>hanged commands</dt> 
<dd>currently <b>TakTuk</b> do not quit (even if asked to do so) if some local commands do not terminate upon the closing of their standard input. Interrupting <b>TakTuk</b> actually terminate the engine but do not kill these commands. We still have to decide if this is the appropriate behavior.</dd> 
<dt>command order</dt> 
<dd>broadcasts and multicast (set specifications) are not synchronized the same way in <b>TakTuk</b>. Thus, broadcast commands given after multicast commands might be executed before these last ones. Use the &quot;synchronize&quot; command to avoid this.</dd> 
<dt>fork failures</dt> 
<dd>this is not really a bug : when a machine is highly loaded, fork may fail. If this happen to a local command, a distributed application may deadlock, because the taktuk instances numbering is correct but some instance didn't fork the local command. The simplest fix is to use timeouts on TakTuk::recv().</dd>
</dl>
<p>You might also want to have a look at:</p>

<pre>    http://taktuk.gforge.inria.fr/Bugs.txt
</pre>
<p>where all the temporary bugs are listed version by version.</p> <h2>SEE ALSO</h2>
<p>taktukcomm(3), TakTuk(3), TakTuk::Pilot(3)</p> <h2>AUTHOR</h2>
<p>The original concept of <b>TakTuk</b> has been proposed by Cyrille Martin in his PhD thesis. People involved in this work include Jacques Briat, Olivier Richard, Thierry Gautier and Guillaume Huard.</p>
<p>The author of the version 3 (perl version) and current maintainer of the package is Guillaume Huard.</p> <h2>COPYRIGHT</h2>
<p><b>TakTuk</b> is provided under the terms of the GNU General Public License version 2 or later.</p>
