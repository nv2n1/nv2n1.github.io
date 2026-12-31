---

title: "ipengine(1)"
name: "ipengine"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipengine/"
description: "ipengine – start an IPython cluster engine"
---

<p>ipengine – start an IPython cluster engine</p> <h2>DESCRIPTION</h2>
<p>Start an IPython engine for parallel computing.</p>
<p>IPython engines run in parallel and perform computations on behalf of a client and controller. A controller needs to be started before the engines. The engine can be configured using command line options or using a cluster directory. Cluster directories contain config, log and security files and are usually located in your ipython directory and named as &quot;profile_name&quot;. See the `profile` and `profile-dir` options for details.</p>
<p>Options <b>-------</b></p>
<p>Arguments that take values are actually convenience aliases to full Configurables, whose aliases are listed on the help line. For more information on full configurables, see '--help-all'.</p>
<p><b>--mpi</b></p>
<dl> 
 
<dd>enable MPI integration</dd>
</dl>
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
<p><b>--secure</b></p>
<dl> 
 
<dd>Use HMAC digests for authentication of messages. Setting this flag will generate a new UUID to use as the HMAC key.</dd>
</dl>
<p><b>--no-secure</b></p>
<dl> 
 
<dd>Don't authenticate messages.</dd>
</dl>
<p><b>--file=</b>&lt;Unicode&gt; (IPEngineApp.url_file)</p>
<dl> 
 
<dd>Default: '' The full location of the file containing the connection information for the controller. If this is not given, the file must be in the security directory of the cluster directory. This location is resolved using the `profile` or `profile_dir` options.</dd>
</dl>
<p><b>-c</b> &lt;Unicode&gt; (IPEngineApp.startup_command)</p>
<dl> 
 
<dd>Default: '' specify a command to be run at startup</dd>
</dl>
<p><b>-s</b> &lt;Unicode&gt; (IPEngineApp.startup_script)</p>
<dl> 
 
<dd>Default: '' specify a script to be run at startup</dd>
</dl>
<p><b>--url=</b>&lt;Unicode&gt; (EngineFactory.url)</p>
<dl> 
 
<dd>Default: '' The 0MQ url used for registration. This sets transport, ip, and port in one variable. For example: url='tcp://127.0.0.1:12345' or url='epgm://*:90210'</dd>
</dl>
<p><b>--ssh=</b>&lt;Unicode&gt; (EngineFactory.sshserver)</p>
<dl> 
 
<dd>Default: '' The SSH server to use for tunneling connections to the Controller.</dd>
</dl>
<p><b>--sshkey=</b>&lt;Unicode&gt; (EngineFactory.sshkey)</p>
<dl> 
 
<dd>Default: '' The SSH private key file to use when tunneling connections to the Controller.</dd>
</dl>
<p><b>--ip=</b>&lt;Unicode&gt; (EngineFactory.ip)</p>
<dl> 
 
<dd>Default: '' The IP address for registration. This is generally either '127.0.0.1' for loopback only or '*' for all interfaces.</dd>
</dl>
<p><b>--transport=</b>&lt;Unicode&gt; (EngineFactory.transport)</p>
<dl> 
 
<dd>Default: 'tcp' The 0MQ transport for communications. This will likely be the default of 'tcp', but other values include 'ipc', 'epgm', 'inproc'.</dd>
</dl>
<p><b>--port=</b>&lt;Int&gt; (EngineFactory.regport)</p>
<dl> 
 
<dd>Default: 0 The port on which the Hub listens for registration.</dd>
</dl>
<p><b>--location=</b>&lt;Unicode&gt; (EngineFactory.location)</p>
<dl> 
 
<dd>Default: '' The location (an IP address) of the controller. This is used for disambiguating URLs, to determine whether loopback should be used to connect or the public address.</dd>
</dl>
<p><b>--timeout=</b>&lt;Float&gt; (EngineFactory.timeout)</p>
<dl> 
 
<dd>Default: 5.0 The time (in seconds) to wait for the Controller to respond to registration requests before giving up.</dd>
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
<dt>ipengine <b>--ip</b>=<i>192.168.0.1</i> <b>--port</b>=<i>1000</i></dt> 
<dd># connect to hub at ip and port</dd> 
<dt>ipengine <b>--log-to-file</b> <b>--log-level</b>=<i>DEBUG</i></dt> 
<dd># log to a file with DEBUG verbosity</dd>
</dl>
