---
title: "Rex::Commands(3)"
name: "rex-commands"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands/"
description: "Rex::Commands – All the basic commands"
---

<p>Rex::Commands – All the basic commands</p> <h2>DESCRIPTION</h2>
<p>This module is the core commands module.</p> <h2>SYNOPSIS</h2>
<pre><code> desc "Task description";
 task "taskname", sub { ... };
 task "taskname", "server1", ..., "server20", sub { ... };
 group "group" =&gt; "server1", "server2", ...;
 user "user";
 password "password";
 environment live =&gt; sub {
   user "root";
   password "foobar";
   pass_auth;
   group frontend =&gt; "www01", "www02";
 };</code></pre><h2>COMMANDLIST</h2>
<ul> <li>Augeas config file management library Rex::Commands::Augeas</li> <li>Cloud Management Rex::Commands::Cloud</li> <li>Cron Management Rex::Commands::Cron</li> <li>Database Commands Rex::Commands::DB</li> <li>SCP Up- and Download Rex::Commands::Upload, Rex::Commands::Download</li> <li>File Manipulation Rex::Commands::File</li> <li>Filesystem Manipulation Rex::Commands::Fs</li> <li>Information Gathering Rex::Commands::Gather</li> <li>Manipulation of /etc/hosts Rex::Commands::Host</li> <li>Get an inventory of your Hardware Rex::Commands::Inventory</li> <li>Manage your iptables rules Rex::Commands::Iptables</li> <li>Kernel Commands Rex::Commands::Kernel</li> <li>LVM Commands Rex::Commands::LVM</li> <li>MD5 checksums Rex::Commands::MD5</li> <li>Network commands Rex::Commands::Network</li> <li>Notify resources to execute Rex::Commands::Notify</li> <li>Package Commands Rex::Commands::Pkg</li> <li>Partition your storage device(s) Rex::Commands::Partition</li> <li>Configure packages (via debconf) Rex::Commands::PkgConf</li> <li>Process Management Rex::Commands::Process</li> <li>Rsync Files Rex::Commands::Rsync</li> <li>Run Remote Commands Rex::Commands::Run</li> <li>Source control via Subversion/Git Rex::Commands::SCM</li> <li>Manage System Services (sysvinit) Rex::Commands::Service</li> <li>Simple TCP/alive checks Rex::Commands::SimpleCheck</li> <li>Sync directories Rex::Commands::Sync</li> <li>Sysctl Commands Rex::Commands::Sysctl</li> <li>Live Tail files Rex::Commands::Tail</li> <li>Upload local file to remote server Rex::Commands::Upload</li> <li>Manage user and group accounts Rex::Commands::User</li> <li>Manage your virtual environments Rex::Commands::Virtualization</li>
</ul> <h2>EXPORTED FUNCTIONS</h2> <h3>no_ssh([$task])</h3>
<p>Disable ssh for all tasks or a specified task.</p>
<p>If you want to disable ssh connection for your complete tasks (for example if you only want to use libVirt) put this in the main section of your Rexfile.</p>

<pre> no_ssh;
</pre>
<p>If you want to disable ssh connection for a given task, put <i>no_ssh</i> in front of the task definition.</p>

<pre> no_ssh task &quot;mytask&quot;, &quot;myserver&quot;, sub {
   say &quot;Do something without a ssh connection&quot;;
 };
</pre> <h3>task($name [, @servers], $funcref)</h3>
<p>This function will create a new task.</p>
<dl> 
<dt>Create a local task (a server independent task)</dt> 
<dd> <pre> task &quot;mytask&quot;, sub {
   say &quot;Do something&quot;;
 };
    </pre> <p>If you call this task with (R)?ex it will run on your local machine. You can explicit run this task on other machines if you specify the <i>-H</i> command line parameter.</p> </dd> 
<dt>Create a server bound task.</dt> 
<dd> <pre> task &quot;mytask&quot;, &quot;server1&quot;, sub {
   say &quot;Do something&quot;;
 };
    </pre> <p>You can also specify more than one server.</p>  <pre> task &quot;mytask&quot;, &quot;server1&quot;, &quot;server2&quot;, &quot;server3&quot;, sub {
   say &quot;Do something&quot;;
 };
    </pre> <p>Or you can use some expressions to define more than one server.</p>  <pre> task &quot;mytask&quot;, &quot;server[1..3]&quot;, sub {
   say &quot;Do something&quot;;
 };
    </pre> <p>If you want, you can overwrite the servers with the <i>-H</i> command line parameter.</p> </dd> 
<dt>Create a group bound task.</dt> 
<dd>You can define server groups with the <i>group</i> function.  <pre> group &quot;allserver&quot; =&gt; &quot;server[1..3]&quot;, &quot;workstation[1..10]&quot;;
 task &quot;mytask&quot;, group =&gt; &quot;allserver&quot;, sub {
   say &quot;Do something&quot;;
 };
    </pre> </dd>
</dl> <h3>desc($description)</h3>
<p>Set the description of the task, batch, or environment following it.</p>

<pre> desc 'This is the description of the following task';
 task 'mytask', sub {
   say 'Do something';
 };
 desc 'This is the description of the following batch';
 batch mybatch =&gt; 'task1', 'task2', 'task3';
 desc 'This is the description of the following environment';
 environment production =&gt; sub {
   ...
 };
</pre> <h3>group($name, @servers)</h3>
<p>With this function you can group servers, so that you don't need to write too much ;-)</p>

<pre> group &quot;servergroup&quot;, &quot;www1&quot;, &quot;www2&quot;, &quot;www3&quot;, &quot;memcache01&quot;, &quot;memcache02&quot;, &quot;memcache03&quot;;
</pre>
<p>Or with the expression syntax:</p>

<pre> group &quot;servergroup&quot;, &quot;www[1..3]&quot;, &quot;memcache[01..03]&quot;;
</pre>
<p>If the &quot;use_server_auth&quot; feature flag is enabled, you can also specify server options after a server name with a hash reference:</p>

<pre> use Rex -feature =&gt; ['use_server_auth'];
 group &quot;servergroup&quot;, &quot;www1&quot; =&gt; { user =&gt; &quot;other&quot; }, &quot;www2&quot;;
</pre>
<p>These expressions are allowed:</p>
<ul> <li>\d+..\d+ (range) <p>The first number is the start and the second number is the end for numbering the servers.</p>  <pre> group &quot;name&quot;, &quot;www[1..3]&quot;; # www1, www2, www3
    </pre> </li> <li>\d+..\d+/\d+ (range with step) <p>Just like the range notation, but with an additional &quot;step&quot; defined. If step is omitted, it defaults to 1 (i.e. it behaves like a simple range expression).</p>  <pre> group &quot;name&quot;, &quot;www[1..5/2]&quot;;      # www1, www3, www5
 group &quot;name&quot;, &quot;www[111..133/11]&quot;; # www111, www122, www133
    </pre> </li> <li>\d+,\d+,\d+ (list) <p>With this variant you can define fixed values.</p>  <pre> group &quot;name&quot;, &quot;www[1,3,7,01]&quot;; # www1, www3, www7, www01
    </pre> </li> <li>Mixed list, range and range with step <p>You can mix the three variants above</p>  <pre> www[1..3,5,9..21/3]; # www1, www2, www3, www5, www9, www12, www15, www18, www21
    </pre> </li>
</ul> <h3>batch($name, @tasks)</h3>
<p>With the batch function you can call tasks in a batch.</p>

<pre> batch &quot;name&quot;, &quot;task1&quot;, &quot;task2&quot;, &quot;task3&quot;;
</pre>
<p>And call it with the <i>-b</i> console parameter. <i>rex -b name</i></p> <h3>user($user)</h3>
<p>Set the user for the ssh connection.</p> <h3>password($password)</h3>
<p>Set the password for the ssh connection (or for the private key file).</p> <h3>auth(for =&gt; $entity, %data)</h3>
<p>With this command you can set or modify authentication parameters for tasks and groups. (Please note this is different than setting authentication details for the members of a host group. If you are looking for that, please check out the group &lt;https://metacpan.org/pod/Rex::Commands#group&gt; command.)</p>
<p>If you want to set special login information for a group you have to enable at least the 0.31 feature flag, and ensure the &quot;group&quot; is declared before the &quot;auth&quot; command.</p>
<p>Command line options to set locality or authentication details are still taking precedence, and may override these settings.</p>

<pre> # auth for groups
 use Rex -feature =&gt; ['0.31']; # activate setting auth for a group
 group frontends =&gt; &quot;web[01..10]&quot;;
 group backends =&gt; &quot;be[01..05]&quot;;
 auth for =&gt; &quot;frontends&quot; =&gt;
            user =&gt; &quot;root&quot;,
            password =&gt; &quot;foobar&quot;;
 auth for =&gt; &quot;backends&quot; =&gt;
            user =&gt; &quot;admin&quot;,
            private_key =&gt; &quot;/path/to/id_rsa&quot;,
            public_key =&gt; &quot;/path/to/id_rsa.pub&quot;,
            sudo =&gt; TRUE;
 # auth for tasks
 task &quot;prepare&quot;, group =&gt; [&quot;frontends&quot;, &quot;backends&quot;], sub {
   # do something
 };
 auth for =&gt; &quot;prepare&quot; =&gt;
            user =&gt; &quot;root&quot;;
 # auth for multiple tasks with regular expression
 task &quot;step_1&quot;, sub {
  # do something
 };
 task &quot;step_2&quot;, sub {
  # do something
 };
 auth for =&gt; qr/step/ =&gt;
   user     =&gt; $user,
   password =&gt; $password;
 # fallback auth
 auth fallback =&gt; {
   user        =&gt; &quot;fallback_user1&quot;,
   password    =&gt; &quot;fallback_pw1&quot;,
   public_key  =&gt; &quot;&quot;,
   private_key =&gt; &quot;&quot;,
 }, {
   user        =&gt; &quot;fallback_user2&quot;,
   password    =&gt; &quot;fallback_pw2&quot;,
   public_key  =&gt; &quot;keys/public.key&quot;,
   private_key =&gt; &quot;keys/private.key&quot;,
   sudo        =&gt; TRUE,
 };
</pre> <h3>port($port)</h3>
<p>Set the port where the ssh server is listening.</p> <h3>sudo_password($password)</h3>
<p>Set the password for the sudo command.</p> <h3>timeout($seconds)</h3>
<p>Set the timeout for the ssh connection and other network related stuff.</p> <h3>max_connect_retries($count)</h3>
<p>Set the maximum number of connection retries.</p> <h3>get_random($count, @chars)</h3>
<p>Returns a random string of $count characters on the basis of @chars.</p>

<pre> my $rnd = get_random(8, 'a' .. 'z');
</pre> <h3>do_task($task)</h3>
<p>Call $task from another task. It will establish a new connection to the server defined in $task and then execute $task there.</p>

<pre> task &quot;task1&quot;, &quot;server1&quot;, sub {
   say &quot;Running on server1&quot;;
   do_task &quot;task2&quot;;
 };
 task &quot;task2&quot;, &quot;server2&quot;, sub {
   say &quot;Running on server2&quot;;
 };
</pre>
<p>You may also use an arrayRef for $task if you want to call multiple tasks.</p>

<pre> do_task [ qw/task1 task2 task3/ ];
</pre> <h3>run_task($task_name, %option)</h3>
<p>Run a task on a given host.</p>

<pre> my $return = run_task &quot;taskname&quot;, on =&gt; &quot;192.168.3.56&quot;;
</pre>
<p>Do something on server5 if memory is less than 100 MB free on server3.</p>

<pre> task &quot;prepare&quot;, &quot;server5&quot;, sub {
   my $free_mem = run_task &quot;get_free_mem&quot;, on =&gt; &quot;server3&quot;;
   if($free_mem &lt; 100) {
     say &quot;Less than 100 MB free mem on server3&quot;;
     # create a new server instance on server5 to unload server3
   }
 };
 task &quot;get_free_mem&quot;, sub {
    return memory-&gt;{free};
 };
</pre>
<p>If called without a hostname the task is run localy.</p>

<pre> # this task will run on server5
 task &quot;prepare&quot;, &quot;server5&quot;, sub {
   # this will call task check_something. but this task will run on localhost.
   my $check = run_task &quot;check_something&quot;;
 }
 task &quot;check_something&quot;, &quot;server4&quot;, sub {
   return &quot;foo&quot;;
 };
</pre>
<p>If you want to add custom parameters for the task you can do it this way.</p>

<pre> task &quot;prepare&quot;, &quot;server5&quot;, sub {
  run_task &quot;check_something&quot;, on =&gt; &quot;foo&quot;, params =&gt; { param1 =&gt; &quot;value1&quot;, param2 =&gt; &quot;value2&quot; };
 };
</pre> <h3>run_batch($batch_name, %option)</h3>
<p>Run a batch on a given host.</p>

<pre> my @return = run_batch &quot;batchname&quot;, on =&gt; &quot;192.168.3.56&quot;;
</pre>
<p>It calls internally run_task, and passes it any option given.</p> <h3>public_key($key)</h3>
<p>Set the public key.</p> <h3>private_key($key)</h3>
<p>Set the private key.</p> <h3>pass_auth</h3>
<p>If you want to use password authentication, then you need to call <i>pass_auth</i>.</p>

<pre> user &quot;root&quot;;
 password &quot;root&quot;;
 pass_auth;
</pre> <h3>key_auth</h3>
<p>If you want to use pubkey authentication, then you need to call <i>key_auth</i>.</p>

<pre> user &quot;bob&quot;;
 private_key &quot;/home/bob/.ssh/id_rsa&quot;; # passphrase-less key
 public_key &quot;/home/bob/.ssh/id_rsa.pub&quot;;
 key_auth;
</pre> <h3>krb5_auth</h3>
<p>If you want to use kerberos authentication, then you need to call <i>krb5_auth</i>. This authentication mechanism is only available if you use Net::OpenSSH.</p>

<pre> set connection =&gt; &quot;OpenSSH&quot;;
 user &quot;root&quot;;
 krb5_auth;
</pre> <h3>parallelism($count)</h3>
<p>Will execute the tasks in parallel on the given servers. $count is the thread count to be used:</p>

<pre> parallelism '2'; # set parallelism to 2
</pre>
<p>Alternatively, the following notation can be used to set thread count more dynamically:</p>

<pre> parallelism 'max';     # set parallelism to the number of servers a task is asked to run on
 parallelism 'max/3';   # set parallelism to 1/3 of the number of servers
 parallelism 'max 10%'; # set parallelism to 10% of the number of servers
</pre>
<p>If an unrecognized value is passed, or the calculated thread count would be less than 1, Rex falls back to use a single thread.</p> <h3>proxy_command($cmd)</h3>
<p>Set a proxy command to use for the connection. This is only possible with OpenSSH connection method.</p>

<pre> set connection =&gt; &quot;OpenSSH&quot;;
 proxy_command &quot;ssh user@jumphost nc %h %p 2&gt;/dev/null&quot;;
</pre> <h3>set_distributor($distributor)</h3>
<p>This sets the task distribution module. Default is &quot;Base&quot;.</p>
<p>Possible values are: Base, Gearman, Parallel_ForkManager</p> <h3>template_function(sub { ... })</h3>
<p>This function sets the template processing function. So it is possible to change the template engine. For example to Template::Toolkit.</p> <h3>logging</h3>
<p>With this function you can define the logging behaviour of (R)?ex.</p>
<dl> 
<dt>Logging to a file</dt> 
<dd> <pre> logging to_file =&gt; &quot;rex.log&quot;;
    </pre> </dd> 
<dt>Logging to syslog</dt> 
<dd> <pre> logging to_syslog =&gt; $facility;
    </pre> </dd>
</dl> <h3>needs($package [, @tasks])</h3>
<p>With <i>needs</i> you can define dependencies between tasks. The &quot;needed&quot; tasks will be called with the same server configuration as the calling task.</p>
<p><i>needs</i> will not execute before, around and after hooks.</p>
<dl> 
<dt>Depend on all tasks in a given package.</dt> 
<dd>Depend on all tasks in the package MyPkg. All tasks will be called with the server <i>server1</i>.  <pre> task &quot;mytask&quot;, &quot;server1&quot;, sub {
   needs MyPkg;
 };
    </pre> </dd> 
<dt>Depend on a single task in a given package.</dt> 
<dd>Depend on the <i>uname</i> task in the package MyPkg. The <i>uname</i> task will be called with the server <i>server1</i>.  <pre> task &quot;mytask&quot;, &quot;server1&quot;, sub {
   needs MyPkg &quot;uname&quot;;
 };
    </pre> </dd> 
<dt>To call tasks defined in the Rexfile from within a module</dt> 
<dd> <pre> task &quot;mytask&quot;, &quot;server1&quot;, sub {
   needs main &quot;uname&quot;;
 };
    </pre> </dd>
</dl> <h3>include Module::Name</h3>
<p>Include a module without registering its tasks.</p>

<pre>  include qw/
    Module::One
    Module::Two
  /;
</pre> <h3>environment($name =&gt; $code)</h3>
<p>Define an environment. With environments one can use the same task for different hosts. For example if you want to use the same task on your integration-, test- and production servers.</p>

<pre> # define default user/password
 user &quot;root&quot;;
 password &quot;foobar&quot;;
 pass_auth;
 # define default frontend group containing only testwww01.
 group frontend =&gt; &quot;testwww01&quot;;
 # define live environment, with different user/password
 # and a frontend server group containing www01, www02 and www03.
 environment live =&gt; sub {
   user &quot;root&quot;;
   password &quot;livefoo&quot;;
   pass_auth;
   group frontend =&gt; &quot;www01&quot;, &quot;www02&quot;, &quot;www03&quot;;
 };
 # define stage environment with default user and password. but with
 # a own frontend group containing only stagewww01.
 environment stage =&gt; sub {
   group frontend =&gt; &quot;stagewww01&quot;;
 };
 task &quot;prepare&quot;, group =&gt; &quot;frontend&quot;, sub {
    say run &quot;hostname&quot;;
 };
</pre>
<p>Calling this task <i>rex prepare</i> will execute on testwww01. Calling this task with <i>rex -E live prepare</i> will execute on www01, www02, www03. Calling this task <i>rex -E stage prepare</i> will execute on stagewww01.</p>
<p>You can call the function within a task to get the current environment.</p>

<pre> task &quot;prepare&quot;, group =&gt; &quot;frontend&quot;, sub {
   if(environment() eq &quot;dev&quot;) {
     say &quot;i'm in the dev environment&quot;;
   }
 };
</pre>
<p>If no <i>-E</i> option is passed on the command line, the default environment (named 'default') will be used.</p> <h3>LOCAL(&amp;)</h3>
<p>With the LOCAL function you can do local commands within a task that is defined to work on remote servers.</p>

<pre> task &quot;mytask&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
    # this will call 'uptime' on the servers 'server1' and 'server2'
    say run &quot;uptime&quot;;
    # this will call 'uptime' on the local machine.
    LOCAL {
      say run &quot;uptime&quot;;
    };
 };
</pre> <h3>path(@path)</h3>
<p>Set the execution path for all commands.</p>

<pre> path &quot;/bin&quot;, &quot;/sbin&quot;, &quot;/usr/bin&quot;, &quot;/usr/sbin&quot;, &quot;/usr/pkg/bin&quot;, &quot;/usr/pkg/sbin&quot;;
</pre>
<p>It's a convenience wrapper for the set_path configuration option.</p> <h3>set($key, $value)</h3>
<p>Set a configuration parameter. These variables can be used in templates as well.</p>

<pre> set database =&gt; &quot;db01&quot;;
 task &quot;prepare&quot;, sub {
   my $db = get &quot;database&quot;;
 };
</pre>
<p>Or in a template</p>

<pre> DB: &lt;%= $::database %&gt;
</pre>
<p>The following list of configuration parameters are Rex specific:</p> <h3>get($key, $value)</h3>
<p>Get a configuration parameter.</p>

<pre> set database =&gt; &quot;db01&quot;;
 task &quot;prepare&quot;, sub {
   my $db = get &quot;database&quot;;
 };
</pre>
<p>Or in a template</p>

<pre> DB: &lt;%= $::database %&gt;
</pre> <h3>before($task =&gt; sub {})</h3>
<p>Run code before executing the specified task.</p>
<p>The task name is a regular expression to find all tasks with a matching name. The special task name 'ALL' can also be used to run code before all tasks.</p>
<p>If called repeatedly, each sub will be appended to a list of 'before' functions.</p>
<p>In this hook you can overwrite the server to which the task will connect to. The second argument is a reference to the server object that will be used for the connection.</p>
<p>Please note, this must come after the definition of the specified task.</p>

<pre> before mytask =&gt; sub {
  my ($server, $server_ref, $cli_args) = @_;
  run &quot;vzctl start vm$server&quot;;
 };
</pre> <h3>after($task =&gt; sub {})</h3>
<p>Run code after executing the specified task.</p>
<p>The task name is a regular expression to find all tasks with a matching name. The special task name 'ALL' can be used to run code after all tasks.</p>
<p>If called repeatedly, each sub will be appended to a list of 'after' functions.</p>
<p>Please note, this must come after the definition of the specified task.</p>

<pre> after mytask =&gt; sub {
  my ($server, $failed, $cli_args) = @_;
  if($failed) { say &quot;Connection to $server failed.&quot;; }
  run &quot;vzctl stop vm$server&quot;;
 };
</pre> <h3>around($task =&gt; sub {})</h3>
<p>Run code around the specified task (that is both before and after executing it).</p>
<p>The task name is a regular expression to find all tasks with a matching name. The special task name 'ALL' can be used to run code around all tasks.</p>
<p>If called repeatedly, each sub will be appended to a list of 'around' functions.</p>
<p>In this hook you can overwrite the server to which the task will connect to. The second argument is a reference to the server object that will be used for the connection.</p>
<p>Please note, this must come after the definition of the specified task.</p>

<pre> around mytask =&gt; sub {
  my ($server, $server_ref, $cli_args, $position) = @_;
  unless($position) {
    say &quot;Before Task\n&quot;;
  }
  else {
    say &quot;After Task\n&quot;;
  }
 };
</pre> <h3>before_task_start($task =&gt; sub {})</h3>
<p>Run code before executing the specified task. This gets executed only once for a task.</p>
<p>The task name is a regular expression to find all tasks with a matching name. The special task name 'ALL' can be used to run code before all tasks.</p>
<p>If called repeatedly, each sub will be appended to a list of 'before_task_start' functions.</p>
<p>Please note, this must come after the definition of the specified task.</p>

<pre> before_task_start mytask =&gt; sub {
   # do some things
 };
</pre> <h3>after_task_finished($task =&gt; sub {})</h3>
<p>Run code after the task is finished (and after the ssh connection is terminated). This gets executed only once for a task.</p>
<p>The task name is a regular expression to find all tasks with a matching name. The special task name 'ALL' can be used to run code after all tasks.</p>
<p>If called repeatedly, each sub will be appended to a list of 'after_task_finished' functions.</p>
<p>Please note, this must come after the definition of the specified task.</p>

<pre> after_task_finished mytask =&gt; sub {
   # do some things
 };
</pre> <h3>logformat($format)</h3>
<p>You can define the logging format with the following parameters.</p>
<p>%D - Appends the current date yyyy-mm-dd HH:mm:ss</p>
<p>%h - The target host</p>
<p>%p - The pid of the running process</p>
<p>%l - Loglevel (INFO or DEBUG)</p>
<p>%s - The Logstring</p>
<p>Default is: [%D] %l - %s</p> <h3>connection</h3>
<p>This function returns the current connection object.</p>

<pre> task &quot;foo&quot;, group =&gt; &quot;baz&quot;, sub {
   say &quot;Current Server: &quot; . connection-&gt;server;
 };
</pre> <h3>cache</h3>
<p>This function returns the current cache object.</p> <h3>profiler</h3>
<p>Returns the profiler object for the current connection.</p> <h3>report($switch, $type)</h3>
<p>This function will initialize the reporting.</p>

<pre> report -on =&gt; &quot;YAML&quot;;
</pre> <h3>source_global_profile(0|1)</h3>
<p>If this option is set, every <b>run()</b> command will first source /etc/profile before getting executed.</p> <h3>last_command_output</h3>
<p>This function returns the output of the last &quot;run&quot; command.</p>
<p>On a debian system this example will return the output of <i>apt-get install foobar</i>.</p>

<pre> task &quot;mytask&quot;, &quot;myserver&quot;, sub {
   install &quot;foobar&quot;;
   say last_command_output();
 };
</pre> <h3>case($compare, $option)</h3>
<p>This is a function to compare a string with some given options.</p>

<pre> task &quot;mytask&quot;, &quot;myserver&quot;, sub {
   my $ntp_service = case operating_system, {
                 Debian  =&gt; &quot;ntp&quot;,
                 default =&gt; &quot;ntpd&quot;,
               };
   my $ntp_service = case operating_system, {
                 qr{debian}i =&gt; &quot;ntp&quot;,
                 default    =&gt; &quot;ntpd&quot;,
               };
   my $ntp_service = case operating_system, {
                 qr{debian}i =&gt; &quot;ntp&quot;,
                 default    =&gt; sub { return &quot;foo&quot;; },
               };
 };
</pre> <h3>set_executor_for($type, $executor)</h3>
<p>Set the executor for a special type. This is primary used for the upload_and_run helper function.</p>

<pre> set_executor_for perl =&gt; &quot;/opt/local/bin/perl&quot;;
</pre> <h3>tmp_dir($tmp_dir)</h3>
<p>Set the tmp directory on the remote host to store temporary files.</p> <h3>inspect($varRef)</h3>
<p>This function dumps the contents of a variable to STDOUT.</p>

<pre> task &quot;mytask&quot;, &quot;myserver&quot;, sub {
   my $myvar = {
     name =&gt; &quot;foo&quot;,
     sys  =&gt; &quot;bar&quot;,
   };
   inspect $myvar;
 };
</pre> <h3>sayformat($format)</h3>
<p>You can define the format of the <b>say()</b> function.</p>
<p>%D - The current date yyyy-mm-dd HH:mm:ss</p>
<p>%h - The target host</p>
<p>%p - The pid of the running process</p>
<p>%s - The Logstring</p>
<p>You can also define the following values:</p>
<p>default - the default behaviour.</p>
<p>asis - will print every single parameter in its own line. This is useful if you want to print the output of a command.</p>
