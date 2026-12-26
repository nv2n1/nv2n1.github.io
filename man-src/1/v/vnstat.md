---

title: "vnstat(1)"
name: "vnstat"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnstat/"
description: "vnstat – a console-based network traffic monitor"
---

<p>vnstat – a console-based network traffic monitor</p>
 <h2>SYNOPSIS</h2>
<pre><code>vnstat [-5bDedhlmqstvy?] [--95th]
    [--add] [--alert output exit type condition limit unit]
    [--begin date] [--config file] [--days
    [limit]] [--db file] [--dbdir directory]
    [--dbiflist [mode]] [--debug] [--end
    date] [--fiveminutes [limit]] [--help]
    [-hg] [--hours [limit]] [--hoursgraph]
    [-i interface] [--iface interface]
    [--iflist [mode]] [--json [mode] [limit]]
    [--limit limit] [--live [mode]] [--locale
    locale] [--longhelp] [--merge source
    destination] [--months [limit]] [--oneline
    [mode]] [--query [mode]] [--rateunit
    [mode]] [--remove] [--rename name] [-ru
    [mode]] [--setalias alias] [--short]
    [--showconfig] [--style number] [--top
    [limit]] [-tr [time]] [--traffic [time]]
    [--version] [--xml [mode] [limit]]
    [--years [limit]] [interface]</code></pre><h2>DESCRIPTION</h2>
<p><b>vnStat</b> is a console-based network traffic monitor. It keeps a log of 5 minute interval, hourly, daily, monthly and yearly network traffic for the selected interface(s). However, it isn't a packet sniffer. The traffic information is read from the <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) or <b>sys</b> filesystems depending on availability resulting in light use of system resources regardless of network traffic rate. That way vnStat can be used even without root permissions on most systems.</p>
<p>Functionality is divided into two commands. The purpose of the <b>vnstat</b> command is to provide an interface for querying the traffic information stored in the database whereas the daemon <b>vnstatd</b>(8) is responsible for data retrieval, caching and storage. Although the daemon process is constantly running as a service, it is actually spending most of its time sleeping between data updates.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--95th</b></dt> 
<dd>Show 95th percentile output for the ongoing month. This output uses the 5 minute resolution data of the ongoing month to calculate the 95th percentile traffic rate for received, transmitted and total. In addition, the minimum, average and maximum traffic rates for received, transmitted and total are also shown. This output requires the <b>5MinuteHours</b> configuration option to have a value of at least 744 for storing all the necessary data, otherwise 100% coverage isn't possible.  </dd> 
<dt><b>--add</b></dt> 
<dd>Create database entry for interface specified with <b>-i</b> or <b>--iface</b> option. The daemon can be running during this operation and will automatically start monitoring the interface without a restart within <b>SaveInterval</b> minutes if configuration option <b>RescanDatabaseOnSave</b> is enabled. Otherwise the daemon needs to be restarted in order for the added interface to be monitored.  </dd> 
<dt><b>--alert </b><i>output exit type condition limit unit</i></dt> 
<dd>Depending on values of given parameters, show alert, use different exit status or a combination of both when configured situation is met.  </dd>
<dd><i>output</i> parameter takes a number from 0 to 3 and controls when, if at all, the command will result in output. '0' never produces output, '1' always produces output, '2' shows output only when usage estimate exceeds <i>limit</i> and '3' shows output only when <i>limit</i> is exceeded.  </dd> 
 
<dd><i>exit</i> parameter takes a number from 0 to 5 and controls the exit status of the command. '0' always uses exit status 0, '1' always uses exit status 1, '2' uses exit status 1 if usage estimate exceeds <i>limit</i> but otherwise exit status 0 and '3' uses exit status 1 if <i>limit</i> is exceeded but otherwise exit status 0. '4' and '5' are equivalents of '2' and '3' with the difference that exit status 2 is used instead of exit status 1 when the condition is met. This can help differentiate alerts from errors as errors will always use exit status 1.  </dd> 
 
<dd><i>type</i> parameter defines to which time range type usage the <i>limit</i> is compared against. Available options: 'h', 'hour', 'hourly', 'd', 'day', 'daily', 'm', 'month', 'monthly', 'y', 'year', 'yearly', 'p', '95', '95%'.  </dd> 
 
<dd><i>condition</i> parameter defines if <i>limit</i> is compared to received (rx), transmitted (tx), total or estimated usage of these three. Available options: 'rx', 'tx', 'total', 'rx_estimate', 'tx_estimate', 'total_estimate'. Estimate options aren't available for 95th percentile <i>type</i>.  </dd> 
 
<dd><i>limit</i> is a greater than zero integer without decimals which defines the traffic usage limit using the unit defined with the <i>unit</i> parameter. <i>unit</i> accepts the following options: 'B', 'KiB', 'MiB', 'GiB', 'TiB', 'PiB', 'EiB', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB'. For 95th percentile <i>type</i> the following options are available: 'B/s', 'KiB/s', 'MiB/s', 'GiB/s', 'TiB/s', 'PiB/s', 'EiB/s', 'kB/s', 'MB/s', 'GB/s', 'TB/s', 'PB/s', 'EB/s', 'bit/s', 'Kibit/s', 'Mibit/s', 'Gibit/s', 'Tibit/s', 'Pibit/s', 'Eibit/s', 'kbit/s', 'Mbit/s', 'Gbit/s', 'Tbit/s', 'Pbit/s', 'Ebit/s'. Usage must exceed <i>limit</i> in order for the alarm to activate. Exactly the same usage as <i>limit</i> does not raise the alarm.  </dd> 
 
<dd>Estimate calculation isn't limited to the estimate options in <i>condition</i> parameter but can also be achieved by using the estimate option in <i>output</i> or <i>exit</i> parameters. Missing or invalid parameters or parameter combination will result in <b>--alert</b> specific help output being shown.  </dd></dl>
<dl> 
<dt><b>-b, --begin </b><i>date</i></dt> 
<dd>Begin the list output with a specific date / time defined by <i>date</i> instead of the begin being selected based on the number of entries to be shown. If <i>date</i> isn't available in the database then the closest later date will be used. <i>date</i> supports the following formats: YYYY-MM-DD HH:MM, YYYY-MM-DD and &quot;today&quot;. This option can only be used with <b>--json</b> , <b>--xml</b> and list outputs.  </dd> 
<dt><b>--config </b><i>file</i></dt> 
<dd>Use <i>file</i> as configuration file instead of using automatic configuration file search functionality. If <b>--config</b> is used multiple times, the configuration settings from files later on the command line will override configuration settings loaded from earlier files if the settings defined in the files overlap.  </dd> 
<dt><b>-d, --days </b><i>[limit]</i></dt> 
<dd>Show traffic statistics on a daily basis for the last days. The length of the list will be limited to 30 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>--db </b><i>file</i></dt> 
<dd>Use <i>file</i> as database file instead of searching for a database from the directory specified in the configuration file or the hardcoded default if no configuration file is available. This option overrides <b>--dbdir</b>.  </dd> 
<dt><b>--dbdir </b><i>directory</i></dt> 
<dd>Use <i>directory</i> as database directory instead of using the directory specified in the configuration file or the hardcoded default if no configuration file is available. This option is ignored if <b>--db</b> is also defined.  </dd> 
<dt><b>--dbiflist </b><i>[mode]</i></dt> 
<dd>List interfaces currently in the database. If <i>mode</i> is not defined or is set to 0 then the output will use a one line verbose format. If <i>mode</i> is set to 1 then the output will contain one interface per line and if <i>mode</i> is set to 2 then only the interface count will be shown as a single number. See also <b>--iflist</b>.  </dd> 
<dt><b>-D, --debug</b></dt> 
<dd>Show additional debug output.  </dd> 
<dt><b>-e, --end </b><i>date</i></dt> 
<dd>End the list output with a specific date / time defined by <i>date</i> instead of the latest date / time in the database. If <i>date</i> isn't available in the database then the closest earlier date will be used. <i>date</i> supports the following formats: YYYY-MM-DD HH:MM and YYYY-MM-DD. This option can only be used with <b>--json</b> , <b>--xml</b> and list outputs. In list outputs the estimate line is replaced with a sum line with values representing the sums of each column. The sum line is shown only if the output consists of more than one data line. This is applicable even if the defined <i>date</i> is the same as the current date. The top list also requires <b>--begin</b> to be used at the same time with this option.  </dd> 
<dt><b>-5, --fiveminutes </b><i>[limit]</i></dt> 
<dd>Show traffic statistics with a 5 minute resolution for the last hours. The length of the list will be limited to 24 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>-h, --hours </b><i>[limit]</i></dt> 
<dd>Show traffic statistics on a hourly basis. The length of the list will be limited to 24 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries store in the database will be shown if the <i>limit</i> is set to 0.  </dd> 
<dt><b>-hg, --hoursgraph</b></dt> 
<dd>Show traffic statistics on a hourly basis for the last 24 hours using a bar graph followed by a table representing the numerical data.  </dd> 
<dt><b>-i, --iface </b><i>interface</i></dt> 
<dd>Select one specific <i>interface</i> and apply actions to only it. For database queries, it is possible to merge the information of two or more interfaces using the <i>interface1+interface2+...</i> syntax. All provided interfaces must be unique and must exist in the database when the merge syntax is used. Optionally, depending on the <b>InterfaceMatchMethod</b> configuration setting, <i>interface</i> can be replaced with <i>alias</i> previously set using <b>--setalias</b>. Merge syntax isn't supported when <i>alias</i> is used. The <b>-i, --iface</b> option is optional and <i>interface</i> can be used as parameter on the command line for selecting the used interface even without the option being explicitly used.  </dd> 
<dt><b>--iflist </b><i>[mode]</i></dt> 
<dd>List currently available interfaces. If <i>mode</i> is not defined or is set to 0 then the output will use a one line verbose format. If <i>mode</i> is set to 1 then the output will contain one interface per line and if <i>mode</i> is set to 2 then only the interface count will be shown as a single number. See also <b>--dbiflist</b>.  </dd> 
<dt><b>--json </b><i>[mode] [limit]</i></dt> 
<dd>Show database content for selected interface or all interfaces in json format. All traffic values in the output are in bytes unless otherwise indicated by the name of the key. An optional <i>mode</i> parameter can be used for limiting the output to only selected information. Everything except the 95th percentile output is shown by default. Setting <i>mode</i> to 's' will output a summary containing the last 2 entries of 5 minute, hourly, daily, monthly and yearly resolution data, 'f' will output only 5 minute resolution entries, 'h' hours, 'd' days, 'm' months, 'y' years, 't' the top days and 'p' the 95th percentile. Alternatively or in combination with <i>mode</i> an optional <i>limit</i> parameter can be used to limit the number of entries in the output. The <b>--json</b> option can be used in combination with <b>-l, --live</b> and <b>-tr</b> options without <i>mode</i> or <i>limit</i> having any effect to the output. The <b>jsonversion</b> field in the output contains the API version information. It will be changed only when the names or structures of previously existing content gets changed. In comparison, the <b>vnstatversion</b> field exists only as extra information.  </dd> 
<dt><b>--limit </b><i>limit</i></dt> 
<dd>Set the maximum number of shown entries in list outputs to <i>limit</i>. Usage of <b>--limit</b> overrides the default list entry limit values and the optional <i>limit</i> parameter given directly for a list query. All entries stored in the database will be shown if <i>limit</i> is set to 0. <b>--limit</b> can also be used to control the length of <b>--json</b> and <b>--xml</b> outputs.  </dd> 
<dt><b>-l, --live </b><i>[mode]</i></dt> 
<dd>Display current transfer rate for the selected interface in real time until interrupted. Statistics will be shown after interruption if the runtime was more than 10 seconds. An optional <i>mode</i> parameter can be used to select between the displaying of packets per second (mode 0) and transfer counters (mode 1) during execution. <b>--style</b> can also be used to affect the layout of the output. The output will be in json format if used in combination with <b>--json</b> option.  </dd> 
<dt><b>--locale </b><i>locale</i></dt> 
<dd>Use <i>locale</i> instead of using the locale setting specified in the configuration file or the system default if no configuration file is available.  </dd> 
<dt><b>--longhelp</b></dt> 
<dd>Show complete options list.  </dd> 
<dt><b>--merge </b><i>source destination</i></dt> 
<dd>Merge interface data from <i>source</i> database to <i>destination</i> database. Unless interfaces are specified, all interfaces from <i>source</i> will be merged to <i>destination</i>. A new database will be created if <i>destination</i> doesn't exist. If an interface of the same name doesn't exist in <i>destination</i> then a direct copy action for the data from <i>source</i> will be executed. If an interface of the same name already exists in <i>destination</i> then an additive merge action will be executed. The <i>source</i> database is always accessed as read-only and will never be modified by the merge actions. Changes to the <i>destination</i> database cannot be reversed as subtraction actions aren't supported. Execution of the merge needs to be acknowledged with an additional parameter. If this additional parameter isn't provided then a preview of the actions with additional guidance will be shown.  </dd>
<dd>Both <i>source</i> and <i>destination</i> can either refer directly to database files or use an alternative <i>file:interface</i> syntax where the database file is suffixed with <i>:</i> followed with an interface name. When used as <i>source</i>, the alternative syntax allows specifying one interface to be merged from <i>source</i> to <i>destination</i> instead of all interfaces being merged. Additionally, it's possible to use the alternative syntax in <i>destination</i> for specifying to which interface the data will be merged to.  </dd></dl>
<dl> 
<dt><b>-m, --months </b><i>[limit]</i></dt> 
<dd>Show traffic statistics on a monthly basis for the last months. The length of the list will be limited to 12 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>--oneline </b><i>[mode]</i></dt> 
<dd>Show traffic summary for selected interface using one line with a parsable format. The output contains 15 fields with ; used as field delimiter. The 1st field contains the API version information of the output that will only be changed in future versions if the field content or structure changes. The following fields in order 2) interface name, 3) timestamp for today, 4) rx for today, 5) tx for today, 6) total for today, 7) average traffic rate for today, 8) timestamp for current month, 9) rx for current month, 10) tx for current month, 11) total for current month, 12) average traffic rate for current month, 13) all time total rx, 14) all time total tx, 15) all time total traffic. An optional <i>mode</i> parameter can be used to force all fields to output in bytes without the unit itself shown.  </dd> 
<dt><b>-q, --query </b><i>[mode]</i></dt> 
<dd>Force database query mode. An optional <i>mode</i> parameter can be used to override the default query mode. 'a' results in short summary output being used when there are more than one interface in the database, otherwise regular summary output is used. 's' results in regular summary output being shown for one interface regardless of the number of interfaces in the database. When the optional <i>mode</i> parameter isn't defined, the configured <i>QueryMode</i> will be used instead.  </dd> 
<dt><b>--remove</b></dt> 
<dd>Delete the database entry for the interface specified with <b>-i</b> or <b>--iface</b> and stop monitoring it. The daemon can be running during this operation and will automatically detect the change.  </dd> 
<dt><b>--rename </b><i>name</i></dt> 
<dd>Rename the interface specified with <b>-i</b> or <b>--iface</b> in the database with new name <b>name</b>. The new name cannot already exist in the database. This operation doesn't cause any data loss. The daemon should not be running during this operation.  </dd> 
<dt><b>-ru, --rateunit </b><i>[mode]</i></dt> 
<dd>Swap the configured rate unit. If rate has been configured to be shown in bytes then rate will be shown in bits if this option is present. In the same way, if rate has been configured to be shown in bits then rate will be shown in bytes when this option is present. Alternatively, <i>mode</i> with either 0 or 1 can be used as parameter for this option in order to select between bytes (0) and bits (1) regardless of the configuration file setting.  </dd> 
<dt><b>--setalias </b><i>alias</i></dt> 
<dd>Set <i>alias</i> as an alias for the selected interface to be shown in queries. The set alias can be removed by specifying an empty string for <i>alias</i>. The daemon can be running during this operation.  </dd> 
<dt><b>-s, --short</b></dt> 
<dd>Use short output mode. This mode is also used when more than one interface is available in the database and no specific interface is selected.  </dd> 
<dt><b>--showconfig</b></dt> 
<dd>Show current configuration using the same format as the configuration file itself uses.  </dd> 
<dt><b>--style </b><i>number</i></dt> 
<dd>Modify the content and style of outputs. Set <i>number</i> to 0 for a narrower output, 1 for enabling bar column, 2 for same as previous but with average traffic rate visible in summary output and 3 for enabling average traffic rate in all outputs where it is supported. 4 disables the use of terminal control characters in <b>-l, --live</b> and <b>-tr, --traffic</b> modes.  </dd> 
<dt><b>-t, --top </b><i>[limit]</i></dt> 
<dd>Show all time top traffic days. The length of the list will be limited to 10 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0. When used with <b>--begin</b> and optionally with <b>--end</b>, the list will be generated using the daily data instead of separate top entries. The availability of daily data defines the boundaries the date specific query can access.  </dd> 
<dt><b>-tr, --traffic </b><i>[time]</i></dt> 
<dd>Calculate how much traffic goes through the selected interface during the given <i>time</i> seconds. The <i>time</i> will be 5 seconds if a number parameter isn't specified. The output will be in json format if used in combination with <b>--json</b> option. However, in that case, the countdown before results isn't shown. <b>--style</b> can also be used to affect the layout of the output.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show current version.  </dd> 
<dt><b>--xml </b><i>[mode] [limit]</i></dt> 
<dd>Show database content for selected interface or all interfaces in xml format. All traffic values in the output are in bytes unless otherwise indicated by the name of the key. An optional <i>mode</i> parameter can be used for limiting the output to only selected information. Everything except the 95th percentile output is shown by default. Setting <i>mode</i> to 's' will output a summary containing the last 2 entries of 5 minute, hourly, daily, monthly and yearly resolution data, 'f' will output only 5 minute resolution entries, 'h' hours, 'd' days, 'm' months, 'y' years, 't' the top days and 'p' the 95th percentile. Alternatively or in combination with <i>mode</i> an optional <i>limit</i> parameter can be used to limit the number of entries in the output. The <b>xmlversion</b> field in the output contains the API version information. It will be changed only when the names or structures of previously existing content gets changed. In comparison, the <b>vnstatversion</b> field exists only as extra information.  </dd> 
<dt><b>-y, --years </b><i>[limit]</i></dt> 
<dd>Show traffic statistics on a yearly basis for the last years. The list will show all entries by default unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will also be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show a command option summary.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/lib/vnstat/</i></dt> 
<dd>Default database directory.  </dd> 
<dt><i>/etc/vnstat.conf</i></dt> 
<dd>Config file that will be used unless <i>$HOME/.vnstatrc</i> exists. See <b><a href="/docs/linux/man/5-vnstat-conf/">vnstat.conf</a></b>(5) for more information.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>vnstat</b></dt> 
<dd>Display traffic summary for the default interface or multiple interfaces when more than one is monitored.  </dd> 
<dt><b>vnstat -i eth0+eth1+eth3</b></dt> 
<dd>Display traffic summary for a merge of interfaces eth0, eth1 and eth3.  </dd> 
<dt><b>vnstat -i eth2 --xml</b></dt> 
<dd>Output all information about interface eth2 in xml format.  </dd> 
<dt><b>vnstat --json</b></dt> 
<dd>Output all information of all monitored interfaces in json format.  </dd> 
<dt><b>vnstat -i eth0 --setalias local</b></dt> 
<dd>Give interface eth0 the alias &quot;local&quot;. That information will be later visible as a label when eth0 is queried.  </dd> 
<dt><b>vnstat -i eth2 --remove</b></dt> 
<dd>Delete database entries for interface eth2 and stop monitoring it.  </dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Updates need to be executed at least as often as it is possible for the interface to generate enough traffic to overflow the kernel interface traffic counter. Otherwise, it is possible that some traffic won't be seen. With 32-bit interface traffic counters, the maximum time between two updates depends on how fast the interface can transfer 4 GiB. Note that there is no guarantee that a 64-bit kernel has 64-bit interface traffic counters for all interfaces. Calculated theoretical times are:</p> <table> <tr> <td>10 Mbit: 54 minutes</td> </tr> <tr> <td>100 Mbit: 5 minutes</td> </tr> <tr> <td>1000 Mbit: 30 seconds</td> </tr>
</table> <p>Virtual and aliased interfaces cannot be monitored because the kernel doesn't provide traffic information for that type of interfaces. Such interfaces are usually named eth0:0, eth0:1, eth0:2 etc. where eth0 is the actual interface being aliased.</p>
<p>Using long date output formats may cause misalignment in shown columns if the length of the date exceeds the fixed size allocation.</p>
 <h2>AUTHOR</h2>
<p>Teemu Toivola &lt;tst at iki dot fi&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>vnstatd</b>(8), <b><a href="/docs/linux/man/1-vnstati/">vnstati</a></b>(1), <b><a href="/docs/linux/man/5-vnstat-conf/">vnstat.conf</a></b>(5), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/7-units/">units</a></b>(7)</p>
