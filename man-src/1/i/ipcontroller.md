---

title: "ipcontroller(1)"
name: "ipcontroller"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipcontroller/"
description: "ipcontroller – starts an IPython cluster controller"
---

<p>ipcontroller – starts an IPython cluster controller</p> <h2>DESCRIPTION</h2>
<p>Start the IPython controller for parallel computing.</p>
<p>The IPython controller provides a gateway between the IPython engines and clients. The controller needs to be started before the engines and can be configured using command line options or using a cluster directory. Cluster directories contain config, log and security files and are usually located in your ipython directory and named as &quot;profile_name&quot;. See the `profile` and `profile-dir` options for details.</p>
<p>Options <b>-------</b></p>
<p>Arguments that take values are actually convenience aliases to full Configurables, whose aliases are listed on the help line. For more information on full configurables, see '--help-all'.</p>
<p><b>--log-to-file</b></p>
<dl> 
 
<dd>send log output to a file</dd>
</dl>
<p><b>--debug</b></p>
<dl> 
 
<dd>set log level to logging.DEBUG (maximize logging output)</dd>
</dl>
<p><b>--quiet</b></p>
<dl> 
 
<dd>set log level to logging.CRITICAL (minimize logging output)</dd>
</dl>
<p><b>--init</b></p>
<dl> 
<dt>Initialize profile with default config files.</dt> 
<dd>This is equivalent</dd>
<dd>to running `ipython profile create &lt;profile&gt;` prior to startup.</dd></dl>
<p><b>--usethreads</b></p>
<dl> 
 
<dd>Use threads instead of processes for the schedulers</dd>
</dl>
<p><b>--sqlitedb</b></p>
<dl> 
 
<dd>use the SQLiteDB backend</dd>
</dl>
<p><b>--mongodb</b></p>
<dl> 
 
<dd>use the MongoDB backend</dd>
</dl>
<p><b>--dictdb</b></p>
<dl> 
 
<dd>use the in-memory DictDB backend</dd>
</dl>
<p><b>--nodb</b></p>
<dl> 
 
<dd>use dummy DB backend, which doesn't store any information.</dd> 
 
<dd>This is the default as of IPython 0.13.</dd> 
 
<dd>To enable delayed or repeated retrieval of results from the Hub, select one of the true db backends.</dd>
</dl>
<p><b>--reuse</b></p>
<dl> 
 
<dd>reuse existing json connection files</dd>
</dl>
<p><b>--restore</b></p>
<dl> 
<dt>Attempt to restore engines from a JSON file.</dt> 
<dd>For use when resuming a crashed controller</dd>
</dl>
<p><b>--secure</b></p>
<dl> 
 
<dd>Use HMAC digests for authentication of messages. Setting this flag will generate a new UUID to use as the HMAC key.</dd>
</dl>
<p><b>--no-secure</b></p>
<dl> 
 
<dd>Don't authenticate messages.</dd>
</dl>
<p><b>--ssh=</b>&lt;Unicode&gt; (IPControllerApp.ssh_server)</p>
<dl> 
 
<dd>Default: '' ssh url for clients to use when connecting to the Controller processes. It should be of the form: [user@]server[:port]. The Controller's listening addresses must be accessible from the ssh server</dd>
</dl>
<p><b>--enginessh=</b>&lt;Unicode&gt; (IPControllerApp.engine_ssh_server)</p>
<dl> 
 
<dd>Default: '' ssh url for engines to use when connecting to the Controller processes. It should be of the form: [user@]server[:port]. The Controller's listening addresses must be accessible from the ssh server</dd>
</dl>
<p><b>--location=</b>&lt;Unicode&gt; (IPControllerApp.location)</p>
<dl> 
 
<dd>Default: 'pesto' The external IP or domain name of the Controller, used for disambiguating engine and client connections.</dd>
</dl>
<p><b>--url=</b>&lt;Unicode&gt; (HubFactory.url)</p>
<dl> 
 
<dd>Default: '' The 0MQ url used for registration. This sets transport, ip, and port in one variable. For example: url='tcp://127.0.0.1:12345' or url='epgm://*:90210'</dd>
</dl>
<p><b>--ip=</b>&lt;Unicode&gt; (HubFactory.ip)</p>
<dl> 
 
<dd>Default: '' The IP address for registration. This is generally either '127.0.0.1' for loopback only or '*' for all interfaces.</dd>
</dl>
<p><b>--transport=</b>&lt;Unicode&gt; (HubFactory.transport)</p>
<dl> 
 
<dd>Default: 'tcp' The 0MQ transport for communications. This will likely be the default of 'tcp', but other values include 'ipc', 'epgm', 'inproc'.</dd>
</dl>
<p><b>--port=</b>&lt;Int&gt; (HubFactory.regport)</p>
<dl> 
 
<dd>Default: 0 The port on which the Hub listens for registration.</dd>
</dl>
<p><b>--ping=</b>&lt;Int&gt; (HeartMonitor.period)</p>
<dl> 
 
<dd>Default: 3000 The frequency at which the Hub pings the engines for heartbeats (in ms)</dd>
</dl>
<p><b>--scheme=</b>&lt;Enum&gt; (TaskScheduler.scheme_name)</p>
<dl> 
 
<dd>Default: 'leastload' Choices: ('leastload', 'pure', 'lru', 'plainrandom', 'weighted', 'twobin') select the task scheduler scheme [default: Python LRU] Options are: 'pure', 'lru', 'plainrandom', 'weighted', 'twobin','leastload'</dd>
</dl>
<p><b>--hwm=</b>&lt;Int&gt; (TaskScheduler.hwm)</p>
<dl> 
 
<dd>Default: 1 specify the High Water Mark (HWM) for the downstream socket in the Task scheduler. This is the maximum number of allowed outstanding tasks on each engine. The default (1) means that only one task can be outstanding on each engine. Setting TaskScheduler.hwm=0 means there is no limit, and the engines continue to be assigned tasks while they are working, effectively hiding network latency behind computation, but can result in an imbalance of work when submitting many heterogenous tasks all at once. Any positive value greater than one is a compromise between the two.</dd>
</dl>
<p><b>--profile-dir=</b>&lt;Unicode&gt; (ProfileDir.location)</p>
<dl> 
 
<dd>Default: '' Set the profile location directly. This overrides the logic used by the `profile` option.</dd>
</dl>
<p><b>--profile=</b>&lt;Unicode&gt; (BaseIPythonApplication.profile)</p>
<dl> 
 
<dd>Default: 'default' The IPython profile to use.</dd>
</dl>
<p><b>--ipython-dir=</b>&lt;Unicode&gt; (BaseIPythonApplication.ipython_dir)</p>
<dl> 
 
<dd>Default: '' The name of the IPython directory. This directory is used for logging configuration (through profiles), history storage, etc. The default is usually $HOME/.ipython. This option can also be specified through the environment variable IPYTHONDIR.</dd>
</dl>
<p><b>--log-level=</b>&lt;Enum&gt; (Application.log_level)</p>
<dl> 
 
<dd>Default: 30 Choices: (0, 10, 20, 30, 40, 50, 'DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL') Set the log level by value or name.</dd>
</dl>
<p><b>--config=</b>&lt;Unicode&gt; (BaseIPythonApplication.extra_config_file)</p>
<dl> 
 
<dd>Default: '' Path to an extra config file to load. If specified, load this config file in addition to any other IPython config.</dd>
</dl>
<p><b>--work-dir=</b>&lt;Unicode&gt; (BaseParallelApplication.work_dir)</p>
<dl> 
 
<dd>Default: '/home/joe' Set the working dir for the process.</dd>
</dl>
<p><b>--log-to-file=</b>&lt;Bool&gt; (BaseParallelApplication.log_to_file)</p>
<dl> 
 
<dd>Default: False whether to log to a file</dd>
</dl>
<p><b>--clean-logs=</b>&lt;Bool&gt; (BaseParallelApplication.clean_logs)</p>
<dl> 
 
<dd>Default: False whether to cleanup old logfiles before starting</dd>
</dl>
<p><b>--log-url=</b>&lt;Unicode&gt; (BaseParallelApplication.log_url)</p>
<dl> 
 
<dd>Default: '' The ZMQ URL of the iplogger to aggregate logging.</dd>
</dl>
<p><b>--cluster-id=</b>&lt;Unicode&gt; (BaseParallelApplication.cluster_id)</p>
<dl> 
 
<dd>Default: '' String id to add to runtime files, to prevent name collisions when using multiple clusters with a single profile simultaneously. When set, files will be named like: 'ipcontroller-&lt;cluster_id&gt;-engine.json' Since this is text inserted into filenames, typical recommendations apply: Simple character strings are ideal, and spaces are not recommended (but should generally work).</dd>
</dl>
<p><b>--ident=</b>&lt;CUnicode&gt; (Session.session)</p>
<dl> 
 
<dd>Default: '' The UUID identifying this session.</dd>
</dl>
<p><b>--user=</b>&lt;Unicode&gt; (Session.username)</p>
<dl> 
 
<dd>Default: 'joe' Username for the Session. Default is your system username.</dd>
</dl>
<p><b>--keyfile=</b>&lt;Unicode&gt; (Session.keyfile)</p>
<dl> 
 
<dd>Default: '' path to file containing execution key.</dd>
</dl>
<p>To see all available configurables, use <b>--help-all</b>.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>ipcontroller <b>--ip</b>=<i>192.168.0.1</i> <b>--port</b>=<i>1000</i></dt> 
<dd># listen on ip, port for engines</dd> 
<dt>ipcontroller <b>--scheme</b>=<i>pure</i></dt> 
<dd># use the pure zeromq scheduler</dd>
</dl>
