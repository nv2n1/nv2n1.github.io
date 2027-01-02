---
title: "linuxcncrsh(1)"
name: "linuxcncrsh"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linuxcncrsh/"
description: "linuxcncrsh – text-mode interface for commanding LinuxCNC over the network"
---

<p>linuxcncrsh – text-mode interface for commanding LinuxCNC over the network</p> <h2>SYNOPSIS</h2>
<pre><code>linuxcncrsh [OPTIONS] [-- LINUXCNC_OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>linuxcncrsh</b> is a user interface for LinuxCNC. Instead of popping up a GUI window like AXIS(1) and Touchy(1) do, it processes text-mode commands that it receives via the network. A human (or a program) can interface with <b>linuxcncrsh</b> using <a href="/docs/linux/man/1-telnet/">telnet</a>(1), <a href="/docs/linux/man/1-nc/">nc</a>(1) or similar programs.</p>
<p>All features of LinuxCNC are available via the <b>linuxcncrsh</b> interface.</p> <h2>OPTIONS</h2>
<p><b>-p,--port PORT_NUMBER</b></p>
<p>Specify the port for linuxcncrsh to listen on. Defaults to 5007 if omitted.</p>
<p><b>-n,--name SERVER_NAME</b></p>
<p>Sets the server name that linuxcncrsh will use to identify itself during handshaking with a new client. Defaults to EMCNETSVR if omitted.</p>
<p><b>-w,--connectpw PASSWORD</b></p>
<p>Specify the connection password to use during handshaking with a new client. Note that the password is sent in the clear, so it can be read by anyone who can read packets on the network between the server and the client. Defaults to EMC if omitted.</p>
<p><b>-e,--enablepw PASSWORD</b></p>
<p>Specify the password required to enable LinuxCNC via linuxcncrsh. Note that the password is sent in the clear, so it can be read by anyone who can read packets on the network between the server and the client. Defaults to EMCTOO if omitted.</p>
<p><b>-s,--sessions MAX_SESSIONS</b></p>
<p>Specify the maximum number of simultaneous connections. Defaults to -1 (no limit) if not specified.</p>
<p>In addition to the options listed above, linuxcncrsh accepts an optional special LINUXCNC_OPTION at the end:</p>
<p><b>-ini LINUXCNC_INI_FILE</b></p>
<p>LinuxCNC INI file to use. The -ini option <b>must</b> be preceded by two dashes: &quot;--&quot;. Defaults to emc.ini if omitted.</p> <h2>Starting linuxcncrsh</h2>
<p>To use linuxcncrsh instead of a normal LinuxCNC GUI like AXIS or Touchy, specify it in your INI file like this:</p> <p><b>[DISPLAY]</b></p>
<p><b>DISPLAY=linuxcncrsh</b></p> <p>To use linuxcncrsh in addition to a normal GUI, you can either start it at the end of your HAL file, or run it by hand in a terminal window.</p>
<p>To start it from HAL, add a line like this to the end of your HAL file:</p> <p><b>loadusr linuxcncrsh [OPTIONS] [-- LINUXCNC_OPTIONS]</b></p> <p>To start it from the terminal, run linuxcncrsh manually like this:</p> <p><b>linuxcncrsh [OPTIONS] [-- LINUXCNC_OPTIONS]</b></p> <h2>Connecting</h2>
<p>Once LinuxCNC is up and linuxcncrsh is running, you can connect to it using <b>telnet</b> or <b>nc</b> or similar:</p> <p><b>telnet HOST PORT</b></p>
<p>HOST is the hostname or IP address of the computer running linuxcncrsh, and PORT is the port it's listening on (5007 if you did not give linuxcncrsh the --port option).</p> <h2>Network protocol</h2>
<p>linuxcncrsh accepts TCP connections on the port specified by the --port option, or 5007 if not specified.</p>
<p>The client sends requests, and the linuxcncrsh server returns replies. Requests consist of a command word followed by optional command-specific parameters. Requests and most request parameters are case insensitive. The exceptions are passwords, file paths and text strings.</p>
<p>Requests to linuxcncrsh are terminated with line endings, any combination of one or more '\r' and '\n' characters. Replies from linuxcncrsh are terminated with the sequence '\r\n'.</p>
<p>The supported commands are as follows:</p>
<p><b>hello &lt;password&gt; &lt;client&gt; &lt;version&gt;</b></p>
<p>&lt;password&gt; must match linuxcncrsh's connect password, or &quot;EMC&quot; if no --connectpw was supplied. The three arguments may not contain whitespace. If a valid password was entered the server will respond with:</p><p><i>HELLO ACK &lt;ServerName&gt; &lt;ServerVersion&gt;</i></p>
<p>If an invalid password or any other syntax error occurs then the server responds with:</p>
<p><i>HELLO NAK</i></p> <p><b>get &lt;subcommand&gt; [&lt;parameters&gt;]</b></p>
<p>The get command takes one of the LinuxCNC sub-commands (described in the section <b>LinuxCNC Subcommands</b>, below) and zero or more additional subcommand-specific parameters.</p>
<p><b>set &lt;subcommand&gt; &lt;parameters&gt;</b></p>
<p>The set command takes one of the LinuxCNC sub-commands (described in the section <b>LinuxCNC Subcommands</b>, below) and one or more additional parameters.</p>
<p><b>quit</b></p>
<p>The quit command disconnects the associated socket connection.</p>
<p><b>shutdown</b></p>
<p>The shutdown command tells LinuxCNC to shutdown and disconnect the session. This command may only be issued if the Hello has been successfully negotiated and the connection has control of the CNC (see <b>enable</b> subcommand in the <b>LinuxCNC Subcommands</b> section, below).</p>
<p><b>help</b></p>
<p>The help command will return help information in text format over the connection. If no parameters are specified, it will itemize the available commands. If a command is specified, it will provide usage information for the specified command. Help will respond regardless of whether a &quot;Hello&quot; has been successfully negotiated.</p> <h2>LinuxCNC Subcommands</h2>
<p>Subcommands for <b>get</b> and <b>set</b> are:</p>
<p><b>echo {on|off}</b></p>
<p>With get, any on/off parameter is ignored and the current echo state is returned. With set, sets the echo state as specified. Echo defaults to on when the connection is first established. When echo is on, all commands will be echoed upon receipt. This state is local to each connection.</p>
<p><b>verbose {on|off}</b></p>
<p>With get, any on/off parameter is ignored and the current verbose state is returned. With set, sets the verbose state as specified. When verbose mode is on, all set commands return positive acknowledgement in the form SET &lt;COMMAND&gt; ACK, and text error messages will be issued (FIXME: I don't know what this means). The verbose state is local to each connection, and starts out OFF on new connections.</p>
<p><b>enable {&lt;passwd&gt;|off}</b></p>
<p>The session's enable state indicates whether the current connection is enabled to perform control functions. With get, any parameter is ignored, and the current enable state is returned. With set and a valid password matching linuxcncrsh's --enablepw (EMCTOO if not specified), the current connection is enabled for control functions. &quot;OFF&quot; may not be used as a password and disables control functions for this connection.</p>
<p><b>config [TBD]</b></p>
<p>Unused, ignore for now.</p>
<p><b>comm_mode {ascii|binary}</b></p>
<p>With get, any parameter is ignored and the current communications mode is returned. With set, will set the communications mode to the specified mode. The ASCII mode is the text request/reply mode, the binary protocol is not currently designed or implemented.</p>
<p><b>comm_prot &lt;version&gt;</b></p>
<p>With get, any parameter is ignored and the current protocol version used by the server is returned. With set, sets the server to use the specified protocol version, provided it is lower than or equal to the highest version number supported by the server implementation.</p>
<p><b>inifile</b></p>
<p>Not currently implemented! With get, returns the string &quot;emc.ini&quot;. Should return the full path and file name of the current configuration INI file. Setting this does nothing.</p>
<p><b>plat</b></p>
<p>With get, returns the string &quot;Linux&quot;.</p>
<p><b>ini &lt;var&gt; &lt;section&gt;</b></p>
<p>Not currently implemented, do not use! Should return the string value of &lt;var&gt; in section &lt;section&gt; of the INI file.</p>
<p><b>debug &lt;value&gt;</b></p>
<p>With get, any parameter is ignored and the current integer value of EMC_DEBUG is returned. Note that the value of EMC_DEBUG returned is the from the UI's INI file, which may be different than emc's INI file. With set, sends a command to the EMC to set the new debug level, and sets the EMC_DEBUG global here to the same value. This will make the two values the same, since they really ought to be the same.</p>
<p><b>set_wait {received|done}</b></p>
<p>The set_wait setting controls the wait after receiving a command. It can be &quot;received&quot; (after the command was sent and received) or &quot;done&quot; (after the command was done). With get, any parameter is ignored and the current set_wait setting is returned. With set, set the set_wait setting to the specified value.</p>
<p><b>wait {received|done}</b></p>
<p>With set, force a wait for the previous command to be received, or done.</p>
<p><b>set_timeout &lt;timeout&gt;</b></p>
<p>With set, set the timeout for commands to return to &lt;timeout&gt; seconds. Timeout is a real number. If it's &lt;= 0.0, it means wait forever. Default is 0.0, wait forever.</p>
<p><b>update {none|auto}</b></p>
<p>The update mode controls whether to return fresh or stale values for &quot;get&quot; requests. When the update mode is &quot;none&quot; it returns stale values, when it's &quot;auto&quot; it returns fresh values. Defaults to &quot;auto&quot; for new connections. Set this to &quot;none&quot; if you like to be confused.</p>
<p><b>error</b></p>
<p>With get, returns the current error string, or &quot;ok&quot; if no error.</p>
<p><b>operator_display</b></p>
<p>With get, returns the current operator display string, or &quot;ok&quot; if none.</p>
<p><b>operator_text</b></p>
<p>With get, returns the current operator text string, or &quot;ok&quot; if none.</p>
<p><b>time</b></p>
<p>With get, returns the time, in seconds, from the start of the epoch. This starting time depends on the platform.</p>
<p><b>estop {on|off}</b></p>
<p>With get, ignores any parameters and returns the current estop setting as &quot;on&quot; or &quot;off&quot;. With set, sets the estop as specified. E-stop &quot;on&quot; means the machine is in the estop state and won't run.</p>
<p><b>machine {on|off}</b></p>
<p>With get, ignores any parameters and returns the current machine power setting as &quot;on&quot; or &quot;off&quot;. With set, sets the machine on or off as specified.</p>
<p><b>mode {manual|auto|mdi}</b></p>
<p>With get, ignores any parameters and returns the current machine mode. With set, sets the machine mode as specified.</p>
<p><b>mist {on|off}</b></p>
<p>With get, ignores any parameters and returns the current mist coolant setting. With set, sets the mist setting as specified.</p>
<p><b>flood {on|off}</b></p>
<p>With get, ignores any parameters and returns the current flood coolant setting. With set, sets the flood setting as specified.</p>
<p><b>lube {on|off}</b></p>
<p>With get, ignores any parameters and returns the current lube pump setting. With set, sets the lube pump setting as specified.</p>
<p><b>lube_level</b></p>
<p>With get, returns the lubricant level sensor reading as &quot;ok&quot; or &quot;low&quot;. With set, mocks you for wishful thinking.</p>
<p><b>spindle {forward|reverse|increase|decrease|constant|off}</b></p>
<p>With get, any parameter is ignored and the current spindle state is returned as &quot;forward&quot;, &quot;reverse&quot;, &quot;increase&quot;, &quot;decrease&quot;, or &quot;off&quot;. With set, sets the spindle as specified. Note that &quot;increase&quot; and &quot;decrease&quot; will cause a speed change in the corresponding direction until a &quot;constant&quot; command is sent.</p>
<p><b>brake {on|off}</b></p>
<p>With get, any parameter is ignored and the current brake setting is returned. With set, the brake is set as specified.</p>
<p><b>tool</b></p>
<p>With get, returns the id of the currently loaded tool.</p>
<p><b>tool_offset</b></p>
<p>With get, returns the currently applied tool length offset.</p>
<p><b>load_tool_table &lt;file&gt;</b></p>
<p>With set, loads the tool table specified by &lt;file&gt;.</p>
<p><b>home {0|1|2|...} | -1</b></p>
<p>With set, homes the indicated joint or, if -1, homes all joints.</p>
<p><b>jog_stop joint_number|axis_letter</b></p>
<p>With set, stop any in-progress jog on the specified joint or axis. If TELEOP_ENABLE is NO, use joint_number; If TELEOP_ENABLE is YES, use axis_letter.</p>
<p><b>jog joint_number|axis_letter &lt;speed&gt;</b></p>
<p>With set, jog the specified joint or axis at &lt;speed&gt;; sign of speed is direction. If TELEOP_ENABLE is NO, use joint_number; If TELEOP_ENABLE is YES, use axis_letter.</p>
<p><b>jog_incr jog_number|axis_letter &lt;speed&gt; &lt;incr&gt;</b></p>
<p>With set, jog the indicated joint or axis by increment &lt;incr&gt; at the &lt;speed&gt;; sign of speed is direction. If TELEOP_ENABLE is NO, use joint_number; If TELEOP_ENABLE is YES, use axis_letter.</p>
<p><b>feed_override &lt;percent&gt;</b></p>
<p>With get, any parameter is ignored and the current feed override is returned (as a percentage of commanded feed). With set, sets the feed override as specified.</p>
<p><b>spindle_override &lt;percent&gt;</b></p>
<p>With get, any parameter is ignored and the current spindle override is returned (as a percentage of commanded speed). With set, sets the spindle override as specified.</p>
<p><b>abs_cmd_pos [{0|1|...}]</b></p>
<p>With get, returns the specified axis' commanded position in absolute coordinates. If no axis is specified, returns all axes' commanded absolute position.</p>
<p><b>abs_act_pos [{0|1|...}]</b></p>
<p>With get, returns the specified axis' actual position in absolute coordinates. If no axis is specified, returns all axes' actual absolute position.</p>
<p><b>rel_cmd_pos [{0|1|...}]</b></p>
<p>With get, returns the specified axis' commanded position in relative coordinates, including tool length offset. If no axis is specified, returns all axes' commanded relative position.</p>
<p><b>rel_act_pos [{0|1|...}]</b></p>
<p>With get, returns the specified axis' actual position in relative coordinates, including tool length offset. If no axis is specified, returns all axes' actual relative position.</p>
<p><b>joint_pos [{0|1|...}]</b></p>
<p>With get, returns the specified joint's actual position in absolute coordinates, excluding tool length offset. If no joint is specified, returns all joints' actual absolute position.</p>
<p><b>pos_offset [{X|Y|Z|R|P|W}]</b></p>
<p>With get, returns the position offset associated with the world coordinate provided.</p>
<p><b>joint_limit [{0|1|...}]</b></p>
<p>With get, returns limit status of the specified joint as &quot;ok&quot;, &quot;minsoft&quot;, &quot;minhard&quot;, &quot;maxsoft&quot;, or &quot;maxhard&quot;. If no joint number is specified, returns the limit status of all joints.</p>
<p><b>joint_fault [{0|1|...}]</b></p>
<p>With get, returns the fault status of the specified joint as &quot;ok&quot; or &quot;fault&quot;. If no joint number is specified, returns the fault status of all joints.</p>
<p><b>joint_homed [{0|1|...}]</b></p>
<p>With get, returns the homed status of the specified joint as &quot;homed&quot; or &quot;not&quot;. If no joint number is specified, returns the homed status of all joints.</p>
<p><b>mdi &lt;string&gt;</b></p>
<p>With set, sends &lt;string&gt; as an MDI command.</p>
<p><b>task_plan_init</b></p>
<p>With set, initializes the program interpreter.</p>
<p><b>open &lt;filename&gt;</b></p>
<p>With set, opens the named file. The &lt;filename&gt; is opened by linuxcnc, so it should either be an absolute path or a relative path starting in the LinuxCNC working directory (the directory of the active INI file).</p>
<p><b>run [&lt;StartLine&gt;]</b></p>
<p>With set, runs the opened program. If no StartLine is specified, runs from the beginning. If a StartLine is specified, start line, runs from that line. A start line of -1 runs in verify mode.</p>
<p><b>pause</b></p>
<p>With set, pause program execution.</p>
<p><b>resume</b></p>
<p>With set, resume program execution.</p>
<p><b>abort</b></p>
<p>With set, abort program or MDI execution.</p>
<p><b>step</b></p>
<p>With set, step the program one line.</p>
<p><b>program</b></p>
<p>With get, returns the name of the currently opened program, or &quot;none&quot;.</p>
<p><b>program_line</b></p>
<p>With get, returns the currently executing line of the program.</p>
<p><b>program_status</b></p>
<p>With get, returns &quot;idle&quot;, &quot;running&quot;, or &quot;paused&quot;.</p>
<p><b>program_codes</b></p>
<p>With get, returns the string for the currently active program codes.</p>
<p><b>joint_type [&lt;joint&gt;]</b></p>
<p>With get, returns &quot;linear&quot;, &quot;angular&quot;, or &quot;custom&quot; for the type of the specified joint (or for all joints if none is specified).</p>
<p><b>joint_units [&lt;joint&gt;]</b></p>
<p>With get, returns &quot;inch&quot;, &quot;mm&quot;, &quot;cm&quot;, or &quot;deg&quot;, &quot;rad&quot;, &quot;grad&quot;, or &quot;custom&quot;, for the corresponding native units of the specified joint (or for all joints if none is specified). The type of the axis (linear or angular) is used to resolve which type of units are returned. The units are obtained heuristically, based on the EMC_AXIS_STAT::units numerical value of user units per mm or deg. For linear joints, something close to 0.03937 is deemed &quot;inch&quot;, 1.000 is &quot;mm&quot;, 0.1 is &quot;cm&quot;, otherwise it's &quot;custom&quot;. For angular joints, something close to 1.000 is deemed &quot;deg&quot;, PI/180 is &quot;rad&quot;, 100/90 is &quot;grad&quot;, otherwise it's &quot;custom&quot;.</p>
<p><b>program_units</b></p>
<p>Synonym for program_linear_units.</p>
<p><b>program_linear_units</b></p>
<p>With get, returns &quot;inch&quot;, &quot;mm&quot;, &quot;cm&quot;, or &quot;none&quot;, for the corresponding linear units that are active in the program interpreter.</p>
<p><b>program_angular_units</b></p>
<p>With get, returns &quot;deg&quot;, &quot;rad&quot;, &quot;grad&quot;, or &quot;none&quot; for the corresponding angular units that are active in the program interpreter.</p>
<p><b>user_linear_units</b></p>
<p>With get, returns &quot;inch&quot;, &quot;mm&quot;, &quot;cm&quot;, or &quot;custom&quot;, for the corresponding native user linear units of the LinuxCNC trajectory level. This is obtained heuristically, based on the EMC_TRAJ_STAT::linearUnits numerical value of user units per mm. Something close to 0.03937 is deemed &quot;inch&quot;, 1.000 is &quot;mm&quot;, 0.1 is &quot;cm&quot;, otherwise it's &quot;custom&quot;.</p>
<p><b>user_angular_units</b></p>
<p>Returns &quot;deg&quot;, &quot;rad&quot;, &quot;grad&quot;, or &quot;custom&quot; for the corresponding native user angular units of the LinuxCNC trajectory level. Like with linear units, this is obtained heuristically.</p>
<p><b>display_linear_units</b></p>
<p>With get, returns &quot;inch&quot;, &quot;mm&quot;, &quot;cm&quot;, or &quot;custom&quot;, for the linear units that are active in the display. This is effectively the value of linearUnitConversion.</p><p><b>display_angular_units</b></p><p>With get, returns &quot;deg&quot;, &quot;rad&quot;, &quot;grad&quot;, or &quot;custom&quot;, for the angular units that are active in the display. This is effectively the value of angularUnitConversion.</p>
<p><b>linear_unit_conversion {inch|mm|cm|auto}</b></p>
<p>With get, any parameter is ignored and the active unit conversion is returned. With set, sets the unit to be displayed. If it's &quot;auto&quot;, the units to be displayed match the program units.</p>
<p><b>angular_unit_conversion {deg|rad|grad|auto}</b></p>
<p>With get, any parameter is ignored and the active unit conversion is returned. With set, sets the units to be displayed. If it's &quot;auto&quot;, the units to be displayed match the program units.</p>
<p><b>probe_clear</b></p>
<p>With set, clear the probe tripped flag.</p>
<p><b>probe_tripped</b></p>
<p>With get, return the probe state - has the probe tripped since the last clear?</p>
<p><b>probe_value</b></p>
<p>With get, return the current value of the probe signal.</p>
<p><b>probe</b></p>
<p>With set, move toward a certain location. If the probe is tripped on the way stop motion, record the position and raise the probe tripped flag.</p>
<p><b>teleop_enable [on|off]</b></p>
<p>With get, any parameter is ignored and the current teleop mode is returned. With set, sets the teleop mode as specified.</p>
<p><b>kinematics_type</b></p>
<p>With get, returns the type of kinematics functions used (identity=1, serial=2, parallel=3, custom=4).</p>
<p><b>override_limits {on|off}</b></p>
<p>With get, any parameter is ignored and the override_limits setting is returned. With set, the override_limits parameter is set as specified. If override_limits is on, disables end of travel hardware limits to allow jogging off of a limit. If parameters is off, then hardware limits are enabled.</p>
<p><b>optional_stop {0|1}</b></p>
<p>With get, any parameter is ignored and the current &quot;optional stop on M1&quot; setting is returned. With set, the setting is set as specified.</p> <h2>Example Session</h2>
<p>This section shows an example session to the local machine (<b>localhost</b>). Bold items are typed by you, non-bold is machine output. Default values are shown for --port PORT_NUMBER (<b>5007</b>), --conectpw PASSWORD (<b>EMC</b>), and --enablepw PASSWORD (<b>EMCTOO</b>).</p>
<p>The user connects to linuxcncrsh, handshakes with the server (hello), enables machine commanding from this session (set enable), brings the machine out of E-stop (set estop off) and turns it on (set machine on), homes all the axes, switches the machine to mdi mode, sends an MDI G-code command, then disconnects and shuts down LinuxCNC.</p>
<p>&gt; <b>telnet localhost 5007</b> <br/> Trying 127.0.0.1... <br/> Connected to 127.0.0.1 <br/> Escape character is '^]'. <br/> <b>hello EMC user-typing-at-telnet 1.0</b> <br/> HELLO ACK EMCNETSVR 1.1 <br/> <b>set enable EMCTOO</b> <br/> set enable EMCTOO <br/> <b>set mode manual</b> <br/> set mode manual <br/> <b>set estop off</b> <br/> set estop off <br/> <b>set machine on</b> <br/> set machine on <br/> <b>set home 0</b> <br/> set home 0 <br/> <b>set home 1</b> <br/> set home 1 <br/> <b>set home 2</b> <br/> set home 2 <br/> <b>set mode mdi</b> <br/> set mode mdi <br/> <b>set mdi g0x1</b> <br/> set mdi g0x1 <br/> <b>help</b> <br/> help <br/> Available commands: <br/> Hello &lt;password&gt; &lt;client name&gt; &lt;protocol version&gt; <br/> Get &lt;emc command&gt; <br/> Set &lt;emc command&gt; <br/> Shutdown <br/> Help &lt;command&gt; <br/> <b>help get</b> <br/> help get <br/> Usage: Get &lt;emc command&gt; <br/> Get commands require that a hello has been successfully negotiated. <br/> Emc command may be one of: <br/> Abs_act_pos <br/> Abs_cmd_pos <br/> <b> ... </b> <br/> <b>shutdown</b> <br/> shutdown <br/> Connection closed by foreign host.</p>
