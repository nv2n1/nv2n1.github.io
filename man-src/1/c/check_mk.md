---

title: "check_mk(1)"
name: "check_mk"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_mk/"
description: "check_mk – command line utility for managing Check_MK"
---

<p> check_mk &#8211; command line utility for managing Check_MK</p>
<h2>SYNOPSIS</h2>
<p> <code>check_mk</code> [<i>GLOBAL OPTIONS</i>] [<i>MODE</i>] [<i>MODE OPTIONS</i>] [<i>ARGUMENTS&#8230;</i>] </p>
<h2>DESCRIPTION</h2>
<p> <code>check_mk</code> (or its alias <code>cmk</code>) is a command line utility for managing some aspects of the Check_MK Monitoring System. It can be used for diagnosis, for automating things in scripts and for doing some tasks more efficiently than with the web based WATO. </p>
<h2>GENERIC OPTIONS</h2>
<p> The following options work in all modes and all situations. </p>
<dl>
<dt><code>-v</code></dt>
<dd> More verbose output. In good old Unix tradition check_mk only outputs texts if something goes wrong. By using <code>-v</code> you can get some more information about what&#8217;s going on. </dd>
<dt><code>-vv</code></dt>
<dd> Even more vebose output. Some operations give even more details when this options is used. </dd>
<dt><code>--debug</code></dt>
<dd> Disables the intern exception handling in Check_MK and let all Python exceptions through. That way you can see the exact location in the code where the actual problem is. This helps finding problems in self written check plugins. </dd>
</dl>
<h2>SERVICE DISCOVERY</h2>
<p> <code>cmk [--checks=CHECK_TYPE1,CHECK_TYPE2,&#8230;] -I|-II [HOSTS&#8230;]</code> </p>
<p> The options <code>-I</code> and <code>-II</code> do service discovery. Check_MK will analyse the agent output of the specified hosts (or all hosts if none are specified) and automatically create monitored services where it does make sense. While <code>-I</code> only creates new services and keeps the existing ones untouched, <code>-II</code> first removes all existing services before staring the discovery. </p>
<p> The option <code>--checks=</code> restricts the option to a list of check types (e.g. <code>--checks=Bdf,diskstat</code>). When combined with the mode <code>-II</code> only checks of the specified types are be removed and rediscovered. </p>
<p> When no hosts are specified then Check_MK will do a discovery for <code>all</code> hosts that are defined in your configuration. In order to speed this operation up no actual data is being fetched from the hosts but cached agent data will be used. When you specify host names then fresh data is fetched from these. </p>
<h2>AD HOC CHECKING</h2>
<p> <code>cmk [-n] [-p] [--checks=CHECK_TYPE1,CHECK_TYPE2,&#8230;] -v HOST</code> </p>
<p> This does an ad hoc checking of the host HOST via Check_MK. HOST must be a host that is configured in Check_MK. Check_MK does the same like in real monitoring &#8211; it fetches data from the agent and computes the result of all services. Then it outputs each result and sends the result to the monitoring core. </p>
<p> <code>-p</code> Also prints metrics data of the services. </p>
<p> <code>-n</code> Prevents the check results from being sent to the monitoring core. That way </p>
<p> <code>-v</code> Outputs the results of the passive checks on the terminal. Without this option Check_MK behaves like a classical monitoring plugin: it outputs one line of text (essentially the output of the <i>Check_MK</i> service) and exists with 0, 1, 2 or 3 (OK, WARN, CRIT, UNKNOWN). This was how Nagios called Check_MK in ancient times. </p>
<p> The option <code>--checks=</code> restricts the option to a list of check types (e.g. <code>--checks=Bdf,diskstat</code>). That way only a reduced set of service is being checked. This is useful for testing and debugging a check plugin. </p>
<h2>check_mk</h2>
<p>&nbsp;cmk&nbsp;[-n]&nbsp;[-v]&nbsp;[-p]&nbsp;HOST&nbsp;[IPADDRESS]&nbsp;&nbsp;check all services on HOST<br/>
&nbsp;cmk -I&nbsp;[HOST ..]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;inventory &#8211; find new services<br/>
&nbsp;cmk -II &#8230;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;renew inventory, drop old services<br/>
&nbsp;cmk -N&nbsp;[HOSTS&#8230;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;output Nagios configuration<br/>
&nbsp;cmk -B&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create configuration for core<br/>
&nbsp;cmk -C, &#8211;compile&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;precompile host checks<br/>
&nbsp;cmk -U, &#8211;update&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;precompile&nbsp;+&nbsp;create config for core<br/>
&nbsp;cmk -O, &#8211;reload&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;precompile&nbsp;+&nbsp;config&nbsp;+&nbsp;core reload<br/>
&nbsp;cmk -R, &#8211;restart&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;precompile&nbsp;+&nbsp;config&nbsp;+&nbsp;core restart<br/>
&nbsp;cmk -D, &#8211;dump&nbsp;[H1 H2 ..]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;dump all or some hosts<br/>
&nbsp;cmk -d HOSTNAME|IPADDRESS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show raw information from agent<br/>
&nbsp;cmk &#8211;check-discovery HOSTNAME&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;check for items not yet checked<br/>
&nbsp;cmk &#8211;discover-marked-hosts&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;run discovery for hosts known to have changed services<br/>
&nbsp;cmk &#8211;update-dns-cache&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;update IP address lookup cache<br/>
&nbsp;cmk -l, &#8211;list-hosts&nbsp;[G1 G2 &#8230;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print list of all hosts<br/>
&nbsp;cmk &#8211;list-tag TAG1 TAG2 &#8230;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list hosts having certain tags<br/>
&nbsp;cmk -L, &#8211;list-checks&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list all available check types<br/>
&nbsp;cmk -M, &#8211;man&nbsp;[CHECKTYPE]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show manpage for check CHECKTYPE<br/>
&nbsp;cmk -m, &#8211;browse-man&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;open interactive manpage browser<br/>
&nbsp;cmk &#8211;paths&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list all pathnames and directories<br/>
&nbsp;cmk -X, &#8211;check-config&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;check configuration for invalid vars<br/>
&nbsp;cmk &#8211;backup BACKUPFILE.tar.gz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make backup of configuration and data<br/>
&nbsp;cmk &#8211;restore BACKUPFILE.tar.gz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;restore configuration and data<br/>
&nbsp;cmk &#8211;flush&nbsp;[HOST1 HOST2&#8230;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flush all data of some or all hosts<br/>
&nbsp;cmk &#8211;donate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Email data of configured hosts to MK<br/>
&nbsp;cmk &#8211;snmpwalk HOST1 HOST2 &#8230;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do snmpwalk on one or more hosts<br/>
&nbsp;cmk &#8211;snmptranslate HOST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do snmptranslate on walk<br/>
&nbsp;cmk &#8211;snmpget OID HOST1 HOST2 &#8230;&nbsp;&nbsp;&nbsp;&nbsp;Fetch single OIDs and output them<br/>
&nbsp;cmk &#8211;scan-parents&nbsp;[HOST1 HOST2&#8230;]&nbsp;&nbsp;autoscan parents, create conf.d/parents.mk<br/>
&nbsp;cmk -P, &#8211;package COMMAND&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;do package operations<br/>
&nbsp;cmk &#8211;localize COMMAND&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;do localization operations<br/>
&nbsp;cmk &#8211;handle-alerts&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;used to handle alerts from core<br/>
&nbsp;cmk &#8211;notify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;used to send notifications from core<br/>
&nbsp;cmk &#8211;create-rrd&nbsp;[&#8211;keepalive|SPEC]&nbsp;&nbsp;create round robin database&nbsp;(only CEE)<br/>
&nbsp;cmk &#8211;convert-rrds&nbsp;[&#8211;split]&nbsp;[H&#8230;]&nbsp;&nbsp;convert exiting RRD to new format&nbsp;(only CEE)<br/>
&nbsp;cmk &#8211;compress-history FILES&#8230;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;optimize monitoring history files for CMC<br/>
&nbsp;cmk &#8211;handle-alerts&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alert handling, always in keepalive mode&nbsp;(only CEE)<br/>
&nbsp;cmk -i, &#8211;inventory&nbsp;[HOST1 HOST2&#8230;]&nbsp;Do a HW/SW-Inventory of some ar all hosts<br/>
&nbsp;cmk &#8211;inventory-as-check HOST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do HW/SW-Inventory, behave like check plugin<br/>
&nbsp;cmk -A, &#8211;bake-agents&nbsp;[-f]&nbsp;[H1 H2..]&nbsp;Bake agents for hosts&nbsp;(not in all versions)<br/>
&nbsp;cmk &#8211;cap pack|unpack|list FILE.cap&nbsp;&nbsp;Pack/unpack agent packages&nbsp;(not in all versions)<br/>
&nbsp;cmk &#8211;show-snmp-stats&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Analyzes recorded Inline SNMP statistics<br/>
&nbsp;cmk -V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version<br/>
&nbsp;cmk -h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print this help </p>
<p> OPTIONS:<br/>
&nbsp;&nbsp;-v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show what&#8217;s going on<br/>
&nbsp;&nbsp;-p&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also show performance data&nbsp;(use with -v)<br/>
&nbsp;&nbsp;-n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;do not submit results to core, do not save counters<br/>
&nbsp;&nbsp;-c FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;read config file FILE instead of&nbsp;%s<br/>
&nbsp;&nbsp;&#8211;cache&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;read info from cache file is present and fresh, use TCP<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;only, if cache file is absent or too old<br/>
&nbsp;&nbsp;&#8211;no-cache&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;never use cached information<br/>
&nbsp;&nbsp;&#8211;no-tcp&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for -I: only use cache files. Skip hosts without<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cache files.<br/>
&nbsp;&nbsp;&#8211;fake-dns IP&nbsp;&nbsp;fake IP addresses of all hosts to be IP. This<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;prevents DNS lookups.<br/>
&nbsp;&nbsp;&#8211;usewalk&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use snmpwalk stored with &#8211;snmpwalk<br/>
&nbsp;&nbsp;&#8211;debug&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;never catch Python exceptions<br/>
&nbsp;&nbsp;&#8211;interactive&nbsp;&nbsp;Some errors are only reported in interactive mode, i.e. if stdout<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is a TTY. This option forces interactive mode even if the output<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is directed into a pipe or file.<br/>
&nbsp;&nbsp;&#8211;procs N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;start up to N processes in parallel during &#8211;scan-parents<br/>
&nbsp;&nbsp;&#8211;checks A,..&nbsp;&nbsp;restrict checks/inventory to specified checks&nbsp;(tcp/snmp/check type)<br/>
&nbsp;&nbsp;&#8211;keepalive&nbsp;&nbsp;&nbsp;&nbsp;used by Check_MK Mirco Core: run check and &#8211;notify<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;in continous mode. Read data from stdin and from cmd line.<br/>
&nbsp;&nbsp;&#8211;cmc-file=X&nbsp;&nbsp;&nbsp;relative filename for CMC config file&nbsp;(used by -B/-U)<br/>
&nbsp;&nbsp;&#8211;extraoid A&nbsp;&nbsp;&nbsp;Do &#8211;snmpwalk also on this OID, in addition to mib-2 and enterprises.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;You can specify this option multiple times.<br/>
&nbsp;&nbsp;&#8211;oid A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do &#8211;snmpwalk on this OID instead of mib-2 and enterprises.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;You can specify this option multiple times.<br/>
&nbsp;&nbsp;&#8211;hw-changes=S &#8211;inventory-as-check: Use monitoring state S for HW changes<br/>
&nbsp;&nbsp;&#8211;sw-changes=S &#8211;inventory-as-check: Use monitoring state S for SW changes </p>
<p> NOTES:<br/>
&nbsp;&nbsp;-I can be restricted to certain check types. Write&nbsp;&#8216;&#8211;checks df -I&#8217;&nbsp;if you<br/>
&nbsp;&nbsp;just want to look for new filesystems. Use&nbsp;&#8216;check_mk -L&#8217;&nbsp;for a list<br/>
&nbsp;&nbsp;of all check types. Use&nbsp;&#8216;tcp&#8217;&nbsp;for all TCP based checks and&nbsp;&#8216;snmp&#8217;&nbsp;for<br/>
&nbsp;&nbsp;all SNMP based checks. </p>
<p>&nbsp;&nbsp;-II does the same as -I but deletes all existing checks of the<br/>
&nbsp;&nbsp;specified types and hosts. </p>
<p>&nbsp;&nbsp;-N outputs the Nagios configuration. You may optionally add a list<br/>
&nbsp;&nbsp;of hosts. In that case the configuration is generated only for<br/>
&nbsp;&nbsp;that hosts&nbsp;(useful for debugging). </p>
<p>&nbsp;&nbsp;-U redirects both the output of -S and -H to the file&nbsp;%s<br/>
&nbsp;&nbsp;and also calls check_mk -C. </p>
<p>&nbsp;&nbsp;-D, &#8211;dump dumps out the complete configuration and information<br/>
&nbsp;&nbsp;about one, several or all hosts. It shows all services, hostgroups,<br/>
&nbsp;&nbsp;contacts and other information about that host. </p>
<p>&nbsp;&nbsp;-d does not work on clusters&nbsp;(such defined in main.mk)&nbsp;but only on<br/>
&nbsp;&nbsp;real hosts. </p>
<p>&nbsp;&nbsp;&#8211;check-discovery make check_mk behave as monitoring plugins that<br/>
&nbsp;&nbsp;checks if an inventory would find new or vanished services for the host.<br/>
&nbsp;&nbsp;If configured to do so, this will queue those hosts for automatic<br/>
&nbsp;&nbsp;discover-marked-hosts </p>
<p>&nbsp;&nbsp;&#8211;discover-marked-hosts run actual service discovery on all hosts that<br/>
&nbsp;&nbsp;are known to have new/vanished services due to an earlier run of<br/>
&nbsp;&nbsp;check-discovery. The results of this discovery may be activated<br/>
&nbsp;&nbsp;automatically if that was discovered. </p>
<p>&nbsp;&nbsp;&#8211;list-hosts called without argument lists all hosts. You may<br/>
&nbsp;&nbsp;specify one or more host groups to restrict the output to hosts<br/>
&nbsp;&nbsp;that are in at least one of those groups. </p>
<p>&nbsp;&nbsp;&#8211;list-tag prints all hosts that have all of the specified tags<br/>
&nbsp;&nbsp;at once. </p>
<p>&nbsp;&nbsp;-M, &#8211;man shows documentation about a check type. If<br/>
&nbsp;&nbsp;/usr/bin/less is available it is used as pager. Exit by pressing<br/>
&nbsp;&nbsp;Q. Use -M without an argument to show a list of all manual pages. </p>
<p>&nbsp;&nbsp;&#8211;backup saves all configuration and runtime data to a gzip<br/>
&nbsp;&nbsp;compressed tar file. &#8211;restore&nbsp;*erases*&nbsp;the current configuration<br/>
&nbsp;&nbsp;and data and replaces it with that from the backup file. </p>
<p>&nbsp;&nbsp;&#8211;flush deletes all runtime data belonging to a host. This includes<br/>
&nbsp;&nbsp;the inventorized checks, the state of performance counters,<br/>
&nbsp;&nbsp;cached agent output, and logfiles. Precompiled host checks<br/>
&nbsp;&nbsp;are not deleted. </p>
<p>&nbsp;&nbsp;-P, &#8211;package brings you into packager mode. Packages are<br/>
&nbsp;&nbsp;used to ship inofficial extensions of Check_MK. Call without<br/>
&nbsp;&nbsp;arguments for a help on packaging. </p>
<p>&nbsp;&nbsp;&#8211;localize brings you into localization mode. You can create<br/>
&nbsp;&nbsp;and/or improve the localization of Check_MKs Multisite.&nbsp;&nbsp;Call without<br/>
&nbsp;&nbsp;arguments for a help on localization. </p>
<p>&nbsp;&nbsp;&#8211;donate is for those who decided to help the Check_MK project<br/>
&nbsp;&nbsp;by donating live host data. It tars the cached agent data of<br/>
&nbsp;&nbsp;those host which are configured in main.mk:donation_hosts and sends<br/>
&nbsp;&nbsp;them via email to donatehosts [at] mathias-kettner.de. The host data<br/>
&nbsp;&nbsp;is then publicly available for others and can be used for setting<br/>
&nbsp;&nbsp;up demo sites, implementing checks and so on.<br/>
&nbsp;&nbsp;Do this only with test data from test hosts &#8211; not with productive<br/>
&nbsp;&nbsp;data!&nbsp;By donating real-live host data you help others trying out<br/>
&nbsp;&nbsp;Check_MK and developing checks by donating hosts. This is completely<br/>
&nbsp;&nbsp;voluntary and turned off by default. </p>
<p>&nbsp;&nbsp;&#8211;snmpwalk does a complete snmpwalk for the specified hosts both<br/>
&nbsp;&nbsp;on the standard MIB and the enterprises MIB and stores the<br/>
&nbsp;&nbsp;result in the directory&nbsp;%s. Use the option &#8211;oid one or several<br/>
&nbsp;&nbsp;times in order to specify alternative OIDs to walk. You need to<br/>
&nbsp;&nbsp;specify numeric OIDs. If you want to keep the two standard OIDS<br/>
&nbsp;&nbsp;.1.3.6.1.2.1&nbsp;&nbsp;and .1.3.6.1.4.1 then use &#8211;extraoid for just adding<br/>
&nbsp;&nbsp;additional OIDs to walk. </p>
<p>&nbsp;&nbsp;&#8211;snmptranslate does not contact the host again, but reuses the hosts<br/>
&nbsp;&nbsp;walk from the directory&nbsp;%s.%s </p>
<p>&nbsp;&nbsp;&#8211;scan-parents uses traceroute in order to automatically detect<br/>
&nbsp;&nbsp;hosts&#8217;s parents. It creates the file conf.d/parents.mk which<br/>
&nbsp;&nbsp;defines gateway hosts and parent declarations. </p>
<p>&nbsp;&nbsp;-A, &#8211;bake-agents creates RPM/DEB/MSI packages with host-specific<br/>
&nbsp;&nbsp;monitoring agents. If you add the option -f, &#8211;force then all<br/>
&nbsp;&nbsp;agents are renewed, even if an uptodate version for a configuration<br/>
&nbsp;&nbsp;already exists. Note: baking agents is only contained in the<br/>
&nbsp;&nbsp;subscription version of Check_MK. </p>
<p>&nbsp;&nbsp;&#8211;show-snmp-stats analyzes and shows a summary of the Inline SNMP<br/>
&nbsp;&nbsp;statistics which might have been recorded on your system before.<br/>
&nbsp;&nbsp;Note: This is only contained in the subscription version of Check_MK. </p>
<p>&nbsp;&nbsp;&#8211;convert-rrds converts the internal structure of existing RRDs<br/>
&nbsp;&nbsp;to the new structure as configured via the rulesets cmc_host_rrd_config<br/>
&nbsp;&nbsp;and cmc_service_rrd_config. If you do not specify hosts, then all<br/>
&nbsp;&nbsp;RRDs will be converted. Conversion just takes place if the configuration<br/>
&nbsp;&nbsp;of the RRDs has changed. The option &#8211;split will activate conversion<br/>
&nbsp;&nbsp;from exising RRDs in PNP storage type SINGLE to MULTIPLE. </p>
<p>&nbsp;&nbsp;-i, &#8211;inventory does a HW/SW-Inventory for all, one or several<br/>
&nbsp;&nbsp;hosts. If you add the option -f, &#8211;force then persisted sections<br/>
&nbsp;&nbsp;will be used even if they are outdated. </p>
