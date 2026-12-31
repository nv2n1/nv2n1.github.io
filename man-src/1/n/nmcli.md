---

title: "nmcli(1)"
name: "nmcli"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nmcli/"
description: "nmcli – command-line tool for controlling NetworkManager"
---

<p>nmcli – command-line tool for controlling NetworkManager</p> <h2>SYNOPSIS</h2>
<pre><code>nmcli [OPTIONS...] {help | general | networking | radio | connection | device | agent | monitor} [COMMAND] [ARGUMENTS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>nmcli</b> is a command-line tool for controlling NetworkManager and reporting network status. It can be utilized as a replacement for <b>nm-applet</b> or other graphical clients. <b>nmcli</b> is used to create, display, edit, delete, activate, and deactivate network connections, as well as control and display network device status. See <b><a href="/docs/linux/man/7-nmcli-examples/">nmcli-examples</a></b>(7) for ready to run nmcli examples.</p>
<p>Typical uses include:</p>

<p>•Scripts: Utilize NetworkManager via <b>nmcli</b> instead of managing network connections manually. <b>nmcli</b> supports a terse output format which is better suited for script processing. Note that NetworkManager can also execute scripts, called &quot;dispatcher scripts&quot;, in response to network events. See <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8) for details about these dispatcher scripts.</p>

<p>•Servers, headless machines, and terminals: <b>nmcli</b> can be used to control NetworkManager without a GUI, including creating, editing, starting and stopping network connections and viewing network status.</p> <h2>OPTIONS</h2>
<p><b>-a</b> | <b>--ask</b></p>
<p>When using this option <b>nmcli</b> will stop and ask for any missing required arguments, so do not use this option for non-interactive purposes like scripts. This option controls, for example, whether you will be prompted for a password if it is required for connecting to a network.</p>
<p><b>-c</b> | <b>--colors</b> {yes | no | auto}</p>
<p>This option controls color output (using terminal escape sequences). yes enables colors, no disables them, auto only produces colors when standard output is directed to a terminal. The default value is auto.</p><p>The actual colors used are configured as described in <b><a href="/docs/linux/man/5-terminal-colors-d/">terminal-colors.d</a></b>(5). Please refer to the COLORS section for a list of color names supported by <b>nmcli</b>.</p>
<p>If the environment variable NO_COLOR is set (to any non-empty value), then coloring is disabled with mode &quot;auto&quot;. If the environment variable CLICOLOR_FORCE is set (to any non-empty value), then coloring is enabled with mode &quot;auto&quot;. Explicitly enabling coloring overrides the environment variable.</p> <p><b>--complete-args</b></p>
<p>Instead of conducting the desired action, <b>nmcli</b> will list possible completions for the last argument. This is useful to implement argument completion in shell.</p><p>The exit status will indicate success or return a code 65 to indicate the last argument is a file name.</p>
<p>NetworkManager ships with command completion support for GNU Bash.</p> <p><b>-e</b> | <b>--escape</b> {yes | no}</p>
<p>Whether to escape : and \ characters in terse tabular mode. The escape character is \.</p><p>If omitted, default is yes.</p> <p><b>-f</b> | <b>--fields</b> {<i>field1</i>,<i>field2</i>... | all | common}</p>
<p>This option is used to specify what fields (column names) should be printed. Valid field names differ for specific commands. List available fields by providing an invalid value to the <b>--fields</b> option. all is used to print all valid field values of the command. common is used to print common field values of the command.</p><p>If omitted, default is common.</p> <p><b>-g</b> | <b>--get-values</b> {<i>field1</i>,<i>field2</i>... | all | common}</p>
<p>This option is used to print values from specific fields. It is basically a shortcut for --mode tabular --terse --fields and is a convenient way to retrieve values for particular fields. The values are printed one per line without headers.</p><p>If a section is specified instead of a field, the section name will be printed followed by colon separated values of the fields belonging to that section, all on the same line.</p> <p><b>-h</b> | <b>--help</b></p>
<p>Print help information.</p>
<p><b>-m</b> | <b>--mode</b> {tabular | multiline}</p>
<p>Switch between tabular and multiline output:</p><p>tabular</p>
<p>Output is a table where each line describes a single entry. Columns define particular properties of the entry.</p>
<p>multiline</p>
<p>Each entry comprises multiple lines, each property on its own line. The values are prefixed with the property name.</p>
<p>If omitted, default is tabular for most commands. For the commands producing more structured information, that cannot be displayed on a single line, default is multiline. Currently, they are:</p>

<p>•nmcli connection show <i>ID</i></p>

<p>•nmcli device show</p> <p><b>-p</b> | <b>--pretty</b></p>
<p>Output is pretty. This causes <b>nmcli</b> to produce easily readable outputs for humans, i.e. values are aligned, headers are printed, etc.</p>
<p><b>-s</b> | <b>--show-secrets</b></p>
<p>When using this option <b>nmcli</b> will display passwords and secrets that might be present in an output of an operation. This option also influences echoing passwords typed by user as an input.</p>
<p><b>-t</b> | <b>--terse</b></p>
<p>Output is terse. This mode is designed and suitable for computer (script) processing.</p>
<p><b>--offline</b></p>
<p>Work without a daemon. Makes <b>connection add</b> and <b>connection modify</b> commands accept and produce connection data via standard input/output. Ordinarily, nmcli would communicate with the NetworkManager service.</p><p>The connection data format (keyfile) is described in <b><a href="/docs/linux/man/5-nm-settings-keyfile/">nm-settings-keyfile</a></b>(5) manual.</p> <p><b>-v</b> | <b>--version</b></p>
<p>Show <b>nmcli</b> version.</p>
<p><b>-w</b> | <b>--wait</b> <i>seconds</i></p>
<p>This option sets a timeout period for which <b>nmcli</b> will wait for NetworkManager to finish operations. It is especially useful for commands that may take a longer time to complete, e.g. connection activation.</p><p>Specifying a value of 0 instructs <b>nmcli</b> not to wait but to exit immediately with a status of success. The default value depends on the executed command.</p> <h2>GENERAL COMMANDS</h2>
<p><b>nmcli general</b> {<b>status</b> | <b>hostname</b> | <b>permissions</b> | <b>logging</b> | <b>reload</b>} [<i>ARGUMENTS</i>...]</p>
<p>Use this command to show NetworkManager status and permissions. You can also get and change system hostname, as well as NetworkManager logging level and domains.</p>
<p><b>status</b></p>
<p>Show overall status of NetworkManager. This is the default action, when no additional command is provided for <b>nmcli general</b>.</p>
<p><b>hostname</b> [<i>hostname</i>]</p>
<p>Get and change system hostname. With no arguments, this prints currently configured hostname. When you pass a hostname, it will be handed over to NetworkManager to be set as a new system hostname.</p><p>Note that the term &quot;system&quot; hostname may also be referred to as &quot;persistent&quot; or &quot;static&quot; by other programs or tools. The hostname is stored in /etc/hostname file in most distributions. For example, systemd-hostnamed service uses the term &quot;static&quot; hostname and it only reads the /etc/hostname file when it starts.</p> <p><b>permissions</b></p>
<p>Show the permissions a caller has for various authenticated operations that NetworkManager provides, like enable and disable networking, changing Wi-Fi and WWAN state, modifying connections, etc.</p>
<p><b>logging</b> [<b>level</b> <i>level</i>] [<b>domains</b> <i>domains</i>...]</p>
<p>Get and change NetworkManager logging level and domains. Without any argument current logging level and domains are shown. In order to change logging state, provide <b>level</b> and, or, <b>domain</b> parameters. See <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5) for available level and domain values.</p>
<p><b>reload</b> [<i>flags</i>...]</p>
<p>Reload NetworkManager's configuration and perform certain updates, like flushing caches or rewriting external state to disk. This is similar to sending SIGHUP to NetworkManager but it allows for more fine-grained control over what to reload through the flags argument. It also allows non-root access via PolicyKit and contrary to signals it is synchronous. Available flags are:</p><p><b>conf</b></p>
<p>Reload the NetworkManager.conf configuration from disk. Note that this does not include connections, which can be reloaded through <b>nmcli connection reload</b> instead.</p>
<p><b>dns-rc</b></p>
<p>Update DNS configuration, which usually involves writing /etc/resolv.conf anew. This is equivalent to sending the SIGUSR1 signal to the NetworkManager process.</p>
<p><b>dns-full</b></p>
<p>Restart the DNS plugin. This is for example useful when using dnsmasq plugin, which uses additional configuration in /etc/NetworkManager/dnsmasq.d. If you edit those files, you can restart the DNS plugin. This action shortly interrupts name resolution.</p>
<p>With no flags, everything that is supported is reloaded, which is identical to sending a SIGHUP. See <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8) for more details about signals.</p> <h2>NETWORKING CONTROL COMMANDS</h2>
<p><b>nmcli networking</b> {<b>on</b> | <b>off</b> | <b>connectivity</b>} [<i>ARGUMENTS</i>...]</p>
<p>Query NetworkManager networking status, enable and disable networking.</p>
<p><b>on</b>, <b>off</b></p>
<p>Enable or disable networking control by NetworkManager. All interfaces managed by NetworkManager are deactivated when networking is disabled.</p>
<p><b>connectivity</b> [check]</p>
<p>Get network connectivity state. The optional <b>check</b> argument tells NetworkManager to re-check the connectivity, else the most recent known connectivity state is displayed without re-checking.</p><p>Possible states are:</p>
<p>none</p>
<p>the host is not connected to any network.</p>
<p>portal</p>
<p>the host is behind a captive portal and cannot reach the full Internet.</p>
<p>limited</p>
<p>the host is connected to a network, but it has no access to the Internet.</p>
<p>full</p>
<p>the host is connected to a network and has full access to the Internet.</p>
<p>unknown</p>
<p>the connectivity status cannot be found out.</p> <h2>RADIO TRANSMISSION CONTROL COMMANDS</h2>
<p><b>nmcli radio</b> {<b>all</b> | <b>wifi</b> | <b>wwan</b>} [<i>ARGUMENTS</i>...]</p>
<p>Show radio switches status, or enable and disable the switches.</p>
<p><b>wifi</b> [on | off]</p>
<p>Show or set status of Wi-Fi in NetworkManager. If no arguments are supplied, Wi-Fi status is printed; <b>on</b> enables Wi-Fi; <b>off</b> disables Wi-Fi.</p>
<p><b>wwan</b> [on | off]</p>
<p>Show or set status of WWAN (mobile broadband) in NetworkManager. If no arguments are supplied, mobile broadband status is printed; <b>on</b> enables mobile broadband, <b>off</b> disables it.</p>
<p><b>all</b> [on | off]</p>
<p>Show or set all previously mentioned radio switches at the same time.</p> <h2>ACTIVITY MONITOR</h2>
<p><b>nmcli monitor</b></p>
<p>Observe NetworkManager activity. Watches for changes in connectivity state, devices or connection profiles.</p>
<p>See also <b>nmcli connection monitor</b> and <b>nmcli device monitor</b> to watch for changes in certain devices or connections.</p> <h2>CONNECTION MANAGEMENT COMMANDS</h2>
<p><b>nmcli connection</b> {<b>show</b> | <b>up</b> | <b>down</b> | <b>modify</b> | <b>add</b> | <b>edit</b> | <b>clone</b> | <b>delete</b> | <b>monitor</b> | <b>reload</b> | <b>load</b> | <b>import</b> | <b>export</b> | <b>migrate</b>} [<i>ARGUMENTS</i>...]</p>
<p>NetworkManager stores all network configuration as &quot;connections&quot;, which are collections of data (Layer2 details, IP addressing, etc.) that describe how to create or connect to a network. A connection is &quot;active&quot; when a device uses that connection's configuration to create or connect to a network. There may be multiple connections that apply to a device, but only one of them can be active on that device at any given time. The additional connections can be used to allow quick switching between different networks and configurations.</p>
<p>Consider a machine which is usually connected to a DHCP-enabled network, but sometimes connected to a testing network which uses static IP addressing. Instead of manually reconfiguring eth0 each time the network is changed, the settings can be saved as two connections which both apply to eth0, one for DHCP (called default) and one with the static addressing details (called testing). When connected to the DHCP-enabled network the user would run <b>nmcli con up default</b> , and when connected to the static network the user would run <b>nmcli con up testing</b>.</p>
<p><b>show</b> [<b>--active</b>] [<b>--order</b> [+-]<i>category</i>:...]</p>
<p>List in-memory and on-disk connection profiles, some of which may also be active if a device is using that connection profile. Without a parameter, all profiles are listed. When <b>--active</b> option is specified, only the active profiles are shown.</p><p>The <b>--order</b> option can be used to get custom ordering of connections. The connections can be ordered by active status (active), name (name), type (type) or D-Bus path (path). If connections are equal according to a sort order category, an additional category can be specified. The default sorting order is equivalent to --order active:name:path. + or no prefix means sorting in ascending order (alphabetically or in numbers), - means reverse (descending) order. The category names can be abbreviated (e.g. --order -a:na).</p> <p><b>show</b> [<b>--active</b>] [<b>id</b> | <b>uuid</b> | <b>path</b> | <b>apath</b>] <i>ID</i>...</p>
<p>Show details for specified connections. By default, both static configuration and active connection data are displayed. When <b>--active</b> option is specified, only the active profiles are taken into account. Use global <b>--show-secrets</b> option to display secrets associated with the profile.</p><p><b>id</b>, <b>uuid</b>, <b>path</b> and <b>apath</b> keywords can be used if <i>ID</i> is ambiguous. Optional <i>ID</i>-specifying keywords are:</p>
<p><b>id</b></p>
<p>the <i>ID</i> denotes a connection name.</p>
<p><b>uuid</b></p>
<p>the <i>ID</i> denotes a connection UUID.</p>
<p><b>path</b></p>
<p>the <i>ID</i> denotes a D-Bus static connection path in the format of /org/freedesktop/NetworkManager/Settings/<i>num</i> or just <i>num</i>.</p>
<p><b>apath</b></p>
<p>the <i>ID</i> denotes a D-Bus active connection path in the format of /org/freedesktop/NetworkManager/ActiveConnection/<i>num</i> or just <i>num</i>.</p>
<p>It is possible to filter the output using the global <b>--fields</b> option. Use the following values:</p>
<p><b>profile</b></p>
<p>only shows static profile configuration.</p>
<p><b>active</b></p>
<p>only shows active connection data (when the profile is active).</p>
<p>You can also specify particular fields. For static configuration, use setting and property names as described in <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) manual page. For active data use GENERAL, IP4, DHCP4, IP6, DHCP6, VPN.</p>
<p>When no command is given to the <b>nmcli connection</b>, the default action is <b>nmcli connection show</b>.</p> <p><b>up</b> [<b>id</b> | <b>uuid</b> | <b>path</b>] <i>ID</i> [<b>ifname</b> <i>ifname</i>] [<b>ap</b> <i>BSSID</i>] [<b>passwd-file</b> <i>file</i>]</p>
<p>Activate a connection. The connection is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b> or <b>path</b> can be used. When requiring a particular device to activate the connection on, the <b>ifname</b> option with interface name should be given. If the <i>ID</i> is not given an <b>ifname</b> is required, and NetworkManager will activate the best available connection for the given <b>ifname</b>. In case of a VPN connection, the <b>ifname</b> option specifies the device of the base connection. The <b>ap</b> option specify what particular AP should be used in case of a Wi-Fi connection.</p><p>If <b>--wait</b> option is not specified, the default timeout will be 90 seconds.</p>
<p>See <b>connection show</b> above for the description of the <i>ID</i>-specifying keywords.</p>
<p>Available options are:</p>
<p><b>ifname</b></p>
<p>interface that will be used for activation.</p>
<p><b>ap</b></p>
<p>BSSID of the AP which the command should connect to (for Wi-Fi connections).</p>
<p><b>passwd-file</b></p>
<p>some networks may require credentials during activation. You can give these credentials using this option. Each line of the file should contain one password in the form:</p> <pre>setting_name.property_name:the password</pre> <p>For example, for WPA Wi-Fi with PSK, the line would be</p>
 <pre>802-11-wireless-security.psk:secret12345</pre> <p>For 802.1X password, the line would be</p>
 <pre>802-1x.password:my 1X password</pre> 
<p><b>nmcli</b> also accepts wifi-sec and wifi strings instead of 802-11-wireless-security. When NetworkManager requires a password and it is not given, <b>nmcli</b> will ask for it when run with <b>--ask</b>. If <b>--ask</b> was not passed, NetworkManager can ask another secret agent that may be running (typically a GUI secret agent, such as nm-applet or gnome-shell).</p> <p><b>down</b> [<b>id</b> | <b>uuid</b> | <b>path</b> | <b>apath</b>] <i>ID</i>...</p>
<p>Deactivate a connection from a device without preventing the device from further auto-activation. Multiple connections can be passed to the command.</p><p>Be aware that this command deactivates the specified active connection, but the device on which the connection was active, is still ready to connect and will perform auto-activation by looking for a suitable connection that has the 'autoconnect' flag set. Note that the deactivating connection profile is internally blocked from autoconnecting again. Hence it will not autoconnect until reboot or until the user performs an action that unblocks autoconnect, like modifying the profile or explicitly activating it.</p>
<p>In most cases you may want to use <b>device down</b> command instead.</p>
<p>The connection is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b>, <b>path</b> or <b>apath</b> can be used.</p>
<p>See <b>connection show</b> above for the description of the <i>ID</i>-specifying keywords.</p>
<p>If <b>--wait</b> option is not specified, the default timeout will be 10 seconds.</p> <p><b>modify</b> [<b>--temporary</b>] [<b>id</b> | <b>uuid</b> | <b>path</b>] [<i>ID</i>] {<i>option</i> <i>value</i> | [+|-]<i>setting</i>.<i>property</i> <i>value</i>}...</p>
<p>Add, modify or remove properties in the connection profile.</p><p>To set the property just specify the property name followed by the value. An empty value (&quot;&quot;) resets the property value to the default.</p>
<p>See <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) for complete reference of setting and property names, their descriptions and default values. The <i>setting</i> and <i>property</i> can be abbreviated provided they are unique.</p>
<p>If you want to append an item or a flag to the existing value, use + prefix for the property name or alias. If you want to remove items from a container-type or flag property, use - prefix. For certain properties you can also remove elements by specifying the zero-based index(es). The + and - modifiers only have a real effect for properties that support them. These are for example multi-value (container) properties or flags like ipv4.dns, ip4, ipv4.addresses, bond.options, 802-1x.phase1-auth-flags etc.</p>
<p>The connection is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b> or <b>path</b> can be used. The <i>ID</i> is not used with the global <b>--offline</b> option.</p>
<p>When the global <b>--offline</b> is used, the command reads the connection from the standard input and prints the modified connection to standard output instead of making the the NetworkManager daemon act upon specified connection.</p> <p><b>modify</b> [<b>--temporary</b>] [<b>id</b> | <b>uuid</b> | <b>path</b>] <i>ID</i> <b>remove</b> <i>setting</i></p>
<p>Removes a setting from the connection profile.</p>
<p><b>add</b> [<b>save</b> {yes | no}] {<i>option</i> <i>value</i> | [+|-]<i>setting</i>.<i>property</i> <i>value</i>}...</p>
<p>Create a new connection using specified properties.</p><p>You need to describe the newly created connections with the property and value pairs. See <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) for the complete reference. The syntax is the same as of the <b>nmcli connection modify</b> command.</p>
<p>To construct a meaningful connection you at the very least need to set the <b>connection.type</b> property (or use the <b>type</b> alias) to one of known NetworkManager connection types:</p>

<p>•6lowpan</p>

<p>•802-11-olpc-mesh (alias olpc-mesh)</p>

<p>•802-11-wireless (alias wifi)</p>

<p>•802-3-ethernet (alias ethernet)</p>

<p>•adsl</p>

<p>•bluetooth</p>

<p>•bond</p>

<p>•bond-slave (deprecated for ethernet with controller)</p>

<p>•bridge</p>

<p>•bridge-slave (deprecated for ethernet with controller)</p>

<p>•cdma</p>

<p>•dummy</p>

<p>•generic</p>

<p>•gsm</p>

<p>•hsr</p>

<p>•infiniband</p>

<p>•ip-tunnel</p>

<p>•ipvlan</p>

<p>•loopback</p>

<p>•macsec</p>

<p>•macvlan</p>

<p>•olpc-mesh</p>

<p>•ovs-bridge</p>

<p>•ovs-interface</p>

<p>•ovs-port</p>

<p>•pppoe</p>

<p>•team</p>

<p>•team-slave (deprecated for ethernet with controller)</p>

<p>•tun</p>

<p>•veth</p>

<p>•vlan</p>

<p>•vpn</p>

<p>•vrf</p>

<p>•vxlan</p>

<p>•wifi-p2p</p>

<p>•wimax</p>

<p>•wireguard</p>

<p>•wpan</p>
<p>The most typical uses are described in the EXAMPLES section.</p>
<p>Aside from the properties and values two special options are accepted:</p>
<p><b>save</b></p>
<p>Controls whether the connection should be persistent, i.e. NetworkManager should store it on disk (default: yes).</p>
<p><b>--</b></p>
<p>If a single <b>--</b> argument is encountered it is ignored. This is for compatibility with older versions on <b>nmcli</b>.</p>
<p>When the global <b>--offline</b> is used, the command prints the resulting connection to standard output instead of actually adding the connection via the NetworkManager daemon.</p> <p><b>edit</b> {[<b>id</b> | <b>uuid</b> | <b>path</b>] <i>ID</i> | [<b>type</b> <i>type</i>] [<b>con-name</b> <i>name</i>] }</p>
<p>Edit an existing connection or add a new one, using an interactive editor.</p><p>The existing connection is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b>, or <b>path</b> can be used. See <b>connection show</b> above for the description of the <i>ID</i>-specifying keywords. Not providing an <i>ID</i> means that a new connection will be added.</p>
<p>The interactive editor will guide you through the connection editing and allow you to change connection parameters according to your needs by means of a simple menu-driven interface. The editor indicates what settings and properties can be modified and provides in-line help.</p>
<p>Available options:</p>
<p><b>type</b></p>
<p>type of the new connection; valid types are the same as for <b>connection add</b> command.</p>
<p><b>con-name</b></p>
<p>name for the new connection. It can be changed later in the editor.</p>
<p>See also <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) for all NetworkManager settings and property names, and their descriptions; and <b><a href="/docs/linux/man/7-nmcli-examples/">nmcli-examples</a></b>(7) for sample editor sessions.</p> <p><b>clone</b> [<b>--temporary</b>] [<b>id</b> | <b>uuid</b> | <b>path</b>] <i>ID</i> <i>new_name</i></p>
<p>Clone a connection. The connection to be cloned is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b> or <b>path</b> can be used. See <b>connection show</b> above for the description of the <i>ID</i>-specifying keywords. <i>new_name</i> is the name of the new cloned connection. The new connection will be the exact copy except the connection.id (<i>new_name</i>) and connection.uuid (generated) properties.</p><p>The new connection profile will be saved as persistent unless <b>--temporary</b> option is specified, in which case the new profile won't exist after NetworkManager restart.</p> <p><b>delete</b> [<b>id</b> | <b>uuid</b> | <b>path</b>] <i>ID</i>...</p>
<p>Delete a configured connection. The connection to be deleted is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b> or <b>path</b> can be used. See <b>connection show</b> above for the description of the <i>ID</i>-specifying keywords.</p><p>If <b>--wait</b> option is not specified, the default timeout will be 10 seconds.</p> <p><b>monitor</b> [<b>id</b> | <b>uuid</b> | <b>path</b>] <i>ID</i>...</p>
<p>Monitor connection profile activity. This command prints a line whenever the specified connection changes. The connection to be monitored is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b> or <b>path</b> can be used. See <b>connection show</b> above for the description of the <i>ID</i>-specifying keywords.</p><p>Monitors all connection profiles in case none is specified. The command terminates when all monitored connections disappear. If you want to monitor connection creation consider using the global monitor with <b>nmcli monitor</b> command.</p> <p><b>reload</b></p>
<p>Reload all connection files from disk. NetworkManager does not monitor changes to connection. So you need to use this command in order to tell NetworkManager to re-read the connection profiles from disk when a change was made to them.</p>
<p><b>load</b> <i>filename</i>...</p>
<p>Load/reload one or more connection files from disk. Use this after manually editing a connection file to ensure that NetworkManager is aware of its latest state.</p>
<p><b>import</b> [<b>--temporary</b>] <b>type</b> <i>type</i> <b>file</b> <i>file</i></p>
<p>Import an external/foreign configuration as a NetworkManager connection profile. The type of the input file is specified by <b>type</b> option.</p><p>Only VPN configurations are supported at the moment. The configuration is imported by NetworkManager VPN plugins. <b>type</b> values are the same as for <b>vpn-type</b> option in <b>nmcli connection add</b>. VPN configurations are imported by VPN plugins. Therefore the proper VPN plugin has to be installed so that <b>nmcli</b> could import the data.</p>
<p>The imported connection profile will be saved as persistent unless <b>--temporary</b> option is specified, in which case the new profile won't exist after NetworkManager restart.</p> <p><b>export</b> [<b>id</b> | <b>uuid</b> | <b>path</b>] <i>ID</i> [<i>file</i>]</p>
<p>Export a connection.</p><p>Only VPN connections are supported at the moment. A proper VPN plugin has to be installed so that <b>nmcli</b> could export a connection. If no <i>file</i> is provided, the VPN configuration data will be printed to standard output.</p> <p><b>migrate</b> [<b>--plugin</b> <i>plugin</i>...] [<b>id</b> | <b>uuid</b> | <b>path</b>] [<i>ID</i>...]</p>
<p>Migrate connection profiles to a different settings plugin, such as keyfile (default) or ifcfg-rh.</p><p>The connection to be migrated is identified by its name, UUID or D-Bus path. If <i>ID</i> is ambiguous, a keyword <b>id</b>, <b>uuid</b> or <b>path</b> can be used. See <b>connection show</b> above for the description of the <i>ID</i>-specifying keywords.</p>
<p>If no connections are specified, the command acts on all available connections. Therefore, with no arguments, the command migrates all connection profiles to the keyfile plugin.</p>
<p>If <b>--wait</b> option is not specified, the default timeout will be 10 seconds.</p> <h2>DEVICE MANAGEMENT COMMANDS</h2>
<p><b>nmcli device</b> {<b>status</b> | <b>show</b> | <b>set</b> | <b>up</b> | <b>connect</b> | <b>reapply</b> | <b>modify</b> | <b>down</b> | <b>disconnect</b> | <b>delete</b> | <b>monitor</b> | <b>wifi</b> | <b>lldp</b> | <b>checkpoint</b>} [<i>ARGUMENTS</i>...]</p>
<p>Show and manage network interfaces.</p>
<p><b>status</b></p>
<p>Print status of devices.</p><p>This is the default action if no command is specified to <b>nmcli device</b>.</p> <p><b>show</b> [<i>ifname</i>]</p>
<p>Show detailed information about devices. Without an argument, all devices are examined. To get information for a specific device, the interface name has to be provided.</p>
<p><b>set</b> [ifname] <i>ifname</i> [<b>autoconnect</b> {yes | no}] [<b>managed</b> [--permanent | --permanent-only] {yes | no | up | down | reset}]</p>
<p>Set device properties.</p><p>The <b>managed</b> property accepts a <b>--permanent</b> option to persist the managed state to disk, and not only in runtime. With <b>--permanent-only</b> only the permanent managed state is set, and not the runtime managed state. The special values <b>up</b> and <b>down</b> can be used to set the administrative state of the device at the same time as the runtime managed state. The <b>reset</b> value clears the explicit managed setting, and with <b>--permanent</b> or <b>--permanent-only</b> it also removes the persisted managed setting.</p> <p><b>up</b> <i>ifname</i></p>
<p>Connect the device. NetworkManager will try to find a suitable connection that will be activated. It will also consider connections that are not set to auto connect.</p><p>If no compatible connection exists, a new profile with default settings will be created and activated. This differentiates <b>nmcli connection up ifname &quot;$DEVICE&quot;</b> from <b>nmcli device up &quot;$DEVICE&quot;</b></p>
<p>If <b>--wait</b> option is not specified, the default timeout will be 90 seconds.</p> <p><b>connect</b> <i>ifname</i></p>
<p>Alias for command <b>up</b>. Before version 1.34.0 <b>up</b> was not supported.</p>
<p><b>reapply</b> <i>ifname</i></p>
<p>Attempt to update device with changes to the currently active connection made since it was last applied.</p>
<p><b>modify</b> <i>ifname</i> {<i>option</i> <i>value</i> | [+|-]<i>setting</i>.<i>property</i> <i>value</i>}...</p>
<p>Modify the settings currently active on the device.</p><p>This command lets you do temporary changes to a configuration active on a particular device. The changes are not preserved in the connection profile.</p>
<p>See <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) for the list of available properties. Please note that some properties can't be changed on an already connected device.</p> <p><b>down</b> <i>ifname</i>...</p>
<p>Disconnect a device and prevent the device from automatically activating further connections without user/manual intervention. Note that disconnecting software devices may mean that the devices will disappear.</p><p>If <b>--wait</b> option is not specified, the default timeout will be 10 seconds.</p> <p><b>disconnect</b> <i>ifname</i>...</p>
<p>Alias for command <b>down</b>. Before version 1.34.0 <b>down</b> was not supported.</p>
<p><b>delete</b> <i>ifname</i>...</p>
<p>Delete a device. The command removes the interface from the system. Note that this only works for software devices like bonds, bridges, teams, etc. Hardware devices (like Ethernet) cannot be deleted by the command.</p><p>If <b>--wait</b> option is not specified, the default timeout will be 10 seconds.</p> <p><b>monitor</b> [<i>ifname</i>...]</p>
<p>Monitor device activity. This command prints a line whenever the specified devices change state.</p><p>Monitors all devices in case no interface is specified. The monitor terminates when all specified devices disappear. If you want to monitor device addition consider using the global monitor with <b>nmcli monitor</b> command.</p> <p><b>wifi</b> [<b>list</b> [<b>--rescan</b> | <b>auto</b> | <b>no</b> | <b>yes</b>] [<b>ifname</b> <i>ifname</i>] [<b>bssid</b> <i>BSSID</i>]]</p>
<p>List available Wi-Fi access points. The <b>ifname</b> and <b>bssid</b> options can be used to list APs for a particular interface or with a specific BSSID, respectively.</p><p>By default, <b>nmcli</b> ensures that the access point list is no older than 30 seconds and triggers a network scan if necessary. The <b>--rescan</b> can be used to either force or disable the scan regardless of how fresh the access point list is.</p> <p><b>wifi</b> <b>connect</b> <i>(B)SSID</i> [<b>password</b> <i>password</i>] [<b>wep-key-type</b> {key | phrase}] [<b>ifname</b> <i>ifname</i>] [<b>bssid</b> <i>BSSID</i>] [<b>name</b> <i>name</i>] [<b>private</b> {yes | no}] [<b>hidden</b> {yes | no}]</p>
<p>Connect to a Wi-Fi network specified by SSID or BSSID. The command finds a matching connection or creates one and then activates it on a device. This is a command-line counterpart of clicking an SSID in a GUI client. If a connection for the network already exists, it is possible to bring up (activate) the existing profile as follows: <b>nmcli con up id </b><b></b><i>name</i>. Note that only open, WEP and WPA-PSK networks are supported if no previous connection exists. It is also assumed that IP configuration is obtained via DHCP.</p><p>If <b>--wait</b> option is not specified, the default timeout will be 90 seconds.</p>
<p>Available options are:</p>
<p><b>password</b></p>
<p>password for secured networks (WEP or WPA).</p>
<p><b>wep-key-type</b></p>
<p>type of WEP secret, either <b>key</b> for ASCII/HEX key or <b>phrase</b> for passphrase.</p>
<p><b>ifname</b></p>
<p>interface that will be used for activation.</p>
<p><b>bssid</b></p>
<p>if specified, the created connection will be restricted just for the BSSID.</p>
<p><b>name</b></p>
<p>if specified, the connection will use the name (else NM creates a name itself).</p>
<p><b>private</b></p>
<p>if set to yes, the connection will only be visible to the user who created it. Otherwise, the connection is system-wide, which is the default.</p>
<p><b>hidden</b></p>
<p>set to yes when connecting for the first time to an AP not broadcasting its SSID. Otherwise, the SSID would not be found and the connection attempt would fail.</p> <p><b>wifi</b> <b>hotspot</b> [<b>ifname</b> <i>ifname</i>] [<b>con-name</b> <i>name</i>] [<b>ssid</b> <i>SSID</i>] [<b>band</b> {a | bg | 6GHz}] [<b>channel</b> <i>channel</i>] [<b>password</b> <i>password</i>]</p>
<p>Create a Wi-Fi hotspot. The command creates a hotspot connection profile according to Wi-Fi device capabilities and activates it on the device. The hotspot is secured with WPA if device/driver supports that, otherwise WEP is used. Use <b>connection down</b> or <b>device down</b> to stop the hotspot.</p><p>Parameters of the hotspot can be influenced by the optional parameters:</p>
<p><b>ifname</b></p>
<p>what Wi-Fi device is used.</p>
<p><b>con-name</b></p>
<p>name of the created hotspot connection profile.</p>
<p><b>ssid</b></p>
<p>SSID of the hotspot.</p>
<p><b>band</b></p>
<p>Wi-Fi band to use.</p>
<p><b>channel</b></p>
<p>Wi-Fi channel to use.</p>
<p><b>password</b></p>
<p>password to use for the created hotspot. If not provided, <b>nmcli</b> will generate a password. The password is either WPA pre-shared key or WEP key.</p><p>Note that <b>--show-secrets</b> global option can be used to print the hotspot password. It is useful especially when the password was generated.</p> <p><b>wifi</b> <b>rescan</b> [<b>ifname</b> <i>ifname</i>] [<b>ssid</b> <i>SSID</i>...]</p>
<p>Request that NetworkManager immediately re-scan for available access points. NetworkManager scans Wi-Fi networks periodically, but in some cases it can be useful to start scanning manually (e.g. after resuming the computer). By using <b>ssid</b>, it is possible to scan for a specific SSID, which is useful for APs with hidden SSIDs. You can provide multiple <b>ssid</b> parameters in order to scan more SSIDs.</p><p>This command does not show the APs, use <b>nmcli device wifi list</b> for that.</p> <p><b>wifi</b> <b>show-password</b> [<b>ifname</b> <i>ifname</i>]</p>
<p>Show the details of the active Wi-Fi networks, including the secrets.</p>
<p><b>lldp</b> [<b>list</b> [<b>ifname</b> <i>ifname</i>]]</p>
<p>Display information about neighboring devices learned through the Link Layer Discovery Protocol (LLDP). The <b>ifname</b> option can be used to list neighbors only for a given interface. The protocol must be enabled in the connection settings.</p>
<p><b>checkpoint</b> [<b>--timeout</b> <i>seconds</i>] [<i>ifname</i>...] <b>--</b> <i>COMMAND</i>...</p>
<p>Runs the command with a configuration checkpoint taken and asks for a confirmation when finished. When the confirmation is not given, the checkpoint is automatically restored after timeout.</p><p>This allows doing disruptive configuration changes over remote connections with an option of restoring the network configuration to a known good state in case of an error.</p>
<p>If a list of interface names is specified, the checkpoint is taken only on the specified devices. Otherwise a checkpoint is taken for all devices.</p>
<p>Currently the timeout defaults to 15 seconds. This may change in a future version.</p> <h2>SECRET AGENT</h2>
<p><b>nmcli agent</b> {<b>secret</b> | <b>polkit</b> | <b>all</b>}</p>
<p>Run <b>nmcli</b> as a NetworkManager secret agent, or polkit agent.</p>
<p><b>secret</b></p>
<p>Register <b>nmcli</b> as a NetworkManager secret agent and listen for secret requests. You usually do not need this command, because <b>nmcli</b> can handle secrets when connecting to networks. However, you may find the command useful when you use another tool for activating connections and you do not have a secret agent available (like nm-applet).</p>
<p><b>polkit</b></p>
<p>Register <b>nmcli</b> as a polkit agent for the user session and listen for authorization requests. You do not usually need this command, because <b>nmcli</b> can handle polkit actions related to NetworkManager operations (when run with <b>--ask</b>). However, you may find the command useful when you want to run a simple text based polkit agent and you do not have an agent of a desktop environment. Note that running this command makes <b>nmcli</b> handle all polkit requests, not only NetworkManager related ones, because only one polkit agent can run for the session.</p>
<p><b>all</b></p>
<p>Runs <b>nmcli</b> as both NetworkManager secret and a polkit agent.</p> <h2>COLORS</h2>
<p>Implicit coloring can be disabled by an empty file /etc/terminal-colors.d/nmcli.disable.</p>
<p>See <b><a href="/docs/linux/man/5-terminal-colors-d/">terminal-colors.d</a></b>(5) for more details about colorization configuration. The logical color names supported by <b>nmcli</b> are:</p>
<p><b>connection-activated</b></p>
<p>A connection that is active.</p>
<p><b>connection-activating</b></p>
<p>Connection that is being activated.</p>
<p><b>connection-disconnecting</b></p>
<p>Connection that is being disconnected.</p>
<p><b>connection-external</b></p>
<p>Connection representing configuration created externally to NetworkManager.</p>
<p><b>connection-invisible</b></p>
<p>Connection whose details is the user not permitted to see.</p>
<p><b>connection-deprecated</b></p>
<p>Connection that uses deprecated settings. It might not be possible to activate it.</p>
<p><b>connectivity-full</b></p>
<p>Connectivity state when Internet is reachable.</p>
<p><b>connectivity-limited</b></p>
<p>Connectivity state when only a local network reachable.</p>
<p><b>connectivity-none</b></p>
<p>Connectivity state when the network is disconnected.</p>
<p><b>connectivity-portal</b></p>
<p>Connectivity state when a captive portal hijacked the connection.</p>
<p><b>connectivity-unknown</b></p>
<p>Connectivity state when a connectivity check didn't run.</p>
<p><b>device-activated</b></p>
<p>Device that is connected.</p>
<p><b>device-activating</b></p>
<p>Device that is being configured.</p>
<p><b>device-disconnected</b></p>
<p>Device that is not connected.</p>
<p><b>device-external</b></p>
<p>Device configured externally to NetworkManager.</p>
<p><b>device-firmware-missing</b></p>
<p>Warning of a missing device firmware.</p>
<p><b>device-plugin-missing</b></p>
<p>Warning of a missing device plugin.</p>
<p><b>device-unavailable</b></p>
<p>Device that is not available for activation.</p>
<p><b>device-disabled</b></p>
<p>Device is disabled by software or hardware kill switch.</p>
<p><b>manager-running</b></p>
<p>Notice that the NetworkManager daemon is available.</p>
<p><b>manager-starting</b></p>
<p>Notice that the NetworkManager daemon is being initially connected.</p>
<p><b>manager-stopped</b></p>
<p>Notice that the NetworkManager daemon is not available.</p>
<p><b>permission-auth</b></p>
<p>An action that requires user authentication to get permission.</p>
<p><b>permission-no</b></p>
<p>An action that is not permitted.</p>
<p><b>permission-yes</b></p>
<p>An action that is permitted.</p>
<p><b>prompt</b></p>
<p>Prompt in interactive mode.</p>
<p><b>state-asleep</b></p>
<p>Indication that NetworkManager in suspended state.</p>
<p><b>state-connected-global</b></p>
<p>Indication that NetworkManager in connected to Internet.</p>
<p><b>state-connected-local</b></p>
<p>Indication that NetworkManager in local network.</p>
<p><b>state-connected-site</b></p>
<p>Indication that NetworkManager in connected to networks other than Internet.</p>
<p><b>state-connecting</b></p>
<p>Indication that NetworkManager is establishing a network connection.</p>
<p><b>state-disconnected</b></p>
<p>Indication that NetworkManager is disconnected from a network.</p>
<p><b>state-disconnecting</b></p>
<p>Indication that NetworkManager is being disconnected from a network.</p>
<p><b>wifi-signal-excellent</b></p>
<p>Wi-Fi network with an excellent signal level.</p>
<p><b>wifi-signal-fair</b></p>
<p>Wi-Fi network with a fair signal level.</p>
<p><b>wifi-signal-good</b></p>
<p>Wi-Fi network with a good signal level.</p>
<p><b>wifi-signal-poor</b></p>
<p>Wi-Fi network with a poor signal level.</p>
<p><b>wifi-signal-unknown</b></p>
<p>Wi-Fi network that hasn't been actually seen (a hidden AP).</p>
<p><b>wifi-deprecated</b></p>
<p>Wi-Fi network that might be impossible to connect to due to use of deprecated functionality.</p>
<p><b>disabled</b></p>
<p>A property that is turned off.</p>
<p><b>enabled</b></p>
<p>A property that is turned on.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>nmcli</b>'s behavior is affected by the following environment variables.</p>
<p><b>LC_ALL</b></p>
<p>If set to a non-empty string value, it overrides the values of all the other internationalization variables.</p>
<p><b>LC_MESSAGES</b></p>
<p>Determines the locale to be used for internationalized messages.</p>
<p><b>LANG</b></p>
<p>Provides a default value for the internationalization variables that are unset or null.</p>
<p><b>NO_COLOR</b></p>
<p>Default to not producing colored and paged output. The <b>--colors</b> option, if used, takes precedence.</p>
<p><b>PAGER</b></p>
<p>Filter to pipe the output through if it doesn't fit on a screen. Can be a file name of an executable or a shell command. Empty string to disable the functionality.</p><p>Note that the pager command is expected to handle wide characters and ANSI escape sequences for changing colors (unless they're disabled). <b>nmcli</b> sets up the environment variables <b>LESS</b> and <b>LESSCHARSET</b> appropriately for the <b><a href="/docs/linux/man/1-less/">less</a></b>(1) pager, other pagers may or may not need extra configuration.</p>
<p>If unspecified, <b><a href="/docs/linux/man/1-pager/">pager</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1) and <b><a href="/docs/linux/man/1-more/">more</a></b>(1) will be tried (in that order).</p> <p><b>TERM</b></p>
<p>Terminal type. If dumb, <b>nmcli</b> will not use a pager or produce ANSI escape sequences for coloring.</p><p>Terminal types other than dumb are assumed to support ASCII escape sequences for setting the output color.</p> <h2>INTERNATIONALIZATION NOTES</h2>
<p>Be aware that <b>nmcli</b> is localized and that is why the output depends on your environment. This is important to realize especially when you parse the output.</p>
<p>Call <b>nmcli</b> as <b>LC_ALL=C nmcli</b> to be sure the locale is set to C while executing in a script.</p>
<p><b>LC_ALL</b>, <b>LC_MESSAGES</b>, <b>LANG</b> variables specify the <b>LC_MESSAGES</b> locale category (in that order), which determines the language that <b>nmcli</b> uses for messages. The C locale is used if none of these variables are set, and this locale uses English messages.</p> <h2>EXIT STATUS</h2>
<p><b>nmcli</b> exits with status 0 if it succeeds, a value greater than 0 is returned if an error occurs.</p>
<p><b>0</b></p>
<p>Success – indicates the operation succeeded.</p>
<p><b>1</b></p>
<p>Unknown or unspecified error.</p>
<p><b>2</b></p>
<p>Invalid user input, wrong <b>nmcli</b> invocation.</p>
<p><b>3</b></p>
<p>Timeout expired (see <b>--wait</b> option).</p>
<p><b>4</b></p>
<p>Connection activation failed.</p>
<p><b>5</b></p>
<p>Connection deactivation failed.</p>
<p><b>6</b></p>
<p>Disconnecting device failed.</p>
<p><b>7</b></p>
<p>Connection deletion failed.</p>
<p><b>8</b></p>
<p>NetworkManager is not running.</p>
<p><b>10</b></p>
<p>Connection, device, or access point does not exist.</p>
<p><b>65</b></p>
<p>When used with <b>--complete-args</b> option, a file name is expected to follow.</p> <h2>EXAMPLES</h2>
<p>This section presents various examples of <b>nmcli</b> usage. If you want even more, please refer to <b><a href="/docs/linux/man/7-nmcli-examples/">nmcli-examples</a></b>(7) manual page.</p>
<p><b>nmcli -t -f RUNNING general</b></p>
<p>tells you whether NetworkManager is running or not.</p>
<p><b>nmcli -t -f STATE general</b></p>
<p>shows the overall status of NetworkManager.</p>
<p><b>nmcli radio wifi off</b></p>
<p>switches Wi-Fi off.</p>
<p><b>nmcli connection show</b></p>
<p>lists all connections NetworkManager has.</p>
<p><b>nmcli -p -m multiline -f all con show</b></p>
<p>shows all configured connections in multi-line mode.</p>
<p><b>nmcli connection show --active</b></p>
<p>lists all currently active connections.</p>
<p><b>nmcli -f name,autoconnect c s</b></p>
<p>shows all connection profile names and their auto-connect property.</p>
<p><b>nmcli -p connection show &quot;My default em1&quot;</b></p>
<p>shows details for &quot;My default em1&quot; connection profile.</p>
<p><b>nmcli --show-secrets connection show &quot;My Home Wi-Fi&quot;</b></p>
<p>shows details for &quot;My Home Wi-Fi&quot; connection profile with all passwords. Without <b>--show-secrets</b> option, secrets would not be displayed.</p>
<p><b>nmcli -f active connection show &quot;My default em1&quot;</b></p>
<p>shows details for &quot;My default em1&quot; active connection, like IP, DHCP information, etc.</p>
<p><b>nmcli -f profile con s &quot;My wired connection&quot;</b></p>
<p>shows static configuration details of the connection profile with &quot;My wired connection&quot; name.</p>
<p><b>nmcli -p con up &quot;My wired connection&quot; ifname eth0</b></p>
<p>activates the connection profile with name &quot;My wired connection&quot; on interface eth0. The -p option makes <b>nmcli</b> show progress of the activation.</p>
<p><b>nmcli con up 6b028a27-6dc9-4411-9886-e9ad1dd43761 ap 00:3A:98:7C:42:D3</b></p>
<p>connects the Wi-Fi connection with UUID 6b028a27-6dc9-4411-9886-e9ad1dd43761 to the AP with BSSID 00:3A:98:7C:42:D3.</p>
<p><b>nmcli device status</b></p>
<p>shows the status for all devices.</p>
<p><b>nmcli dev down em2</b></p>
<p>disconnects a connection on interface em2 and marks the device as unavailable for auto-connecting. As a result, no connection will automatically be activated on the device until the device's 'autoconnect' is set to TRUE or the user manually activates a connection.</p>
<p><b>nmcli -f GENERAL,WIFI-PROPERTIES dev show wlan0</b></p>
<p>shows details for wlan0 interface; only GENERAL and WIFI-PROPERTIES sections will be shown.</p>
<p><b>nmcli -f CONNECTIONS device show wlp3s0</b></p>
<p>shows all available connection profiles for your Wi-Fi interface wlp3s0.</p>
<p><b>nmcli dev wifi</b></p>
<p>lists available Wi-Fi access points known to NetworkManager.</p>
<p><b>nmcli dev wifi con &quot;Cafe Hotspot 1&quot; password caffeine name &quot;My cafe&quot;</b></p>
<p>creates a new connection named &quot;My cafe&quot; and then connects it to &quot;Cafe Hotspot 1&quot; SSID using password &quot;caffeine&quot;. This is mainly useful when connecting to &quot;Cafe Hotspot 1&quot; for the first time. Next time, it is better to use <b>nmcli con up id &quot;My cafe&quot;</b> so that the existing connection profile can be used and no additional is created.</p>
<p><b>nmcli -s dev wifi hotspot con-name QuickHotspot</b></p>
<p>creates a hotspot profile and connects it. Prints the hotspot password the user should use to connect to the hotspot from other devices.</p>
<p><b>nmcli dev modify em1 ipv4.method shared</b></p>
<p>starts IPv4 connection sharing using em1 device. The sharing will be active until the device is disconnected.</p>
<p><b>nmcli dev modify em1 ipv6.address 2001:db8::a:bad:c0de</b></p>
<p>temporarily adds an IP address to a device. The address will be removed when the same connection is activated again.</p>
<p><b>nmcli connection add type ethernet autoconnect no ifname eth0</b></p>
<p>non-interactively adds an Ethernet connection tied to eth0 interface with automatic IP configuration (DHCP), and disables the connection's autoconnect flag.</p>
<p><b>nmcli c a ifname Maxipes-fik type vlan dev eth0 id 55</b></p>
<p>non-interactively adds a VLAN connection with ID 55. The connection will use eth0 and the VLAN interface will be named Maxipes-fik.</p>
<p><b>nmcli c a ifname eth0 type ethernet ipv4.method disabled ipv6.method link-local</b></p>
<p>non-interactively adds a connection that will use eth0 Ethernet interface and only have an IPv6 link-local address configured.</p>
<p><b>nmcli connection edit ethernet-em1-2</b></p>
<p>edits existing &quot;ethernet-em1-2&quot; connection in the interactive editor.</p>
<p><b>nmcli connection edit type ethernet con-name &quot;yet another Ethernet connection&quot;</b></p>
<p>adds a new Ethernet connection in the interactive editor.</p>
<p><b>nmcli con mod ethernet-2 connection.autoconnect no</b></p>
<p>modifies 'autoconnect' property in the 'connection' setting of 'ethernet-2' connection.</p>
<p><b>nmcli con mod &quot;Home Wi-Fi&quot; wifi.mtu 1350</b></p>
<p>modifies 'mtu' property in the 'wifi' setting of 'Home Wi-Fi' connection.</p>
<p><b>nmcli con mod em1-1 ipv4.method manual ipv4.addr &quot;192.168.1.23/24 192.168.1.1, 10.10.1.5/8, 10.0.0.11&quot;</b></p>
<p>sets manual addressing and the addresses in em1-1 profile.</p>
<p><b>nmcli con modify ABC +ipv4.dns 8.8.8.8</b></p>
<p>appends a Google public DNS server to DNS servers in ABC profile.</p>
<p><b>nmcli con modify ABC -ipv4.addresses &quot;192.168.100.25/24 192.168.1.1&quot;</b></p>
<p>removes the specified IP address from (static) profile ABC.</p>
<p><b>nmcli con import type openvpn file ~/Downloads/frootvpn.ovpn</b></p>
<p>imports an OpenVPN configuration to NetworkManager.</p>
<p><b>nmcli con export corp-vpnc /home/joe/corpvpn.conf</b></p>
<p>exports NetworkManager VPN profile corp-vpnc as standard Cisco (vpnc) configuration.</p> <h2>NOTES</h2>
<p><b>nmcli</b> accepts abbreviations, as long as they are a unique prefix in the set of possible options. As new options get added, these abbreviations are not guaranteed to stay unique. For scripting and long term compatibility it is therefore strongly advised to spell out the full option names.</p> <h2>BUGS</h2>
<p>There are probably some bugs. If you find a bug, please report it to your distribution or upstream at https://gitlab.freedesktop.org/NetworkManager/NetworkManager.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-nmcli-examples/">nmcli-examples</a></b>(7), <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5), <b><a href="/docs/linux/man/1-nm-online/">nm-online</a></b>(1), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8), <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5), <b><a href="/docs/linux/man/1-nm-applet/">nm-applet</a></b>(1), <b><a href="/docs/linux/man/1-nm-connection-editor/">nm-connection-editor</a></b>(1), <b><a href="/docs/linux/man/5-terminal-colors-d/">terminal-colors.d</a></b>(5).</p>
