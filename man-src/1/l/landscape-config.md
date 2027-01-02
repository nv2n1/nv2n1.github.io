---
title: "landscape-config(1)"
name: "landscape-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-landscape-config/"
description: "landscape-config – configure the Landscape management client"
---

<p><b>landscape-config </b>- configure the Landscape management client <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>landscape-config [options]</code></pre><h2>DESCRIPTION</h2>
<p>Before using the landscape-client it must be configured with account and computer information that is transmitted to the Landscape server when the client connects. The registration can be performed with or without user interaction.</p>
<p>Running the <b>landscape-config</b> program without arguments will start the program, prompting you for the necessary information to run the client. Optionally you can provide command-line arguments (detailed below) to specify default responses.</p>
<p>You will be told if the registration was successful or if an error occurred. When registration is successful Landscape is configured and running on your system. Errors can occur if you provide incorrect registration details or if there are network issues. In the latter case, the client will keep trying to complete the registration in the background.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--version</b></b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b><b>-c</b> FILE, <b>--config</b>=FILE</b></dt> 
<dd>Use config from this file (any command line <i>options</i> override settings from the file) (default: '/etc/landscape/client.conf').</dd> 
<dt><b><b>-d</b> PATH, <b>--data-path</b>=PATH</b></dt> 
<dd>The directory to store data files in (default: '/var/lib/landscape/client').</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Do not log to the standard output.</dd> 
<dt><b><b>-l</b> FILE, <b>--log-dir</b>=FILE</b></dt> 
<dd>The directory to write log files to (default: '/var/log/landscape').</dd> 
<dt><b><b>--log-level</b>=LOG_LEVEL</b></dt> 
<dd>One of 'debug', 'info', 'warning', 'error' or 'critical' (default: 'info').</dd> 
<dt><b><b>--ignore-sigint</b></b></dt> 
<dd>Ignore interrupt signals.</dd> 
<dt><b><b>--ignore-sigusr1</b></b></dt> 
<dd>Ignore SIGUSR1 signal to rotate logs.</dd> 
<dt><b><b>-a</b> NAME, <b>--account-name</b>=NAME</b></dt> 
<dd>The account this computer belongs to.</dd> 
<dt><b><b>-p</b> KEY, <b>--registration-key</b>=KEY</b></dt> 
<dd>The account-wide key used for registering clients.</dd> 
<dt><b><b>-t</b> TITLE, <b>--computer-title</b>=TITLE</b></dt> 
<dd>The title of this computer.</dd> 
<dt><b><b>-u</b> URL, <b>--url</b>=URL</b></dt> 
<dd>The server URL to connect to (default: 'https://landscape.canonical.com/message-system').</dd> 
<dt><b><b>-k</b> SSL_PUBLIC_KEY, <b>--ssl-public-key</b>=SSL_PUBLIC_KEY</b></dt> 
<dd>The public SSL key is a CA Certificate to verify the server. Only used if the given server URL is https.</dd> 
<dt><b><b>--exchange-interval</b>=INTERVAL</b></dt> 
<dd>The number of seconds between server exchanges (default: 900).</dd> 
<dt><b><b>--urgent-exchange-interval</b>=INTERVAL</b></dt> 
<dd>The number of seconds between urgent server exchanges (default: 60).</dd> 
<dt><b><b>--ping-interval</b>=INTERVAL</b></dt> 
<dd>The number of seconds between pings (default: 30).</dd> 
<dt><b><b>--ping-url</b>=PING_URL</b></dt> 
<dd>The URL to perform lightweight exchange initiation with (default: 'http://landscape.canonical.com/ping').</dd> 
<dt><b><b>--package-monitor-interval</b>=PACKAGE_MONITOR_INTERVAL</b></dt> 
<dd>The interval between package monitor runs (default: 1800).</dd> 
<dt><b><b>--snap-monitor-interval</b>=SNAP_MONITOR_INTERVAL</b></dt> 
<dd>The interval between snap monitor runs (default: 1800).</dd> 
<dt><b><b>--apt-update-interval</b>=APT_UPDATE_INTERVAL</b></dt> 
<dd>The interval between apt update runs (default: 21600).</dd> 
<dt><b><b>--flush-interval</b></b></dt> 
<dd>The number of seconds between flushes to disk for persisent data.</dd> 
<dt><b><b>--stagger-launch</b>=STAGGER_RATIO</b></dt> 
<dd>Ratio, between 0 and 1, by which to stagger various tasks of landscape.</dd> 
<dt><b><b>--http-proxy</b>=URL</b></dt> 
<dd>The URL of the HTTP proxy, if one is needed.</dd> 
<dt><b><b>--https-proxy</b>=URL</b></dt> 
<dd>The URL of the HTTPS proxy, if one is needed.</dd> 
<dt><b><b>--access-group</b></b></dt> 
<dd>Suggested access group for this computer.</dd> 
<dt><b><b>--tags</b>=TAGS</b></dt> 
<dd>Comma separated list of tag names to be sent to the server.</dd> 
<dt><b><b>--import</b>=FILENAME_OR_URL</b></dt> 
<dd>Filename or URL to import configuration from. Imported <i>options</i> behave as if they were passed in the command line, with precedence being given to real command line <i>options</i>.</dd> 
<dt><b><b>--script-users</b>=USERS</b></dt> 
<dd>A comma-separated list of users to allow scripts to run. To allow scripts to be run by any user, enter: ALL.</dd> 
<dt><b><b>--script-tempdir</b>=SCRIPT_TEMPDIR</b></dt> 
<dd>The working directory to use for script executions. Must have read, write, and exec privileges for any script users</dd> 
<dt><b><b>--include-manager-plugins</b>=PLUGINS</b></dt> 
<dd>A comma-separated list of manager plugins to load explicitly.</dd> 
<dt><b><b>--manage-sources-list-d</b> [MANAGE_SOURCES_LIST_D]</b></dt> 
<dd>Repository profiles manage the files in ’etc/apt/sources.list.d'. (default: true)</dd> 
<dt><b><b>-n</b>, <b>--no-start</b></b></dt> 
<dd>Don't start the client automatically.</dd> 
<dt><b><b>--ok-no-register</b></b></dt> 
<dd>Return exit code 0 instead of 2 if the client can't be registered.</dd> 
<dt><b><b>--silent</b></b></dt> 
<dd>Run without manual interaction.</dd> 
<dt><b><b>--disable</b></b></dt> 
<dd>Stop running clients and disable start at boot.</dd> 
<dt><b><b>--init</b></b></dt> 
<dd>Set up the client directories structure and exit.</dd> 
<dt><b><b>--is-registered</b></b></dt> 
<dd>(Deprecated) Same as <b>--registration-sent</b>. Use <b>--registration-sent</b> instead. This option will be removed in the 26.04 release. Exit with code 0 (success) if client has sent registration request else returns 5. Display registration sent info. (NOTE: use <b>--actively-registered</b> to detect if registration has been accepted server-side)</dd> 
<dt><b><b>--registration-sent</b></b></dt> 
<dd>Exit with code 0 (success) if client has sent registration request else returns 5. Display registration sent info. (NOTE: use <b>--actively-registered</b> to detect if registration has been accepted server-side)</dd> 
<dt><b><b>--actively-registered</b></b></dt> 
<dd>Exit with code 0 (success) if client is registered else returns 5. Display registration info.</dd> 
<dt><b><b>--show</b></b></dt> 
<dd>Output all configuration data as plain text and exit.</dd> 
<dt><b><b>--show-json</b></b></dt> 
<dd>Output all configuration data as JSON and exit.</dd>
</dl> <h2>CLOUD</h2>
<p>Landscape has some cloud features that become available when the EC2 or UEC machine instance was started using Landscape and the AMI is one of the official ones provided in the Web user interface. We call these instances &quot;Landscape enabled&quot;, because they contain a pre-configured landscape-client installed in them which will register the running instance automatically with Landscape as soon as it starts up.</p>
<p>You can deploy your own AMI, but if you wish the instance to become &quot;Landscape managed&quot; you need to take a few steps:</p>
<ul> <li>make sure the cloud is created in Landscape</li> <li>add &quot;CLOUD=1&quot; to /etc/default/landscape-client</li> <li>make sure the client is configured to start at boot (i.e., the /etc/default/landscape-client has the line &quot;RUN=1&quot;)</li>
</ul>
<p>There is no need to further configure the /etc/landscape/client.conf file with details such as account or key, because when in cloud mode this is all discovered by the client itself.</p>
<p>You can avoid this all if you just re-bundle the AMIs we provide. landscape-client is already configured and prepared for the cloud in them.</p> <h2>EXAMPLES</h2>
<p>Register a machine for the first time, or reconfigure an already registered machine, interactively. Command line parameters suppress interaction for provided values.</p>

<pre>  landscape-config
</pre><p>Register a machine for the first time, or reconfigure an already registered machine, without requiring user interaction. The client will be configured to start on boot automatically:</p>
<pre>  landscape-config --silent -a account-name -p secret -t `hostname`
</pre><p>Register a machine with the script execution plugin enabled, without requiring user interaction:</p>
<pre>  landscape-config --silent -a account-name -p secret -t `hostname` --script-users nobody,landscape,root
</pre><p>Register a machine with some tags:</p>
<pre>  landscape-config --silent -a account-name -p secret -t `hostname` --tags=server,www
</pre><p>To disable a client, stopping current instances and disabling start at bootup:</p>
<pre>  landscape-config --disable
</pre> <h2>SEE ALSO</h2>
<p>landscape-client (1)</p> <h2>AUTHOR</h2>
<p>Landscape Development Team &lt;landscape-team@canonical.com&gt;</p>
