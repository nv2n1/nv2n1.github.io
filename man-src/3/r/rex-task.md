---
title: "Rex::Task(3)"
name: "rex-task"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-task/"
description: "Rex::Task – The Task Object"
---

<p>Rex::Task – The Task Object</p> <h2>DESCRIPTION</h2>
<p>The Task Object. Typically you only need this class if you want to manipulate tasks after their initial creation.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Task;
 # create a new task
 my $task = Rex::Task-&gt;new( name =&gt; 'testtask' );
 $task-&gt;set_server('remoteserver');
 $task-&gt;set_code( sub { say 'Hello'; } );
 $task-&gt;modify( 'no_ssh', 1 );
 # retrieve an existing task
 use Rex::TaskList;
 my $existing_task = Rex::TaskList-&gt;create-&gt;get_task('my_task');</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>This is the constructor.</p>

<pre> $task = Rex::Task-&gt;new(
   func =&gt; sub { some_code_here },
   server =&gt; [ @server ],
   desc =&gt; $description,
   no_ssh =&gt; $no_ssh,
   hidden =&gt; $hidden,
   auth =&gt; {
     user      =&gt; $user,
     password   =&gt; $password,
     private_key =&gt; $private_key,
     public_key  =&gt; $public_key,
   },
   before =&gt; [sub {}, sub {}, ...],
   after  =&gt; [sub {}, sub {}, ...],
   around =&gt; [sub {}, sub {}, ...],
   before_task_start =&gt; [sub {}, sub {}, ...],
   after_task_finished =&gt; [sub {}, sub {}, ...],
   name =&gt; $task_name,
   executor =&gt; Rex::Interface::Executor-&gt;create,
   opts =&gt; {key1 =&gt; val1, key2 =&gt; val2, ...},
   args =&gt; [arg1, arg2, ...],
 );
</pre> <h3>connection</h3>
<p>Returns the current connection object.</p> <h3>executor</h3>
<p>Returns the current executor object.</p> <h3>hidden</h3>
<p>Returns true if the task is hidden. (Should not be displayed on ,,rex -T''.)</p> <h3>server</h3>
<p>Returns the servers on which the task should be executed as an ArrayRef.</p> <h3>set_server(@server)</h3>
<p>With this method you can set new servers on which the task should be executed on.</p> <h3>delete_server</h3>
<p>Delete every server registered to the task.</p> <h3>current_server</h3>
<p>Returns the current server on which the tasks gets executed right now.</p> <h3>desc</h3>
<p>Returns the description of a task.</p> <h3>set_desc($description)</h3>
<p>Set the description of a task.</p> <h3>is_remote</h3>
<p>Returns true (1) if the task will be executed remotely.</p> <h3>is_local</h3>
<p>Returns true (1) if the task gets executed on the local host.</p> <h3>is_http</h3>
<p>Returns true (1) if the task gets executed over http protocol.</p> <h3>is_https</h3>
<p>Returns true (1) if the task gets executed over https protocol.</p> <h3>is_openssh</h3>
<p>Returns true (1) if the task gets executed with openssh.</p> <h3>want_connect</h3>
<p>Returns true (1) if the task will establish a connection to a remote system.</p> <h3>get_connection_type</h3>
<p>This method tries to guess the right connection type for the task and returns it.</p>
<p>Current return values are below:</p>
<ul> <li>SSH: connect to the remote server using Net::SSH2</li> <li>OpenSSH: connect to the remote server using Net::OpenSSH</li> <li>Local: runs locally (without any connections)</li> <li>HTTP: uses experimental HTTP connection</li> <li>HTTPS: uses experimental HTTPS connection</li> <li>Fake: populate the connection properties, but do not connect <p>So you can use this type to iterate over a list of remote hosts, but don't let rex build a connection. For example if you want to use Sys::Virt or other modules.</p> </li>
</ul> <h3>modify($key, $value)</h3>
<p>With this method you can modify values of the task.</p> <h3>rethink_connection</h3>
<p>Deletes current connection object.</p> <h3>user</h3>
<p>Returns the username the task will use.</p> <h3>set_user($user)</h3>
<p>Set the username of a task.</p> <h3>password</h3>
<p>Returns the password that will be used.</p> <h3>set_password($password)</h3>
<p>Set the password of the task.</p> <h3>name</h3>
<p>Returns the name of the task.</p> <h3>code</h3>
<p>Returns the code of the task.</p> <h3>set_code(\&amp;code_ref)</h3>
<p>Set the code of the task.</p> <h3>run_hook($server, $hook)</h3>
<p>This method is used internally to execute the specified hooks.</p> <h3>set_auth($key, $value)</h3>
<p>Set the authentication of the task.</p>

<pre> $task-&gt;set_auth(&quot;user&quot;, &quot;foo&quot;);
 $task-&gt;set_auth(&quot;password&quot;, &quot;bar&quot;);
</pre> <h3>merge_auth($server)</h3>
<p>Merges the authentication information from $server into the task. Tasks authentication information have precedence.</p> <h3>get_sudo_password</h3>
<p>Returns the sudo password.</p> <h3>parallelism</h3>
<p>Get the parallelism count of a task.</p> <h3>set_parallelism($count)</h3>
<p>Set the parallelism of the task.</p> <h3>connect($server)</h3>
<p>Initiate the connection to $server.</p> <h3>disconnect</h3>
<p>Disconnect from the current connection.</p> <h3>get_data</h3>
<p>Dump task data.</p> <h3>run($server, %options)</h3>
<p>Run the task on $server, with %options.</p> <h3>modify_task($task, $key =&gt; $value)</h3>
<p>Modify $task, by setting $key to $value.</p> <h3>is_task</h3>
<p>Returns <b><a href="/docs/linux/man/1-true/">true</a></b>(1) if the passed object is a task.</p> <h3>get_tasks</h3>
<p>Returns list of tasks.</p> <h3>get_desc</h3>
<p>Returns description of task.</p> <h3>exit_on_connect_fail</h3>
<p>Returns true if rex should exit on connect failure.</p> <h3>set_exit_on_connect_fail</h3>
<p>Sets if rex should exit on connect failure.</p> <h3>get_args</h3>
<p>Returns arguments of task.</p> <h3>get_opts</h3>
<p>Returns options of task.</p> <h3>set_args</h3>
<p>Sets arguments for task.</p> <h3>set_opt</h3>
<p>Sets an option for task.</p> <h3>set_opts</h3>
<p>Sets options for task.</p> <h3>clone</h3>
<p>Clones a task.</p>
