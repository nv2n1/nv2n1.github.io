---
title: "shorewall(8)"
name: "shorewall"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shorewall/"
description: "shorewall – Administration tool for Shoreline Firewall (Shorewall)"
---

<p>shorewall – Administration tool for Shoreline Firewall (Shorewall)</p> <h2>SYNOPSIS</h2>
<p>shorewall[6][-lite] [options] add { interface[:host-list]... zone | zone host-list }</p><p>shorewall[6][-lite] [options] allow address</p><p>shorewall[6][-lite] [options] blacklist[!] address [option ...]</p><p>shorewall[6][-lite] [options] call function [parameter ...]</p><p>shorewall[6] [trace|debug] [options] [check | ck ] [-e] [-d] [-p] [-r] [-T] [-i] [directory]</p><p>shorewall[6][-lite] [options] clear [-f]</p><p>shorewall[6][-lite] [options] close { open-number | sourcedest [protocol [ port ]]}</p><p>shorewall[6] [trace|debug] [options] [compile | co ] [-e] [-c] [-d] [-p] [-T] [-i] [directory] [pathname]</p><p>shorewall[6][-lite] [options] delete { interface[:host-list]... zone | zone host-list }</p><p>shorewall[6][-lite] [options] disable { interface | provider }</p><p>shorewall[6][-lite] [options] drop address</p><p>shorewall[6][-lite] [options] dump [-x] [-l] [-m] [-c]</p><p>shorewall[6][-lite] [options] enable { interface | provider }</p><p>shorewall[6] [options] export [directory1] [user@]system[:directory2]</p><p>shorewall[6][-lite] [options] forget [filename]</p><p>shorewall[6][-lite] [options] help</p><p>shorewall[-lite] [options] hits [-t]</p><p>shorewall[-lite] [options] ipcalc {address mask | address/vlsm}</p><p>shorewall[-lite] [options] iprange address1-address2</p><p>shorewall[6][-lite] [options] iptrace iptables match expression</p><p>shorewall[6][-lite] [options] logdrop address</p><p>shorewall[6][-lite] [options] logwatch [-m] [refresh-interval]</p><p>shorewall[6][-lite] [options] logreject address</p><p>shorewall[6][-lite] [options] noiptrace iptables match expression</p><p>shorewall[6][-lite] [options] open source dest [ protocol [ port ] ]</p><p>shorewall[6][-lite] [options] reenable { interface | provider }</p><p>shorewall[6][-lite] [options] reject address</p><p>shorewall[6][-lite] [options] reload [-n] [-p [-d]] [-f] [-c] [-T] [-i] [-C] [directory]</p><p>shorewall[6] remote-getcaps [-s] [-R] [-r root-user-name] [-T] [-i] [[-D]directory] [system]</p><p>shorewall[6] [options] remote-getrc [-s] [-c] [-r root-user-name] [-T] [-i] [[-D]directory] [system]</p><p>shorewall[6] [options] remote-start [-s] [-c] [-r root-user-name] [-T] [-i] [[-D]directory] [system]</p><p>shorewall[6] [options] remote-reload [-s] [-c] [-r root-user-name] [-T] [-i] [[-D]directory] [system]</p><p>shorewall[6] [options] remote-restart [-s] [-c] [-r root-user-name] [-T] [-i] [[-D]directory] [system]</p><p>shorewall[6][-lite] [options] reset [chain ...]</p><p>shorewall[6][-lite] [options] restart [-n] [-p [-d]] [-f] [-c] [-T] [-i] [-C] [directory]</p><p>shorewall[6][-lite] [options] restore [-n] [-p] [-C] [filename]</p><p>shorewall[6][-lite] [options] run command [parameter ...]</p><p>shorewall[6] [options] safe-restart [-d] [-p] [-t timeout] [directory]</p><p>shorewall[6] [options] safe-start [-d] [-p] [-t timeout] [directory]</p><p>shorewall[6][-lite] [options] save [-C] [filename]</p><p>shorewall[6][-lite] [options] savesets</p><p>shorewall[6][-lite] [options] {show | list | ls } [-x] {bl|blacklists}</p><p>shorewall[6][-lite] [options] {show | list | ls } [-b] [-x] [-l] [-t {filter|mangle|nat|raw}] [chain...]</p><p>shorewall[6][-lite] [options] {show | list | ls } [-f] capabilities</p><p>shorewall[6] [options] {show | list | ls } [-f] {actions|macros}</p><p>shorewall[6] [options] {show | list | ls } action action</p><p>shorewall[6][-lite] [options] {show | list | ls } {classifiers|connections|config|events|filters|ip|ipa|ipsec|zones|policies|marks}</p><p>shorewall[6][-lite] [options] {show | list | ls } event event</p><p>shorewall[6][-lite] [options] {show | list | ls } [-c] routing</p><p>shorewall[6] [options] {show | list | ls } macro macro</p><p>shorewall[6][-lite] [options] {show | list | ls } [-x] {mangle|nat|raw}</p><p>shorewall[6][-lite] [options] {show | list | ls } saves</p><p>shorewall[6][-lite] [options] {show | list | ls } [-m] log</p><p>shorewall[6][-lite] [trace|debug] [options] start [-n] [-f] [-p] [-c] [-T [-i]] [-C] [directory]</p><p>shorewall[6][-lite] [options] stop [-f]</p><p>shorewall[6][-lite] [options] status [-i]</p><p>shorewall[6] [options] try directory [timeout]</p><p>shorewall[6] [options] update [-b] [-d] [-r] [-T] [-a] [-i] [-A] [directory]</p><p>shorewall[6][-lite] [options] version [-a]</p><h2>DESCRIPTION</h2>
<p>Beginning with Shorewall 5.1.0, the <b>shorewall</b> utility is used to control the Shoreline Firewall (Shorewall), Shorewall Firewall 6 (Shorewall6), Shorewall Firewall Lite (Shorewall-lite) and Shorewall Firewall 6 Lite (Shorewall6-lite). The utility may be accessed under four different names:</p>
<p><b>shorewall</b></p>
<p>Controls the Shorewall configuration when Shorewall is installed. If Shorewall is not installed, the <b>shorewall</b> command controls Shorewall-lite if it is installed. If neither Shorewall nor Shorewall-lite is installed, the <b>shorewall</b> command controls Shorewall6-lite if it is installed.</p>
<p><b>shorewall6</b></p>
<p>The <b>shorewall6</b> command controls Shorewall6 when Shorewall6 is installed.</p>
<p>shorewall-lite</p>
<p>The <b>shorewall-lite</b> command controls Shorewall-lite when Shorewall-lite is installed.</p>
<p>shorewall6-lite</p>
<p>The <b>shorewall6-lite</b> command controls Shorewall6-lite when Shorewall6-lite is installed.</p>
<p>Prior to Shorewall 5.1.0, these four commands were implemented as four separate program, each of which controlled only a single firewall package. This manpage serves to document both the Shorewall 5.1 and Shorewall 5.0 CLI.</p> <h2>OPTIONS</h2>
<p>The <i>options</i> are:</p>
<p><b>-4</b></p>
<p>Added in Shorewall 5.1.0. Causes the command to operate on the Shorewall configuration or the Shorewall-lite configuration. It is the default when either of those products is installed and when the command is <b>shorewall</b> or <b>shorewall-lite</b>.</p>
<p><b>-6</b></p>
<p>Added in Shorewall 5.1.0. Causes the command to operate on the Shorewall6 or Shorewall6-lite configuration. It is the default when only Shorewall6-lite is installed and when the command is <b>shorewall6</b> or <b>shorewall6-lite</b>.</p>
<p><b>-l</b></p>
<p>Added in Shorewall 5.1.0. Causes the command to operate on either Shorewall-lite or Shorewall-6 lite and is the default when Shorewall is not installed or when the command is <b>shorewall-lite</b> or <b>shorewall6-lite</b>.</p><p>With all four firewall products (Shorewall, Shorewall6, Shorewall-lite and Shorewall6-lite) installed, the following table shows the correspondence between the name used to invoke the command and the <b>shorewall</b> command with the above three options.</p>
<p><b>Table 1. All four products installed</b></p>

<p>The next table shows the correspondence when only Shorewall-lite and Shorewall6-lite are installed.</p>
<p><b>Table 2. Only Shorewall-lite and Shorewall6-lite installed</b></p>

<p>Note that when Shorewall isn't installed, the 'shorewall' command behaves like shorewall-lite. The same is not true with respect to Shorewall6, &quot;shorewall6&quot; and 'shorewall6-lite&quot;. You can make 'shorewall6' behave like 'shorewallt-lite' by adding the following command to root's .profile file (or to .bashrc, if root's shell is bash):</p>
 <pre>    alias shorewall6=shorewall6-lite</pre> <p><b>-v</b>[<i>verbosity</i>]</p>
<p>Alters the amount of output produced by the command. If neither the <b>-v</b> nor <b>-q</b> option are specified, the amount of output is determined by the VERBOSITY setting in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)).</p><p>When no <i>verbosity</i> is specified, each instance of this option causes 1 to be added to the effective verbosity. When <i>verbosity</i> (-1,0,1 or 2) is given, the command is executed at the specified VERBOSITY. There may be no white-space between <b>-v</b> and the <i>verbosity</i>.</p> <p><b>-q</b></p>
<p>Alters the amount of output produced by the command. If neither the <b>-v</b> nor <b>-q</b> option are specified, the amount of output is determined by the VERBOSITY setting in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)).</p><p>Each instance of this option causes 1 to be subtracted from the effective verbosity.</p> <p><b>-t</b></p>
<p>Causes all progress messages to be timestamped.</p>
<p>-T</p>
<p>Added in Shorewall 5.2.4 to replace the earlier <b>trace</b> keyword.. If the command invokes the generated firewall script, the script's execution will be traced to standard error.</p>
<p>-D</p>
<p>Added in Shorewall 5.2.4 to replace the earlier debug keyword. If the command invokes the generated firewall script, individual invocations of the ip[6]tables utility will be used to configure the ruleset rather than ip[6]tables-restore. This is useful for diagnosing ip[6]tables-restore failures on a *COMMIT command.</p>

<p><br/>
<b>Note</b>
</p><p>Prior to Shorewall 5.2.4, the general syntax for a CLI command was:</p>
<p>[<b>trace|debug</b>] [<b>nolock</b>] [<i>options</i>] <i>command</i> [<i>command-options</i>] [<i>command-arguments</i>]</p>
<p>Examples:</p>
 <pre>    shorewall debug -tv2 reload
    shorewall trace check
    shorewall nolock enable eth0</pre> <p>In Shorewall 5.2.4 and later, those commands would be:</p>
 <pre>    shorewall -Dtv2 reload
    shorewall check -D
    shorewall -N enable eth0</pre> <p>While not shown in the command synopses at the top of this page, the <b>nolock</b> keyword is still supported in Shorewall 5.2.4 and later, but is deprecated in favor of the -<b>N </b>option.</p>
 <h2>COMMANDS</h2>
<p>The available commands are listed below.</p>
<p><b>add </b>{ <i>interface</i>[:<i>host-list</i>]... <i>zone</i> | <i>zone</i> <i>host-list</i> }</p>
<p>Adds a list of hosts or subnets to a dynamic zone usually used with VPN's.</p><p>The <i>interface</i> argument names an interface defined in the <b>shorewall-interfaces</b>[2](5) (<b>shorewall6-interfaces</b>[2](5))file. A <i>host-list</i> is comma-separated list whose elements are host or network addresses..if n .sp</p>
<p><br/>
<b>Caution</b>
<br/>
The <b>add</b> command is not very robust. If there are errors in the <i>host-list</i>, you may see a large number of error messages yet a subsequent <b>shorewall show zones</b> command will indicate that all hosts were added. If this happens, replace <b>add</b> by <b>delete</b> and run the same command again. Then enter the correct command.</p> <p>Beginning with Shorewall 4.5.9, the <b>dynamic_shared</b> zone option (<b>shorewall-zones</b>[3](5),<b>shorewall6-zones</b>[3](5)) allows a single ipset to handle entries for multiple interfaces. When that option is specified for a zone, the <b>add</b> command has the alternative syntax in which the <i>zone</i> name precedes the <i>host-list</i>.</p> <p><b>allow</b> <i>address</i></p>
<p>Re-enables receipt of packets from hosts previously blacklisted by a <b>blacklist</b>, <b>drop</b>, <b>logdrop</b>, <b>reject</b>, or <b>logreject</b> command.</p>
<p><b>blacklist[!]</b> <i>address</i> [ <i>option</i> ... ]</p>
<p>Added in Shorewall 5.0.8 and requires DYNAMIC_BLACKLIST=ipset.. in <b>shorewall.conf</b>[1](5). Causes packets from the given host or network <i>address</i> to be dropped, based on the setting of BLACKLIST in <b>shorewall.conf</b>[1](5). The <i>address</i> along with any <i>option</i>s are passed to the <b>ipset add</b> command. Probably the most useful <i>option</i> is the <b>timeout</b> option. For example, to permanently blacklist 192.0.2.22, the command would be:</p> <pre>    shorewall blacklist 192.0.2.22 timeout 0</pre> <p>Beginning with Shorewall 5.2.5, the above command can be shortened to:</p>
 <pre>    shorewall blacklist! 192.0.2.22</pre> <p>If the <b>disconnect</b> option is specified in the DYNAMIC_BLACKLISTING setting, then the effective VERBOSITY determines the amount of information displayed:</p>

<p>•If the effective verbosity is &gt; 0, then a message giving the number of conntrack flows deleted by the command is displayed.</p>

<p>•If the effective verbosity is &gt; 1, then the conntrack table entries deleted by the command are also displayed.</p> <p><b>call </b><b></b><i>function</i><b> [ </b><b></b><i>parameter</i><b> ... ]</b></p>
<p>Added in Shorewall 4.6.10. Allows you to call a function in one of the Shorewall libraries or in your compiled script. function must name the shell function to be called. The listed parameters are passed to the function.</p><p>The function is first searched for in lib.base, lib.common, lib.cli and lib.cli-std. If it is not found, the call command is passed to the generated script to be executed.</p> <p><b>check</b> [-<b>e</b>] [-<b>d</b>] [-<b>p</b>] [-<b>r</b>] [-<b>T</b>] [-<b>i</b>] [-D][<i>directory</i>]</p>
<p>Not available with Shorewall[6]-lite.</p><p>Compiles the configuration in the specified <i>directory</i> and discards the compiled output script. If no <i>directory</i> is given, then /etc/shorewall is assumed.</p>
<p>The <b>-e</b> option causes the compiler to look for a file named capabilities. This file is produced using the command <b>shorewall-lite show -f capabilities &gt; capabilities</b> on a system with Shorewall Lite installed.</p>
<p>The <b>-d</b> option causes the compiler to be run under control of the Perl debugger.</p>
<p>The <b>-p</b> option causes the compiler to be profiled via the Perl <b>-wd:DProf</b> command-line option.</p>
<p>The <b>-r</b> option was added in Shorewall 4.5.2 and causes the compiler to print the generated ruleset to standard out.</p>
<p>The <b>-T</b> option was added in Shorewall 4.4.20 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p>
<p>The <b>-i</b> option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)).</p>
<p>The <b>-D </b>option was added in Shoewall 5.2.4 and causes the compiler to write a large amount of debugging information to standard output.</p> <p><b>clear</b> [-<b>f</b>]</p>
<p>Clear will remove all rules and chains installed by Shorewall. The firewall is then wide open and unprotected. Existing connections are untouched. Clear is often used to see if the firewall is causing connection problems.</p><p>If <b>-f</b> is given, the command will be processed by the compiled script that executed the last successful <b>start</b>, <b>restart</b> or <b>reload</b> command if that script exists.</p> <p><b>close</b> { <i>open-number</i> | <i>source</i> <i>dest</i> [ <i>protocol</i> [ <i>port</i> ] ] }</p>
<p>Added in Shorewall 4.5.8. This command closes a temporary open created by the <b>open</b> command. In the first form, an <i>open-number</i> specifies the open to be closed. Open numbers are displayed in the <b>num</b> column of the output of the <b>shorewall show opens </b>command.</p><p>When the second form of the command is used, the parameters must match those given in the earlier <b>open</b> command.</p>
<p>This command requires that the firewall be in the started state and that DYNAMIC_BLACKLIST=Yes in <b>shorewall.conf (5)</b>[1].</p> <p><b>compile </b>[-<b>e</b>] [-<b>c</b>] [-<b>d</b>] [-<b>p</b>] [-<b>T</b>] [-<b>i</b>] [-D] [<i> directory </i>] [<i> pathname</i> ]</p>
<p>Not available with shorewall[6]-lite.</p><p>Compiles the current configuration into the executable file <i>pathname</i>. If a <i>directory</i> is supplied, Shorewall will look in that directory first for configuration files. If the <i>pathname</i> is omitted, the file firewall in the VARDIR (normally /var/lib/shorewall/) is assumed. A <i>pathname</i> of '-' causes the compiler to send the generated script to it's standard output file. Note that '-v-1' is usually specified in this case (e.g., <b>shorewall -v-1 compile -- -</b>) to suppress the 'Compiling...' message normally generated by /sbin/shorewall.</p>
<p>When <b>-e</b> is specified, the compilation is being performed on a system other than where the compiled script will run. This option disables certain configuration options that require the script to be compiled where it is to be run. The use of <b>-e</b> requires the presence of a configuration file named capabilities which may be produced using the command <b>shorewall-lite show -f capabilities &gt; capabilities</b> on a system with Shorewall Lite installed</p>
<p>The <b>-c</b> option was added in Shorewall 4.5.17 and causes conditional compilation of a script. The script specified by <i>pathname</i> (or implied if <b>pathname</b> is omitted) is compiled if it doesn't exist or if there is any file in the <i>directory</i> or in a directory on the CONFIG_PATH that has a modification time later than the file to be compiled. When no compilation is needed, a message is issued and an exit status of zero is returned.</p>
<p>The <b>-d</b> option causes the compiler to be run under control of the Perl debugger.</p>
<p>The <b>-p</b> option causes the compiler to be profiled via the Perl <b>-wd:DProf</b> command-line option.</p>
<p>The <b>-T</b> option was added in Shorewall 4.4.20 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p>
<p>The <b>-i</b> option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)).</p>
<p>The <b>-D </b>option was added in Shoewall 5.2.4 and causes the compiler to write a large amount of debugging information to standard output.</p> <p><b>delete </b>{ <i>interface</i>[:<i>host-list</i>]... <i>zone</i> | <i>zone</i> <i>host-list</i> }</p>
<p>The delete command reverses the effect of an earlier <b>add</b> command.</p><p>The <i>interface</i> argument names an interface defined in the <b>shorewall-interfaces</b>[2](5) (<b>shorewall6-interfaces</b>[2](5) file. A <i>host-list</i> is comma-separated list whose elements are a host or network address.</p>
<p>Beginning with Shorewall 4.5.9, the <b>dynamic_shared</b> zone option (<b>shorewall-zones</b>[3](5), <b>shorewall6-zones</b>[3](5)) allows a single ipset to handle entries for multiple interfaces. When that option is specified for a zone, the <b>delete</b> command has the alternative syntax in which the <i>zone</i> name precedes the <i>host-list</i>.</p> <p><b>disable </b>{ <i>interface</i> | <i>provider</i> }</p>
<p>Added in Shorewall 4.4.26. Disables the optional provider associated with the specified <i>interface</i> or <i>provider</i>. Where more than one provider share a single network interface, a <i>provider</i> name must be given.</p><p>Beginning with Shorewall 4.5.10, this command may be used with any optional network interface. <i>interface</i> may be either the logical or physical name of the interface. The command removes any routes added from <b>shorewall-routes</b>[4](5) (<b>shorewall6-routes</b>[4](5))and any traffic shaping configuration for the interface.</p> <p><b>drop</b> <i>address</i></p>
<p>Causes traffic from the listed <i>address</i>es to be silently dropped. This command requires that the firewall be in the started state and that DYNAMIC_BLACKLIST=Yes in <b>shorewall.conf (5)</b>[1].</p>
<p><b>dump </b> [-<b>x</b>] [-<b>l</b>] [-<b>m</b>] [-<b>c</b>]</p>
<p>Produces a verbose report about the firewall configuration for the purpose of problem analysis.</p><p>The <b>-x</b> option causes actual packet and byte counts to be displayed. Without that option, these counts are abbreviated.</p>
<p>The <b>-m</b> option causes any MAC addresses included in Shorewall log messages to be displayed.</p>
<p>The <b>-l</b> option causes the rule number for each Netfilter rule to be displayed.</p>
<p>The <b>-c</b> option causes the route cache to be dumped in addition to the other routing information.</p> <p><b>enable </b>{ <i>interface</i> | <i>provider</i> }</p>
<p>Added in Shorewall 4.4.26. Enables the optional provider associated with the specified <i>interface</i> or <i>provider</i>. Where more than one provider share a single network interface, a <i>provider</i> name must be given.</p><p>Beginning with Shorewall 4.5.10, this command may be used with any optional network interface. <i>interface</i> may be either the logical or physical name of the interface. The command sets /proc entries for the interface, adds any route specified in <b>shorewall-routes</b>[4](5) (<b>shorewall6-routes</b>[4](5)) and installs the interface's traffic shaping configuration, if any.</p> <p><b>export </b>[<i> directory1</i> ] [<i> user</i>@]<i>system</i>[:<i>directory2</i> ]</p>
<p>Not available with Shorewall[6]-lite.</p><p>If <i>directory1</i> is omitted, the current working directory is assumed.</p>
<p>Allows a non-root user to compile a shorewall script and stage it on a system (provided that the user has access to the system via ssh). The command is equivalent to:</p>
 <pre>    <b>/sbin/shorewall compile -e</b> <i>directory1</i> <i>directory1</i><b>/firewall &amp;&amp;\</b>
    <b>scp</b> directory1<b>/firewall</b> <i>directory1</i><b>/firewall.conf</b> [<i>user</i>@]<b>system</b>:[<i>directory2</i>]</pre> <p>In other words, the configuration in the specified (or defaulted) directory is compiled to a file called firewall in that directory. If compilation succeeds, then firewall and firewall.conf are copied to <i>system</i> using scp.</p> <p><b>forget</b> [ <i>filename</i> ]</p>
<p>Deletes /var/lib/shorewall/<i>filename</i> and /var/lib/shorewall/save. If no <i>filename</i> is given then the file specified by RESTOREFILE in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)) is assumed.</p>
<p><b>help</b></p>
<p>Displays a syntax summary.</p>
<p><b>hits</b> [-<b>t</b>]</p>
<p>Generates several reports from Shorewall log messages in the current log file. If the <b>-t</b> option is included, the reports are restricted to log messages generated today. Not available with Shorewall6[-lite].</p>
<p><b>ipcalc</b> { address mask | address/vlsm }</p>
<p>Ipcalc displays the network address, broadcast address, network in CIDR notation and netmask corresponding to the input[s]. Not available with Shorewall6[-lite].</p>
<p><b>iprange </b><i>address1</i>-<i>address2</i></p>
<p>Iprange decomposes the specified range of IP addresses into the equivalent list of network/host addresses. Not available with Shorewall6[-lite].</p>
<p><b>iptrace</b> <i>iptables match expression</i></p>
<p>This is a low-level debugging command that causes iptables TRACE log records to be created. See <a href="/docs/linux/man/8-iptables/">iptables</a>(8) for details.</p><p>The <i>iptables match expression</i> must be one or more matches that may appear in both the raw table OUTPUT and raw table PREROUTING chains.</p>
<p>The log message destination is determined by the currently-selected IPv4 or IPv6 <b>logging backend</b>[5].</p> <p><b>list</b></p>
<p><b>list</b> is a synonym for <b>show</b> -- please see below.</p>
<p><b>logdrop</b> <i>address</i></p>
<p>Causes traffic from the listed <i>address</i>es to be logged then discarded. Logging occurs at the log level specified by the BLACKLIST_LOGLEVEL setting in <b>shorewall.conf</b>[1] (5) (<b>shorewall6.conf</b>[1](5)). This command requires that the firewall be in the started state and that DYNAMIC_BLACKLIST=Yes in <b>shorewall.conf (5)</b>[1].</p>
<p><b>logwatch </b>[-<b>m</b>] [<i> refresh-interval </i>]</p>
<p>Monitors the log file specified by the LOGFILE option in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)) and produces an audible alarm when new Shorewall messages are logged. The <b>-m</b> option causes the MAC address of each packet source to be displayed if that information is available. The <i>refresh-interval</i> specifies the time in seconds between screen refreshes. You can enter a negative number by preceding the number with &quot;--&quot; (e.g., <b>shorewall logwatch -- -30</b>). In this case, when a packet count changes, you will be prompted to hit any key to resume screen refreshes.</p>
<p><b>logreject</b><i> address</i></p>
<p>Causes traffic from the listed <i>address</i>es to be logged then rejected. Logging occurs at the log level specified by the BLACKLIST_LOGLEVEL setting in <b>shorewall.conf</b>[1] (5), (<b>shorewall6.conf</b>[1](5)). This command requires that the firewall be in the started state and that DYNAMIC_BLACKLIST=Yes in <b>shorewall.conf (5)</b>[1].</p>
<p><b>ls</b></p>
<p><b>ls</b> is a synonym for <b>show</b> -- please see below.</p>
<p><b>noiptrace </b><i>iptables match expression</i></p>
<p>This is a low-level debugging command that cancels a trace started by a preceding <b>iptrace</b> command.</p><p>The <i>iptables match expression</i> must be one given in the <b>iptrace</b> command being canceled.</p> <p><b>open</b> <i>source</i> <i>dest</i> [ <i>protocol</i> [ <i>port</i> ] ]</p>
<p>Added in Shorewall 4.6.8. This command requires that the firewall be in the started state and that DYNAMIC_BLACKLIST=Yes in <b>shorewall.conf (5)</b>[1]. The effect of the command is to temporarily open the firewall for connections matching the parameters.</p><p>The <i>source</i> and <i>dest</i> parameters may each be specified as <b>all</b> if you don't wish to restrict the connection source or destination respectively. Otherwise, each must contain a host or network address or a valid DNS name.</p>
<p>The <i>protocol</i> may be specified either as a number or as a name listed in /etc/protocols. The <i>port</i> may be specified numerically or as a name listed in /etc/services.</p>
<p>To reverse the effect of a successful <b>open</b> command, use the <b>close</b> command with the same parameters or simply restart the firewall.</p>
<p>Example: To open the firewall for SSH connections to address 192.168.1.1, the command would be:</p>
 <pre>    shorewall open all 192.168.1.1 tcp 22</pre> <p>To reverse that command, use:</p>
 <pre>    shorewall close all 192.168.1.1 tcp 22</pre> <p><b>reenable</b>{ <i>interface</i> | <i>provider</i> }</p>
<p>Added in Shorewall 4.6.9. This is equivalent to a <b>disable</b> command followed by an <b>enable</b> command on the specified <i>interface</i> or <i>provider</i>.</p>
<p><b>reject</b><i> address</i></p>
<p>Causes traffic from the listed <i>address</i>es to be silently rejected. This command requires that the firewall be in the started state and that DYNAMIC_BLACKLIST=Yes in <b>shorewall.conf (5)</b>[1].</p>
<p><b>reload </b>[-<b>n</b>] [-<b>p</b>] [-<b>d</b>] [-<b>f</b>] [-<b>c</b>] [-<b>T</b>] [-<b>i</b>] [-<b>C</b>] [-D] [ <i>directory</i> ]</p>
<p>This command was re-implemented in Shorewall 5.0.0. The pre-5.0.0 <b>reload</b> command is now called <b>remote-restart</b> (see below).</p><p>Shorewall and Shorewall6</p>
<p>Reload is similar to <b>shorewall start</b> except that it assumes that the firewall is already started. Existing connections are maintained. If a <i>directory</i> is included in the command, Shorewall will look in that <i>directory</i> first for configuration files.</p><p>The <b>-n</b> option causes Shorewall to avoid updating the routing table(s).</p>
<p>The <b>-p</b> option causes the connection tracking table to be flushed; the <b>conntrack</b> utility must be installed to use this option.</p>
<p>The <b>-d</b> option causes the compiler to run under the Perl debugger.</p>
<p>The <b>-f</b> option suppresses the compilation step and simply reused the compiled script which last started/restarted Shorewall, provided that /etc/shorewall and its contents have not been modified since the last start/restart.</p>
<p>The <b>-c</b> option was added in Shorewall 4.4.20 and performs the compilation step unconditionally, overriding the AUTOMAKE setting in <b>shorewall.conf</b>[1](5) (Shorewall and Shorewall6 only). When both <b>-f</b> and <b>-c</b> are present, the result is determined by the option that appears last.</p>
<p>The <b>-T</b> option was added in Shorewall 4.5.3 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p>
<p>The <b>-i</b> option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5))..</p>
<p>The <b>-C</b> option was added in Shorewall 4.6.5 and is only meaningful when AUTOMAKE=Yes in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)). If an existing firewall script is used and if that script was the one that generated the current running configuration, then the running netfilter configuration will be reloaded as is so as to preserve the iptables packet and byte counters.</p>
<p>The <b>-D </b>option was added in Shoewall 5.2.4 and causes the compiler to write a large amount of debugging information to standard output.</p> <p>Shorewall-lite and Shorewall6-lite</p>
<p>Reload is similar to <b>shorewall start</b> except that it assumes that the firewall is already started. Existing connections are maintained.</p><p>The <b>-n</b> option causes Shorewall to avoid updating the routing table(s).</p>
<p>The <b>-p</b> option causes the connection tracking table to be flushed; the <b>conntrack</b> utility must be installed to use this option.</p>
<p>The <b>-C</b> option was added in Shorewall 4.6.5 If the existing firewall script is the one that generated the current running configuration, then the running netfilter configuration will be reloaded as is so as to preserve the iptables packet and byte counters.</p> <p><b>remote-getcaps</b> [-<b>R</b>] [-<b>r</b> <i>root-user-name</i>] [ [ -D ] <i>directory</i> ] [ <i>system</i> ]</p>
<p>Added in Shoreall 5.2.0, this command executes <b>shorewall[6]-lite show capabilities -f &gt; /var/lib/shorewall[6]-lite/capabilities</b> on the remote <i>system</i> via ssh then the generated file is copied to <i>directory</i> on the local system. If no <i>directory</i> is given, the current working directory is assumed.</p><p>if <b>-R</b> is included, the remote shorewallrc file is also copied to <i>directory</i>.</p>
<p>If <b>-r</b> is included, it specifies that the root user on <i>system</i> is named <i>root-user-name</i> rather than &quot;root&quot;.</p> <p><b>remote-getrc</b> [-<b>c</b>] [-<b>r</b> <i>root-user-name</i>] [ [ -D ] <i>directory</i> ] [ <i>system</i> ]</p>
<p>Added in Shoreall 5.2.0, this command copies the shorewallrc file from the remote <i>system</i> to <i>directory</i> on the local system. If no <i>directory</i> is given, the current working directory is assumed.</p><p>if <b>-c</b> is included, the remote capabilities are also copied to <i>directory</i>, as is done by the <b>remote-getcaps</b> command.</p>
<p>If <b>-r</b> is included, it specifies that the root user on <i>system</i> is named <i>root-user-name</i> rather than &quot;root&quot;.</p> <p><b>remote-start</b> [-<b>n</b>] [-<b>s</b>] [-<b>c</b>] [-<b>r</b> <i>root-user-name</i>] [-<b>T</b>] [-<b>i</b>] [ [ -D ] <i>directory</i> ] [ <i>system</i> ]</p>
<p>This command was renamed from <b>load</b> in Shorewall 5.0.0 and is only available in Shorewall and Shoreawall6.</p><p>If <i>directory</i> is omitted, the current working directory is assumed. Allows a non-root user to compile a shorewall script and install it on a system (provided that the user has root access to the system via ssh). The command is equivalent to:</p>
 <pre>    <b>/sbin/shorewall compile -e</b> <i></i><i>directory</i> <i>directory</i><b>/firewall &amp;&amp;\</b>
    <b>scp</b> <i>directory</i><b>/firewall</b> <i>directory</i><b>/firewall.conf</b> <b>root@</b><i>system</i><b>:/var/lib/shorewall-lite/ &amp;&amp;\</b>
    <b>ssh root@</b><i>system</i> <b>'/sbin/shorewall-lite start'</b></pre> <p>In other words, the configuration in the specified (or defaulted) directory is compiled to a file called firewall in that directory. If compilation succeeds, then firewall is copied to <i>system</i> using scp. If the copy succeeds, Shorewall Lite on <i>system</i> is started via ssh. Beginning with Shorewall 5.0.13, if <i>system</i> is omitted, then the FIREWALL option setting in <b>shorewall.conf</b>[6](5) (<b><a href="/docs/linux/man/5-shorewall6-conf/">shorewall6.conf</a>(5)</b>[1]) is assumed. In that case, if you want to specify a <i>directory</i>, then the <b>-D</b> option must be given.</p>
<p>The <b>-n</b> option causes Shorewall to avoid updating the routing table(s).</p>
<p>If <b>-s</b> is specified and the <b>start</b> command succeeds, then the remote Shorewall-lite configuration is saved by executing <b>shorewall-lite save</b> via ssh.</p>
<p>if <b>-c</b> is included, the command <b>shorewall[6]-lite show capabilities -f &gt; /var/lib/shorewall[6]-lite/capabilities</b> is executed via ssh then the generated file is copied to <i>directory</i> using scp. This step is performed before the configuration is compiled.</p>
<p>If <b>-r</b> is included, it specifies that the root user on <i>system</i> is named <i>root-user-name</i> rather than &quot;root&quot;.</p>
<p>The <b>-T</b> option was added in Shorewall 4.5.3 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p> <p><b>remote-reload </b>[-<b>s</b>] [-<b>c</b>] [-<b>r</b> <i>root-user-name</i>] [-<b>T</b>] [-<b>i</b>] [ [ -D ] <i>directory</i> ] [ <i>system</i> ]</p>
<p>This command was added in Shorewall 5.0.0 and is only available in Shorewall and Shorewall6.</p><p>If <i>directory</i> is omitted, the current working directory is assumed. Allows a non-root user to compile a shorewall script and install it on a system (provided that the user has root access to the system via ssh). The command is equivalent to:</p>
 <pre>    <b>/sbin/shorewall compile -e</b> <i>directory</i> <i>directory</i><b>/firewall &amp;&amp;\</b>
    <b>scp</b> <i>directory</i><b>/firewall</b> <i>directory</i><b>/firewall.conf</b> <b>root@</b><i>system</i><b>:/var/lib/shorewall-lite/ &amp;&amp;\</b>
    <b>ssh root@</b><i>system</i> <b>'/sbin/shorewall-lite reload'</b></pre> <p>In other words, the configuration in the specified (or defaulted) directory is compiled to a file called firewall in that directory. If compilation succeeds, then firewall is copied to <i>system</i> using scp. If the copy succeeds, Shorewall Lite on <i>system</i> is restarted via ssh. Beginning with Shorewall 5.0.13, if <i>system</i> is omitted, then the FIREWALL option setting in <b><a href="/docs/linux/man/5-shorewall6-conf/">shorewall6.conf</a>(5)</b>[1] (<b>shorewall6.conf</b>[1](5)) is assumed. In that case, if you want to specify a <i>directory</i>, then the <b>-D</b> option must be given.</p>
<p>If <b>-s</b> is specified and the <b>restart</b> command succeeds, then the remote Shorewall-lite configuration is saved by executing <b>shorewall-lite save</b> via ssh.</p>
<p>if <b>-c</b> is included, the command <b>shorewall-lite show capabilities -f &gt; /var/lib/shorewall-lite/capabilities</b> is executed via ssh then the generated file is copied to <i>directory</i> using scp. This step is performed before the configuration is compiled.</p>
<p>If <b>-r</b> is included, it specifies that the root user on <i>system</i> is named <i>root-user-name</i> rather than &quot;root&quot;.</p>
<p>The <b>-T</b> option was added in Shorewall 4.5.3 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p>
<p>The <b>-i</b> option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)).</p> <p><b>remote-restart </b>[-<b>s</b>] [-<b>c</b>] [-<b>r</b> <i>root-user-name</i>] [-<b>T</b>] [-<b>i</b>] [ [ -D ] <i>directory</i> ] [ <i>system</i> ]</p>
<p>This command was renamed from <b>reload</b> in Shorewall 5.0.0 and is available in Shorewall and Shorewall6 only.</p><p>If <i>directory</i> is omitted, the current working directory is assumed. Allows a non-root user to compile a shorewall script and install it on a system (provided that the user has root access to the system via ssh). The command is equivalent to:</p>
 <pre>    <b>/sbin/shorewall compile -e</b> <i>directory</i> <i>directory</i><b>/firewall &amp;&amp;\</b>
    <b>scp</b> <i>directory</i><b>/firewall</b> <i>directory</i><b>/firewall.conf</b> <b>root@</b><i>system</i><b>:/var/lib/shorewall-lite/ &amp;&amp;\</b>
    <b>ssh root@</b><i>system</i> <b>'/sbin/shorewall-lite restart'</b></pre> <p>In other words, the configuration in the specified (or defaulted) directory is compiled to a file called firewall in that directory. If compilation succeeds, then firewall is copied to <i>system</i> using scp. If the copy succeeds, Shorewall Lite on <i>system</i> is restarted via ssh. Beginning with Shorewall 5.0.13, if <i>system</i> is omitted, then the FIREWALL option setting in <b><a href="/docs/linux/man/5-shorewall6-conf/">shorewall6.conf</a>(5)</b>[1] (<b>shorewall6.conf</b>[1](5)) is assumed. In that case, if you want to specify a <i>directory</i>, then the <b>-D</b> option must be given.</p>
<p>If <b>-s</b> is specified and the <b>restart</b> command succeeds, then the remote Shorewall-lite configuration is saved by executing <b>shorewall-lite save</b> via ssh.</p>
<p>if <b>-c</b> is included, the command <b>shorewall-lite show capabilities -f &gt; /var/lib/shorewall-lite/capabilities</b> is executed via ssh then the generated file is copied to <i>directory</i> using scp. This step is performed before the configuration is compiled.</p>
<p>If <b>-r</b> is included, it specifies that the root user on <i>system</i> is named <i>root-user-name</i> rather than &quot;root&quot;.</p>
<p>The <b>-T</b> option was added in Shorewall 4.5.3 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p>
<p>The <b>-i</b> option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5).</p> <p><b>reset [</b><b></b><i>chain</i><b>, ...]</b></p>
<p>Resets the packet and byte counters in the specified <i>chain</i>(s). If no <i>chain</i> is specified, all the packet and byte counters in the firewall are reset.</p><p>Beginning with Shorewall 5.0.0, <i>chain</i> may be composed of both a table name and a chain name separated by a colon (e.g., mangle:PREROUTING). Chain names following that don't include a table name are assumed to be in that same table. If no table name is given in the command, the filter table is assumed.</p> <p><b>restart </b>[-<b>n</b>] [-<b>p</b>] [-<b>d</b>] [-<b>f</b>] [-<b>c</b>] [-<b>T</b>] [-<b>i</b>] [-<b>C</b>] [-D] [ <i>directory</i> ]</p>
<p>Beginning with Shorewall 5.0.0, this command performs a true restart. The firewall is completely stopped as if a <b>stop</b> command had been issued then it is started again.</p><p>Shorewall and Shorewall6</p>
<p>If a <i>directory</i> is included in the command, Shorewall will look in that <i>directory</i> first for configuration files.</p><p>The <b>-n</b> option causes Shorewall to avoid updating the routing table(s).</p>
<p>The <b>-p</b> option causes the connection tracking table to be flushed; the <b>conntrack</b> utility must be installed to use this option.</p>
<p>The <b>-d</b> option causes the compiler to run under the Perl debugger.</p>
<p>The <b>-f</b> option suppresses the compilation step and simply reused the compiled script which last started/restarted Shorewall, provided that /etc/shorewall and its contents have not been modified since the last start/restart.</p>
<p>The <b>-c</b> option was added in Shorewall 4.4.20 and performs the compilation step unconditionally, overriding the AUTOMAKE setting in <b>shorewall.conf</b>[1](5). When both <b>-f</b> and <b>-c</b> are present, the result is determined by the option that appears last.</p>
<p>The <b>-T</b> option was added in Shorewall 4.5.3 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p>
<p>The <b>-i</b> option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b>shorewall.conf</b>[1](5).</p>
<p>The <b>-C</b> option was added in Shorewall 4.6.5 and is only meaningful when AUTOMAKE=Yes in <b>shorewall.conf</b>[1](5). If an existing firewall script is used and if that script was the one that generated the current running configuration, then the running netfilter configuration will be reloaded as is so as to preserve the iptables packet and byte counters.</p>
<p>The <b>-D </b>option was added in Shoewall 5.2.4 and causes the compiler to write a large amount of debugging information to standard output.</p> <p>Shorewall-lite and Shorewall6-lite</p>
<p>The <b>-n</b> option causes Shorewall to avoid updating the routing table(s).</p><p>The <b>-p</b> option causes the connection tracking table to be flushed; the <b>conntrack</b> utility must be installed to use this option.</p>
<p>The <b>-C</b> option was added in Shorewall 4.6.5 If the existing firewall script is the one that generated the current running configuration, then the running netfilter configuration will be reloaded as is so as to preserve the iptables packet and byte counters.</p> <p><b>restore </b> [-<b>n</b>] [-<b>p</b>] [-<b>C</b>] [ <i>filename</i> ]</p>
<p>Restore Shorewall to a state saved using the <b>shorewall save</b> command. Existing connections are maintained. The <i>filename</i> names a restore file in /var/lib/shorewall created using <b>shorewall save</b>; if no <i>filename</i> is given then Shorewall will be restored from the file specified by the RESTOREFILE option in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)).</p>
<p><br/>
<b>Caution</b>
<br/>
If your iptables ruleset depends on variables that are detected at run-time, either in your params file or by Shorewall-generated code, <b>restore</b> will use the values that were current when the ruleset was saved, which may be different from the current values.</p>
<p>The <b>-n</b> option causes Shorewall to avoid updating the routing table(s).</p><p>The <b>-p</b> option, added in Shorewall 4.6.5, causes the connection tracking table to be flushed; the <b>conntrack</b> utility must be installed to use this option.</p>
<p>The <b>-C</b> option was added in Shorewall 4.6.5. If the <b>-C</b> option was specified during <b>shorewall save</b>, then the counters saved by that operation will be restored.</p> <p><b>run </b><i>command</i> [ <i>parameter</i> ... ]</p>
<p>Added in Shorewall 4.6.3. Executes <i>command</i> in the context of the generated script passing the supplied <i>parameter</i>s. Normally, the <i>command</i> will be a function declared in lib.private.</p><p>Before executing the <i>command</i>, the script will detect the configuration, setting all SW_* variables and will run your init extension script with $COMMAND = 'run'.</p>
<p>If there are files in the CONFIG_PATH that were modified after the current firewall script was generated, the following warning message is issued:</p>
<p>WARNING: /var/lib/shorewall/firewall is not up to
<br/> date</p> <p><b>safe-reload </b>[-<b>d</b>] [-<b>p</b>] [-<b>t </b><i>timeout</i> ] [ <i>directory</i> ]</p>
<p>Added in Shorewall 5.0.0, this command performs the same function as did <b>safe_restart</b> in earlier releases. The command is available in Shorewall and Shorewall6 only.</p><p>Only allowed if Shorewall is running. The current configuration is saved in /var/lib/shorewall/safe-reload (see the save command below) then a <b>shorewall reload</b> is done. You will then be prompted asking if you want to accept the new configuration or not. If you answer &quot;n&quot; or if you fail to answer within 60 seconds (such as when your new configuration has disabled communication with your terminal), the configuration is restored from the saved configuration. If a directory is given, then Shorewall will look in that directory first when opening configuration files.</p>
<p>Beginning with Shorewall 4.5.0, you may specify a different <i>timeout</i> value using the <b>-t</b> option. The numeric <i>timeout</i> may optionally be followed by an <b>s</b>, <b>m</b> or <b>h</b> suffix (e.g., 5m) to specify seconds, minutes or hours respectively. If the suffix is omitted, seconds is assumed.</p> <p><b>safe-restart </b>[-<b>d</b>] [-<b>p</b>] [-<b>t </b><i>timeout</i> ] [ <i>directory</i> ]</p>
<p>Only allowed if Shorewall[6] is running and is not available in Shorewall-lite and Shorewall6-lite. The current configuration is saved in /var/lib/shorewall/safe-restart (see the save command below) then a <b>shorewall restart</b> is done. You will then be prompted asking if you want to accept the new configuration or not. If you answer &quot;n&quot; or if you fail to answer within 60 seconds (such as when your new configuration has disabled communication with your terminal), the configuration is restored from the saved configuration. If a directory is given, then Shorewall will look in that directory first when opening configuration files.</p><p>Beginning with Shorewall 4.5.0, you may specify a different <i>timeout</i> value using the <b>-t</b> option. The numeric <i>timeout</i> may optionally be followed by an <b>s</b>, <b>m</b> or <b>h</b> suffix (e.g., 5m) to specify seconds, minutes or hours respectively. If the suffix is omitted, seconds is assumed.</p> <p><b>safe-start</b><b> </b>[-<b>d</b>] [-<b>p</b>] [-<b>t</b><i>timeout</i> ] [ <i>directory</i> ]</p>
<p>Shorewall is started normally. You will then be prompted asking if everything went all right. If you answer &quot;n&quot; or if you fail to answer within 60 seconds (such as when your new configuration has disabled communication with your terminal), a shorewall clear is performed for you. If a directory is given, then Shorewall will look in that directory first when opening configuration files.</p><p>Beginning with Shorewall 4.5.0, you may specify a different <i>timeout</i> value using the <b>-t</b> option. The numeric <i>timeout</i> may optionally be followed by an <b>s</b>, <b>m</b> or <b>h</b> suffix (e.g., 5m) to specify seconds, minutes or hours respectively. If the suffix is omitted, seconds is assumed.</p>
<p>This command is available in Shorewall and Shorewall6 only.</p> <p><b>save </b> [-<b>C</b>] [ <i>filename</i> ]</p>
<p>Creates a snapshot of the currently running firewall. The dynamic blacklist is stored in /var/lib/shorewall/save. The state of the firewall is stored in /var/lib/shorewall/<i>filename</i> for use by the <b>shorewall restore</b> command. If <i>filename</i> is not given then the state is saved in the file specified by the RESTOREFILE option in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)).</p><p>The <b>-C</b> option, added in Shorewall 4.6.5, causes the iptables packet and byte counters to be saved along with the chains and rules.</p> <p><b>savesets</b></p>
<p>Added in shorewall 4.6.8. Performs the same action as the <b>stop</b> command with respect to saving ipsets (see the SAVE_IPSETS option in <b>shorewall.conf</b>[1] (5) (<b>shorewall6.conf</b>[1](5)). This command may be used to proactively save your ipset contents in the event that a system failure occurs prior to issuing a <b>stop</b> command.</p>
<p><b>show</b></p>
<p>The show command can have a number of different arguments:</p><p><b>action </b><b></b><i>action</i></p>
<p>Lists the named action file. Available on Shorewall and Shorewall6 only.</p>
<p><b>actions</b></p>
<p>Produces a report about the available actions (built-in, standard and user-defined). Available on Shorewall and Shorewall6 only.</p>
<p><b>bl|blacklists</b> [-<b>x</b>]</p>
<p>Added in Shorewall 4.6.2. Displays the dynamic chain along with any chains produced by entries in <a href="/docs/linux/man/5-shorewall-blrules/">shorewall-blrules</a>(5). The <b>-x</b> option is passed directly through to iptables and causes actual packet and byte counts to be displayed. Without this option, those counts are abbreviated.</p>
<p>[-<b>f</b>] <b>capabilities</b></p>
<p>Displays your kernel/iptables capabilities. The <b>-f</b> option causes the display to be formatted as a capabilities file for use with <b>compile -e</b>.</p>
<p>[-<b>b</b>] [-<b>x</b>] [-<b>l</b>] [-<b>t</b> {<b>filter</b>|<b>mangle</b>|<b>nat</b>|<b>raw</b>}] [ <i>chain</i>... ]</p>
<p>The rules in each <i>chain</i> are displayed using the <b>iptables -L</b> <i>chain</i> <b>-n -v</b> command. If no <i>chain</i> is given, all of the chains in the filter table are displayed. The <b>-x</b> option is passed directly through to iptables and causes actual packet and byte counts to be displayed. Without this option, those counts are abbreviated. The <b>-t</b> option specifies the Netfilter table to display. The default is <b>filter</b>.</p><p>The <b>-b</b> ('brief') option causes rules which have not been used (i.e. which have zero packet and byte counts) to be omitted from the output. Chains with no rules displayed are also omitted from the output.</p>
<p>The <b>-l</b> option causes the rule number for each Netfilter rule to be displayed.</p>
<p>If the -<b>t</b> option and the <b>chain</b> keyword are both omitted and any of the listed <i>chain</i>s do not exist, a usage message is displayed.</p> <p><b>classifiers|filters</b></p>
<p>Displays information about the packet classifiers defined on the system as a result of traffic shaping configuration. Beginning with Shorewall 5.2.8, this command is deprecated, as its output is included in the information displayed by the 'show tc' command.</p>
<p><b>config</b></p>
<p>Displays distribution-specific defaults.</p>
<p><b>connections [</b><b></b><i>filter_parameter</i><b> ...]</b></p>
<p>Displays the IP connections currently being tracked by the firewall.</p><p>If the <b>conntrack</b> utility is installed, beginning with Shorewall 4.6.11 the set of connections displayed can be limited by including conntrack filter parameters (-p , -s, --dport, etc). See <a href="/docs/linux/man/8-conntrack/">conntrack</a>(8) for details.</p> <p><b>event</b><i> event</i></p>
<p>Added in Shorewall 4.5.19. Displays the named event.</p>
<p><b>events</b></p>
<p>Added in Shorewall 4.5.19. Displays all events.</p>
<p><b>ip</b></p>
<p>Displays the system's IPv4 configuration.</p>
<p><b>ipa</b></p>
<p>Added in Shorewall 4.4.17. Displays the per-IP accounting counters (<b>shorewall-accounting</b>[7] (5), <b>shorewall6-accounting</b>[7](5)).</p>
<p><b>ipsec</b></p>
<p>Added in Shorewall 5.1.0. Displays the contents of the IPSEC Security Policy Database (SPD) and Security Association Database (SAD). SAD keys are not displayed.</p>
<p>[-<b>m</b>] <b>log</b></p>
<p>Displays the last 20 Shorewall messages from the log file specified by the LOGFILE option in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)). The <b>-m</b> option causes the MAC address of each packet source to be displayed if that information is available.</p>
<p><b>macros</b></p>
<p>Displays information about each macro defined on the firewall system (Shorewall and Shorewall6 only)</p>
<p><b>macro </b><i>macro</i></p>
<p>Added in Shorewall 4.4.6. Displays the file that implements the specified <i>macro</i> (usually /usr/share/shorewall/macro.<i>macro</i>). Available only in Shorewall and Shorewall6.</p>
<p>[-<b>x</b>] <b>mangle</b></p>
<p>Displays the Netfilter mangle table using the command <b>iptables -t mangle -L -n -v</b>. The <b>-x</b> option is passed directly through to iptables and causes actual packet and byte counts to be displayed. Without this option, those counts are abbreviated.</p>
<p><b>marks</b></p>
<p>Added in Shorewall 4.4.26. Displays the various fields in packet marks giving the min and max value (in both decimal and hex) and the applicable mask (in hex).</p>
<p>[-<b>x</b>] <b>nat</b></p>
<p>Displays the Netfilter nat table using the command <b>iptables -t nat -L -n -v</b>. The <b>-x</b> option is passed directly through to iptables and causes actual packet and byte counts to be displayed. Without this option, those counts are abbreviated.</p>
<p><b>opens</b></p>
<p>Added in Shorewall 4.5.8. Displays the iptables rules in the 'dynamic' chain created through use of the <b>open </b>command..</p>
<p><b>policies</b></p>
<p>Added in Shorewall 4.4.4. Displays the applicable policy between each pair of zones. Note that implicit intrazone ACCEPT policies are not displayed for zones associated with a single network where that network doesn't specify <b>routeback</b>.</p>
<p><b>rc</b></p>
<p>Added in Shorewall 5.2.0. Displays the contents of $SHAREDIR/shorewall/shorewallrc.</p>
<p>[-<b>c</b>]<b> routing</b></p>
<p>Displays the system's IPv4 routing configuration. The<b> -c</b> option causes the route cache to be displayed along with the other routing information.</p>
<p>[-<b>x</b>] <b>raw</b></p>
<p>Displays the Netfilter raw table using the command <b>iptables -t raw -L -n -v</b>. The <b>-x</b> option is passed directly through to iptables and causes actual packet and byte counts to be displayed. Without this option, those counts are abbreviated.</p>
<p>saves</p>
<p>Added in Shorewall 5.2.0. Lists snapshots created by the <b>save</b> command. Each snapshot is listed with the date and time when it was taken. If there is a snapshot with the name specified in the RESTOREFILE option in <b>shorewall.conf(5</b>[6]), that snapshot is listed as the <i>default</i> snapshot for the <b>restore</b> command.</p>
<p><b>tc</b></p>
<p>Displays information about queuing disciplines, classes and filters.</p>
<p><b>zones</b></p>
<p>Displays the current composition of the Shorewall zones on the system.</p> <p><b>start </b><b> </b>[-<b>n</b>] [-<b>p</b>] [-<b>d</b>] [-<b>f</b>] [-<b>c</b>] [-<b>T</b>] [-<b>i</b>] [-<b>C</b>] [-D] [ <i>directory</i> ]</p> <p>Shorewall and Shorewall6</p>
<p>Start shorewall[6]. Existing connections through shorewall managed interfaces are untouched. New connections will be allowed only if they are allowed by the firewall rules or policies. If a <i>directory</i> is included in the command, Shorewall will look in that <i>directory</i> first for configuration files. If <b>-f</b> is specified, the saved configuration specified by the RESTOREFILE option in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)) will be restored if that saved configuration exists and has been modified more recently than the files in /etc/shorewall. When <b>-f</b> is given, a <i>directory</i> may not be specified.</p><p>Update: In Shorewall 4.4.20, a new LEGACY_FASTSTART option was added to <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)). When LEGACY_FASTSTART=No, the modification times of files in /etc/shorewall are compared with that of /var/lib/shorewall/firewall (the compiled script that last started/restarted the firewall).</p>
<p>The <b>-n</b> option causes Shorewall to avoid updating the routing table(s).</p>
<p>The <b>-p</b> option causes the connection tracking table to be flushed; the <b>conntrack</b> utility must be installed to use this option.</p>
<p>The <b>-c</b> option was added in Shorewall 4.4.20 and performs the compilation step unconditionally, overriding the AUTOMAKE setting in <b>shorewall.conf</b>[1](5) (<b>shorewall6.conf</b>[1](5)). When both <b>-f</b> and <b>-c</b>are present, the result is determined by the option that appears last.</p>
<p>The <b>-T</b> option was added in Shorewall 4.5.3 and causes a Perl stack trace to be included with each compiler-generated error and warning message.</p>
<p>The -i option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[1] (<b>shorewall6.conf</b>[1](5)).</p>
<p>The <b>-C</b> option was added in Shorewall 4.6.5 and is only meaningful when the <b>-f</b> option is also specified. If the previously-saved configuration is restored, and if the <b>-C</b> option was also specified in the <b>save</b> command, then the packet and byte counters will be restored.</p>
<p>The <b>-D </b>option was added in Shoewall 5.2.4 and causes the compiler to write a large amount of debugging information to standard output.</p> <p>Shorewall-lite and Shorewall6-lite</p>
<p>Start Shorewall[6] Lite. Existing connections through shorewall[6]-lite managed interfaces are untouched. New connections will be allowed only if they are allowed by the firewall rules or policies.</p><p>The <b>-p</b> option causes the connection tracking table to be flushed; the <b>conntrack</b> utility must be installed to use this option.</p>
<p>The <b>-n</b> option prevents the firewall script from modifying the current routing configuration.</p>
<p>The <b>-f</b> option was added in Shorewall 4.6.5. If the RESTOREFILE named in <b>shorewall.conf</b>[6](5) exists, is executable and is not older than the current filewall script, then that saved configuration is restored.</p>
<p>The <b>-C</b> option was added in Shorewall 4.6.5 and is only meaningful when the <b>-f</b> option is also specified. If the previously-saved configuration is restored, and if the <b>-C</b> option was also specified in the <b>save</b> command, then the packet and byte counters will be restored.</p> <p><b>stop</b></p>
<p>Stops the firewall. All existing connections, except those listed in <b>shorewall-stoppedrules</b>[8](5) or permitted by the ADMINISABSENTMINDED option in <b>shorewall.conf</b>[1], are taken down. The only new traffic permitted through the firewall is from systems listed in <b>shorewall-stoppedrules</b>[8](5) or by ADMINISABSENTMINDED.</p>
<p><b>status</b> [-<b>i</b>]</p>
<p>Produces a short report about the state of the Shorewall-configured firewall.</p><p>The <b>-i </b>option was added in Shorewall 4.6.2 and causes the status of each optional or provider interface to be displayed.</p> <p><b>try</b> <i>directory</i> [ <i>timeout</i> ]</p>
<p>This command is available in Shorewall and Shorewall6 only.</p><p>If Shorewall[6] is started then the firewall state is saved to a temporary saved configuration (/var/lib/shorewall/.try). Next, if Shorewall[6] is currently started then a <b>restart</b> command is issued using the specified configuration <i>directory</i>; otherwise, a <b>start</b> command is performed using the specified configuration <i>directory</i>. if an error occurs during the compilation phase of the <b>restart</b> or <b>start</b>, the command terminates without changing the Shorewall[6] state. If an error occurs during the <b>restart</b> phase, then a <b>shorewall restore</b> is performed using the saved configuration. If an error occurs during the <b>start</b> phase, then Shorewall is cleared. If the <b>start</b>/<b>restart</b> succeeds and a <i>timeout</i> is specified then a <b>clear</b> or <b>restore</b> is performed after <i>timeout</i> seconds.</p>
<p>Beginning with Shorewall 4.5.0, the numeric <i>timeout</i> may optionally be followed by an <b>s</b>, <b>m</b> or <b>h</b> suffix (e.g., 5m) to specify seconds, minutes or hours respectively. If the suffix is omitted, seconds is assumed.</p> <p><b>update </b> [-<b>d</b>] [-<b>r</b>] [-<b>T</b>] [-<b>a</b>] [-<b>i</b>] [-<b>A</b>] [ <i>directory</i> ]</p>
<p>This command is available only in Shorewall and Shorewall6.</p><p>Added in Shorewall 4.4.21 and causes the compiler to update /etc/shorewall/shorewall.conf then validate the configuration. The update will add options not present in the old file with their default values, and will move deprecated options with non-defaults to a deprecated options section at the bottom of the file. Your existing shorewall.conf file is renamed shorewall.conf.bak.</p>
<p>The command was extended over the years with a set of options that caused additional configuration updates.</p>

<p>•Convert an existing blacklist file into an equivalent blrules file.</p>

<p>•Convert an existing routestopped file into an equivalent stoppedrules file.</p>

<p>•Convert existing tcrules and tos files into an equivalent mangle file.</p>

<p>•Convert an existing notrack file into an equivalent conntrack file.</p>

<p>•Convert FORMAT, SECTION and COMMENT entries into ?FORMAT, ?SECTION and ?COMMENT directives.</p>
<p>In each case, the old file is renamed with a .bak suffix.</p>
<p>In Shorewall 5.0.0, the options were eliminated and the <b>update</b> command performs all of the updates described above.</p>

<p><br/>
<b>Important</b>
<br/>
There are some notable restrictions with the <b>update</b> command:</p>
<p>1.Converted rules will be appended to the existing file; if there is no existing file in the CONFIG_PATH, one will be created in the directory specified in the command or in the first entry in the CONFIG_PATH (normally /etc/shorewall) otherwise.</p>

<p>2.Existing comments in the file being converted will not be transferred to the output file.</p>

<p>3.With the exception of the notrack-&gt;conntrack conversion, INCLUDEd files will be expanded inline in the output file.</p>

<p>4.Columns in the output file will be separated by a single tab character; there is no attempt made to otherwise align the columns.</p>

<p>5.Prior to Shorewall 5.0.15, shell variables will be expanded in the output file.</p>

<p>6.Prior to Shorewall 5.0.15, lines omitted by compiler directives (?if ...., etc.) will not appear in the output file.</p>
<p><br/>
<b>Important</b>
<br/>
Because the translation of the 'blacklist' and 'routestopped' files is not 1:1, omitted lines and compiler directives are not transferred to the converted files. If either are present, the compiler issues a warning:</p> <pre> WARNING: &quot;Omitted rules and compiler directives were not translated</pre>  
<p>The <b>-a</b> option causes the updated shorewall.conf file to be annotated with documentation.</p><p>The <b>-i</b> option was added in Shorewall 4.6.0 and causes a warning message to be issued if the current line contains alternative input specifications following a semicolon (&quot;;&quot;). Such lines will be handled incorrectly if INLINE_MATCHES is set to Yes in <b>shorewall.conf</b>[1](5).</p>
<p>The <b>-A</b> option is included for compatibility with Shorewall 4.6 and is equivalent to specifying the <b>-i</b> option.</p>
<p>For a description of the other options, see the <b>check</b> command above.</p> <p><b>version</b> [-<b>a</b>]</p>
<p>Displays Shorewall's version. The <b>-a</b> option is included for compatibility with earlier Shorewall releases and is ignored.</p> <h2>EXIT STATUS</h2>
<p>In general, when a command succeeds, status 0 is returned; when the command fails, a non-zero status is returned.</p>
<p>The <b>status</b> command returns exit status as follows:</p>
<p>0 - Firewall is started.</p>
<p>3 - Firewall is stopped or cleared</p>
<p>4 - Unknown state; usually means that the firewall has never been started.</p> <h2>ENVIRONMENT</h2>
<p>Two environmental variables are recognized by Shorewall:</p>
<p>SHOREWALL_INIT_SCRIPT</p>
<p>When set to 1, causes Std out to be redirected to the file specified in the STARTUP_LOG option in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[6].</p>
<p>SW_LOGGERTAG</p>
<p>Added in Shorewall 5.0.8. When set to a non-empty value, that value is passed to the logger utility in its -t (--tag) option.</p> <h2>FILES</h2>
<p>/etc/shorewall/*</p>
<p>/etc/shorewall6/*</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/starting_and_stopping_shorewall.htm</b>[9]
<br/> - Describes operational aspects of Shorewall.</p>
<p><b>shorewall-files(5)</b>[10] -
<br/> Describes the various configuration files along with features and
<br/> conventions common to those files.</p>
<p><b>shorewall-names(5)</b>[11] -
<br/> Describes naming of objects within a Shorewall configuration.</p>
<p><b>shorewall-addresses(5)</b>[12] -
<br/> Describes how to specify addresses within a Shorewall
<br/> configuration.</p>
<p><b><a href="/docs/linux/man/5-shorewall-exclusion/">shorewall-exclusion</a>(5)</b>[13] -
<br/> Describes how to exclude certain hosts and/or networks from matching a
<br/> rule.</p>
<p><b><a href="/docs/linux/man/5-shorewall-nesting/">shorewall-nesting</a>(5)</b>[14]
<br/> - Describes how to nest one Shorewall zone inside another.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages//manpages/shorewall.conf.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages//manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-zones</dd>
</dl>
<p>https://shorewall.org/manpages//manpages/shorewall-zones.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall-routes</dd>
</dl>
<p>https://shorewall.org/manpages//manpages/shorewall-routes.html</p>
<dl> 
<dt> 5.</dt> 
<dd>logging backend</dd>
</dl>
<p>https://shorewall.org/manpages//shorewall_logging.html#Backends</p>
<dl> 
<dt> 6.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 7.</dt> 
<dd>shorewall-accounting</dd>
</dl>
<p>https://shorewall.org/manpages//manpages/shorewall-accounting.html</p>
<dl> 
<dt> 8.</dt> 
<dd>shorewall-stoppedrules</dd>
</dl>
<p>https://shorewall.org/manpages//manpages/shorewall-stoppedrules.html</p>
<dl> 
<dt> 9.</dt> 
<dd>https://shorewall.org/starting_and_stopping_shorewall.htm</dd>
</dl>
<p>https://shorewall.org/manpages//starting_and_stopping_shorewall.htm</p>
<dl> 
<dt>10.</dt> 
<dd>shorewall-files(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-files.html</p>
<dl> 
<dt>11.</dt> 
<dd>shorewall-names(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-names.html</p>
<dl> 
<dt>12.</dt> 
<dd>shorewall-addresses(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-addresses.html</p>
<dl> 
<dt>13.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-exclusion/">shorewall-exclusion</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt>14.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-nesting/">shorewall-nesting</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-nesting.html</p>
