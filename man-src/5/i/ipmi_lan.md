---
title: "ipmi_lan(5)"
name: "ipmi_lan"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ipmi_lan/"
description: "ipmi/lan.conf – IPMI LAN Interface config file"
---

<p>ipmi/lan.conf – IPMI LAN Interface config file</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/ipmi/lan.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ipmi_sim</b> and <b>ipmilan</b> commands are configured using this configuration file.</p>
 <h2>CONFIGURATION ITEMS</h2>
<p>The following fields are used in many commands:</p>
<p><i>boolean</i> May be &quot;<b>true</b>&quot;, &quot;<b>false</b>&quot;, &quot;<b>on</b>&quot; or &quot;<b>off</b>&quot;.</p>
<p><i>priv</i> An IPMI privilege level. This may be &quot;<b>callback</b>&quot;, &quot;<b>user</b>&quot;, &quot;<b>operator</b>&quot;, or &quot;<b>admin</b>&quot;.</p>
<p><i>auth</i> An IPMI authorization type. This may be &quot;<b>none</b>&quot; for no authentication, &quot;<b>straight</b>&quot; for straight, in-the-clear password authentication, &quot;<b>md2</b>&quot; for use MD2 message digest authentication, or &quot;<b>md5</b>&quot; for using MD5 message digest authentication.</p>
 <h2>FILE STRUCTURE</h2>
<p>Blank lines and lines starting with `#' are ignored.</p>

<p>The following commands are allowed the configuration file:</p>

<dl> 
<dt><b>name</b> <i>&quot;name&quot;</i></dt> 
<dd>Set a name for the BMC. This will control other things, like the default value of the ipmi_sim startup command file and the place where persistent data is stored.  </dd> 
<dt><b>user</b> <i>usernum</i> <i>enabled</i> <i>username</i> <i>password</i> <i>max-priv</i> <i>max-session</i></dt> 
<dd><i>usernum</i> specifies the user number for the user. Note that user number <b>0</b> is invalid, and user number <b>1</b> is the special &quot;anonymous&quot; user, whose username is ignored. This value may be up to <b>63</b>, the maximum possible IPMI user. If you want anonymous access, you <b>must</b> have a user number <b>1</b><i>.</i> <p><i>enabled</i> is a boolean that specified whether the user is enabled or not.</p> <p><i>username</i> specifies the name of the user, specified as a name.</p> <p><i>password</i> specifies the password of the user, specified as a name.</p> <p><i>max-priv</i> specifies the maximum privilege level allowed for the user.</p> <p><i>max.sessions</i> specifies the maximum number of session the user may open.</p>  </dd> 
<dt><b>startcmd</b> <i>&quot;cmd&quot;</i></dt> 
<dd>specifies a command to execute when a power on is requested. This lets a virtual machine be started that can then connect back to the simulator. The simulator does management of the process here, and the power on state of the process depends on if the process exists or not. If a poweroff is requested, if the process is connected to a VM serial interface, a graceful shutdown is first requested. If the process does not terminate in a specified amount of time, a SIGTERM is sent to the process. The SIGTERM is sent immediately if there is no connection. If the process doesn't go way in another specified amount of time, a SIGKILL is sent.  </dd> 
<dt><b>startnow</b>true|false<i></i></dt> 
<dd>If true, start the startcmd at the startup of the simulator. Otherwise wait until a poweron is issued.  </dd> 
<dt><b>poweroff_wait</b> <i>seconds</i></dt> 
<dd>specifies the amount of time to wait for the startcmd to do a graceful shutdown on a powerdown request. The simulator will send a request to the target, wait this amount of time, and then do a SIGTERM kill on the process. If this is zero, a SIGTERM will not be done (nor will a SIGKILL). Note that if the simulator does not have a connection to the VM, the graceful shutdown is skipped and a SIGTERM is done immediately. Default time is 60 seconds.  </dd> 
<dt><b>kill_wait</b> <i>seconds</i></dt> 
<dd>specifies the amount of time to wait for SIGTERM to kill the process. If the process does not terminate in this period of time, send a SIGKILL kill. If this is zero, don't send the SIGKILL. Default time is 20 seconds.  </dd> 
<dt><b>console</b> <i>address</i> <i>port</i></dt> 
<dd>specifies that a console port be opened at the given address and port. You can telnet to the console and execute emulation commands. Note that this is a pretty huge security hole, it should only be used for debugging in a captive environment.  </dd> 
<dt><b>serial</b> <i>channel</i> <i>addr</i> <i>port</i> [<i>option</i> [<i>option</i> [...]]]</dt> 
<dd><i>channel</i> specifies the channel number or type. This may be <b>kcs</b>, <b>smic</b>, or <b>bt</b> or it may be 15. Currently, only the system interface channel (channel 15) is supported for serial interfaces, if the others are specified it is channel 15 and the given interface is reported in channel configuration commands. <p><i>addr</i> specifies the IP address to listen on for connections.</p> <p><i>port</i> specifies the port to listen on for connections.</p> <p>Valid options are:</p> <p><i>codec name</i> specifies which codec to use on the serial port. Valid options are: <b>TerminalMode</b>, <b>Direct</b>, <b>RadisysAscii</b>, and <b>VM</b>. The first three are implementations of IPMI serial interfaces on certain systems and might be used for simulations of that system. The <b>VM</b> is probably the most interesting; it is designed to be used with a virtual machine like qemu.</p> <p><i>oem name</i> specified implementation of some OEM custom commands and options on the interface. Valid options oare <b>PigeonPoint</b> and <b>Radisys</b>.</p> <p><i>attn c1[,c2[...]]</i> specifies a list of characters, separated by commas, to use as the attention character on the interface. Generally the default is correct. The characters are specified as decimal, octal, or hex digits in C style.</p> <p><i>ipmb addr</i> specifies the IPMI address of the interface. The default, 0x20, is usually correct, but when emulating ATCA systems this might be required.</p>  </dd> 
<dt><b>sol</b> <i>device</i> <i>default_baud</i> [<i>history=size[,backupfile=filename]</i>] [<i>historyfru=frunum</i>]</dt> 
<dd> <p>Allow a Serial Over LAN (SOL) connection to the given device. This will be over interface 1 for the MC.</p> <p><i>device</i> is the full path to the device name. It can also be in the form &quot;tcp:address:port&quot; or &quot;telnet:address:port&quot; to do connections over tcp (without or with telnet processing). This is useful for providing SOL access to qemu ports.</p> <p><i>default_baud</i> sets the initial default baud rate to use. This is overriden by the persistent SOL settings.</p> <p><i>history</i> creates a history device on SOL interface 2. The size is the size of the buffer. Data from the device is stored in the history buffer all the time. Connecting to SOL interface 2 will cause the full history buffer to be dumped. If <i>backupfile</i> is specified, then the history is made persistent. However, it is only stored when a catchable signal or normal shutdown is done, so a poweroff or fatal signal will cause the data to be lost.</p> <p><i>historyfru</i> makes the history available via the given FRU number on the MC.</p> <p>Note that if the connection fails to come up, the simulator will continue to try to connect. This way you can fix UDP serial ports or qemu sessions and it will automatically reconnect.</p>  </dd> 
<dt><b>loadlib</b> <i>&quot;module&quot;</i> [<i>&quot;options&quot;</i>]</dt> 
<dd> <p>Load the given shared object into the program.</p> <p><i>module</i> is the full path to the module. It must be in quotes.</p> <p><i>options</i> is an optional string in quotes that passes options to the module. The contents of the string are not specified, the module defines that.</p> <p>The module may have a number of functions that are called:</p> <p><i>ipmi_sim_module_print_version(sys_data_t *sys, char *options)</i> is called when ipmi_sim is started with the version print option. This way the versions of all loaded modules may be printed. The module should print it's version. You must provide this function.</p> <p><i>ipmi_sim_module_init(sys_data_t *sys, char *options)</i> is called after the configuration file is read and before any other initialization is done. The module should do most of its initialization here. You must provide this function.</p> <p><i>ipmi_sim_module_post_init(sys_data_t *sys)</i> is called after ipmi_sim has finished initializing. This function is optional.</p>  </dd>
</dl>
<p><i>sys</i> parameter is used for most functions interfacing to the main ipmi_sim code, like logging, timers, and a few of the MC calls. The contents are opaque to the module.</p>

<dl> 
<dt><b>startlan</b> <i>channel</i></dt> 
<dd>Starts a LAN configuration area. This specifies the settings for a LAN connection using the given channel. This may be specified more than once in a file to support multiple LAN connections. Commands following this, up to <b>endlan</b>, are LAN-specific commands listed below. <i>channel</i> specifies the channel to set the LAN configuration for.  </dd>
</dl> <h2>LAN CONFIGURATION COMMANDS</h2>
<p>The following commands are only valid inside a <b>startlen</b> area.</p>

<dl> 
<dt><b>addr</b> <i>IP-address</i> [<i>UDP-port</i>]</dt> 
<dd><i>IP-address</i> specifies the IP address to use for an IP port. Up to 4 addresses may be specified. If no address is specified, it defaults to one port at <b>0.0.0.0</b> (for every address on the machine) at port <b>623</b>. <p><i>UDP-port</i> specifies an optional port to listen on. It defaults to <b>623</b> (the standard port).</p>  </dd> 
<dt><b>PEF_alerting </b><i>boolean</i></dt> 
<dd>Turn PEF alerting on or off (not currently supported).  </dd> 
<dt><b>per_msg_auth </b><i>boolean</i></dt> 
<dd>Turn per-message authentication on or off.  </dd> 
<dt><b>priv_limit </b><i>priv</i></dt> 
<dd>The maximum privilege allowed on this interface.  </dd> 
<dt><b>allowed_auths_callback</b> [<i>auth</i> [<i>auth</i> [...]]]</dt> 
<dd><i>auth</i> specifies allowed authorization levels for the callback privilege level. Only the levels specified on this line are allowed for the authorization level. If this line is not present, callback authorization cannot be used.  </dd> 
<dt><b>allowed_auths_user</b> [<i>auth</i> [<i>auth</i> [...]]]</dt> 
<dd><i>auth</i> specifies allowed authorization levels for the user privilege level. Only the levels specified on this line are allowed for the authorization level. If this line is not present, user authorization cannot be used.  </dd> 
<dt><b>allowed_auths_operator</b> [<i>auth</i> [<i>auth</i> [...]]]</dt> 
<dd><i>auth</i> specifies allowed authorization levels for the operator privilege level. Only the levels specified on this line are allowed for the authorization level. If this line is not present, operator authorization cannot be used.  </dd> 
<dt><b>allowed_auths_admin</b> [<i>auth</i> [<i>auth</i> [...]]]</dt> 
<dd><i>auth</i> specifies allowed authorization levels for the admin privilege level. Only the levels specified on this line are allowed for the authorization level. If this line is not present, user authorization cannot be used.  </dd> 
<dt><b>guid</b> <i>name</i></dt> 
<dd>Allows the 16-byte GUID for the IPMI LAN connection to be specified. If this is not specified, then the GUID command is not supported.  </dd>
</dl> <h2>FILES</h2>
<p>/etc/ipmi_lan.conf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ipmilan/">ipmilan</a></b>(8),<b><a href="/docs/linux/man/1-ipmi_sim/">ipmi_sim</a></b>(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>IPMI is unnecessarily complicated.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>
