---

title: "irsim(1)"
name: "irsim"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irsim/"
description: "irsim – An event-driven logic-level simulator for MOS circuits"
---

<p>irsim – An event-driven logic-level simulator for MOS circuits</p> <h2>SYNOPSIS</h2>
<pre><code>irsim [-s] prm_file sim_file ... [+hist_file] [-cmd_file ...]</code></pre><h2>DESCRIPTION</h2>
<p>IRSIM is an event-driven logic-level simulator for MOS (both N and P) transistor circuits. Two simulation models are available:</p>
<dl> 
<dt><b>switch</b></dt> 
<dd>Each transistor is modeled as a voltage-controlled switch. Useful for initializing or determining the functionality of the network.</dd> 
<dt><b>linear</b></dt> 
<dd>Each transistor is modeled as a resistor in series with a voltage-controlled switch; each node has a capacitance. Node values and transition times are computed from the resulting RC network, using Chorng-Yeoung Chu's model. Chris Terman's original model is not supported any more.</dd>
</dl>
<p>If the <b>-s</b> switch is specified, 2 or more transistors of the same type connected in series, with no other connections to their common source/drain will be <i>stacked</i> into a compound transistor with multiple gates.</p>
<p>The <b>prm_file</b> is the electrical parameters file that configure the devices to be simulated. It defines the capacitance of the various layers, transistor resistances, threshold voltages, etc... (see presim(1)).</p>
<p>If <i>prm_file</i> does not specify an absolute path then IRSIM will search for the <i>prm_file</i> as follows (in that order):</p>

<p>	1) <i>./&lt;prm_file&gt;</i> (in the current directory).</p>
<p>	2) <b>${CAD_ROOT}/irsim/</b><i>&lt;prm_file&gt;</i><b></b></p>
<p>	3) <b>${CAD_ROOT}/irsim/</b><i>&lt;prm_file&gt;</i><b>.prm</b><i></i></p>
<p>The default search directory (nominally /usr/local/lib) can be overridden by setting the environment variable CAD_ROOT to the appropriate directory prior to running IRSIM (i.e. setenv CAD_ROOT /cad/lib).</p>
<p>IRSIM first processes the files named on the command line, then (assuming the exit command has not been processed) accepts commands from the user, executing each command before reading the next.</p>
<p>File names NOT beginning with a '-' are assumed to be sim files (see <a href="/docs/linux/man/5-sim/">sim</a>(5)), note that this version does not require to run the sim files through presim. These files are read and added to the network database. There is only a single name space for nodes, so references to node &quot;A&quot; in different network files all refer to the same node. While this feature allows one to modularize a large circuit into several network files, care must be taken to ensure that no unwanted node merges happen due to an unfortunate clash in names.</p>
<p>File names prefaced with a '-' are assumed to be command files: text files which contain command lines to be processed in the normal fashion. These files are processed line by line; when an end-of-file is encountered, processing continues with the next file. After all the command files have been processed, and if an &quot;exit&quot; command has not terminated the simulation run, IRSIM will accept further commands from the user, prompting for each one like so:</p>
<dl> 
<dt><b>irsim&gt;</b></dt> 

</dl>
<p>The <b>hist_file</b> is the name of a file created with the <i>dumph</i> command (see below). If it is present, IRSIM will initialize the network to the state saved in that file. This file is different from the ones created with the &quot;&gt;&quot; command since it saves the state of every node for all times, including any pending events.</p>
<p>This version supports changes to the network through the <b>update</b> command. Also, the capability to incrementally re-simulate the network up to the current time is provided by the <b>isim</b> command.</p>

 <h2>COMMAND SUMMARY</h2> <dl> 
<dt><b>@ </b><i>filename</i><b></b></dt> 
<dd>take commands from command file</dd> 
<dt><b>? </b><i>wnode...</i><b></b></dt> 
<dd>print info about node's source/drain connections</dd> 
<dt><b>! </b><i>wnode...</i><b></b></dt> 
<dd>print info about node's gate connections</dd> 
<dt><b>&lt; </b><i>filename</i><b></b></dt> 
<dd>restore network state from file</dd> 
<dt><b>&gt; </b><i>filename</i><b></b></dt> 
<dd>write current network state to file</dd> 
<dt><b>&lt;&lt; </b><i>filename</i><b></b></dt> 
<dd>same as &quot;&lt;&quot; but restores inputs too</dd> 
<dt><b>| </b><i>comment...</i><b></b></dt> 
<dd>comment line</dd> 
<dt><b>activity </b><i>from [to]</i><b></b></dt> 
<dd>graph circuit activity in time interval</dd> 
<dt><b>ana </b><i>wnode...</i><b></b></dt> 
<dd>display nodes in analyzer window</dd> 
<dt><b>analyzer </b><i>wnode...</i><b></b></dt> 
<dd>display nodes in analyzer window</dd> 
<dt><b>assert </b><i>wnode [m] val</i><b></b></dt> 
<dd>assert that <i>wnode</i> equals <i>value</i></dd> 
<dt><b>assertWhen nodeT valT node val</b></dt> 
<dd>assert when a condition is met</dd> 
<dt><b>back </b><i>[time]</i><b></b></dt> 
<dd>move back to <i>time</i></dd> 
<dt><b>c </b><i>[n]</i><b></b></dt> 
<dd>simulate for <i>n</i> clock cycles (default:1)</dd> 
<dt><b>changes </b><i>from [to]</i><b></b></dt> 
<dd>print nodes that changed in time interval</dd> 
<dt><b>clock </b><i>[node [val]]</i><b></b></dt> 
<dd>define value sequence for clock node</dd> 
<dt><b>clear</b></dt> 
<dd>clear analyzer window (remove signals)</dd> 
<dt><b>d </b><i>[wnode]...</i><b></b></dt> 
<dd>print display list or specified node(s)</dd> 
<dt><b>debug </b><i>[debug_level...]</i><b></b></dt> 
<dd>set debug level (default: off)</dd> 
<dt><b>decay </b><i>[n]</i><b></b></dt> 
<dd>set charge decay time (0 =&gt; no decay)</dd> 
<dt><b>display </b><i>[arg]...</i><b></b></dt> 
<dd>control what gets displayed when</dd> 
<dt><b>dumph </b><i>filename...</i><b></b></dt> 
<dd>write net history to file</dd> 
<dt><b>hist [on|off]</b></dt> 
<dd>turn history on or off</dd> 
<dt><b>exit </b><i>[status]</i><b></b></dt> 
<dd>return to system</dd> 
<dt><b>flush</b> <i>[time]</i></dt> 
<dd>flush out history up to <i>time</i> (default: now)</dd> 
<dt><b>h </b><i>wnode...</i><b></b></dt> 
<dd>make node logic high (1) input</dd> 
<dt><b>has_coords</b></dt> 
<dd>print YES if transistor coordinates are available</dd> 
<dt><b>inputs</b></dt> 
<dd>print current list of input nodes</dd> 
<dt><b>ires </b><i>[n]</i><b></b></dt> 
<dd>set incremental resolution to <i>n</i> ns</dd> 
<dt><b>isim </b><i>[filename]</i><b></b></dt> 
<dd>incrementally resimulate changes form <i>filename</i></dd> 
<dt><b>l </b><i>wnode...</i><b></b></dt> 
<dd>make node logic low (0) input</dd> 
<dt><b>logfile </b><i>[filename]</i><b></b></dt> 
<dd>start/stop log file</dd> 
<dt><b>model </b><i>[name]</i><b></b></dt> 
<dd>set simulation model to <i>name</i></dd> 
<dt><b>p</b></dt> 
<dd>step clock one simulation step (phase)</dd> 
<dt><b>path </b><i>wnode...</i><b></b></dt> 
<dd>display critical path for last transition of a node</dd> 
<dt><b>powlogfile </b><i>[filename]</i><b></b></dt> 
<dd>start/stop power logfile</dd> 
<dt><b>powtrace </b><i>-[node]...</i><b></b></dt> 
<dd>start/stop power tracing of specified node(s)/vector(s)</dd> 
<dt><b>powstep</b></dt> 
<dd>toggle the display of power estimate for each timestep</dd> 
<dt><b>print </b><i>comment...</i><b></b></dt> 
<dd>print specified text</dd> 
<dt><b>printp</b></dt> 
<dd>print a list of all pending events</dd> 
<dt><b>printx</b></dt> 
<dd>print all undefined (X) nodes</dd> 
<dt><b>q</b></dt> 
<dd>terminate input from current stream</dd> 
<dt><b>R </b><i>[n]</i><b></b></dt> 
<dd>simulate for <i>n</i> cycles (default:longest sequence)</dd> 
<dt><b>readh </b><i>filename</i><b></b></dt> 
<dd>read history from <i>filename</i></dd> 
<dt><b>report</b><i>[level]</i><b></b></dt> 
<dd>set/reset reporting of decay events</dd> 
<dt><b>s </b><i>[n]</i><b></b></dt> 
<dd>simulate for <i>n</i> ns. (default: stepsize)</dd> 
<dt><b>stepsize </b><i>[n]</i><b></b></dt> 
<dd>set simulation step size to <i>n</i> ns.</dd> 
<dt><b>set </b><i>vector value</i><b></b></dt> 
<dd>assign <i>value</i> to <i>vector</i></dd> 
<dt><b>setlog</b><i>[file|off]</i><b></b></dt> 
<dd>log net changes to file (<i>off</i> -&gt; no log)</dd> 
<dt><b>setpath </b><i>[path...]</i><b></b></dt> 
<dd>set search path for cmd files</dd> 
<dt><b>stats</b></dt> 
<dd>print event statistics</dd> 
<dt><b>sumcap</b></dt> 
<dd>print out the sum of the capacitance of all nodes</dd> 
<dt><b>t </b><i>[-]wnode...</i><b></b></dt> 
<dd>start/stop tracing of specified nodes</dd> 
<dt><b>tcap</b></dt> 
<dd>print list of shorted transistors</dd> 
<dt><b>time </b><i>[command]</i><b></b></dt> 
<dd>print resource utilization summary</dd> 
<dt><b>until wnode [mask] value count</b></dt> 
<dd>delayed assert based on the clock count.</dd> 
<dt><b>u </b><i>wnode...</i><b></b></dt> 
<dd>make node undefined (X) input</dd> 
<dt><b>unitdelay </b><i>[n]</i><b></b></dt> 
<dd>force transitions to take <i>n</i> ns. (0 disables)</dd> 
<dt><b>update </b><i>filename</i><b></b></dt> 
<dd>read net changes from file</dd> 
<dt><b>V </b><i>[node [value...]]</i><b></b></dt> 
<dd>define sequence of inputs for a node</dd> 
<dt><b>vector </b><i>label node...</i><b></b></dt> 
<dd>define bit vector</dd> 
<dt><b>vsupply </b><i>voltage</i><b></b></dt> 
<dd>set supply voltage for calculating power (default 5V)</dd> 
<dt><b>w </b><i>[-]wnode...</i><b></b></dt> 
<dd>add/delete nodes from display list</dd> 
<dt><b>wnet </b><i>[filename]</i><b></b></dt> 
<dd>write network to file</dd> 
<dt><b>x </b><i>wnode...</i><b></b></dt> 
<dd>remove node from input lists</dd> 
<dt><b>Xdisplay </b><i>[host:n]</i><b></b></dt> 
<dd>set/show X display (for analyzer)   </dd>
</dl> <dl> 
<dt>COMMAND DESCRIPTIONS</dt> 

</dl>
<p>Commands have the following simple syntax:</p>
<dl> 
<dt><b>cmd </b><i>arg1 arg2 ... argn</i><b> &lt;newline&gt;</b><i></i></dt> 

</dl>
<p>where <b>cmd</b> specifies the command to be performed and the <i>argi</i> are arguments to that command. The arguments are separated by spaces (or tabs) and the command is terminated by a <b>&lt;newline&gt;.</b></p>
<p>If <b>cmd</b> is not one of the built-in commands documented below, IRSIM appends &quot;.cmd&quot; to the command name and tries to open that file as a command file (see &quot;<b>@</b>&quot; command). Thus the command &quot;foo&quot; has the same effect as &quot;<b>@</b> foo.cmd&quot;.</p>
<p>Notation:</p>

<dl> 
<dt><b>...</b></dt> 
<dd>indicates zero or more repetitions</dd> 
<dt><b>[ ]</b></dt> 
<dd>enclosed arguments are optional</dd> 
<dt><b>node</b></dt> 
<dd>name of node or vector in network</dd> 
<dt><b>wnode</b></dt> 
<dd>name of node or vector in network, can include <b>'*'</b> wildcard which matches any sequence of zero or more characters. The pair of characters <b>'{'</b> and <b>'}'</b> denote iteration over the limits enclosed by it, for example: <b>name{1:10}</b> will expand into <i>name1, name2 ... name10.</i> A 3rd optional argument sets the stride, for example: <b>name{1:10:2}</b> will expand into <i>name1, name3, ... name7, name9.</i></dd> 
<dt><b>| comment...</b></dt> 
<dd>Lines beginning with vertical bar are treated as comments and ignored -- useful for comments or temporarily disabling certain commands in a command file.</dd>
</dl>
<p>Most commands take one or more node names as arguments. Whenever a node name is acceptable in a command line, one can also use the name of a bit vector. In this case, the command will be applied to each node of the vector (the &quot;<b>t</b>&quot; and &quot;<b>d</b>&quot; treat vectors specially, see below).</p>
<dl> 
<dt><b>vector </b><i>label node...</i><b></b></dt> 
<dd>Define a bit vector named &quot;label&quot; which includes the specified nodes. If you redefine a bit vector, any special attributes of the old vector (e.g., being on the display or trace list) are lost. Wild cards are not accepted in the list of node names since you would have no control over the order in which matching nodes would appear in the vector.</dd>
</dl>
<p>The simulator performs most commands silently. To find out what's happened you can use one of the following commands to examine the state of the network and/or the simulator.</p>
<dl> 
<dt><b>set </b><i>vector value</i><b></b></dt> 
<dd>Assign <i>value</i> to <i>vector.</i> For example, the following sequence of commands:</dd>
</dl> <p>	<b>vector </b>BUS bit.1 bit.2 bit.3</p>
<p>	<b>set </b>BUS 01x</p> <dl> 
 
<dd>The first command will define <i>BUS</i> to be a vector composed of nodes <i>bit.1, bit.2,</i> and <i>bit.3.</i> The second command will assign the following values:</dd>
</dl>

<p>		bit.1 = 0</p>
<p>		bit.2 = 1</p>
<p>		bit.3 = X</p>
<dl> 
 
<dd>Value can be any sequence of [0,1,h,H,l,L,x,X], and must be of the same length as the bit vector itself.</dd>
</dl>
<dl> 
<dt><b>d </b><i>[wnode]...</i><b></b></dt> 
<dd>Display. Without arguments displays the values all nodes and bit vectors currently on the display list (see <b>w</b> command). With arguments, only displays the nodes or bit vectors specified. See also the &quot;display&quot; command if you wish to have the display list printed out automatically at the end of certain simulation commands.</dd> 
<dt><b>w </b><i>[-]wnode...</i><b></b></dt> 
<dd>Watch/unwatch one or more nodes. Whenever a &quot;<b>d</b>&quot; command is given, each watched node will displayed like so:</dd>
<dd><b>node1=0 node2=X ...</b></dd></dl>

<p>To remove a node from the watched list, preface its name with a '-'. If <i>wnode</i> is the name of a bit vector, the values of the nodes which make up the vector will be displayed as follows:</p>
<dl> 
 
<dd><b>label=010100</b></dd>
</dl>

<p>where the first 0 is the value of first node in the list, the first 1 the value of the second node, etc.</p>
<dl> 
<dt><b>assert </b><i>wnode [mask] value</i><b></b></dt> 
<dd>Assert that the boolean value of the node or vector <i>wnode</i> is <i>value</i>. If the comparison fails, an error message is printed. If <i>mask</i> is given then only those bits corresponding to zero bits in <i>mask</i> take part in the comparison, any character other than 0 will skip that bit. The format of the error message is the following:</dd>
</dl>

<p>		(tty, 3): assertion failed on 'name' 10X10 (1010X)</p>
<dl> 
 
<dd>Where <i>name</i> is the name of the vector, followed by the actual value and the expected value enclosed in parenthesis. If a <i>mask</i> is specified, then bits that were not compared are printed as '-'.</dd>
</dl>
<dl> 
<dt><b>until wnode [mask] value count</b></dt> 
<dd>Acts just like the assert command except it requires an additional argument &lt;count&gt; which is the max number of clock cycles to run. Instead of just testing the current state, like assert, until tests for true and if false it runs clock cycles until condition becomes true or count runs out.</dd> 
<dt><b>ana </b><i>wnode...</i><b></b></dt> 
<dd>This is a shorthand for the <b>analyzer</b> command (described below).</dd> 
<dt><b>analyzer </b><i>wnode...</i><b></b></dt> 
<dd>Add the specified node(s)/vector(s) to the analyzer display list (see <a href="/docs/linux/man/3-irsim-analyzer/">irsim-analyzer</a>(3) for a detailed explanation). If the analyzer window does not exist, it will be created. If no arguments are given and the analyzer window already exists, nothing happens.</dd> 
<dt><b>Xdisplay </b><i>[host:display]</i><b></b></dt> 
<dd>You must be able to connect to an X-server to start the analyzer. If you haven't set up the <b>DISPLAY</b> environment variable properly, the analyzer command may fail. If this is the case you can use the <b>Xdisplay</b> command to set it from within the simulator. With no arguments, the name of the current X-server will be printed.</dd> 
<dt><b>clear</b></dt> 
<dd>Removes all nodes and vectors from the analyzer window. This command is most useful in command scripts for switching between different signals being displayed on the analyzer.</dd>
</dl>
<p>&quot;<b>?</b>&quot; and &quot;<b>!</b>&quot; allow the user to go both backwards and forwards through the network. This is a useful debugging aid.</p>
<dl> 
<dt><b>? </b><i>wnode...</i><b></b></dt> 
<dd>Prints a synopsis of the named nodes including their current values and the state of all transistors that affect the value of these nodes. This is the most common way of wandering through the network in search of what went wrong. <p>The output from the command <i>? out</i> looks like</p> </dd>
</dl> 
<p>out=0 (vl=0.3 vh=0.8) (0.100 pf) is computed from:</p>
<p>n-channel phi2=0 out=0 in=0 [1.0e+04, 1.3e+04, 8.7e+03]</p>
<p>pulled down by (a=1 b=1) [1.0e+04, 1.3e+04, 8.8e+03]</p>
<p>pulled up [4.0e+04, 7.4e+04, 4.0e+04]</p>
<p>The first line gives the node's name and current value, its low and high logic thresholds, user-specifed low-to-high and high-to-low propagation delays if present, and its capacitance if nonzero. Succeeding lines list the transistor whose sources or drains connect to this node: the transistor type (&quot;pulled down&quot; is an n-channel transistor connected to gnd, &quot;pulled up&quot; is a depletion pullup or p-channel transistor connected to vdd), the values of the gate, source, and drain nodes, and the modeling resistances. Simple chains of transistors with the same implant type are collapsed by the <i>-s</i> option into a single transistor with a &quot;compound&quot; gate; compound gates appear as a parenthesized list of nodes (e.g., the pulldown shown above). The three resistance values -- static, dynamic high, dynamic low -- are given in Kilo-ohms.</p>
<p>Finally, any pending events for a node are listed after the electrical information.</p> <dl> 
<dt><b>! </b><i>wnode...</i><b></b></dt> 
<dd>For each node in the argument list, print a list of transistors controlled by that node.</dd> 
<dt><b>tcap</b></dt> 
<dd> <p>Prints a list of all transistors with their source/drain shorted together or whose source/drain are connected to the power supplies. These transistors will have no effect on the simulation other than their gate capacitance load. Although transistors connected across the power supplies are real design errors, the simulator does not complain about them.</p> </dd>
</dl>
<p>Any node can be made an input -- the simulator will not change an input node's value until it is released. Usually on specific nodes -- inputs to the circuit -- are manipulated using the commands below, but you can fool with a subcircuit by forcing values on internal nodes just as easily.</p>
<dl> 
<dt><b>h </b><i>wnode...</i><b></b></dt> 
<dd>Force each node on the argument list to be a high (1) input. Overrides previous input commands if necessary.</dd> 
<dt><b>l </b><i>wnode...</i><b></b></dt> 
<dd>Like &quot;<b>h</b>&quot; except forces nodes to be a low (0) input.</dd> 
<dt><b>u </b><i>wnode...</i><b></b></dt> 
<dd>Like &quot;<b>h</b>&quot; except forces nodes to be a undefined (X) input.</dd> 
<dt><b>x </b><i>wnode...</i><b></b></dt> 
<dd>Removes nodes from whatever input list they happen to be on. The next simulation step will determine the correct node value from the surrounding circuit. This is the default state of most nodes. Note that this does not force nodes to have an &quot;X&quot; value -- it simply removes them from the input lists.</dd> 
<dt><b>inputs</b></dt> 
<dd>prints the high, low, and undefined input lists.   </dd>
</dl>
<p>It is possible to define a sequence of values for a node, and then cycle the circuit as many times as necessary to input each value and simulate the network. A similar mechanism is used to define the sequence of values each clock node goes through during a single cycle.</p>
<p>Each value is a list of characters (with no intervening blanks) chosen from the following:</p>
 <dl> 
<dt>1, h, H</dt> 
<dd>logic high (1)</dd> 
<dt>0, l, L</dt> 
<dd>logic low (0)</dd> 
<dt>u, U</dt> 
<dd>undefined (X)</dd> 
<dt>x, X</dt> 
<dd>remove node from input lists</dd>
</dl> <p>Presumably the length of the character list is the same as the size of the node/vector to which it will be assigned. Blanks (spaces and tabs) are used to separate values in a sequence. The sequence is used one value at a time, left to right. If more values are needed than supplied by the sequence, IRSIM just restarts the sequence again.</p>
<dl> 
<dt><b>V </b><i>[node [value...]]</i><b></b></dt> 
<dd>Define a vector of inputs for a node. After each cycle of an &quot;R&quot; command, the node is set to the next value specified in the sequence.</dd>
</dl>

<p>With no arguments, clears all input sequences (does not affect clock sequences however). With one argument, &quot;node&quot;, clears any input sequences for that node/vector.</p>
<dl> 
<dt><b>clock </b><i>[node [value...]]</i><b></b></dt> 
<dd>Define a phase of the clock. Each cycle, each node specified by a clock command must run through its respective values. For example,</dd>
</dl>

<p>		clock phi1 1 0 0 0</p>
<p>		clock phi2 0 0 1 0</p> <p>defines a simple 4-phase clock using nodes <i>phi1</i> and <i>phi2.</i> Alternatively one could have issued the following commands:</p>

<p>		vector clk phi1 phi2</p>
<p>		clock clk 10 00 01 00</p>
<p>With no arguments, clears all clock sequences. With one argument, &quot;node&quot;, clears any clock sequences for that node/vector.</p> <p>After input values have been established, their effect can be propagated through the network with the following commands. The basic simulated time unit is 0.1ns; all event times are quantized into basic time units. A simulation step continues until <i>stepsize</i> ns. have elapsed, and any events scheduled for that interval are processed. It is possible to build circuits which oscillate -- if the period of oscillation is zero, the simulation command will not return. If this seems to be the case, you can hit <b>&lt;ctrl-C&gt;</b> to return to the command interpreter. Note that if you do this while input is being taken from a file, the simulator will bring you to the top level interpreter, aborting all pending input from any command files.</p>
<p>When using the linear model (see the &quot;<b>model</b>&quot; command) transition times are estimated using an RC time constant calculated from the surrounding circuit. When using the switch model, transitions are scheduled with unit delay. These calculations can be overridden for a node by setting its tplh and tphl parameters which will then be used to determine the time for a transition.</p>
<dl> 
<dt><b>s </b><i>[n]</i><b></b></dt> 
<dd>Simulation step. Propagates new values for the inputs through the network, returns when <i>n</i> (default: <i>stepsize</i>) ns. have passed. If <i>n</i> is specified, it will temporarily override the <i>stepsize</i> value. Unlike previous versions, this value is NOT remembered as the default value for the <i>stepsize</i> parameter. If the display mode is &quot;automatic&quot;, the current display list is printed out on the completion of this command (see &quot;display&quot; command).</dd> 
<dt><b>c </b><i>[n]</i><b></b></dt> 
<dd>Cycle <i>n</i> times (default: 1) through the clock, as defined by the &quot;<b>clock</b>&quot; command. Each phase of the clock lasts <i>stepsize</i> ns. If the display mode is &quot;<i>automatic</i>&quot;, the current display list is printed out on the completion of this command (see &quot;<b>display</b>&quot; command).</dd> 
<dt><b>p</b></dt> 
<dd>Step the clock through one phase (or simulation step). For example, if the clock is defined as above</dd>
</dl>

<p>		clock phi1 1 0 0 0</p>
<p>		clock phi2 0 0 1 0</p> <p>then &quot;<b>p</b>&quot; will set phi1 to 1 and phi2 to 0, and then propagate the effects for one simulation step. The next time &quot;<b>p</b>&quot; is issued, phi1 and phi2 will both be set to 0, and the effects propagated, and so on. If the &quot;<b>c</b>&quot; command is issued after &quot;<b>p</b>&quot; has been used, the effect will be to step through the next 4 phases from where the &quot;<b>p</b>&quot; command left off.</p> <dl> 
<dt><b>R </b><i>[n]</i><b></b></dt> 
<dd>Run the simulator through <i>n</i> cycles (see the &quot;<b>c</b>&quot; command). If <i>n</i> is not present make the run as long as the longest sequence. If display mode is automatic (see &quot;<b>display</b>&quot; command) the display is printed at the end of each cycle. Each &quot;<b>R</b>&quot; command starts over at the beginning of the sequence defined for each node.</dd> 
<dt><b>back </b><i>time</i><b></b></dt> 
<dd>Move back to the specified time. This command restores circuit state as of <i>time</i>, effectively undoing any changes in between. Note that you can not move past any previously flushed out history (see <b>flush</b> command below) as the history mechanism is used to restore the network state. This command can be useful to undo a mistake in the input vectors or to re-simulate the circuit with a different debug level.</dd> 
<dt><b>path </b><i>wnode...</i><b></b></dt> 
<dd>display critical path(s) for last transition of the specified node(s). The critical path transitions are reported using the following format:</dd>
</dl>
<p>		<i>node</i><b> -&gt; </b><i>value</i><b> @ </b><i>time</i><b> (</b><i>delta</i><b>)</b><i></i></p>
<dl> 
 
<dd>where <i>node</i> is the name of the node, <i>value</i> is the value to which the node transitioned, <i>time</i> is the time at which the transition occurred, and <i>delta</i> is the delay through the node since the last transition. For example:</dd>
</dl>

<p>		critical path for last transition of Hit_v1:</p>
<p>			phi1-&gt; 1 @ 2900.0ns , node was an input</p>
<p>			PC_driver-&gt; 0 @ 2900.4ns (0.4ns)</p>
<p>			PC_b_q1-&gt; 1 @ 2904.0ns (3.6ns)</p>
<p>			tagDone_b_v1-&gt; 0 @ 2912.8ns (8.8ns)</p>
<p>			tagDone1_v1-&gt; 1 @ 2915.3ns (2.5ns)</p>
<p>			tagDone1_b_v1-&gt; 0 @ 2916.0ns (0.7ns)</p>
<p>			tagDone_v1-&gt; 1 @ 2918.4ns (2.4ns)</p>
<p>			tagCmp_b_v1-&gt; 0 @ 2922.1ns (3.7ns)</p>
<p>			tagCmp_v1-&gt; 1 @ 2923.0ns (0.9ns)</p>
<p>			Vbit_b_v1-&gt; 0 @ 2923.2ns (0.2ns)</p>
<p>			Hit_v1-&gt; 1 @ 2923.5ns (0.3ns)</p>
<dl> 
<dt><b>activity </b><i>from_time [to_time]</i><b></b></dt> 
<dd>print histogram showing amount of circuit activity in the specified time inteval. Actually only shows number of nodes which had their most recent transition in the interval.</dd> 
<dt><b>changes </b><i>from_time [to_time]</i><b></b></dt> 
<dd>print list of nodes which last changed value in the specified time interval.</dd> 
<dt><b>printp</b></dt> 
<dd>print list of all pending events sorted in time. The node associated with each event and the scheduled time is printed.</dd> 
<dt><b>printx</b></dt> 
<dd>print a list of all nodes with undefined (X) values.</dd>
</dl>
<p>Using the trace command, it is possible to get more detail about what's happening to a particular node. Much of what is said below is described in much more detail in &quot;Logic-level Simulation for VLSI Circuits&quot; by Chris Terman, available from Kluwer Academic Press. When a node is traced, the simulator reports each change in the node's value:</p>
<dl> 
 
<dd>	[event #100] node out.1: 0 -&gt; 1 @ 407.6ns</dd>
</dl>
<p>The event index is incremented for each event that is processed. The transition is reported as</p>
<p>	<i>old value</i><b> -&gt; </b><i>new value</i><b> @ </b><i>report time</i><b></b></p>
<p>Note that since the time the event is processed may differ from the event's report time, the report time for successive events may not be strictly increasing.</p>
<p>Depending on the debug level (see the &quot;<b>debug</b>&quot; command) each calculation of a traced node's value is reported:</p>

<p>	[event #99] node clk: 0 -&gt; 1 @ 400.2ns</p>
<p>	final_value( Load ) V=[0.00, 0.04] =&gt; 0</p>
<p>	..compute_tau( Load )</p>
<p>	{Rmin=2.2K Rdom=2.2K Rmax=2.2K} {Ca=0.06 Cd=0.17}</p>
<p>	tauA=0.1 tauD=0.4 ns</p>
<p>	[event #99: clk-&gt;1] transition for Load: 1 -&gt; 0 (tau=0.5ns, delay=0.6ns)</p>
<p>In this example, a calculation for node <i>Load</i> is reported. The calculation was caused by event 99 in which node clk went to 1. When using the linear model (as in this example) the report shows</p>
<p>	<i>current value</i><b> -&gt; </b><i>final value</i><b></b></p>
<p>The second line displays information regarding the final value (or dc) analysis for node &quot;Load&quot;; the minimum and maximum voltages as well as the final logical value (0 in this case).</p>
<p>The next three lines display timing analysis information used to estimate the delays. The meaning of the variables displayed can be found Chu's thesis: &quot;Improved Models for Switch-Level Simulation&quot;.</p>
<p>When the <i>final value</i> is reported as &quot;D&quot;, the node is not connected to an input and may be scheduled to decay from its current value to X at some later time (see the &quot;<b>decay</b><i>&quot; command).</i></p>
<p>&quot;tau&quot; is the calculated transition time constant, &quot;delta&quot; is when any consequences of the event will be computed; the difference in the two times is how IRSIM accounts for the shape of the transition waveform on subsequent stages (see reference given above for more details). The middle lines of the report indicate the Thevenin and capacitance parameters of the surrounding networks, i.e., the parameters on which the transition calculations are based.</p>
<dl> 
<dt><b>debug </b><i>[ev dc tau taup tw spk][off][all]</i><b></b></dt> 
<dd>Set debugging level. Useful for debugging simulator and/or circuit at various levels of the computation. The meaning of the various debug levels is as follows:</dd>
</dl> <dl> 
<dt><b>ev</b></dt> 
<dd>display event enqueueing and dequeueing.</dd> 
<dt><b>dc</b></dt> 
<dd>display dc calculation information.</dd> 
<dt><b>tau</b></dt> 
<dd>display time constant (timing) calculation.</dd> 
<dt><b>taup</b></dt> 
<dd>display second time constant (timing) calculation.</dd> 
<dt><b>tw</b></dt> 
<dd>display network parameters for each stage of the tree walk, this applies to <b>dc, tau</b>, and <b>taup</b>. This level of debugging detail is usually needed only when debugging the simulator.</dd> 
<dt><b>spk</b></dt> 
<dd>displays spike analysis information.</dd> 
<dt><b>all</b></dt> 
<dd>This is a shorthand for specifying all of the above.</dd> 
<dt><b>off</b></dt> 
<dd>This turns off all debugging information.</dd>
<dd>If a debug switch is on then during a simulation step, each time a watched node is encounted in some event, that fact is indicated to the user along with some event info. If a node keeps appearing in this prinout, chances are that its value is oscillating. Vice versa, if your circuit never settles (ie., it oscillates) , you can use the &quot;<b>debug</b>&quot; and &quot;<b>t</b>&quot; commands to find the node(s) that are causing the problem. <p>Without any arguments, the debug command prints the current debug level.</p> </dd></dl>
<dl> 
<dt><b>t </b><i>[-]wnode...</i><b></b></dt> 
<dd>set trace flag for node. Enables the various printouts described above. Prefacing the node name with '-' clear its trace flag. If &quot;wnode&quot; is the name of a vector, whenever any node of that vector changes value, the current time and the values of all traced vectors is printed. This feature is useful for watching the relative arrival times of values at nodes in an output vector.</dd>
</dl>
<p>System interface commands:</p>
<dl> 
<dt><b>&gt; </b><i>filename</i><b></b></dt> 
<dd>Write current state of each node into specified file. Useful for making a breakpoint in your simulation run. Only stores values so isn't really useful to &quot;dump&quot; a run for later use, i.e., the current input lists, pending events, etc. are NOT saved in the state file.</dd> 
<dt><b>&lt; </b><i>filename</i><b></b></dt> 
<dd>Read from specified file, reinitializing the value of each node as directed. Note that network must already exist and be identical to the network used to create the dump file with the &quot;&gt;&quot; command. These state saving commands are really provided so that complicated initializing sequences need only be simulated once.</dd> 
<dt><b>&lt;&lt; </b><i>filename</i><b></b></dt> 
<dd>Same as &quot;<b>&lt;</b>&quot; command, except that this command will restore the <i>input</i> status of the nodes as well. It does not, however, restore pending events.</dd> 
<dt><b>dumph </b><i>[filename]</i><b></b></dt> 
<dd>Write the history of the simulation to the specified file, that is; all transitions since time = 0. The resulting file is a machine-independent binary file, and contains all the required information to continue simulation at the time the dump takes place. If the filename isn't specified, it will be constructed by taking the name of the sim_file (from the command line) and appending &quot;.hist&quot; to it.</dd> 
<dt><b>readh </b><i>filename</i><b></b></dt> 
<dd>Read the specified history-dump file into the current network. This command will restore the state of the circuit to that of the dump file, overwriting the current state.</dd> 
<dt><b>flush </b><i>[time]</i><b></b></dt> 
<dd>If memory consumption due to history maintanance becomes prohibitive, this command can be used to free the memory consumed by the history up to the time specified. With no arguments, all history up to the current point in the simulation is freed. Flushing out the history may invalidate an incremental simulation and the portions flushed will no longer appear in the analyzer window.</dd> 
<dt><b>setpath </b><i>[path...]</i><b></b></dt> 
<dd>Set the search-path for command files. <i>Path</i> should be a sequence of directories to be searched for &quot;.cmd&quot; files, &quot;.&quot; meaning the current directory. For eaxmple:</dd>
</dl>
<p>	<b>setpath </b>. /usr/me/rsim/cmds /cad/lib/cmds</p>
<dl> 
 
<dd>With no arguments, it will print the current search-path. Initially this is just &quot;.&quot;.</dd>
</dl>
<dl> 
<dt><b>print </b><i>text...</i><b></b></dt> 
<dd>Simply prints the text on the user's console. Useful for keeping user posted of progress through a long command file.</dd> 
<dt><b>logfile </b><i>[filename]</i><b></b></dt> 
<dd>Create a logfile with the specified name, closing current log file if any; if no argument, just close current logfile. All output which appears on user's console will also be placed in the logfile. Output to the logfile is cleverly formatted so that logfiles themselves can serve as command files.</dd> 
<dt><b>setlog </b><i>[filename | off]</i><b></b></dt> 
<dd>Record all net changes, as well as resulting error messages, to the specified file (see &quot;<b>update</b>&quot; command). Net changes are always appended to the log-file, preceding each sequence of changes by the current date. If the argument is <i>off</i> then net-changes will not be logged. With no arguments, the name of the current log-file is printed. <p>The default is to always record net changes; if no filename is specified (using the &quot;<b>setlog</b>&quot; command) the default filename <i>irsim_changes.log</i> will be used. The log-files are formatted so that log-files may themselves be used as net-change files.</p> </dd> 
<dt><b>wnet </b><i>[filename]</i><b></b></dt> 
<dd>Write the current network to the specified file. If the filename isn't specified, it will be constructed by taking the name of the sim_file (from the command line) and appending &quot;.inet&quot; to it. The resulting file can be used in a future simulation run, as if it were a sim file. The file produced is a machine independent binary file, which is typically about 1/3 the size of the sim file and about 8 times faster to load.</dd> 
<dt><b>time </b><i>[command]</i><b></b></dt> 
<dd>With no argument, a summary of time used by the simulator is printed. If arguments are given the specified command is timed and a time summary is printed when the command completes. The format of the time summary is <i>U</i><b>u </b><i>S</i><b>s </b><i>E P</i><b>%</b><i> M</i><b>, where:</b></dd>
</dl>

<p>	<i>U</i> =&gt; User time in seconds</p>
<p>	<i>S</i> =&gt; System time in seconds</p>
<p>	<i>E</i> =&gt; Elapsed time, minutes:seconds</p>
<p>	<i>P</i> =&gt; Percentage of CPU time (((U + S)/E) * 100)</p>
<p>	<i>M</i> =&gt; Median text, data, and stack size use</p>
<dl> 
<dt><b>q</b></dt> 
<dd> <p>Terminate current input stream. If this is typed at top level, the simulator will exit back to the system; otherwise, input reverts to the previous input stream.</p> </dd> 
<dt><b>exit </b><i>[n]</i><b></b></dt> 
<dd>Exit to system, <i>n</i> is the reported status (default: 0).</dd>
</dl>
<p>Simulator parameters are set with the following commands. With no arguments, each of the commands simply prints the current value of the parameter.</p>
<dl> 
<dt><b>decay </b><i>[n]</i><b></b></dt> 
<dd>Set decay parameter to <i>n</i> ns. (default: 0). If non-zero, it tells the number of ns. it takes for charge on a node to decay to X. A value of 0 implies no decay at all. You cannot specify this parameters separately for each node, but this turns out not to be a problem. See &quot;<b>report</b>&quot; command.</dd> 
<dt><b>display </b><i>[-][cmdfile][automatic]</i><b></b></dt> 
<dd>set/reset the display modes, which are</dd>
</dl> <dl> 
<dt><b>cmdfile</b></dt> 
<dd>commands executed from command files are displayed to user before executing. The default is <i>cmdfile = OFF.</i></dd> 
<dt><b>automatic</b></dt> 
<dd>print out current display list (see &quot;<b>d</b>&quot; command) after completion of &quot;<b>s</b>&quot; or &quot;<b>c</b>&quot; command. The default is <i>automatic = ON.</i></dd>
<dd>Prefacing the previous commands with a &quot;-&quot; turns off that display option.</dd></dl>
<dl> 
<dt><b>model </b><i>[name]</i><b></b></dt> 
<dd>Set simulation model to one of the following:</dd>
</dl> <dl> 
<dt><b>switch</b></dt> 
<dd>Model transistors as voltage controlled switches. This model uses interval logic levels, without accounting for transistor resistances, so circuits with fighting transistors may not be accuratelly modelled. Delays may not reflect the <i>true</i> speed of the circuit as well.</dd> 
<dt><b>linear</b></dt> 
<dd>Model transistors as a resistor in series with a voltage controlled switch. This model uses a single-time-constant computed from the resulting RC network and uses a two-time-constant model to analyze charge sharing and spikes.</dd>
<dd>The default is the <b>linear</b> model. You can change the simulation model at any time -- even with events pending -- as only new calculations are affected. Without arguments, this command prints the current model name.</dd></dl>
<dl> 
<dt><b>report </b><i>[level]</i><b></b></dt> 
<dd>When level is nonzero, report all nodes which are set to X because of charge decay, regardless on whether they are being traced. Setting level to zero disables reporting, but not the decay itself (see &quot;<b>decay</b>&quot; command).</dd> 
<dt><b>stepsize </b><i>[n]</i><b></b></dt> 
<dd>Specify duration of simulation step or clock phase. <i>n is specified</i> in ns. (nanoseconds). Floating point numbers with up to 1 digit past the decimal point are allowed. Further decimals are truncated (i.e. 10.299 == 10.2).</dd> 
<dt><b>unitdelay </b><i>[n]</i><b></b></dt> 
<dd>When nonzero, force all transitions to take <i>n</i> ns. Setting the parameter to zero disables this feature. The resolution is the same as for the &quot;<b>stepsize</b>&quot; command.</dd> 
<dt><b>stats</b></dt> 
<dd>Print event statitistics, as follows:</dd>
</dl>

<p>		changes = 26077</p>
<p>		punts (cns) = 208 (34)</p>
<p>		punts = 0.79%, cons_punted = 16.35%</p>
<p>		nevents = 28012; evaluations = 27972</p>
<dl> 
 
<dd>Where <i>changes</i> is the total number of transitions recorded, <i>punts</i> is the number of punted events, <i>(cns)</i> is the number of consecutive punted events (a punted event that punted another event). The penultimate line shows the percentage of punted events with respect to the total number of events, and the percentage of consecutive punted events with respect to the number of punted events. The last line shows the total number of events (nevents) and the number of net evaluations.</dd>
</dl>
<p>Incremental simulation commands:</p>
<p><b>Irsim</b> supports incremental changes to the network and resimulation of the resulting network. This is done incrementally so that only the nodes affected by the changes, either directly or indirectly, are re-evaluated.</p>

<dl> 
<dt><b>update </b><i>filename</i><b></b></dt> 
<dd>Read net-change tokens from the specified file. The following net-change commands are available:  </dd>
</dl> <dl> 
<dt><b>a</b>dd</dt> 
<dd>type gate source drain length width [area]</dd> 
<dt><b>d</b>elete</dt> 
<dd>type gate source drain length width [area]</dd> 
<dt><b>m</b>ove</dt> 
<dd>type gate source drain length width [area] g s d</dd> 
<dt><b>c</b>ap</dt> 
<dd>node value</dd> 
<dt><b>N</b></dt> 
<dd>node metal-area poly-area diff-area diff-perim</dd> 
<dt><b>M</b></dt> 
<dd>node M2A M2P MA MP PA PP DA DP PDA PDP</dd> 
<dt><b>t</b>hresh</dt> 
<dd>node low high</dd> 
<dt><b>D</b>elay</dt> 
<dd>node tplh tphl</dd>
<dd>For a detailed dscription of this file see <a href="/docs/linux/man/5-netchange/">netchange</a>(5). Note that this is an experimental interface and is likely to change in the future.</dd> 
 
<dd>Note that this command doesn't resimulate the circuit so that it may leave the network in an inconsistent state. Usually this command will be followed by an <b>isim</b> command (see below), if that is not the case then it's up to the user to initialize the state of the circuit. This command exists only for historical reasons and will probably disappear in the future. It's use is discouraged.</dd></dl>
<dl> 
<dt><b>isim </b><i>[filename]</i><b></b></dt> 
<dd>Read net-change tokens from the specified file (see <a href="/docs/linux/man/5-netchange/">netchange</a>(5)) and incrementally resimulate the circuit up to the current simulation time (not supported yet).</dd> 
<dt><b>ires </b><i>n</i><b></b></dt> 
<dd>The incremental algorithm keeps track of nodes deviating from their past behavior as recorded in the network history. During resimulation, a node is considered to deviate from its history if it's new state is found to be different within <i>n</i> ns of its previous state. This command allows for changing the incremental resolution. With no arguments, it will print the current resolution. The default resolution is 0 ns.</dd> 
<dt><b>powlogfile </b><i>[filename]</i><b></b></dt> 
<dd>Opens <i>filename</i> for writing nodal transition reports. The format of the report is the same you get when you trace a node normally. With no arguments powlogfile just closes the opened logfile and prints out a power dissipation summary. Nodal transitions in inputs are <b>not</b> included in the transition count.</dd> 
<dt><b>powtrace </b><i>[[-]node...]</i><b></b></dt> 
<dd>The syntax of this command is the same as the normal <b>t</b> (trace) command. If you want to trace and report power dissipation for all the nodes just use powtrace *. Use powtrace <b>-node</b> if you want to exclude some nodes.</dd> 
<dt><b>powstep</b></dt> 
<dd>Toggles whether dynamic power estimation is displayed after each timestep. The ynamic power displayed will only be for the nodes that have been selected using the <b>powtrace</b> command.</dd> 
<dt><b>vsupply </b><i>voltage</i><b></b></dt> 
<dd>Sets the <b>V</b> variable for use in the <b>P=CV^2/(2t)</b> expression where <b>C</b> is capacitance switched, and <b>t</b> is the timestep. The default value for vsupply is 5.0 Volts.</dd> 
<dt><b>sumcap</b></dt> 
<dd>Gives a sum of <b>all</b> nodal capcitances, <b>not</b> just those selected with the <b>powtrace</b> command.     </dd>
</dl> <h2>SEE ALSO</h2>
<p>presim(1) (now obsolete)</p>
<p>rsim(1)</p>
<p><a href="/docs/linux/man/3-irsim-analyzer/">irsim-analyzer</a>(3)</p>
<p><a href="/docs/linux/man/5-sim/">sim</a>(5)</p>
<p><a href="/docs/linux/man/5-netchange/">netchange</a>(5)</p>
