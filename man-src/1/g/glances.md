---

title: "glances(1)"
name: "glances"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glances/"
description: "glances – An eye on your system"
---

<p>glances – An eye on your system</p> <h2>SYNOPSIS</h2>
<pre><code>glances [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>glances</b> is a cross-platform curses-based monitoring tool that aims to present a maximum of information in a minimum of space, ideally fitting in a classic 80x24 terminal or larger for more details. It can adapt dynamically to the displayed information depending on the terminal size. It can also work in client/server mode. Remote monitoring can be performed via a terminal or web interface.</p>
<p><b>glances</b> is written in Python and uses the <i>psutil</i> library to get information from your system.</p>  <h2>COMMAND-LINE OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>show the program’s version number and exit</dd>
</dl><dl> 
<dt><b>-d, --debug</b></dt> 
<dd>enable debug mode</dd>
</dl><dl> 
<dt><b>--print-completion</b></dt> 
<dd>generate shell tab completion scripts for Glances CLI</dd>
</dl><dl> 
<dt><b>-C CONF_FILE, --config CONF_FILE</b></dt> 
<dd>path to the configuration file</dd>
</dl><dl> 
<dt><b>-P PLUGIN_DIRECTORY, --plugins PLUGIN_DIRECTORY</b></dt> 
<dd>path to a directory containing additional plugins</dd>
</dl><dl> 
<dt><b>--modules-list</b></dt> 
<dd>display modules (plugins &amp; exports) list and exit</dd>
</dl><dl> 
<dt><b>--disable-plugin PLUGIN</b></dt> 
<dd>disable PLUGIN (comma-separated list)</dd>
</dl><dl> 
<dt><b>--enable-plugin PLUGIN</b></dt> 
<dd>enable PLUGIN (comma-separated list)</dd>
</dl><dl> 
<dt><b>--stdout PLUGINS_STATS</b></dt> 
<dd>display stats to stdout (comma-separated list of plugins/plugins.attribute)</dd>
</dl><dl> 
<dt><b>--export EXPORT</b></dt> 
<dd>enable EXPORT module (comma-separated list)</dd>
</dl><dl> 
<dt><b>--export-csv-file EXPORT_CSV_FILE</b></dt> 
<dd>file path for CSV exporter</dd>
</dl><dl> 
<dt><b>--export-json-file EXPORT_JSON_FILE</b></dt> 
<dd>file path for JSON exporter</dd>
</dl><dl> 
<dt><b>--disable-process</b></dt> 
<dd>disable process module (reduce Glances CPU consumption)</dd>
</dl><dl> 
<dt><b>--disable-webui</b></dt> 
<dd>disable the Web UI (only the RESTful API will respond)</dd>
</dl><dl> 
<dt><b>--light, --enable-light</b></dt> 
<dd>light mode for Curses UI (disable all but the top menu)</dd>
</dl><dl> 
<dt><b>-0, --disable-irix</b></dt> 
<dd>task’s CPU usage will be divided by the total number of CPUs</dd>
</dl><dl> 
<dt><b>-1, --percpu</b></dt> 
<dd>start Glances in per CPU mode</dd>
</dl><dl> 
<dt><b>-2, --disable-left-sidebar</b></dt> 
<dd>disable network, disk I/O, FS and sensors modules</dd>
</dl><dl> 
<dt><b>-3, --disable-quicklook</b></dt> 
<dd>disable quick look module</dd>
</dl><dl> 
<dt><b>-4, --full-quicklook</b></dt> 
<dd>disable all but quick look and load</dd>
</dl><dl> 
<dt><b>-5, --disable-top</b></dt> 
<dd>disable top menu (QuickLook, CPU, MEM, SWAP, and LOAD)</dd>
</dl><dl> 
<dt><b>-6, --meangpu</b></dt> 
<dd>start Glances in mean GPU mode</dd>
</dl><dl> 
<dt><b>--disable-bold</b></dt> 
<dd>disable bold mode in the terminal</dd>
</dl><dl> 
<dt><b>--disable-bg</b></dt> 
<dd>disable background colors in the terminal</dd>
</dl><dl> 
<dt><b>--enable-process-extended</b></dt> 
<dd>enable extended stats on top process</dd>
</dl><dl> 
<dt><b>-c CLIENT, --client CLIENT</b></dt> 
<dd>connect to a Glances server by IPv4/IPv6 address, hostname or hostname:port</dd>
</dl><dl> 
<dt><b>-s, --server</b></dt> 
<dd>run Glances in server mode</dd>
</dl><dl> 
<dt><b>--browser</b></dt> 
<dd>start TUI Central Glances Browser use –browser -w to start WebUI Central Glances Browser</dd>
</dl><dl> 
<dt><b>--disable-autodiscover</b></dt> 
<dd>disable autodiscover feature</dd>
</dl><dl> 
<dt><b>-p PORT, --port PORT</b></dt> 
<dd>define the client/server TCP port [default: 61209]</dd>
</dl><dl> 
<dt><b>-B BIND_ADDRESS, --bind BIND_ADDRESS</b></dt> 
<dd>bind server to the given IPv4/IPv6 address or hostname</dd>
</dl><dl> 
<dt><b>--username</b></dt> 
<dd>define a client/server username</dd>
</dl><dl> 
<dt><b>--password</b></dt> 
<dd>define a client/server password</dd>
</dl><dl> 
<dt><b>--snmp-community SNMP_COMMUNITY</b></dt> 
<dd>SNMP community</dd>
</dl><dl> 
<dt><b>--snmp-port SNMP_PORT</b></dt> 
<dd>SNMP port</dd>
</dl><dl> 
<dt><b>--snmp-version SNMP_VERSION</b></dt> 
<dd>SNMP version (1, 2c or 3)</dd>
</dl><dl> 
<dt><b>--snmp-user SNMP_USER</b></dt> 
<dd>SNMP username (only for SNMPv3)</dd>
</dl><dl> 
<dt><b>--snmp-auth SNMP_AUTH</b></dt> 
<dd>SNMP authentication key (only for SNMPv3)</dd>
</dl><dl> 
<dt><b>--snmp-force</b></dt> 
<dd>force SNMP mode</dd>
</dl><dl> 
<dt><b>-t TIME, --time TIME</b></dt> 
<dd>set refresh time in seconds [default: 3 sec]</dd>
</dl><dl> 
<dt><b>-w, --webserver</b></dt> 
<dd>run Glances in web server mode (FastAPI lib needed)</dd>
</dl><dl> 
<dt><b>--enable-mcp</b></dt> 
<dd>enable the MCP (Model Context Protocol) server alongside the web server (<b>mcp</b> package needed, see MCP (Model Context Protocol) server &lt;#api-mcp&gt;)</dd>
</dl><dl> 
<dt><b>--mcp-path MCP_PATH</b></dt> 
<dd>set the MCP server mount path [default: /mcp]</dd>
</dl><dl> 
<dt><b>--cached-time CACHED_TIME</b></dt> 
<dd>set the server cache time [default: 1 sec]</dd>
</dl><dl> 
<dt><b>--open-web-browser</b></dt> 
<dd>try to open the Web UI in the default Web browser</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>do not display the curses interface</dd>
</dl><dl> 
<dt><b>-f PROCESS_FILTER, --process-filter PROCESS_FILTER</b></dt> 
<dd>set the process filter pattern (regular expression)</dd>
</dl><dl> 
<dt><b>--process-short-name</b></dt> 
<dd>force short name for processes name</dd>
</dl><dl> 
<dt><b>--hide-kernel-threads</b></dt> 
<dd>hide kernel threads in the process list (not available on Windows)</dd>
</dl><dl> 
<dt><b>-b, --byte</b></dt> 
<dd>display network rate in bytes per second</dd>
</dl><dl> 
<dt><b>--diskio-show-ramfs</b></dt> 
<dd>show RAM FS in the DiskIO plugin</dd>
</dl><dl> 
<dt><b>--diskio-iops</b></dt> 
<dd>show I/O per second in the DiskIO plugin</dd>
</dl><dl> 
<dt><b>--fahrenheit</b></dt> 
<dd>display temperature in Fahrenheit (default is Celsius)</dd>
</dl><dl> 
<dt><b>--fs-free-space</b></dt> 
<dd>display FS free space instead of used</dd>
</dl><dl> 
<dt><b>--theme-white</b></dt> 
<dd>optimize display colors for a white background</dd>
</dl><dl> 
<dt><b>--disable-check-update</b></dt> 
<dd>disable online Glances version check</dd>
</dl><h2>INTERACTIVE COMMANDS</h2>
<p>The following commands (key pressed) are supported while in Glances:</p> <dl> 
<dt><b><b>ENTER</b></b></dt> 
<dd>Set the process filter <p><b>Note:</b></p> </dd>
</dl> <p>On macOS please use <b>CTRL-H</b> to delete filter.</p><p>The filter is a regular expression pattern:</p> <ul> <li><b>gnome</b>: matches all processes starting with the <b>gnome</b> string</li> <li><b>.*gnome.*</b>: matches all processes containing the <b>gnome</b> string</li>
</ul>
<dl> 
<dt><b><b>a</b></b></dt> 
<dd>Sort process list automatically</dd>
</dl> <ul> <li>If CPU <b>&gt;70%</b>, sort processes by CPU usage</li> <li>If MEM <b>&gt;70%</b>, sort processes by MEM usage</li> <li>If CPU iowait <b>&gt;60%</b>, sort processes by I/O read and write</li>
</ul>
<dl> 
<dt><b><b>A</b></b></dt> 
<dd>Enable/disable the Application Monitoring Process</dd> 
<dt><b><b>b</b></b></dt> 
<dd>Switch between bit/s or Byte/s for network I/O</dd> 
<dt><b><b>B</b></b></dt> 
<dd>View disk I/O counters per second</dd> 
<dt><b><b>c</b></b></dt> 
<dd>Sort processes by CPU usage</dd> 
<dt><b><b>C</b></b></dt> 
<dd>Enable/disable cloud stats</dd> 
<dt><b><b>d</b></b></dt> 
<dd>Show/hide disk I/O stats</dd> 
<dt><b><b>D</b></b></dt> 
<dd>Enable/disable Docker stats</dd> 
<dt><b><b>e</b></b></dt> 
<dd>Enable/disable top extended stats</dd> 
<dt><b><b>E</b></b></dt> 
<dd>Erase the current process filter</dd> 
<dt><b><b>f</b></b></dt> 
<dd>Show/hide file system and folder monitoring stats</dd> 
<dt><b><b>F</b></b></dt> 
<dd>Switch between file system used and free space</dd> 
<dt><b><b>g</b></b></dt> 
<dd>Generate graphs for current history</dd> 
<dt><b><b>G</b></b></dt> 
<dd>Enable/disable GPU stats</dd> 
<dt><b><b>h</b></b></dt> 
<dd>Show/hide the help screen</dd> 
<dt><b><b>i</b></b></dt> 
<dd>Sort processes by I/O rate</dd> 
<dt><b><b>I</b></b></dt> 
<dd>Show/hide IP module</dd> 
<dt><b><b>+</b></b></dt> 
<dd>Increase selected process nice level / Lower the priority (need right) - Only in standalone mode.</dd> 
<dt><b><b>-</b></b></dt> 
<dd>Decrease selected process nice level / Higher the priority (need right) - Only in standalone mode.</dd> 
<dt><b><b>k</b></b></dt> 
<dd>Kill selected process (need right) - Only in standalone mode.</dd> 
<dt><b><b>K</b></b></dt> 
<dd>Show/hide TCP connections</dd> 
<dt><b><b>l</b></b></dt> 
<dd>Show/hide log messages</dd> 
<dt><b><b>m</b></b></dt> 
<dd>Sort processes by MEM usage</dd> 
<dt><b><b>M</b></b></dt> 
<dd>Reset processes summary min/max</dd> 
<dt><b><b>n</b></b></dt> 
<dd>Show/hide network stats</dd> 
<dt><b><b>N</b></b></dt> 
<dd>Show/hide current time</dd> 
<dt><b><b>p</b></b></dt> 
<dd>Sort processes by name</dd> 
<dt><b><b>P</b></b></dt> 
<dd>Enable/Disable ports stats</dd> 
<dt><b><b>q|ESC|CTRL-C</b></b></dt> 
<dd>Quit the current Glances session</dd> 
<dt><b><b>Q</b></b></dt> 
<dd>Show/hide IRQ module</dd> 
<dt><b><b>r</b></b></dt> 
<dd>Reset history</dd> 
<dt><b><b>R</b></b></dt> 
<dd>Show/hide RAID plugin</dd> 
<dt><b><b>s</b></b></dt> 
<dd>Show/hide sensors plugin</dd> 
<dt><b><b>S</b></b></dt> 
<dd>Enable/disable spark lines</dd> 
<dt><b><b>t</b></b></dt> 
<dd>Sort process by CPU times (TIME+)</dd> 
<dt><b><b>T</b></b></dt> 
<dd>View network I/O as a combination</dd> 
<dt><b><b>u</b></b></dt> 
<dd>Sort processes by USER</dd> 
<dt><b><b>U</b></b></dt> 
<dd>View cumulative network I/O</dd> 
<dt><b><b>V</b></b></dt> 
<dd>Show/hide VMS plugin</dd> 
<dt><b><b>w</b></b></dt> 
<dd>Delete finished warning log messages</dd> 
<dt><b><b>W</b></b></dt> 
<dd>Show/hide Wifi module</dd> 
<dt><b><b>x</b></b></dt> 
<dd>Delete finished warning and critical log messages</dd> 
<dt><b><b>z</b></b></dt> 
<dd>Show/hide processes stats</dd> 
<dt><b><b>0</b></b></dt> 
<dd>Enable/disable Irix/Solaris mode <p>The task’s CPU usage will be divided by the total number of CPUs</p> </dd> 
<dt><b><b>1</b></b></dt> 
<dd>Switch between global CPU and per-CPU stats</dd> 
<dt><b><b>2</b></b></dt> 
<dd>Enable/disable the left sidebar</dd> 
<dt><b><b>3</b></b></dt> 
<dd>Enable/disable the quick look module</dd> 
<dt><b><b>4</b></b></dt> 
<dd>Enable/disable all but quick look and load module</dd> 
<dt><b><b>5</b></b></dt> 
<dd>Enable/disable the top menu (QuickLook, CPU, MEM, SWAP, and LOAD)</dd> 
<dt><b><b>6</b></b></dt> 
<dd>Enable/disable mean GPU mode</dd> 
<dt><b><b>9</b></b></dt> 
<dd>Switch UI theme between black and white</dd> 
<dt><b><b>/</b></b></dt> 
<dd>Switch between process command line or command name</dd> 
<dt><b><b>F5</b> or <b>CTRL-R</b></b></dt> 
<dd>Refresh user interface</dd> 
<dt><b><b>SHIFT-LEFT</b></b></dt> 
<dd>Navigation left through the process sort</dd> 
<dt><b><b>SHIFT-RIGHT</b></b></dt> 
<dd>Navigation right through the process sort</dd> 
<dt><b><b>LEFT</b></b></dt> 
<dd>Navigation left through the process name</dd> 
<dt><b><b>RIGHT</b></b></dt> 
<dd>Navigation right through the process name</dd> 
<dt><b><b>UP</b></b></dt> 
<dd>Up in the processes list</dd> 
<dt><b><b>DOWN</b></b></dt> 
<dd>Down in the processes list</dd>
</dl><p>In the Glances client browser (accessible through the <b>--browser</b> command line argument):</p> <dl> 
<dt><b><b>ENTER</b></b></dt> 
<dd>Run the selected server</dd> 
<dt><b><b>UP</b></b></dt> 
<dd>Up in the servers list</dd> 
<dt><b><b>DOWN</b></b></dt> 
<dd>Down in the servers list</dd> 
<dt><b><b>q|ESC</b></b></dt> 
<dd>Quit Glances</dd>
</dl><h2>CONFIGURATION</h2>
<p>No configuration file is mandatory to use Glances.</p>
<p>Furthermore, a configuration file is needed to access more settings.</p> <h2>LOCATION</h2>
<p><b>Note:</b></p> <p>A template is available in the <b>/usr{,/local}/share/doc/glances</b> (Unix-like) directory or directly on GitHub &lt;https://raw.githubusercontent.com/nicolargo/glances/master/conf/glances.conf&gt;.</p><p>You can place your <b>glances.conf</b> file in the following locations:</p>
<table style="border-style: solid;"> <tr> <td><b>Linux</b>, <b>SunOS</b>:</td> </tr> <tr> <td> ~/.config/glances/,</td> </tr> <tr> <td> /etc/glances/,</td> </tr> <tr> <td> /usr/share/docs/glances/</td> </tr> <tr> <td><b>*BSD</b>:</td> </tr> <tr> <td> ~/.config/glances/,</td> </tr> <tr> <td> /usr/local/etc/glances/,</td> </tr> <tr> <td> /usr/share/docs/glances/</td> </tr> <tr> <td><b>macOS</b>:</td> </tr> <tr> <td> ~/.config/glances/,</td> </tr> <tr> <td> ~/Library/Application Support/glances/,</td> </tr> <tr> <td> /usr/local/etc/glances/,</td> </tr> <tr> <td> /usr/share/docs/glances/</td> </tr> <tr> <td><b>Windows</b>:</td> </tr> <tr> <td> %APPDATA%\eglances\eglances.conf</td> </tr> <tr> <td><b>All</b>:</td> </tr> <tr> <td> &lt;venv_root_folder&gt;/share/doc/glances/</td> </tr>
</table> <ul> <li>On Windows XP, <b>%APPDATA%</b> is: <b>C:\Documents and Settings\&lt;USERNAME&gt;\Application Data</b>.</li> <li>On Windows Vista and later: <b>C:\Users\&lt;USERNAME&gt;\AppData\Roaming</b>.</li>
</ul><p>User-specific options override system-wide options, and options given on the command line overrides both.</p> <h2>SYNTAX</h2>
<p>Glances read configuration files in the <i>ini</i> syntax.</p>
<p>A first section (called global) is available:</p> 
<pre>[global]
# Refresh rate (default is a minimum of 2 seconds)
# Can be overwritten by the -t &lt;sec&gt; option
# It is also possible to overwrite it in each plugin section
refresh=2
# Should Glances check if a newer version is available on PyPI ?
check_update=true
# History size (maximum number of values)
# Default is 1200 values (~1h with the default refresh rate)
history_size=1200
# Set the way Glances should display the date (default is %Y-%m-%d %H:%M:%S %Z)
#strftime_format=&quot;%Y-%m-%d %H:%M:%S %Z&quot;
# Define external directory for loading additional plugins
# The layout follows the glances standard for plugin definitions
#plugin_dir=/home/user/dev/plugins
</pre>
<p>than a second one concerning the user interface:</p> 
<pre>[outputs]
# Options for all UIs
#--------------------
# Separator in the Curses and WebUI interface (between top and others plugins)
separator=True
# Set the the Curses and WebUI interface left menu plugin list (comma-separated)
#left_menu=network,wifi,connections,ports,diskio,fs,irq,folders,raid,smart,sensors,now
# Limit the number of processes to display (in the WebUI)
max_processes_display=25
# Options for WebUI
#------------------
# Set URL prefix for the WebUI and the API
# Example: url_prefix=/glances/ =&gt; http://localhost/glances/
# Note: The final / is mandatory
# Default is no prefix (/)
#url_prefix=/glances/
# Set root path for WebUI statics files
# Why ? On Debian system, WebUI statics files are not provided.
# You can download it in a specific folder
# thanks to https://github.com/nicolargo/glances/issues/2021
# then configure this folder with the webui_root_path key
# Default is folder where glances_restful_api.py is hosted
#webui_root_path=
# CORS options
# Comma separated list of origins that should be permitted to make cross-origin requests.
# Default is *
#cors_origins=*
# Indicate that cookies should be supported for cross-origin requests.
# Default is True
#cors_credentials=True
# Comma separated list of HTTP methods that should be allowed for cross-origin requests.
# Default is *
#cors_methods=*
# Comma separated list of HTTP request headers that should be supported for cross-origin requests.
# Default is *
#cors_headers=*
# Define SSL files (keyfile_password is optional)
#ssl_keyfile=./glances.local+3-key.pem
#ssl_keyfile_password=kfp
#ssl_certfile=./glances.local+3.pem
</pre>
<p>Each plugin, export module, and application monitoring process (AMP) can have a section. Below is an example for the CPU plugin:</p> 
<pre>[cpu]
disable=False
refresh=3
user_careful=50
user_warning=70
user_critical=90
iowait_careful=50
iowait_warning=70
iowait_critical=90
system_careful=50
system_warning=70
system_critical=90
steal_careful=50
steal_warning=70
steal_critical=90
</pre>
<p>an InfluxDB export module:</p> 
<pre>[influxdb]
# Configuration for the --export influxdb option
# https://influxdb.com/
host=localhost
port=8086
user=root
password=root
db=glances
prefix=localhost
#tags=foo:bar,spam:eggs
</pre>
<p>or a Nginx AMP:</p> 
<pre>[amp_nginx]
# Nginx status page should be enabled (https://easyengine.io/tutorials/nginx/status-page/)
enable=true
regex=\/usr\/sbin\/nginx
refresh=60
one_line=false
status_url=http://localhost/nginx_status
</pre>
<p>With Glances 3.0 or higher, you can use dynamic configuration values by utilizing system commands. For example, if you want to set the prefix of an InfluxDB export to the current hostname, use:</p> 
<pre>[influxdb]
...
prefix=`hostname`
</pre>
<p>Or if you want to add the Operating System name as a tag:</p> 
<pre>[influxdb]
...
tags=system:`uname -a`
</pre>
<h2>LOGGING</h2>
<p>Glances logs all of its internal messages to a log file.</p>
<p><b>DEBUG</b> messages can be logged using the <b>-d</b> option on the command line.</p>
<p>The location of the Glances log file depends on your operating system. You can display the full path of the Glances log file using the <b>glances -V</b> command line.</p>
<p>The file is automatically rotated when its size exceeds 1 MB.</p>
<p>If you want to use another system path or change the log message, you can use your logger configuration. First of all, you have to create a <b>glances.json</b> file with, for example, the following content (JSON format):</p> 
<pre>{
    &quot;version&quot;: 1,
    &quot;disable_existing_loggers&quot;: &quot;False&quot;,
    &quot;root&quot;: {
        &quot;level&quot;: &quot;INFO&quot;,
        &quot;handlers&quot;: [&quot;file&quot;, &quot;console&quot;]
    },
    &quot;formatters&quot;: {
        &quot;standard&quot;: {
            &quot;format&quot;: &quot;%(asctime)s -- %(levelname)s -- %(message)s&quot;
        },
        &quot;short&quot;: {
            &quot;format&quot;: &quot;%(levelname)s: %(message)s&quot;
        },
        &quot;free&quot;: {
            &quot;format&quot;: &quot;%(message)s&quot;
        }
    },
    &quot;handlers&quot;: {
        &quot;file&quot;: {
            &quot;level&quot;: &quot;DEBUG&quot;,
            &quot;class&quot;: &quot;logging.handlers.RotatingFileHandler&quot;,
            &quot;formatter&quot;: &quot;standard&quot;,
            &quot;filename&quot;: &quot;/var/tmp/glances.log&quot;
        },
        &quot;console&quot;: {
            &quot;level&quot;: &quot;CRITICAL&quot;,
            &quot;class&quot;: &quot;logging.StreamHandler&quot;,
            &quot;formatter&quot;: &quot;free&quot;
        }
    },
    &quot;loggers&quot;: {
        &quot;debug&quot;: {
            &quot;handlers&quot;: [&quot;file&quot;, &quot;console&quot;],
            &quot;level&quot;: &quot;DEBUG&quot;
        },
        &quot;verbose&quot;: {
            &quot;handlers&quot;: [&quot;file&quot;, &quot;console&quot;],
            &quot;level&quot;: &quot;INFO&quot;
        },
        &quot;standard&quot;: {
            &quot;handlers&quot;: [&quot;file&quot;],
            &quot;level&quot;: &quot;INFO&quot;
        },
        &quot;requests&quot;: {
            &quot;handlers&quot;: [&quot;file&quot;, &quot;console&quot;],
            &quot;level&quot;: &quot;ERROR&quot;
        },
        &quot;elasticsearch&quot;: {
            &quot;handlers&quot;: [&quot;file&quot;, &quot;console&quot;],
            &quot;level&quot;: &quot;ERROR&quot;
        },
        &quot;elasticsearch.trace&quot;: {
            &quot;handlers&quot;: [&quot;file&quot;, &quot;console&quot;],
            &quot;level&quot;: &quot;ERROR&quot;
        }
    }
}
</pre>
<p>and start Glances using the following command line:</p> 
<pre>LOG_CFG=&lt;path&gt;/glances.json glances
</pre>
<p><b>Note:</b></p> <p>Replace <b>&lt;path&gt;</b> with the directory where your <b>glances.json</b> file is hosted.</p><h2>EXAMPLES</h2>
<p>Monitor local machine, also called standalone mode, with the Text-based user interface (TUI):</p> <p>$ glances</p><p>To monitor the local machine with the Web user interface (WebUI), , run the following command line:</p> <p>$ glances -w</p><p>then, open a Web Browser to the provided URL.</p>
<p>Monitor local machine and export stats to a CSV file:</p> <p>$ glances –export csv –export-csv-file /tmp/glances.csv</p><p>Monitor local machine and export stats to an InfluxDB server with 5s refresh time (also possible to export to OpenTSDB, Cassandra, Statsd, ElasticSearch, RabbitMQ, and Riemann):</p> <p>$ glances -t 5 –export influxdb</p><p>It is also possible to export stats to multiple endpoints:</p> <p>$ glances -t 5 –export influxdb,statsd,csv</p><p>Start a Glances server (server mode):</p> <p>$ glances -s</p><p>Connect Glances to a Glances server (client mode):</p> <p>$ glances -c &lt;ip_server&gt;</p><p>Connect to a Glances server and export stats to a StatsD server:</p> <p>$ glances -c &lt;ip_server&gt; –export statsd</p><p>Start the TUI Central Glances Browser:</p> <p>$ glances –browser</p><p>Start the WebUI Central Glances Browser (new in Glances 4.3 or higher):</p> <p>$ glances –browser -w</p><p>If you do not want to see the local Glances Web Server in the browser list please use –disable-autodiscover option.</p> <h2>AUTHOR</h2>
<p>Nicolas Hennion aka Nicolargo &lt;&lt;contact@nicolargo.com&gt;&gt;</p> <h2>Copyright</h2>
<p>2026, Nicolas Hennion</p>
