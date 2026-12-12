---

title: "fusioninventory-agent(1)"
name: "fusioninventory-agent"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusioninventory-agent/"
description: "fusioninventory-agent – FusionInventory agent For Linux/UNIX, Windows and MacOSX"
---

<p> fusioninventory-agent &#8211; FusionInventory agent For Linux/UNIX, Windows and MacOSX </p>
<h2>SYNOPSIS</h2>
<p> <code>fusioninventory-agent</code> [options] [&#8211;server server|&#8211;local path] </p>
<pre><code>
  Target definition options:
    -s --server=URI                send tasks result to a server
    -l --local=PATH                write tasks results locally
  Target scheduling options:
    --delaytime=LIMIT              maximum delay before first target,
                                     in seconds (3600)
    --lazy                         do not contact the target before
                                   next scheduled time
  Task selection options:
    --list-tasks                   list available tasks and exit
    --no-task=TASK[,TASK]...       do not run given task
    --tasks=TASK1[,TASK]...[,...]  run given tasks in given order
  Inventory task specific options:
    --no-category=CATEGORY         do not list given category items
    --scan-homedirs                scan user home directories (false)
    --scan-profiles                scan user profiles (false)
    --html                         save the inventory as HTML (false)
    -f --force                     always send data to server (false)
    --backend-collect-timeout=TIME timeout for inventory modules
                                     execution (30)
    --additional-content=FILE      additional inventory content file
  Package deployment task specific options:
    --no-p2p                       do not use peer to peer to download
                                     files (false)
  Network options:
    -P --proxy=PROXY               proxy address
    -u --user=USER                 user name for server authentication
    -p --password=PASSWORD         password for server authentication
    --ca-cert-dir=DIRECTORY        CA certificates directory
    --ca-cert-file=FILE            CA certificates file
    --no-ssl-check                 do not check server SSL certificate
                                     (false)
    --timeout=TIME                 connection timeout, in seconds (180)
  Web interface options:
    --no-httpd                     disable embedded web server (false)
    --httpd-ip=IP                  network interface to listen to (all)
    --httpd-port=PORT              network port to listen to (62354)
    --httpd-trust=IP               trust requests without authentication
                                     token (false)
  Logging options:
    --logger=BACKEND               logger backend (stderr)
    --logfile=FILE                 log file
    --logfile-maxsize=SIZE         maximum size of the log file in MB (0)
    --logfacility=FACILITY         syslog facility (LOG_USER)
    --color                        use color in the console (false)
  Configuration options:
    --config=BACKEND                   configuration backend
    --conf-file=FILE                   configuration file
    --conf-reload-interval=&lt;SECONDS&gt;   number of seconds between two
                                         configuration reloadings
  Execution mode options:
    -w --wait=LIMIT                maximum delay before execution,
                                     in seconds
    -d --daemon                    run the agent as a daemon (false)
    --no-fork                      don't fork in background (false)
    -t --tag=TAG                   add given tag to inventory results
    --debug                        debug mode (false)
    --setup                        print the agent setup directories
                                     and exit
    --version                      print the version and exit
    --no-win32-ole-workaround      [win32 only] disable win32 work-around
                                     used to better handle Win32::OLE apis.
                                     !!! Use it at your own risk as you may
                                     experiment perl crash under win32 !!!
</code></pre>
<h2>DESCRIPTION</h2>
<p> The <i>fusioninventory-agent</i> agent is a generic multi-platform agent. It can perform a large array of management tasks, such as local inventory, software deployment or network discovery. It can be used either standalone, or in combination with a compatible server (OCS, GLPI, OTRS) acting as a centralized control point.</p>
<h2>OPTIONS</h2>
<p> Most of the options are available in a <i>short</i> form and a <i>long</i> form. For example, the two lines below are all equivalent: </p>
<pre>
    % fusioninventory-agent -s localhost
    % fusioninventory-agent --server localhost
</pre>
<h3>Target definition options</h3>
<dl>
<dt><code>-s</code>, <code>--server</code>=<i></i><i>URI</i><i></i></dt>
<dd> Send the results of tasks execution to given server. </dd>
<p> If <i></i><i>URI</i><i></i> doesn&#8217;t start with http:// or <a rel="nofollow" href="https://,">https://,</a> the agent assume the parameter is a hostname and rewrite it as: </p>
<pre>
    % --server=<a rel="nofollow" href="http://servername/ocsinventory">http://servername/ocsinventory</a>
</pre>
<p> In general, OCS Inventory server URL have this format: </p>
<pre>
    <a rel="nofollow" href="http://servername/ocsinventory">http://servername/ocsinventory</a>
</pre>
<p> and FusionInventory for GLPI this one: </p>
<pre>
    <a rel="nofollow" href="http://servername/glpi/plugins/fusioninventory/front/plugin_fusioninventory.communication.php">http://servername/glpi/plugins/fusioninventory/front/plugin_fusioninventory.communication.php</a>
</pre>
<p> Multiple values can be specified, using comma as a separator.</p>
<dt><code>-l</code>, <code>--local</code>=<i></i><i>PATH</i><i></i></dt>
<dd> Write the results of tasks execution locally. </dd>
<p> Exact behaviour according to given path:</p>
<dl>
<dl>
<dt>&bull;</dt>
<dd> if <i></i><i>PATH</i><i></i> is a directory, a file will be created therein</dd>
<dt>&bull;</dt>
<dd> if <i></i><i>PATH</i><i></i> is a file, it will be used directly</dd>
<dt>&bull;</dt>
<dd> if <i></i><i>PATH</i><i></i> is &#8216;-&#8216;, STDOUT will be used</dd></dl>
</dl>
<dl>
<dd>
<p> Multiple values can be specified, using comma as a separator.</dd></dl>
</dl>
<h3>Target scheduling options</h3>
<dl>
<dt><code>--delaytime</code>=<i></i><i>LIMIT</i><i></i></dt>
<dd> Set an initial delay before the first target, whose value is computed randomly between LIMIT / 2 and LIMIT seconds. This setting is ignored for server targets after the initial contact, in favor of server-specified parameter (PROLOG_FREQ).</dd>
<dt><code>--lazy</code></dt>
<dd> Do not contact the target before next scheduled time. </dd>
<p> This option is only available when the agent is not run as a server.</dl>
<h3>Task selection options</h3>
<dl>
<dt><code>--list-tasks</code></dt>
<dd> List all available tasks, tasks planned for execution and exit</dd>
<dt><code>--no-task</code>=<i></i><i>TASK</i><i></i></dt>
<dd> Do not run given task. </dd>
<p> Multiple values can be specified, using comma as a separator. See option <i>&#8211;list-tasks</i> for the list of available tasks.</p>
<dt><code>--tasks</code>=<i></i><i>TASK</i><i></i></dt>
<dd> Run given tasks in given order. </dd>
<p> Multiple tasks can be specified, using comma as a separator. A task can be specified several times. if &#8216;&#8230;&#8217; is given as last element, all other available tasks are executed. </p>
<p> See option <i>&#8211;list-tasks</i> for the list of available tasks. </p>
<p> Examples : * &#8211;tasks=inventory,deploy,inventory<br/>
&nbsp;&nbsp;First task executed is&nbsp;&#8216;inventory&#8217;, second task is&nbsp;&#8216;deploy&#8217;, third and last<br/>
&nbsp;&nbsp;task is&nbsp;&#8216;inventory&#8217;. </p>
<p> * &#8211;tasks=inventory,deploy,&#8230;<br/>
&nbsp;&nbsp;First executed task is&nbsp;&#8216;inventory&#8217;, second task is&nbsp;&#8216;deploy&#8217;&nbsp;and then all<br/>
&nbsp;&nbsp;other available tasks are executed.</dl>
<h3>Inventory task specific options</h3>
<dl>
<dt><code>--no-category</code>=<i></i><i>CATEGORY</i><i></i></dt>
<dd> Do not list given category items in inventory. </dd>
<p> Multiple values can be specified, using comma as a separator. The available categories are:</p>
<dl>
<dl>
<dt>&bull;</dt>
<dd> battery</dd>
<dt>&bull;</dt>
<dd> controller</dd>
<dt>&bull;</dt>
<dd> cpu</dd>
<dt>&bull;</dt>
<dd> drive</dd>
<dt>&bull;</dt>
<dd> environment</dd>
<dt>&bull;</dt>
<dd> input</dd>
<dt>&bull;</dt>
<dd> license</dd>
<dt>&bull;</dt>
<dd> local_group</dd>
<dt>&bull;</dt>
<dd> local_user</dd>
<dt>&bull;</dt>
<dd> lvm</dd>
<dt>&bull;</dt>
<dd> memory</dd>
<dt>&bull;</dt>
<dd> modem</dd>
<dt>&bull;</dt>
<dd> monitor</dd>
<dt>&bull;</dt>
<dd> network</dd>
<dt>&bull;</dt>
<dd> printer</dd>
<dt>&bull;</dt>
<dd> process</dd>
<dt>&bull;</dt>
<dd> slot</dd>
<dt>&bull;</dt>
<dd> software</dd>
<dt>&bull;</dt>
<dd> sound</dd>
<dt>&bull;</dt>
<dd> storage</dd>
<dt>&bull;</dt>
<dd> usb</dd>
<dt>&bull;</dt>
<dd> user</dd>
<dt>&bull;</dt>
<dd> video</dd>
<dt>&bull;</dt>
<dd> virtualmachine</dd></dl>
</dl>
<dl>
</dl>
<dt><code>--scan-homedirs</code></dt>
<dd> Allow the agent to scan home directories for virtual machines.</dd>
<dt><code>--scan-profiles</code></dt>
<dd> Allow the agent to scan user profiles for softwares.</dd>
<dt><code>--html</code></dt>
<dd> Save the inventory as HTML. </dd>
<p> This is only used for local inventories.</p>
<dt><code>-f</code>, <code>--force</code></dt>
<dd> Send an inventory to the server, even if this last one doesn&#8217;t ask for it.</dd>
<dt><code>--backend-collect-timeout</code>=<i></i><i>TIME</i><i></i></dt>
<dd> Timeout for inventory modules execution.</dd>
<dt><code>--additional-content</code>=<i></i><i>FILE</i><i></i></dt>
<dd> Additional inventory content file. </dd>
<p> This file should be an XML file, using same syntax as the one produced by the agent.</dl>
<h3>Package deployment task specific options</h3>
<dl>
<dt><code>--no-p2p</code></dt>
<dd> Do not use peer to peer to download files.</dd></dl>
<h3>Server target specific options</h3>
<dl>
<dt><code>-P</code>, <code>--proxy</code>=<i></i><i>PROXY</i><i></i></dt>
<dd> Use <i></i><i>PROXY</i><i></i> as HTTP proxy. </dd>
<p> By default, the agent uses HTTP_PROXY environment variable.</p>
<dt><code>-u</code> <i></i><i>USER</i><i></i>, <code>--user</code>=<i></i><i>USER</i><i></i></dt>
<dd> Use <i></i><i>USER</i><i></i> for server authentication.</dd>
<dt><code>-p</code>, <code>--password</code>=<i></i><i>PASSWORD</i><i></i></dt>
<dd> Use <i></i><i>PASSWORD</i><i></i> for server authentication.</dd>
<dt><code>--ca-cert-dir</code>=<i></i><i>DIRECTORY</i><i></i></dt>
<dd> CA certificates directory.</dd>
<dt><code>--ca-cert-file</code>=<i></i><i>FILE</i><i></i></dt>
<dd> CA certificates file.</dd>
<dt><code>--no-ssl-check</code></dt>
<dd> Do not check server SSL certificate.</dd>
<dt><code>--timeout</code>=<i></i><i>TIME</i><i></i></dt>
<dd> Timeout for server connections.</dd></dl>
<h3>Web interface options</h3>
<dl>
<dt><code>--no-httpd</code></dt>
<dd> Disable the embedded web server.</dd>
<dt><code>--httpd-ip</code>=<i></i><i>IP</i><i></i></dt>
<dd> The network interface to use for the embedded web server (all).</dd>
<dt><code>--httpd-port</code>=<i></i><i>PORT</i><i></i></dt>
<dd> The network port to use for the embedded web server (62354).</dd>
<dt><code>--httpd-trust</code>=<i></i><i>IP</i><i></i></dt>
<dd> Trust requests from given addresses without authentication token (false). </dd>
<p> For example: &#8220;192.168.0.0/24&#8221;, &#8220;192.168.168.0.5&#8221; or an IP range like &#8220;20.34.101.207 &#8211; 201.3.9.99&#8221;. Hostnames are also accepted. See Net::IP documentation to get more example. </p>
<p> Multiple values can be specified, using comma as a separator.</dl>
<h3>Logging options</h3>
<dl>
<dt><code>--logger</code>=<i></i><i>BACKEND</i><i></i></dt>
<dd> Logger backend to use. </dd>
<p> Multiple values can be specified, using comma as a separator. The available backends are:</p>
<dl>
<dl>
<dt>&bull;</dt>
<dd> stderr: log messages directly in the console.</dd>
<dt>&bull;</dt>
<dd> file: log messages in a file.</dd>
<dt>&bull;</dt>
<dd> syslog: log messages through the local syslog server.</dd></dl>
</dl>
<dl>
<dd>
<p> Multiple values can be specified, using comma as a separator.</dd></dl>
<dt><code>--logfile</code>=<i></i><i>FILE</i><i></i></dt>
<dd> Log message in <i></i><i>FILE</i><i></i> (implies File logger backend).</dd>
<dt><code>--logfile-maxsize</code>=<i></i><i>SIZE</i><i></i></dt>
<dd> Max logfile size in MB, default is unlimited. When the max size is reached, the file is truncated. This is only useful if there is no log rotation mechanism on the system.</dd>
<dt><code>--logfacility</code>=<i></i><i>FACILITY</i><i></i></dt>
<dd> Syslog facility to use (default LOG_USER).</dd>
<dt><code>--color</code></dt>
<dd> Display color on the terminal, when the Stderr backend is used. </dd>
<p> This options is ignored on Windows.</dl>
<h3>Configuration options</h3>
<dl>
<dt><code>--config</code>=<i></i><i>BACKEND</i><i></i></dt>
<dd> Configuration backend to use. </dd>
<p> The available backends are:</p>
<dl>
<dl>
<dt>&bull;</dt>
<dd> file: read configuration from a file (default anywhere else as Windows).</dd>
<dt>&bull;</dt>
<dd> registry: read configuration from the registry (default on Windows).</dd>
<dt>&bull;</dt>
<dd> none: don&#8217;t read any configuration.</dd></dl>
</dl>
<dl>
</dl>
<dt><code>--conf-file</code>=<i></i><i>FILE</i><i></i></dt>
<dd> Use <i></i><i>FILE</i><i></i> as configuration file (implies file configuration backend).</dd>
<dt><code>--conf-reload-interval</code>=<i></i><i>SECONDS</i><i></i></dt>
<dd> SECONDS is the number of seconds between two configuration reloadings. Default value is 0, which means that configuration is never reloaded. Minimum value is 60. If given value is less than this minimum, it is set to this minimum. If given value is less than 0, it is set to 0.</dd></dl>
<h3>Execution mode options</h3>
<dl>
<dt><code>-w</code> <i></i><i>LIMIT</i><i></i>, <code>--wait</code>=<i></i><i>LIMIT</i><i></i></dt>
<dd> Wait a random delay whose value is computed randomly between 0 and LIMIT seconds, before execution. This is useful when execution is triggered from some kind of system scheduling on multiple clients, to spread the server load.</dd>
<dt><code>-d</code>, <code>--daemon</code></dt>
<dd> Run the agent as a daemon.</dd>
<dt><code>--no-fork</code></dt>
<dd> Don&#8217;t fork in background. </dd>
<p> This is only useful when running as a daemon.</p>
<dt><code>--pidfile</code>=<i></i><i>FILE</i><i></i></dt>
<dd> Store pid in <i></i><i>FILE</i><i></i>. </dd>
<p> This is only useful when running as a daemon.</p>
<dt><code>--tag</code>=<i></i><i>TAG</i><i></i></dt>
<dd> Add the given tag to every inventory results.</dd>
<dt><code>--debug</code></dt>
<dd> Turn the debug mode on. You can use the parameter up to 3 times in a row to increase the verbosity (e.g: <code>--debug --debug</code>). </dd>
<p> Level 3 turns on the debug mode of some external libraries like Net::SSLeay. These messages will only be be printed on STDERR.</p>
<dt><code>--setup</code></dt>
<dd> Print the agent setup directories and exit.</dd>
<dt><code>--version</code></dt>
<dd> Print the version and exit. </dd>
</dl>
