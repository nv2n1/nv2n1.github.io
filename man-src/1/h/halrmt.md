---
title: "halrmt(1)"
name: "halrmt"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halrmt/"
description: "halrmt – remote-control interface for LinuxCNC"
---

<p>halrmt – remote-control interface for LinuxCNC</p> <h2>SYNOPSIS</h2>
<pre><code>halrmt [--port &lt;port number&gt;] [--name &lt;server name&gt;] [--connectpw &lt;password&gt;] [--enablepw &lt;password&gt;] [--sessions &lt;max sessions&gt;] [-ini &lt;INI file&gt;]</code></pre><h2>OPTIONS</h2><p> With -- --port Waits for socket connections (telnet) on specified socket, without port <br/> specification it uses default port 5006. (note: linuxcncrsh uses 5007 as default) <br/> With -- --name &lt;server name&gt; Sets the server name to specified name for Hello. <br/> With -- --connectpw &lt;password&gt; Sets the connection password to 'password'. Default EMC <br/> With -- --enablepw &lt;password&gt; Sets the enable password to 'password'. Default EMCTOO <br/> With -- --sessions &lt;max sessions&gt; Sets the maximum number of simultaneous connextions <br/> to max sessions. Default is no limit (-1). <br/> With -- -ini <i>&lt;INI file&gt;</i>, uses the specified <i>INI file</i> instead of the default emc.ini.</p>
 <h2>DESCRIPTION</h2>
<p><b>halrmt</b> supports six commands of which the commands <i>set</i> and <i>get</i> contain HAL specific sub-commands based on the commands supported by <i>halcmd</i>. Commands and most parameters are not case sensitive. The exceptions are passwords, file paths and text strings.</p>
<p>The supported commands are as follows:</p>
<p><b>HELLO</b></p>
<p>Hello &lt;password&gt; &lt;client&gt; &lt;version&gt;</p>
<p>If a valid password was entered the server will respond with</p>
<p> <br/> HELLO ACK &lt;Server Name&gt; &lt;Server Version&gt;</p>
<p>Where server name and server version are looked up from the implementation. if an invalid password or any other syntax error occurs then the server responds with:</p>
<p> <br/> HELLO NAK</p>
<p><b>Get</b></p>
<p>The get command includes one of the HAL sub-commands, described below and zero or more additional parameters.</p>
<p><b>Set</b></p>
<p>The set command inclides one of the HAL sub-commands, described below and one or more additional parameters.</p>
<p><b>Quit</b></p>
<p>The quit command disconnects the associated socket connection.</p>
<p><b>Shutdown</b></p>
<p>The shutdown command tells LinuxCNC to shut down before quitting the connection. This command may only be issued if the Hello has been successfully negotiated and the connection has control of the CNC (see enable sub-command below). This command has no parameters.</p>
<p><b>Help</b></p>
<p>The help command will return help information in text format over the telnet connection. If no parameters are specified, it will itemize the available commands. If a command is specified, it will provide usage information for the specified command. Help will respond regardless of whether a &quot;Hello&quot; has been successfully negotiated.</p>
<p><b>HAL sub-commands:</b></p>
<p> <br/> echo on | off With get will return the current echo state, with set, sets the echo state. When echo is on, all commands will be echoed upon receipt. This state is local to each connection.</p>
<p> <br/> verbose on | off With get will return the current verbose state, with set, sets the verbose state. When in verbose mode is on, all set commands return positive acknowledgement in the form SET &lt;COMMAND&gt; ACK. In addition, text error messages will be issued when in verbose mode. This state is local to each connection.</p>
<p> <br/> enable &lt;pwd&gt; | off With get will return On or Off to indicate whether the current connection is enabled to perform control functions. With set and a valid password, the current connection is enabled for control functions. &quot;OFF&quot; may not be used as a password and disables control functions for this connection.</p>
<p> <br/> config [TBD]</p>
<p> <br/> comm_mode ascii | binary With get, will return the current communications mode. With set, will set the communications mode to the specified mode. The binary protocol is TBD.</p>
<p> <br/> comm_prot &lt;version no&gt; With get, returns the current protocol version used by the server, with set, sets the server to use the specified protocol version, provided it is lower than or equal to the highest version number supported by the server implementation.</p>
<p> <br/> Comps [&lt;substring&gt;]</p>
<p>Get only, returns all components beginning with the specified substring. If no substring is specified then it returns all components.</p>
<p> <br/> Pins [&lt;substring&gt;]</p>
<p>Get only, returns all information about all pins beginning with the specified substring. If no substring is specified then it returns all pins.</p>
<p> <br/> PinVals [&lt;substring&gt;]</p>
<p>Get only, returns only value information about all pins beginning with the specified substring. If no substring is specified then it returns all pins.</p>
<p> <br/> Signals [&lt;substring&gt;]</p>
<p>Get only, returns all information about all signals beginning with the specified substring. If no substring is specified then it returns all signals.</p>
<p> <br/> SigVals [&lt;substring&gt;]</p>
<p>Get only, returns only value information about all signals beginning with the specified substring. If no substring is specified then it returns all pins.</p>
<p> <br/> Params [&lt;substring&gt;]</p>
<p>Get only, returns all information about all parameters beginning with the specified substring. If no substring is specified then it returns all parameters.</p>
<p> <br/> ParamVals [&lt;substring&gt;]</p>
<p>Get only, returns only value information about all parameters beginning with the specified substring. If no substring is specified then it returns all pins parameters.</p>
<p> <br/> Functs [&lt;substring&gt;]</p>
<p>Get only, returns all information about all functions beginning with the specified substring. If no substring is specified then it returns all functions.</p>
<p> <br/> Threads</p>
<p>Get only, returns all information about all functions.</p>
<p> <br/> Comp &lt;name&gt;</p>
<p>Get only, returns the component matching the specified name.</p>
<p> <br/> Pin &lt;name&gt;</p>
<p>Get only, returns all information about the pin matching the specified name.</p>
<p> <br/> PinVal &lt;name&gt;</p>
<p>Get only, returns the value of the pin matching the specified name.</p>
<p> <br/> Sig &lt;name&gt;</p>
<p>Get only, returns all information about the pin matching the specified name.</p>
<p> <br/> SigVal &lt;name&gt;</p>
<p>Get only, returns just the value of the signal matching the specified name.</p>
<p> <br/> Param &lt;name&gt;</p>
<p>Get only, returns all information about the parameter matching the specified name.</p>
<p> <br/> ParamVal &lt;name&gt;</p>
<p>Get only, returns just the value of the parameter matching the specified name.</p>
<p> <br/> Funct &lt;name&gt;</p>
<p>Get only, returns all information about the parameter matching the specified name.</p>
<p> <br/> Thread &lt;name&gt;</p>
<p>Get only, returns all information about the thread matching the specified name.</p>
<p> <br/> LoadRt &lt;name&gt;</p>
<p>Set only, loads the real time executable specified by name.</p>
<p> <br/> Unload &lt;name&gt;</p>
<p>Set only, unloads the executable specified by name.</p>
<p> <br/> LoadUsr &lt;name&gt;</p>
<p>Set only, loads the user executable specified by name.</p>
<p> <br/> Linkps &lt;pin name&gt; &lt;signal name&gt;</p>
<p>Set only, links the specified pin to the specified signal.</p>
<p> <br/> Linksp &lt;signal name&gt; &lt;pin name&gt;</p>
<p>Set only, links the specified signal to the specified pin.</p>
<p> <br/> Linkpp &lt;pin name 1&gt; &lt;pin name 2&gt;</p>
<p>Set only, links the pin specified by pin 1 with the pin specified by pin 2.</p>
<p> <br/> Net &lt;net list&gt;</p>
<p>Set only, nets the specified net list.</p>
<p> <br/> Unlinkp &lt;pin name 1&gt; &lt;pin name 2&gt;</p>
<p>Set only, unlinks the specified pins.</p>
<p> <br/> Lock</p>
<p> <br/> Unlock</p>
<p> <br/> NewSig &lt;name&gt; &lt;type&gt;</p>
<p>Set only, creates the signal specified by name and of type specified by type.</p>
<p> <br/> DelSig &lt;name&gt;</p>
<p>Set only, deletes the signal specified by name.</p>
<p> <br/> SetP &lt;name&gt; &lt;value&gt;</p>
<p>Set only, sets the parameter specified by name to the value specified by value.</p>
<p> <br/> SetS &lt;name&gt; &lt;value&gt;</p>
<p>Set only, sets the signal specified by name to the value specified by value.</p>
<p> <br/> AddF &lt;name&gt; &lt;thread&gt; [&lt;parameters&gt;]</p>
<p>Set only, adds the function specified by name, to the thread specified by thread, with the optional parameters specified by parameters.</p>
<p> <br/> DelF &lt;name&gt;</p>
<p>Set only, deletes the function specified by name.</p>
<p> <br/> Save</p>
<p> <br/> Start</p>
<p> <br/> Stop</p>
 <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>It is not known if this interface currently works.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
