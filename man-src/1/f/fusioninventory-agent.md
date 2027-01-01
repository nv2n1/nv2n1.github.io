---

title: "fusioninventory-agent(1)"
name: "fusioninventory-agent"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusioninventory-agent/"
description: "fusioninventory-agent – FusionInventory agent For Linux/UNIX, Windows and MacOSX"
---

<p>fusioninventory-agent – FusionInventory agent For Linux/UNIX, Windows and MacOSX</p> <h2>SYNOPSIS</h2>
<p>fusioninventory-agent [options] [--server server|--local path]</p><pre><code>  Target definition options:
    -s --server=URI                send tasks result to a server
    -l --local=PATH                write tasks results locally
  Target scheduling options:
    --delaytime=LIMIT              maximum delay before first target,
                                     in seconds (3600). It also defines the
                                     maximum delay on network error. Delay on
                                     network error starts from 60, is doubled at
                                     each new failed attempt until reaching max
    --lazy                         do not contact the target before
                                   next scheduled time
    --set-forcerun                 set persistent state 'forcerun' option so a run
                                   will be started immediately during a start or init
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
    -C --no-compression            do not compress communication with server
                                     (false)
    --timeout=TIME                 connection timeout, in seconds (180)
  Web interface options:
    --no-httpd                     disable embedded web server (false)
    --httpd-ip=IP                  network interface to listen to (all)
    --httpd-port=PORT              network port to listen to (62354)
    --httpd-trust=IP               trust requests without authentication
                                     token (false)
    --listen                       enable listener target if no local or
                                   server target is defined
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
                                     experiment perl crash under win32 !!!</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fusioninventory-agent</i> agent is a generic multi-platform agent. It can perform a large array of management tasks, such as local inventory, software deployment or network discovery. It can be used either standalone, or in combination with a compatible server (OCS, GLPI, OTRS) acting as a centralized control point.</p> <h2>OPTIONS</h2>
<p>Most of the options are available in a <i>short</i> form and a <i>long</i> form. For example, the two lines below are all equivalent:</p>

<pre>    % fusioninventory-agent -s localhost
    % fusioninventory-agent --server localhost
</pre> <h3>Target definition options</h3>
<dl> 
<dt><b>-s</b>, <b>--server</b>=<i>URI</i></dt> 
<dd>Send the results of tasks execution to given server. <p>If <i>URI</i> doesn't start with http:// or https://, the agent assume the parameter is a hostname and rewrite it as:</p>  <pre>    % --server=http://example/plugins/fusioninventory
    </pre> <p>In general, OCS Inventory server URL have this format:</p>  <pre>    http://example/ocsinventory
    </pre> <p>and FusionInventory for GLPI this one:</p>  <pre>    http://example/glpi/plugins/fusioninventory/front/plugin_fusioninventory.communication.php
    </pre> <p>Multiple values can be specified, using comma as a separator.</p> </dd> 
<dt><b>-l</b>, <b>--local</b>=<i>PATH</i></dt> 
<dd>Write the results of tasks execution locally. <p>Exact behaviour according to given path:</p> </dd>
</dl> <ul> <li>if <i>PATH</i> is a directory, a file will be created therein</li> <li>if <i>PATH</i> is a file, it will be used directly</li> <li>if <i>PATH</i> is '-', STDOUT will be used</li>
</ul> <p>Multiple values can be specified, using comma as a separator.</p> <h3>Target scheduling options</h3>
<dl> 
<dt><b>--delaytime</b>=<i>LIMIT</i></dt> 
<dd>Set an initial delay before the first target, whose value is computed randomly between LIMIT / 2 and LIMIT seconds. This setting is ignored for server targets after the initial contact, in favor of server-specified parameter (PROLOG_FREQ).</dd> 
<dt><b>--lazy</b></dt> 
<dd>Do not contact the target before next scheduled time. <p>This option is only available when the agent is not run as a server.</p> </dd>
</dl> <h3>Task selection options</h3>
<dl> 
<dt><b>--list-tasks</b></dt> 
<dd>List all available tasks, tasks planned for execution and exit</dd> 
<dt><b>--no-task</b>=<i>TASK</i></dt> 
<dd>Do not run given task. <p>Multiple values can be specified, using comma as a separator. See option <i>--list-tasks</i> for the list of available tasks.</p> </dd> 
<dt><b>--tasks</b>=<i>TASK</i></dt> 
<dd>Run given tasks in given order. <p>Multiple tasks can be specified, using comma as a separator. A task can be specified several times. if '...' is given as last element, all other available tasks are executed.</p> <p>See option <i>--list-tasks</i> for the list of available tasks.</p> <p>Examples :</p> <p>* --tasks=inventory,deploy,inventory <br/> First task executed is 'inventory', second task is 'deploy', third and last <br/> task is 'inventory'.</p> <p>* --tasks=inventory,deploy,... <br/> First executed task is 'inventory', second task is 'deploy' and then all <br/> other available tasks are executed.</p> </dd>
</dl> <h3>Inventory task specific options</h3>
<dl> 
<dt><b>--no-category</b>=<i>CATEGORY</i></dt> 
<dd>Do not list given category items in inventory. <p>Multiple values can be specified, using comma as a separator. The available categories are:</p> </dd>
</dl> <ul> <li>battery</li> <li>controller</li> <li>cpu</li> <li>drive</li> <li>environment</li> <li>input</li> <li>license</li> <li>local_group</li> <li>local_user</li> <li>lvm</li> <li>memory</li> <li>modem</li> <li>monitor</li> <li>network</li> <li>printer</li> <li>process</li> <li>slot</li> <li>software</li> <li>sound</li> <li>storage</li> <li>usb</li> <li>user</li> <li>video</li> <li>virtualmachine</li>
</ul> 
<dl> 
<dt><b>--scan-homedirs</b></dt> 
<dd>Allow the agent to scan home directories for virtual machines.</dd> 
<dt><b>--scan-profiles</b></dt> 
<dd>Allow the agent to scan user profiles for software.</dd> 
<dt><b>--html</b></dt> 
<dd>Save the inventory as HTML. <p>This is only used for local inventories.</p> </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Send an inventory to the server, even if this last one doesn't ask for it.</dd> 
<dt><b>--backend-collect-timeout</b>=<i>TIME</i></dt> 
<dd>Timeout for inventory modules execution.</dd> 
<dt><b>--additional-content</b>=<i>FILE</i></dt> 
<dd>Additional inventory content file. <p>This file should be an XML file, using same syntax as the one produced by the agent.</p> </dd>
</dl> <h3>Package deployment task specific options</h3>
<dl> 
<dt><b>--no-p2p</b></dt> 
<dd>Do not use peer to peer to download files.</dd>
</dl> <h3>Server target specific options</h3>
<dl> 
<dt><b>-P</b>, <b>--proxy</b>=<i>PROXY</i></dt> 
<dd>Use <i>PROXY</i> as HTTP proxy. <p>By default, the agent uses HTTP_PROXY environment variable.</p> </dd> 
<dt><b>-u</b> <i>USER</i>, <b>--user</b>=<i>USER</i></dt> 
<dd>Use <i>USER</i> for server authentication.</dd> 
<dt><b>-p</b>, <b>--password</b>=<i>PASSWORD</i></dt> 
<dd>Use <i>PASSWORD</i> for server authentication.</dd> 
<dt><b>--ca-cert-dir</b>=<i>DIRECTORY</i></dt> 
<dd>CA certificates directory.</dd> 
<dt><b>--ca-cert-file</b>=<i>FILE</i></dt> 
<dd>CA certificates file.</dd> 
<dt><b>--no-ssl-check</b></dt> 
<dd>Do not check server SSL certificate.</dd> 
<dt><b>--timeout</b>=<i>TIME</i></dt> 
<dd>Timeout for server connections.</dd>
</dl> <h3>Web interface options</h3>
<dl> 
<dt><b>--no-httpd</b></dt> 
<dd>Disable the embedded web server.</dd> 
<dt><b>--httpd-ip</b>=<i>IP</i></dt> 
<dd>The network interface to use for the embedded web server (all).</dd> 
<dt><b>--httpd-port</b>=<i>PORT</i></dt> 
<dd>The network port to use for the embedded web server (62354).</dd> 
<dt><b>--httpd-trust</b>=<i>IP</i></dt> 
<dd>Trust requests from given addresses without authentication token (false). <p>For example: &quot;192.168.0.0/24&quot;, &quot;192.168.168.0.5&quot; or an IP range like &quot;20.34.101.207 - 201.3.9.99&quot;. Hostnames are also accepted. See Net::IP documentation to get more example.</p> <p>Multiple values can be specified, using comma as a separator.</p> </dd> 
<dt><b>--listen</b></dt> 
<dd>This option should be used if no local or server target is defined and the agent still needs to answer http requests. <b>--no-httpd</b> should not be set and <b>--httpd-trust</b> should be set to enable trusted remote clients.</dd>
</dl> <h3>Logging options</h3>
<dl> 
<dt><b>--logger</b>=<i>BACKEND</i></dt> 
<dd>Logger backend to use. <p>Multiple values can be specified, using comma as a separator. The available backends are:</p> </dd>
</dl> <ul> <li>stderr: log messages directly in the console.</li> <li>file: log messages in a file.</li> <li>syslog: log messages through the local syslog server.</li>
</ul> <p>Multiple values can be specified, using comma as a separator.</p> <dl> 
<dt><b>--logfile</b>=<i>FILE</i></dt> 
<dd>Log message in <i>FILE</i> (implies File logger backend).</dd> 
<dt><b>--logfile-maxsize</b>=<i>SIZE</i></dt> 
<dd>Max logfile size in MB, default is unlimited. When the max size is reached, the file is truncated. This is only useful if there is no log rotation mechanism on the system.</dd> 
<dt><b>--logfacility</b>=<i>FACILITY</i></dt> 
<dd>Syslog facility to use (default LOG_USER).</dd> 
<dt><b>--color</b></dt> 
<dd>Display color on the terminal, when the Stderr backend is used. <p>This options is ignored on Windows.</p> </dd>
</dl> <h3>Configuration options</h3>
<dl> 
<dt><b>--config</b>=<i>BACKEND</i></dt> 
<dd>Configuration backend to use. <p>The available backends are:</p> </dd>
</dl> <ul> <li>file: read configuration from a file (default anywhere else as Windows).</li> <li>registry: read configuration from the registry (default on Windows).</li> <li>none: don't read any configuration.</li>
</ul> 
<dl> 
<dt><b>--conf-file</b>=<i>FILE</i></dt> 
<dd>Use <i>FILE</i> as configuration file (implies file configuration backend).</dd> 
<dt><b>--conf-reload-interval</b>=<i>SECONDS</i></dt> 
<dd>SECONDS is the number of seconds between two configuration reloadings. Default value is 0, which means that configuration is never reloaded. Minimum value is 60. If given value is less than this minimum, it is set to this minimum. If given value is less than 0, it is set to 0.</dd>
</dl> <h3>Execution mode options</h3>
<dl> 
<dt><b>-w</b> <i>LIMIT</i>, <b>--wait</b>=<i>LIMIT</i></dt> 
<dd>Wait a random delay whose value is computed randomly between 0 and LIMIT seconds, before execution. This is useful when execution is triggered from some kind of system scheduling on multiple clients, to spread the server load.</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>Run the agent as a daemon.</dd> 
<dt><b>--no-fork</b></dt> 
<dd>Don't fork in background. <p>This is only useful when running as a daemon.</p> </dd> 
<dt><b>--pidfile</b>[=<i>FILE</i>]</dt> 
<dd>Store pid in <i>FILE</i> or in default PID file. <p>This is only useful when running as a daemon and still not managed with a system service manager like systemd.</p> </dd> 
<dt><b>--tag</b>=<i>TAG</i></dt> 
<dd>Add the given tag to every inventory results.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn the debug mode on. You can use the parameter up to 3 times in a row to increase the verbosity (e.g: <b>--debug --debug</b>). <p>Level 3 turns on the debug mode of some external libraries like Net::SSLeay. These messages will only be be printed on STDERR.</p> </dd> 
<dt><b>--setup</b></dt> 
<dd>Print the agent setup directories and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd>
</dl>
