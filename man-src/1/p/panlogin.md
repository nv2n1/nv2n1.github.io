---

title: "panlogin(1)"
name: "panlogin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-panlogin/"
description: "clogin – Cisco login script"
---

<p>clogin – Cisco login script</p> <h2>SYNOPSIS</h2>
<pre><code>clogin [-autoenable] [-noenable] [-dhiSV] [-m|M] [-c command] [-E var=x] [-e enable-password] [-f cloginrc-file] [-p user-password] [-s script-file] [-t timeout] [-u username] [-v vty-password] [-w enable-username] [-x command-file] [-y ssh_cypher_type] router [router...]</code></pre><h2>DESCRIPTION</h2>
<p><b>clogin</b> is an <b><a href="/docs/linux/man/1-expect/">expect</a></b>(1) script to automate the process of logging into a Cisco router, Catalyst switch, Arista switch, Extreme switch, Juniper ERX/E-series, or Redback router. There are complementary scripts for A10, Alteon, Avocent (Cyclades), Bay Networks (nortel), Brocade, Cisco Small Business devices, ADC-kentrox EZ-T3 mux, Fortinet firewalls, Foundry, Cisco Firepower, HP Procurve switches and Cisco AGMs, Hitachi routers, Juniper Networks, MRV optical switch, Mikrotik routers, Netscreen firewalls, Nokia (Alcatel-Lucent), Netscaler, Riverbed Steelhead, Riverstone, Netopia, Cisco WLCs, Extreme devices and Xirrus arrays or Arrcus routers, named <b>a10login,</b> <b>alogin,</b> <b>avologin,</b> <b>blogin,</b> <b>brlogin,</b> <b>csblogin,</b> <b>elogin,</b> <b>flogin,</b> <b>fnlogin,</b> <b>fxlogin,</b> <b>hlogin,</b> <b>htlogin,</b> <b>jlogin,</b> <b>mrvlogin,</b> <b>mtlogin,</b> <b>nlogin,</b> <b>noklogin,</b> <b>nslogin,</b> <b>rblogin,</b> <b>rivlogin,</b> <b>tlogin,</b> <b>wlogin,</b> <b>xlogin,</b> and <b>xilogin,</b> respectively. Lastly, <b>plogin</b> is a poly-login script using the <b><a href="/docs/linux/man/5-router-db/">router.db</a></b>(5) files of rancid groups and the <b><a href="/docs/linux/man/5-rancid-types-base/">rancid.types.base</a></b>(5) and <b><a href="/docs/linux/man/5-rancid-types-conf/">rancid.types.conf</a></b>(5) files to determine which login script to execute for the device type of the given device.</p>
<p><b>clogin</b> reads the <i>.cloginrc</i> file for its configuration, then connects and logs into each of the routers specified on the command line in the order listed. Command-line options exist to override some of the directives found in the <i>.cloginrc</i> configuration file.</p>
<p>The command-line options are as follows:</p>
<dl> 
<dt><b>-S</b></dt> 
<dd>Save the configuration on exit, if the device prompts at logout time. This only has affect when used with -c.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints package name and version strings.</dd> 
<dt><b>-c</b></dt> 
<dd>Command to be run on each router list on the command-line. Multiple commands maybe listed by separating them with semi-colons (;). The argument should be quoted to avoid shell expansion.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable expect debugging.</dd> 
<dt><b>-E</b></dt> 
<dd>Specifies a variable to pass through to scripts (-s). For example, the command-line option -Efoo=bar will produce a global variable by the name Efoo with the initial value &quot;bar&quot;.</dd> 
<dt><b>-e</b></dt> 
<dd>Specify a password to be supplied when gaining enable privileges on the router(s). Also see the password directive of the <i>.cloginrc</i> file.</dd> 
<dt><b>-f</b></dt> 
<dd>Specifies an alternate configuration file. The default is <i>$HOME/.cloginrc</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Display usage line and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>Enter interactive mode after processing -[cx] options.</dd> 
<dt><b>-[mM]</b></dt> 
<dd>Display <i>.cloginrc</i> information for matching lines; either the first match (-m) or all matches (-M), then exit. The display format is: <p>look-up variable:filename:line number: glob</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Specifies a password associated with the user specified by the <b>-u</b> option, user directive of the <i>.cloginrc</i> file, or the Unix username of the user.</dd> 
<dt><b>-s</b></dt> 
<dd>The filename of an <b><a href="/docs/linux/man/1-expect/">expect</a></b>(1) script which will be sourced after the login is successful and is expected to return control to <b>clogin,</b> with the connection to the router intact, when it is done. Note that <b>clogin</b> disables <i>log_user</i> of <b><a href="/docs/linux/man/1-expect/">expect</a></b>(1)<b>when</b> <b>-s</b> is used. Example script(s) can be found in share/rancid/*.exp.</dd> 
<dt><b>-t</b></dt> 
<dd>Alters the timeout interval; the period that <b>clogin</b> waits for an individual command to return a prompt or the login process to produce a prompt or failure. The argument is in seconds.</dd> 
<dt><b>-u</b></dt> 
<dd>Specifies the username used when prompted. The command-line option overrides any user directive found in <i>.cloginrc</i>. The default is the current Unix username.</dd> 
<dt><b>-v</b></dt> 
<dd>Specifies a vty password, that which is prompted for upon connection to the router. This overrides the vty password of the <i>.cloginrc</i> file's password directive.</dd> 
<dt><b>-w</b></dt> 
<dd>Specifies the username used if prompted when gaining enable privileges. The command-line option overrides any user or enauser directives found in <i>.cloginrc</i>. The default is the current Unix username.</dd> 
<dt><b>-x</b></dt> 
<dd>Similar to the <b>-c</b> option; <b>-x</b> specifies a file with commands to run on each of the routers. The commands must not expect additional input, such as 'copy rcp startup-config' does. For example:</dd>
</dl>

<pre>show version
show logging</pre><dl> 
<dt><b>-y</b></dt> 
<dd>Specifies the encryption algorithm for use with the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) -c option. The default encryption type is often not supported. See the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) man page for details. The default is 3des.</dd>
</dl> <h2>RETURNS</h2>
<p>If the login script fails for any of the devices on the command-line, the exit value of the script will be non-zero and the value will be the number of failures.</p> <h2>ENVIRONMENT</h2>
<p><b>clogin</b> recognizes the following environment variables.</p>
<dl> 
<dt><b>CISCO_USER</b></dt> 
<dd>Overrides the user directive found in the <i>.cloginrc</i> file, but may be overridden by the <b>-u</b> option.</dd> 
<dt><b>CLOGIN</b></dt> 
<dd><b>clogin</b> will not change the banner on your xterm window if this includes the character 'x'.</dd> 
<dt><b>CLOGINRC</b></dt> 
<dd>Specifies an alternative location for the <i>.cloginrc</i> file, like the <b>-f</b> option.</dd> 
<dt><b>HOME</b></dt> 
<dd>Normally set by <b><a href="/docs/linux/man/1-login/">login</a></b>(1) to the user's home directory, HOME is used by <b>clogin</b> to locate the <i>.cloginrc</i> configuration file.</dd>
</dl> <h2>FILES</h2>
<p><i>$HOME/.cloginrc</i> Configuration file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-cloginrc/">cloginrc</a></b>(5), <b><a href="/docs/linux/man/1-expect/">expect</a></b>(1)</p> <h2>CAVEATS</h2>
<p><b>clogin</b> expects CatOS devices to have a prompt which includes a '&gt;', such as &quot;router&gt; (enable)&quot;. It uses this to determine, for example, whether the command to disable the pager is &quot;set length 0&quot; or &quot;term length 0&quot;.</p>
<p>The HP Procurve switches that are Foundry OEMs use flogin, not hlogin.</p>
<p>The -S option is a recent addition, it may not be supported in all of the login scripts or for every target device.</p> <h2>BUGS</h2>
<p>Do not use greater than (&gt;) or pound sign (#) in device banners or hostnames or prompts. These are the normal terminating characters of device prompts and the login scripts need to locate the initial prompt. Afterward, the full prompt is collected and makes a more precise match so that the scripts know when the device is ready for the next command.</p>
<p>All these login scripts for separate devices should be rolled into one. This goal is exceedingly difficult.</p>
<p>The HP Procurve switch, Motorola BSR, and Cisco AGM CLIs rely heavily upon terminal escape codes for cursor/screen manipulation and assumes a vt100 terminal type. They do not provide a way to set a different terminal type or adjust this behavior. The resulting escape codes make automating interaction with these devices very difficult or impossible. Thus bin/hpuifilter, which must be found in the user's PATH, is used by hlogin to filter these escape sequences. While this works for rancid's collection, there are side effects for interactive logins via hlogin; most of which are formatting annoyances that may be remedied by typing CTRL-R to reprint the current line.</p>
<p>WARNING: repeated ssh login failures to HP Procurves cause the switch's management interface to lock-up (this includes snmp, ping) and sometimes it will crash. This is with the latest firmware; 5.33 at the time of this writing.</p>
