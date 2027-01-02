---
title: "halcmd(1)"
name: "halcmd"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halcmd/"
description: "halcmd – manipulate the LinuxCNC HAL from the command line"
---

<p>halcmd – manipulate the LinuxCNC HAL from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>halcmd [OPTIONS] [COMMAND [ARG]]</code></pre><h2>DESCRIPTION</h2>
<p><b>halcmd</b> is used to manipulate the HAL (Hardware Abstraction Layer) from the command line. <b>halcmd</b> can optionally read commands from a file, allowing complex HAL configurations to be set up with a single command.</p>
<p>If the <b>readline</b> library is available when LinuxCNC is compiled, then <b>halcmd</b> offers commandline editing and completion when running interactively. Use the up arrow to recall previous commands, and press tab to complete the names of items such as pins and signals.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b></dt> 
<dd>Before tearing down the realtime environment, run an interactive halcmd. <b>halrun</b> only. If <b>-I</b> is used, it must precede all other commandline arguments.</dd> 
<dt><b>-f</b> [<i>&lt;file&gt;</i>]</dt> 
<dd>Ignore commands on command line, take input from <i>file</i> instead. If <i>file</i> is not specified, take input from <i>stdin</i>.</dd> 
<dt><b>-i </b><i>&lt;INI file&gt;</i></dt> 
<dd>Use variables from the specified <i>INI file</i> for substitutions. See <b>SUBSTITUTION</b> below.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep going after failed command(s). The default is to stop and return failure if any command fails.</dd> 
<dt><b>-q</b></dt> 
<dd>display errors only (default)</dd> 
<dt><b>-Q</b></dt> 
<dd>display nothing, execute commands silently</dd> 
<dt><b>-s</b></dt> 
<dd>Script-friendly mode. In this mode, <i>show</i> will not output titles for the items shown. Also, module names will be printed instead of ID codes in pin, param, and funct listings. Threads are printed on a single line, with the thread period, FP usage and name first, followed by all of the functions in the thread, in execution order. Signals are printed on a single line, with the type, value, and signal name first, followed by a list of pins connected to the signal, showing both the direction and the pin name.</dd> 
<dt><b>-R</b></dt> 
<dd>Release the HAL mutex. This is useful for recovering when a HAL component has crashed while holding the HAL mutex.</dd> 
<dt><b>-v</b></dt> 
<dd>display results of each command</dd> 
<dt><b>-V</b></dt> 
<dd>display lots of debugging junk</dd> 
<dt><b>-h</b> [<i>&lt;command&gt;</i>]</dt> 
<dd>display a help screen and exit, displays extended help on <i>command</i> if specified</dd>
</dl> <h2>COMMANDS</h2>
<p>Commands tell <b>halcmd</b> what to do. Normally <b>halcmd</b> reads a single command from the command line and executes it. If the '<b>-f</b>' option is used to read commands from a file, <b>halcmd</b> reads each line of the file as a new command. Anything following '<b>#</b>' on a line is a comment.</p>
<dl> 
<dt><b>loadrt</b> <i>modname</i></dt> 
<dd>(<i>load</i> <i>r</i>eal<i>t</i>ime module) Loads a realtime HAL module called <i>modname</i>. <b>halcmd</b> looks for the module in a directory specified at compile time. <p>In systems with kernel-based realtime support (e.g. RTAI), <b>halcmd</b> calls the <b>linuxcnc_module_helper</b> to load realtime modules. <b>linuxcnc_module_helper</b> is a setuid program and is compiled with a whitelist of modules it is allowed to load. This is currently just a list of <b>LinuxCNC</b>-related modules. The <b>linuxcnc_module_helper</b> execs insmod, so return codes and error messages are those from insmod. Administrators who wish to restrict which users can load these <b>LinuxCNC</b>-related kernel modules can do this by setting the permissions and group on <b>linuxcnc_module_helper</b> appropriately.</p> <p>In systems with userspace-based realtime support (e.g. Preempt-RT) and in systems without realtime support <b>halcmd</b> calls the <b>rtapi_app</b> which creates the realtime environment (simulated realtime, on systems with no userspace realtime support) if it did not yet exist, and then loads the requested component with a call to <b><a href="/docs/linux/man/3-dlopen/">dlopen</a>(3)</b>.</p> </dd> 
<dt><b>unloadrt</b> <i>modname</i></dt> 
<dd>(<i>unload</i> <i>r</i>eal<i>t</i>ime module) Unloads a realtime HAL module called <i>modname</i>. If <i>modname</i> is &quot;all&quot;, it will unload all currently loaded realtime HAL modules. <b>unloadrt</b> also works by execing <b>linuxcnc_module_helper</b> or <b>rtapi_app</b>, just like <b>loadrt</b>.</dd> 
<dt><b>loadusr</b> <i>[flags]</i> <i>unix-command</i></dt> 
<dd>(<i>load</i> <i>Us</i>e<i>r</i>space component) Executes the given <i>unix-command</i>, usually to load a non-realtime component. <i>[flags]</i> may be one or more of:</dd>
</dl> <ul> <li><b>-W</b> to wait for the component to become ready. The component is assumed to have the same name as the first argument of the command.</li> <li><b>-Wn name</b> to wait for the component, which will have the given name.</li> <li><b>-w</b> to wait for the program to exit</li> <li><b>-i</b> to ignore the program return value (with -w)</li>
</ul> <dl> 
<dt><b>waitusr</b> <i>name</i></dt> 
<dd>(<i>wait</i> for <i>Us</i>e<i>r</i>space component) Waits for non-realtime component <i>name</i> to disconnect from HAL (usually on exit). The component must already be loaded. Useful near the end of a HAL file to wait until the user closes some user interface component before cleaning up and exiting.</dd> 
<dt><b>unloadusr</b> <i>compname</i></dt> 
<dd>(<i>unload</i> <i>Us</i>e<i>r</i>space component) Unloads a non-realtime component called <i>compname</i>. If <i>compname</i> is &quot;all&quot;, it will unload all non-realtime components. <b>unloadusr</b> works by sending SIGTERM to all non-realtime components.</dd> 
<dt><b>unload</b> <i>compname</i></dt> 
<dd>Unloads a non-realtime component or realtime module. If <i>compname</i> is &quot;all&quot;, it will unload all non-realtime components and realtime modules.</dd> 
<dt><b>newsig</b> <i>signame</i> <i>type</i></dt> 
<dd>(OBSOLETE - use <b>net</b> instead) (<i>new</i> <i>sig</i>nal) Creates a new HAL signal called <i>signame</i> that may later be used to connect two or more HAL component pins. <i>type</i> is the data type of the new signal, and must be one of &quot;<b>bit</b>&quot;, &quot;<b>s32</b>&quot;, &quot;<b>u32</b>&quot;, or &quot;<b>float</b>&quot;. Fails if a signal of the same name already exists.</dd> 
<dt><b>delsig</b> <i>signame</i></dt> 
<dd>(<i>del</i>ete <i>sig</i>nal) Deletes HAL signal <i>signame</i>. Any pins currently linked to the signal will be unlinked. Fails if <i>signame</i> does not exist.</dd> 
<dt><b>sets</b> <i>signame</i> <i>value</i></dt> 
<dd>(<i>set</i> <i>s</i>ignal) Sets the value of signal <i>signame</i> to <i>value</i>. Fails if <i>signame</i> does not exist, if it already has a writer, or if <i>value</i> is not a legal value. Legal values depend on the signals's type.</dd> 
<dt><b>stype</b> <i>name</i></dt> 
<dd>(<i>s</i>ignal type) Gets the type of signal <i>name</i>. Fails if <i>name</i> does not exist as a signal.</dd> 
<dt><b>gets</b> <i>signame</i></dt> 
<dd>(<i>get</i> <i>s</i>ignal) Gets the value of signal <i>signame</i>. Fails if <i>signame</i> does not exist.</dd> 
<dt><b>linkps</b> <i>pinname</i> [<i>arrow</i>] <i>signame</i></dt> 
<dd>(OBSOLETE - use <b>net</b> instead) (<i>link</i> <i>p</i>in to <i>s</i>ignal) Establishes a link between a HAL component pin <i>pinname</i> and a HAL signal <i>signame</i>. Any previous link to <i>pinname</i> will be broken. <i>arrow</i> can be &quot;<b>=&gt;</b>&quot;, &quot;<b>&lt;=</b>&quot;, &quot;<b>&lt;=&gt;</b>&quot;, or omitted. <b>halcmd</b> ignores arrows, but they can be useful in command files to document the direction of data flow. Arrows should not be used on the command line since the shell might try to interpret them. Fails if either <i>pinname</i> or <i>signame</i> does not exist, or if they are not the same type type.</dd> 
<dt><b>linksp</b> <i>signame</i> [<i>arrow</i>] <i>pinname</i></dt> 
<dd>(OBSOLETE - use <b>net</b> instead) (<i>link</i> <i>s</i>ignal to <i>p</i>in) Works like <b>linkps</b> but reverses the order of the arguments. <b>halcmd</b> treats both link commands exactly the same. Use whichever you prefer.</dd> 
<dt><b>linkpp</b> <i>pinname1</i> [<i>arrow</i>] <i>pinname2</i></dt> 
<dd>(OBSOLETE - use <b>net</b> instead) (<i>link</i> <i>p</i>in to <i>p</i>in) Shortcut for <b>linkps</b> that creates the signal (named like the first pin), then links them both to that signal. <b>halcmd</b> treats this just as if it were: <br/> <b>halcmd</b> <b>newsig</b> pinname1 <br/> <b>halcmd</b> <b>linksp</b> pinname1 pinname1 <br/> <b>halcmd</b> <b>linksp</b> pinname1 pinname2</dd> 
<dt><b>net</b> <i>signame</i> <i>pinname</i> <i>...</i></dt> 
<dd>Create <i>signname</i> to match the type of <i>pinname</i> if it does not yet exist. Then, link <i>signame</i> to each <i>pinname</i> in turn. Arrows may be used as in <b>linkps</b>. When linking a pin to a signal for the first time, the signal value will inherit the pin's default value.  </dd> 
<dt><b>unlinkp</b> <i>pinname</i></dt> 
<dd>(<i>unlink</i> <i>p</i>in) Breaks any previous link to <i>pinname</i>. Fails if <i>pinname</i> does not exist. An unlinked pin will retain the last value of the signal it was linked to.  </dd> 
<dt><b>setp</b> <i>name</i> <i>value</i></dt> 
<dd>(<i>set</i> <i>p</i>arameter or <i>p</i>in) Sets the value of parameter or pin <i>name</i> to <i>value</i>. Fails if <i>name</i> does not exist as a pin or parameter, if it is a parameter that is not writable, if it is a pin that is an output, if it is a pin that is already attached to a signal, or if <i>value</i> is not a legal value. Legal values depend on the type of the pin or parameter. If a pin and a parameter both exist with the given name, the parameter is acted on.</dd> 
<dt><i>paramname</i> <b>=</b> <i>value</i></dt> 
 
<dt><i>pinname</i> <b>=</b> <i>value</i></dt> 
<dd>Identical to <b>setp</b>. This alternate form of the command may be more convenient and readable when used in a file.</dd> 
<dt><b>ptype</b> <i>name</i></dt> 
<dd>(<i>p</i>arameter or <i>p</i>in <i>type</i>) Gets the type of parameter or pin <i>name</i>. Fails if <i>name</i> does not exist as a pin or parameter. If a pin and a parameter both exist with the given name, the parameter is acted on.</dd> 
<dt><b>getp</b> <i>name</i></dt> 
<dd>(<i>get</i> <i>p</i>arameter or <i>p</i>in) Gets the value of parameter or pin <i>name</i>. Fails if <i>name</i> does not exist as a pin or parameter. If a pin and a parameter both exist with the given name, the parameter is acted on.</dd> 
<dt><b>addf</b> <i>functname</i> <i>threadname</i></dt> 
<dd>(<i>add</i> <i>f</i>unction) Adds function <i>functname</i> to realtime thread <i>threadname</i>. <i>functname</i> will run after any functions that were previously added to the thread. Fails if either <i>functname</i> or <i>threadname</i> does not exist, or if they are incompatible.</dd> 
<dt><b>delf</b> <i>functname</i> <i>threadname</i></dt> 
<dd>(<i>del</i>ete <i>f</i>unction) Removes function <i>functname</i> from realtime thread <i>threadname</i>. Fails if either <i>functname</i> or <i>threadname</i> does not exist, or if <i>functname</i> is not currently part of <i>threadname</i>.</dd> 
<dt><b>start</b></dt> 
<dd>Starts execution of realtime threads. Each thread periodically calls all of the functions that were added to it with the <b>addf</b> command, in the order in which they were added.</dd> 
<dt><b>stop</b></dt> 
<dd>Stops execution of realtime threads. The threads will no longer call their functions.</dd> 
<dt><b>show</b> [<i>item</i>]</dt> 
<dd>Prints HAL items to <i>stdout</i> in human readable format. <i>item</i> can be one of &quot;<b>comp</b>&quot; (components), &quot;<b>pin</b>&quot;, &quot;<b>sig</b>&quot; (signals), &quot;<b>param</b>&quot; (parameters), &quot;<b>funct</b>&quot; (functions), &quot;<b>thread</b>&quot;, or &quot;<b>alias</b>&quot;. The type &quot;<b>all</b>&quot; can be used to show matching items of all the preceding types. If <i>item</i> is omitted, <b>show</b> will print everything.  </dd> 
<dt><b>save</b> [<i>item</i>]</dt> 
<dd>Prints HAL items to <i>stdout</i> in the form of HAL commands. These commands can be redirected to a file and later executed using <b>halcmd -f</b> to restore the saved configuration. <i>item</i> can be one of the following: <p>&quot;<b>comp</b>&quot; generates a <b>loadrt</b> command for realtime component.</p> <p>&quot;<b>alias</b>&quot; generates an <b>alias</b> command for each pin or parameter alias pairing</p> <p>&quot;<b>sig</b>&quot; (or &quot;<b>signal</b>&quot;) generates a <b>newsig</b> command for each signal, and &quot;<b>sigu</b>&quot; generates a <b>newsig</b> command for each unlinked signal (for use with <b>netl</b> and <b>netla</b>).</p> <p>&quot;<b>link</b>&quot; and &quot;<b>linka</b>&quot; both generate <b>linkps</b> commands for each link. (<b>linka</b> includes arrows, while <b>link</b> does not.)</p> <p> <br/> &quot;<b>net</b>&quot; and &quot;<b>neta</b>&quot; both generate one <b>newsig</b> command for each signal, followed by <b>linksp</b> commands for each pin linked to that signal. (<b>neta</b> includes arrows.)</p> <p>&quot;<b>netl</b>&quot; generates one <b>net</b> command for each linked signal, and &quot;<b>netla</b>&quot; (or &quot;<b>netal</b>&quot;) generates a similar command using arrows.</p> <p>&quot;<b>param</b>&quot; (or &quot;<b>parameter</b>) &quot;generates one <b>setp</b> command for each parameter.</p> <p>&quot;<b>thread</b>&quot; generates one <b>addf</b> command for each function in each realtime thread.</p> <p>&quot;<b>unconnectedinpins</b>&quot; generates a setp command for each unconnected HAL input pin.</p> <p>If <i>item</i> is <b>allu</b>), <b>save</b> does the equivalent of <b>comp</b>, <b>alias</b>, <b>sigu</b>, <b>netla</b>, <b>param</b>, <b>thread</b>, and <b>unconnectedinpins</b>.</p> <p>If <i>item</i> is omitted (or <b>all</b>), <b>save</b> does the equivalent of <b>comp</b>, <b>alias</b>, <b>sigu</b>, <b>netla</b>, <b>param</b>, and <b>thread</b>.</p>  </dd> 
<dt><b>source</b> <i>filename.hal</i></dt> 
<dd>Execute the commands from <i>filename.hal</i>.</dd> 
<dt><b>alias</b> <i>type</i> <i>name</i> <i>alias</i></dt> 
<dd>Assigns &quot;<b>alias</b>&quot; as a second name for the pin or parameter &quot;name&quot;. For most operations, an alias provides a second name that can be used to refer to a pin or parameter, both the original name and the alias will work. <br/> &quot;type&quot; must be <b>pin</b> or <b>param</b>. <br/> &quot;name&quot; must be an existing name or <b>alias</b> of the specified type. Note that the &quot;show&quot; command will only show the aliased name, but the original name is still valid to use in HAL. The original names can still be seen with &quot;show all&quot; or &quot;show alias&quot; Existing nets will be preserved when a pin name is aliased.</dd> 
<dt><b>unalias</b> <i>type</i> <i>alias</i></dt> 
<dd>Removes any alias from the pin or parameter alias. <br/> &quot;type&quot; must be <b>pin</b> or <b>param</b> <br/> &quot;alias&quot; must be an existing name or <b>alias</b> of the specified type.</dd> 
<dt><b>list</b> <i>type</i> [<i>pattern</i>]</dt> 
<dd>Prints the names of HAL items of the specified type. <br/> 'type' is '<b>comp</b>', '<b>pin</b>', '<b>sig</b>', '<b>param</b>', '<b>funct</b>', or <br/> '<b>thread</b>'. If 'pattern' is specified it prints only <br/> those names that match the pattern, which may be a <br/> 'shell glob'. <br/> For '<b>sig</b>', '<b>pin</b>' and '<b>param</b>', the first pattern may be <br/> -t<b>datatype</b> where datatype is the data type (e.g., 'float') <br/> in this case, the listed pins, signals, or parameters <br/> are restricted to the given data type <br/> Names are printed on a single line, space separated.</dd> 
<dt><b>print</b> [<i>message</i>]</dt> 
<dd>Prints the filename, linenumber and an optional message. <br/> wrap the message in quotes if it has spaces.</dd> 
<dt><b>lock</b> [<i>all</i>|<i>tune</i>|<i>none</i>]</dt> 
<dd>Locks HAL to some degree. <br/> none - no locking done. <br/> tune - some tuning is possible (<b>setp</b> &amp; such). <br/> all - HAL completely locked.</dd> 
<dt><b>unlock</b> [<i>all</i>|<i>tune</i>]</dt> 
<dd>Unlocks HAL to some degree. <br/> tune - some tuning is possible (<b>setp</b> &amp; such). <br/> all - HAL completely unlocked.</dd> 
<dt><b>status</b> [<i>type</i>]</dt> 
<dd>Prints status info about HAL. <br/> 'type' is '<b>lock</b>', '<b>mem</b>', or '<b>all</b>'. <br/> If 'type' is omitted, it assumes '<b>all</b>'.</dd> 
<dt><b>debug</b> [<i>level</i>]</dt> 
<dd>Sets the rtapi messaging level (see man3 rtapi_set_msg_level).</dd> 
<dt><b>help</b> [<i>command</i>]</dt> 
<dd>Give help information for command. <br/> If 'command' is omitted, list command and brief description.</dd>
</dl> <h2>SUBSTITUTION</h2>
<p>After a command is read but before it is executed, several types of variable substitution take place.</p> <h3>Environment Variables</h3>
<p>Environment variables have the following formats:</p>
<dl> 
 
<dd><b>$ENVVAR</b> followed by end-of-line or whitespace</dd> 
 
<dd><b>$(ENVVAR)</b></dd>
</dl> <h3>INI file variables</h3>
<p>INI file variables are available only when an INI file was specified with the halcmd <b>-i</b> flag. They have the following formats:</p>
<dl> 
 
<dd><b>[SECTION]VAR</b> followed by end-of-line or whitespace</dd> 
 
<dd><b>[SECTION](VAR)</b></dd>
</dl> <h2>LINE CONTINUATION</h2>
<p>The backslash character (<b>\</b>) may be used to indicate the line is extended to the next line. The backslash character must be the last character before the newline.</p> <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>Original version by John Kasunich, as part of the LinuxCNC project. Now includes major contributions by several members of the project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the LinuxCNC bug tracker ⟨URL: https://github.com/LinuxCNC/linuxcnc/issues ⟩.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 John Kasunich. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>halrun(1)</b> -- a convenience script to start a realtime environment, process a HAL or a .tcl file, and optionally start an interactive command session using <b>halcmd</b> (described here) or <b>haltcl</b>(1).</p>
