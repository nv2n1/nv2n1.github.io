---
title: "ettercap_curses(8)"
name: "ettercap_curses"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ettercap_curses/"
description: "ettercap – Man page for the Ncurses GUI."
---

<p>ettercap – Man page for the Ncurses GUI.</p>
 <h2>GENERAL DESCRIPTION</h2>
<p>The curses GUI is quite simple and intuitive. <br/> It is menu-driven. Every flag or function can be modified/called through the upper menu. All user messages are printed in the bottom window. If you want to see the old messages, you can scroll the window buffer by pressing the UP, DOWN, PPAGE, NPAGE keys. The middle part is used to display information or dialogs for the user.</p>
<p>The menus can be opened by pressing the relative hotkey. For the menus the hotkey is represented by the uppercase initial letter of the title (e.g. 'S' for Sniffing, 'T' for Targets). The functions within a menu can be called by pressing the hotkey depicted near the function name on the right. Hotkeys prefixed with 'C-' are to be used in conjunction with the CTRL key (e.g. 'C-f' means CTRL+f).</p>
<p>You can switch the focus between the objects on the screen by pressing the TAB key or by clicking on it with the mouse (if you are running ettercap within an xterm). Mouse events are supported only through the xterm. You can use the mouse to select objects, open a menu, choose a function, scroll the elevators for the scrolling windows, etc etc.</p>
<p>When you open multiple windows in the middle part, they will overlap. Use the TAB key to switch between them. Use CTRL+Q to close the focused window. <br/> You can also use CTRL+Q to close the input dialog if you want to cancel the requested input. (i.e. you have selected the wrong function and you want to go back).</p>
<p>To have a quick help on the shortcuts you can use against a particular window press the SPACE key. A help window will be displayed with a list of shortcuts that can be used. If the window does not appear, no shortcuts are available.</p>

 <h2>HOW TO SELECT IT</h2>
<p>To use the ncurses GUI you have to:</p>
<p>- compile ettercap with ncurses support (obviously) <br/> - run it with the -C flag</p>
<p>Passing the -C flag is sufficient, but if you want you can pass other flags that will be automatically set for the ncurses GUI. You will be able to override them using the menu to change the options.</p>

 <h2>ONCE STARTED</h2>
<p>As soon as ettercap is launched with the Ncurses GUI, you will be prompted with multiple choices. The first screen lets you select if you want to open a pcap file or dump the sniffed traffic to a file, if you want unified sniffing or bridged one, permits you to set a pcap file on the captured traffic and enables you to log all the sniffed data.</p>
<p>Once you have selected a sniffing method (from file, unified or bridged) this screen will not be reachable anymore. The only way is to restart ettercap.</p>

<p>Let's analyze each menu in the start screen:</p>

<dl> 
<dt><b>File</b></dt> 

</dl> <dl> 
<dt><b>Open...</b></dt> 
<dd>Open a pcap file and analyze it. All the functionalities available for live sniffing are in place except for those sending or forwarding packets (mitm attacks and so on...).</dd> 
<dt><b>Dump to file...</b></dt> 
<dd>All the traffic sniffed by the live capture will be dumped to that file. The filters, not the targets, have effects on this file, as all the packets received by pcap will be dumped. The only way to not dump a certain packet is to set a proper pcap filter (see below).</dd> 
<dt><b>Exit</b></dt> 
<dd>Exits from ettercap and returns to the command prompt.</dd>
</dl> 

<dl> 
<dt><b>Sniff</b></dt> 

</dl> <dl> 
<dt><b>Unified sniffing...</b></dt> 
<dd>Choosing this function you will be prompted to select the network interface to be used for sniffing. The first up and running interface is suggested in the input box. For an explanation of what unified sniffing is, refer to <a href="/docs/linux/man/8-ettercap/">ettercap</a>(8). <br/> TIP: if you use the 'u' hotkey, this step will be skipped and the default interface is automatically selected.</dd> 
<dt><b>Bridged sniffing...</b></dt> 
<dd>After selecting the two interfaces to be used, you will enter the Bridged sniffing mode. For an explanation of what bridged sniffing is, refer to <a href="/docs/linux/man/8-ettercap/">ettercap</a>(8).</dd> 
<dt><b>Set pcap filter...</b></dt> 
<dd>Here you can insert a tcpdump-like filter for the capturing process. <br/> IMPORTANT: if you manage to use a mitm attack, remember that if ettercap does not see a packet, it will NOT be forwarded. So be sure of what you are doing by setting a pcap filter.</dd>
</dl> 

<dl> 
<dt><b>Options</b></dt> 

</dl> <dl> 
<dt><b>Unoffensive</b></dt> 
<dd>This enable/disable the unoffensive flag. The asterisk '*' means &quot;the option is enabled&quot;. Otherwise the option is not enabled.</dd> 
<dt><b>Promisc mode</b></dt> 
<dd>Enable/disable the promisc mode for the live capture on a network interface. This is an &quot;asterisk-option&quot; as the unoffensive one.</dd> 
<dt><b>Set netmask</b></dt> 
<dd>Use the specified netmask instead of the one associated with the current iface. This option is useful if you have the NIC with an associated netmask of class B and you want to scan (with the arp scan) only a C class.</dd>
</dl> 

 <h2>THE INTERESTING PART</h2>
<p>Once you have selected an offline sniffing or a live capture, the upper menu is modified and you can start to do the interesting things... <br/> Some of the following menu are only available in live capture.</p>

<dl> 
<dt><b>Start</b></dt> 

</dl> <dl> 
<dt><b>Start sniffing</b></dt> 
<dd>Starts the sniffing process depending on what you have selected on startup (live or from file)</dd> 
<dt><b>Stop sniffing</b></dt> 
<dd>Stops the sniffing thread.</dd> 
<dt><b>Exit</b></dt> 
<dd>Returns to your favourite shell ;)</dd>
</dl> 

<dl> 
<dt><b>Targets</b></dt> 

</dl> <dl> 
<dt><b>Current Targets</b></dt> 
<dd>Displays a list of hosts in each TARGET. You can selectively remove a host by selecting it and press 'd' or add a new host pressing 'a'. To switch between the two lists, use the ARROWS keys.</dd> 
<dt><b>Select TARGET(s)</b></dt> 
<dd>Lets you select the TARGET(s) as explained in <a href="/docs/linux/man/8-ettercap/">ettercap</a>(8). The syntax is the same as for the command line specification.</dd> 
<dt><b>Protocol...</b></dt> 
<dd>You can choose to sniff only TCP, only UDP or both (ALL).</dd> 
<dt><b>Reverse matching</b></dt> 
<dd>Reverse the matching of a packet. It is equivalent to a NOT before the target specification.</dd> 
<dt><b>Wipe Targets</b></dt> 
<dd>Restores both TARGETS to ANY/ANY/ANY</dd>
</dl> 

<dl> 
<dt><b>Hosts</b></dt> 

</dl> <dl> 
<dt><b>Hosts list</b></dt> 
<dd>Displays the list of hosts detected through an ARP scan or converted from the passive profiles. This list is used by MITM attacks when the ANY target is selected, so if you want to exclude a host from the attack, simply delete it from the list. <br/> You can remove a host from the list by pressing 'd', add it to TARGET1 by pressing '1' or add it to TARGET2 by pressing '2'.</dd> 
<dt><b>Scan for hosts</b></dt> 
<dd>Perform the ARP scan of the netmask if no TARGETS are selected. If TARGETS was specified it only scans for those hosts.</dd> 
<dt><b>Load from file...</b></dt> 
<dd>Loads the hosts list from a file previously saved with &quot;save to file&quot; or hand crafted.</dd> 
<dt><b>Save to file...</b></dt> 
<dd>Save the current hosts list to a file.</dd>
</dl> 

<dl> 
<dt><b>View</b></dt> 

</dl> <dl> 
<dt><b>Connections</b></dt> 
<dd>Displays the connection list. To see detailed information about a connection press 'd', or press 'k' to kill it. To see the traffic for a specific connection, select it and press enter. Once the two-panel interface is displayed you can move the focus with the arrow keys. Press 'j' to switch between joined and split visualization. Press 'k' to kill the connection. Press 'y' to inject interactively and 'Y' to inject a file. Note that it is important which panel has the focus as the injected data will be sent to that address. <br/> HINT: connections marked with an asterisk contain account(s) information.</dd> 
<dt><b>Profiles</b></dt> 
<dd>Displays the passive profile hosts list. Selecting a host will display the relative details (including account with user and pass for that host). <br/> You can convert the passive profile list into the hosts list by pressing 'c'. To purge remote hosts, press 'l'. To purge local hosts, press 'r'. You can also dump the current profile to a file by pressing 'd'; the dumped file can be opened with <a href="/docs/linux/man/8-etterlog/">etterlog</a>(8). <br/> HINT: profiles marked with an asterisk contain account(s) information.</dd> 
<dt><b>Statistics</b></dt> 
<dd>Displays some statistics about the sniffing process.</dd> 
<dt><b>Resolve IP addresses</b></dt> 
<dd>Enables DNS resolution for all the sniffed IP address. CAUTION: this will extremely slow down ettercap. By the way the passive dns resolution is always active. It sniffs dns replies and stores them in a cache. If an ip address is present in that cache, it will be automatically resolved. It is dns resolution for free... ;)</dd> 
<dt><b>Visualization method</b></dt> 
<dd>Change the visualization method for the sniffed data. Available methods: ascii, hex, ebcdic, text, html.</dd> 
<dt><b>Visualization regex</b></dt> 
<dd>Set the visualization regular expression. Only packets matching this regex will be displayed in the connection data window.</dd> 
<dt><b>Set the WiFi key</b></dt> 
<dd>Set the WiFi key used to decrypt WiFi encrypted packets. See <a href="/docs/linux/man/8-ettercap/">ettercap</a>(8) for the format of the key.</dd>
</dl> 

<dl> 
<dt><b>Mitm</b></dt> 

</dl> <dl> 
<dt><b>[...]</b></dt> 
<dd>For each type of attack, a menu entry is displayed. Simply select the attack you want and fill the arguments when asked. You can activate more than one attack at a time.</dd> 
<dt><b>Stop mitm attack(s)</b></dt> 
<dd>Stops all the mitm attacks currently active.</dd>
</dl> 

<dl> 
<dt><b>Filters</b></dt> 

</dl> <dl> 
<dt><b>Load a filter...</b></dt> 
<dd>Load a precompiled filter file. The file must be compiled with <a href="/docs/linux/man/8-etterfilter/">etterfilter</a>(8) before it can be loaded.</dd> 
<dt><b>Stop filtering</b></dt> 
<dd>Unload the filter and stop filtering the connections.</dd>
</dl> 

<dl> 
<dt><b>Logging</b></dt> 

</dl> <dl> 
<dt><b>Log all packets and infos...</b></dt> 
<dd>Given a file name, it will create two files: filename.eci (for information about hosts) and filename.ecp (for all the interesting packets). This is the same as the -L option.</dd> 
<dt><b>Log only infos...</b></dt> 
<dd>This is used only to sniff information about hosts (same as the -l option).</dd> 
<dt><b>Stop logging info</b></dt> 
<dd>Come on... it is self explanatory.</dd> 
<dt><b>Log user messages...</b></dt> 
<dd>Will log all the messages appearing in the bottom window (same as -m option).</dd> 
<dt><b>Compressed file</b></dt> 
<dd>Asterisk-option to control whether or not the logfile should be compressed.</dd>
</dl> 

<dl> 
<dt><b>Plugins</b></dt> 

</dl> <dl> 
<dt><b>Manage the plugins</b></dt> 
<dd>Opens the plugin management window. You can select a plugin and activate it by pressing 'enter'. Plugins already active can be recognized by the [1] symbol instead of [0]. If you select an active plugin, it will be deactivated.</dd> 
<dt><b>Load a plugin...</b></dt> 
<dd>You can load a plugin file that is not in the default search path. (remember that you can browse directories with EC_UID permissions).</dd>
</dl> 
 <h2>ORIGINAL AUTHORS</h2>
<p>Alberto Ornaghi (ALoR) &lt;alor@users.sf.net&gt; <br/> Marco Valleri (NaGA) &lt;naga@antifork.org&gt;</p> <h2>PROJECT STEWARDS</h2>
<p>Emilio Escobar (exfil) &lt;eescobar@gmail.com&gt; <br/> Eric Milam (Brav0Hax) &lt;jbrav.hax@gmail.com&gt;</p> <h2>OFFICIAL DEVELOPERS</h2>
<p>Mike Ryan (justfalter) &lt;falter@gmail.com&gt; <br/> Gianfranco Costamagna (LocutusOfBorg) &lt;costamagnagianfranco@yahoo.it&gt; <br/> Antonio Collarino (sniper) &lt;anto.collarino@gmail.com&gt; <br/> Ryan Linn &lt;sussuro@happypacket.net&gt; <br/> Jacob Baines &lt;baines.jacob@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Dhiru Kholia (kholia) &lt;dhiru@openwall.com&gt; <br/> Alexander Koeppe (koeppea) &lt;format_c@online.de&gt; <br/> Martin Bos (PureHate) &lt;purehate@backtrack.com&gt; <br/> Enrique Sanchez <br/> Gisle Vanem &lt;giva@bgnett.no&gt; <br/> Johannes Bauer &lt;JohannesBauer@gmx.de&gt; <br/> Daten (Bryan Schneiders) &lt;daten@dnetc.org&gt;</p>

 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-ettercap/">ettercap</a>(8)</i> <i><a href="/docs/linux/man/8-ettercap_plugins/">ettercap_plugins</a>(8)</i> <i><a href="/docs/linux/man/8-etterlog/">etterlog</a>(8)</i> <i><a href="/docs/linux/man/8-etterfilter/">etterfilter</a>(8)</i> <i>etter.conf(5)</i> <i>ettercap-pkexec(8)</i></p>
