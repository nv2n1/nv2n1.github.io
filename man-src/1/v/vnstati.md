---

title: "vnstati(1)"
name: "vnstati"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnstati/"
description: "vnstati – image output support for vnStat"
---

<p>vnstati – image output support for vnStat</p>
 <h2>SYNOPSIS</h2>
<pre><code>vnstati [-5bcdDehiLmosStvy?] [--95th mode] [-5g [limit] [height]] [--altdate] [--begin date] [--cache time] [--config file] [--days [limit]] [--db file] [--dbdir directory] [--dbiflist [mode]] [--debug] [--end date] [--fivegraph [limit] [height]] [--fiveminutes [limit]] [--headertext text] [--help] [-hg [mode]] [--hours [limit]] [--hoursgraph [mode]] [-hs [graph]] [--hsummary [graph]] [-i interface] [--iface interface] [-ic [mode]] [--invert-colors [mode]] [--large] [--limit limit] [--locale locale] [--months [limit]] [-ne] [-nh] [-nl] [--noedge] [--noheader] [--nolegend] [--output file] [-ru [mode]] [--rateunit [mode]] [--scale percent] [--small] [--style number] [--summary] [--top [limit]] [--transparent [enabled]] [--version] [-vs [graph]] [--vsummary [graph]] [--months [limit]] [interface]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of <b>vnstati</b> is to provide image output support for statistics collected using <b><a href="/docs/linux/man/1-vnstat/">vnstat</a></b>(1). The available image file formats depend on what is supported by the used GD library. All basic outputs of vnStat are supported excluding live traffic features. The image can be outputted either to a file or to standard output, with the later being limited to png image format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--95th </b><i>mode</i></dt> 
<dd>Show 95th percentile output graph for the ongoing month. This output uses the 5 minute resolution data of the ongoing month to calculate the 95th percentile traffic rate for received, transmitted or total as selected using the mandatory <i>mode</i> parameter. The 95th percentile will be shown as a horizontal line in the graph with the exact 95th percentile traffic rate visible in the legend section of the image. In addition, a one hour resolution traffic rate bar graph averaged from the 5 minute resolution data of the selected <i>mode</i> is presented. This output requires the <b>5MinuteHours</b> configuration option to have a value of at least 744 for storing all the necessary data, otherwise 100% coverage isn't possible. Available modes: 0 = received, 1 = transmitted, 2 = total.  </dd> 
<dt><b>--altdate</b></dt> 
<dd>Use alternative date and time text location. The date and time text will be moved from the upper right header section to the lower left corner. This option will have no effect if <b>-nh, --noheader</b> has been selected.  </dd> 
<dt><b>-b, --begin </b><i>date</i></dt> 
<dd>Begin the list output with a specific date / time defined by <i>date</i> instead of the begin being selected based on the number of entries to be shown. If <i>date</i> isn't available in the database then the closest later date will be used. <i>date</i> supports the following formats: YYYY-MM-DD HH:MM, YYYY-MM-DD and &quot;today&quot;. This option can only be used with list outputs.  </dd> 
<dt><b>-c, --cache </b><i>time</i></dt> 
<dd>Update output file only if at least <i>time</i> minutes have passed since the previous file update. This option is ignored if stdout is used as output.  </dd> 
<dt><b>--config </b><i>file</i></dt> 
<dd>Use <i>file</i> as configuration file instead of using automatic configuration file search functionality. If <b>--config</b> is used multiple times, the configuration settings from files later on the command line will override configuration settings loaded from earlier files if the settings defined in the files overlap.  </dd> 
<dt><b>-d, --days </b><i>[limit]</i></dt> 
<dd>Output traffic statistics on a daily basis for the last days. The length of the list will be limited to 30 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>--db </b><i>file</i></dt> 
<dd>Use <i>file</i> as database file instead of searching for a database from the directory specified in the configuration file or the hardcoded default if no configuration file is available. This option overrides <b>--dbdir</b>.  </dd> 
<dt><b>--dbdir </b><i>directory</i></dt> 
<dd>Use <i>directory</i> as database directory instead of using the directory specified in the configuration file or the hardcoded default if no configuration file is available. This option is ignored if <b>--db</b> is also defined.  </dd> 
<dt><b>--dbiflist </b><i>[mode]</i></dt> 
<dd>List interfaces currently in the database. If <i>mode</i> is not defined or is set to 0 then the output will use a one line verbose format. If <i>mode</i> is set to 1 then the output will contain one interface per line and if <i>mode</i> is set to 2 then only the interface count will be shown as a single number. See also <b>--iflist</b>.  </dd> 
<dt><b>-D, --debug</b></dt> 
<dd>Show additional debug output.  </dd> 
<dt><b>-e, --end </b><i>date</i></dt> 
<dd>End the list output with a specific date / time defined by <i>date</i> instead of the latest date / time in the database. If <i>date</i> isn't available in the database then the closest earlier date will be used. <i>date</i> supports the following formats: YYYY-MM-DD HH:MM and YYYY-MM-DD. This option can only be used with list outputs. The top list also requires <b>--begin</b> to be used at the same time with this option.  </dd> 
<dt><b>-5g, --fivegraph </b><i>[limit] [height]</i></dt> 
<dd>Output traffic statistics with a 5 minute resolution for the last 48 hours using a bar graph. The width of the graph can be modified using the optional <i>limit</i> parameter which represents the number of 5 minute entries with 12 entries for each hour. The smallest supported value is 288 (last 24 hours). Additionally, the height of the graph can be modified using the optional <i>height</i> parameter. The smallest supported height is 150 pixels.  </dd> 
<dt><b>-5, --fiveminutes </b><i>[limit]</i></dt> 
<dd>Output traffic statistics with a 5 minute resolution for the last hours. The length of the list will be limited to 24 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>--headertext </b><i>text</i></dt> 
<dd>Show <i>text</i> in image header section instead of automatically generated interface identification. <i>text</i> is limited to 64 characters and may not get completely shown if longer than the width of the image. Use with <b>--altdate</b> if maximal space is needed. This option will have no effect if <b>-nh, --noheader</b> has been selected.  </dd> 
<dt><b>-h, --hours </b><i>[limit]</i></dt> 
<dd>Output traffic statistics on a hourly basis. The length of the list will be limited to 24 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries store in the database will be shown if the <i>limit</i> is set to 0.  </dd> 
<dt><b>-hg, --hoursgraph </b><i>[mode]</i></dt> 
<dd>Output traffic statistics on a hourly basis for the last 24 hours using a bar graph. The optional <i>mode</i> parameter can be used to override the configuration file setting. Available modes: 0 = 24 hour sliding window, 1 = graph begins from midnight.  </dd> 
<dt><b>-hs, --hsummary </b><i>[graph]</i></dt> 
<dd>Output traffic summary with the graph selected using the <b>SummaryGraph</b> setting in the configuration file next to it using a horizontal layout. The optional <i>graph</i> parameter can be used to override the configuration file setting. Available graphs: 0 = hours, 1 = 5 minutes.  </dd> 
<dt><b>-i, --iface </b><i>interface</i></dt> 
<dd>Use <i>interface</i> instead of default or configured interface. It is also possible to merge the information of two or more interfaces using the <i>interface1+interface2+...</i> syntax. All provided interfaces must be unique and must exist in the database when the merge syntax is used. Optionally, depending on the <b>InterfaceMatchMethod</b> configuration setting, <i>interface</i> can be replaced with <i>alias</i> previously set using <b>vnstat --setalias</b>. Merge syntax isn't supported when <i>alias</i> is used. The <b>-i, --iface</b> option is optional and <i>interface</i> can be used as parameter on the command line for selecting the used interface even without the option being explicitly used.  </dd> 
<dt><b>-ic, --invert-colors </b><i>[mode]</i></dt> 
<dd>Invert image colors. Results in black becoming white, dark colors becoming light, light colors becoming dark and white becoming black. The optional <i>mode</i> parameter can be used to change the color inversion behaviour. Available modes: 0 = no color inversion, 1 = invert all colors except those used for rx and tx, 2 = invert all colors. When <i>mode</i> isn't specific, mode 1 will be used.  </dd> 
<dt><b>-L, --large</b></dt> 
<dd>Use large fonts in output.  </dd> 
<dt><b>--limit </b><i>limit</i></dt> 
<dd>Set the maximum number of shown entries in list outputs to <i>limit</i>. Usage of <b>--limit</b> overrides the default list entry limit values and the optional <i>limit</i> parameter given directly for a list query. All entries stored in the database will be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>--locale </b><i>locale</i></dt> 
<dd>Use <i>locale</i> instead of using the locale setting specified in the configuration file or the system default if no configuration file is available.  </dd> 
<dt><b>-m, --months </b><i>[limit]</i></dt> 
<dd>Output traffic statistics on a monthly basis for the last months. The length of the list will be limited to 12 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0.  </dd> 
<dt><b>-ne, --noedge</b></dt> 
<dd>Remove darker edges from around the image.  </dd> 
<dt><b>-nh, --noheader</b></dt> 
<dd>Remove header containing title and update time. Time of the previous update will still be visible in the lower right corner using a less visible color.  </dd> 
<dt><b>-nl, --nolegend</b></dt> 
<dd>Remove legend containing rx and tx color mapping information from the image.  </dd> 
<dt><b>-o, --output </b><i>file</i></dt> 
<dd>Write image to <i>file</i> and exit. The used image format is selected by the given file extension of <i>file</i>. For example, &quot;image.png&quot; results in the file getting written using the png image format due to the &quot;.png&quot; extension having been used. Usage of png image format usually results in the smallest file size without loss of detail or introduction of compression artifacts. Alternatively, output can be directed to stdout by giving &quot;-&quot; as <i>file</i> in which case png image format is used.  </dd> 
<dt><b>-ru, --rateunit </b><i>[mode]</i></dt> 
<dd>Swap the configured rate unit. If rate has been configured to be shown in bytes then rate will be shown in bits if this option is present. In the same way, if rate has been configured to be shown in bits then rate will be shown in bytes when this option is present. Alternatively, <i>mode</i> with either 0 or 1 can be used as parameter for this option in order to select between bytes (0) and bits (1) regardless of the configuration file setting.  </dd> 
<dt><b>--scale </b><i>percent</i></dt> 
<dd>Scale output to given <i>percent</i> resulting in the image being either smaller or larger than the default size.  </dd> 
<dt><b>-S, --small</b></dt> 
<dd>Use small fonts in output.  </dd> 
<dt><b>--style </b><i>number</i></dt> 
<dd>Modify the content and style of outputs. Setting <i>number</i> to 3 will show average traffic rate in all outputs where it is supported. Other values will show bar graphics instead.  </dd> 
<dt><b>-s, --summary</b></dt> 
<dd>Output traffic statistics summary.  </dd> 
<dt><b>-t, --top </b><i>[limit]</i></dt> 
<dd>Output all time top traffic days. The length of the list will be limited to 10 entries unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will be shown if <i>limit</i> is set to 0. When used with <b>--begin</b> and optionally with <b>--end</b>, the list will be generated using the daily data instead of separate top entries. The availability of daily data defines the boundaries the date specific query can access.  </dd> 
<dt><b>--transparent </b><i>[enabled]</i></dt> 
<dd>Toggle background color transparency depending of the <b>TransparentBg</b> setting in the configuration file. Alternatively, 0 or 1 can be given as parameter <i>enabled</i> for this option in order to either disable (0) or enable (1) transparency regardless of the configuration file setting.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show current version.  </dd> 
<dt><b>-vs, --vsummary </b><i>[graph]</i></dt> 
<dd>Output traffic summary with the graph selected using the <b>SummaryGraph</b> setting in the configuration file below it using a vertical layout. The optional <i>graph</i> parameter can be used to override the configuration file setting. Available graphs: 0 = hours, 1 = 5 minutes.  </dd> 
<dt><b>-y, --years </b><i>[limit]</i></dt> 
<dd>Output traffic statistics on a yearly basis for the last years. The list will show all entries by default unless configured otherwise or unless the optional <i>limit</i> parameter is used. All entries stored in the database will also be shown if <i>limit</i> is set to 0.  </dd> 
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
<dt><b>vnstati -s -i eth0 -o /tmp/vnstat.png</b></dt> 
<dd>Output traffic summary for interface eth0 to file /tmp/vnstat.png.  </dd> 
<dt><b>vnstati -vs -i eth0+eth1+eth2 -o /tmp/vnstat.png</b></dt> 
<dd>Output traffic summary with hourly data under the normal summary for a merge of interfaces eth0, eth1 and eth2 to file /tmp/vnstat.png.  </dd> 
<dt><b>vnstati -h -c 15 -o /tmp/vnstat_h.png</b></dt> 
<dd>Output hourly traffic statistics for default interface to file /tmp/vnstat_h.png if the file has not been updated within the last 15 minutes.  </dd> 
<dt><b>vnstati -d -ne -nh -o -</b></dt> 
<dd>Output daily traffic statistics without displaying the header section and edges for default interface to standard output (stdout).  </dd> 
<dt><b>vnstati -m --config /home/me/vnstat.cfg -i -o -</b></dt> 
<dd>Output monthly traffic statistics for default interface specified in configuration file /home/me/vnstat.cfg to standard output (stdout).  </dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Depending on the built-in fonts provided by the GD library, not all characters may end up shown correctly when a UTF-8 locale is used.</p>
<p>Using long date output formats may cause misalignment in shown columns if the length of the date exceeds the fixed size allocation.</p>
<p>Scaling an image when background transparency is enabled may not result in transparency being retained.</p>
 <h2>AUTHOR</h2>
<p>Teemu Toivola &lt;tst at iki dot fi&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vnstat/">vnstat</a></b>(1), <b><a href="/docs/linux/man/8-vnstatd/">vnstatd</a></b>(8), <b><a href="/docs/linux/man/5-vnstat-conf/">vnstat.conf</a></b>(5), <b><a href="/docs/linux/man/7-units/">units</a></b>(7)</p>
