---
title: "rex(1)"
name: "rex"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rex/"
description: "rex – execute tasks defined in a Rexfile"
---

<p>rex – execute tasks defined in a Rexfile</p> <h2>DESCRIPTION</h2>
<p>The &quot;rex&quot; script can be used to execute tasks defined in a Rexfile from the command line.</p> <h2>SYNOPSIS</h2>
<pre><code> rex -h                      # Show usage
 rex -T                      # List tasks
 rex uname                   # Run the 'uname' task
 rex -H server[01..10] uname # Run the 'uname' task on all the specified hosts
 rex -G production uname     # Run 'uname' on hosts on the 'production' hostgroup
 rex deploy --gracefully     # Pass '--gracefully' to the 'deploy' task</code></pre><h2>USAGE</h2>
<pre> rex [&lt;options&gt;] [-H &lt;host&gt;] [-G &lt;group&gt;] &lt;task&gt; [&lt;task-options&gt;]
 rex -T[m|y|v] [&lt;string&gt;]
 -b     Run batch
 -e     Run the given code fragment
 -E     Execute a task on the given environment
 -G|-g  Execute a task on the given server groups
 -H     Execute a task on the given hosts (space delimited)
 -z     Execute a task on hosts from this command's output
 -K     Public key file for the ssh connection
 -P     Private key file for the ssh connection
 -p     Password for the ssh connection
 -u     Username for the ssh connection
 -d     Show debug output
 -ddd   Show more debug output (includes profiling output)
 -m     Monochrome output: no colors
 -o     Output format
 -q     Quiet mode: no log output
 -qw    Quiet mode: only output warnings and errors
 -Q     Really quiet: output nothing
 -T     List tasks
 -Ta    List all tasks, including hidden
 -Tm    List tasks in machine-readable format
 -Tv    List tasks verbosely
 -Ty    List tasks in YAML format
 -c     Turn cache ON
 -C     Turn cache OFF
 -f     Use this file instead of Rexfile
 -F     Force: disregard lock file
 -h     Display this help message
 -M     Load this module instead of Rexfile
 -O     Pass additional options, like CMDB path
 -s     Use sudo for every command
 -S     Password for sudo
 -t     Number of threads to use (aka 'parallelism' param)
 -v     Display (R)?ex version
</pre> <h2>Rexfile</h2>
<p>When you run &quot;rex&quot; it reads the file &quot;Rexfile&quot; in the current working directory. A Rexfile consists of 2 major parts: configuration and task definitions.</p> <h3>Configuration</h3>
<p>See all the available commands in Rex::Commands.</p>
<p><i>Simple authentication</i></p>

<pre> user 'bruce';
 password 'batman';
 pass_auth;
</pre>
<p><i>Key authentication</i></p>

<pre> private_key '/path/to/your/private/key.file';
 public_key '/path/to/your/public/key.file';
 key_auth;
</pre>
<p><i>Define logging</i></p>

<pre> logging to_file   =&gt; 'rex.log';
 logging to_syslog =&gt; 'local0';
</pre>
<p><i>Group your servers</i></p>
<p>Rex gives you the ability to define groups of servers. Groups can be defined the Rexfile:</p>

<pre> group 'frontends' =&gt; 'frontend01', 'frontend02', 'frontend[03..09]';
</pre>
<p>Groups can also be defined in separate files, like &quot;server.ini&quot;:</p>

<pre> # server.ini
 [frontends]
 frontend[01..04]
 # Rexfile
 use Rex::Group::Lookup::INI;
 groups_file 'file.ini'
</pre>
<p>See Rex::Group::Lookup::INI for more details, and check the &quot;Rex::Group::Lookup&quot; namespace for other formats.</p> <h3>Other configuration</h3>
<pre> timeout 10;    # ssh timeout
 parallelism 2; # execute tasks in parallel
</pre> <h3>Defining tasks</h3>
<p>A basic task looks like this:</p>

<pre> # task description
 desc 'This task tells you how long since the server was rebooted';
 # task definition
 task 'shortname', sub {
   say run 'uptime';
 };
</pre>
<p>By default it will be targeted at the same host where `rex` is being executed.</p>
<p>You can also set a default server as the task's target:</p>

<pre> desc 'This is a long description of a task';
 task 'shortname',
   'frontend01',
   sub {
     say run 'uptime';
   };
</pre>
<p>or even a default server group:</p>

<pre> desc 'This is a long description of a task';
 task 'shortname',
   group =&gt; 'frontends',
   sub {
     say run 'uptime';
   };
</pre>
<p>The task options from the command line will be passed to the task as well:</p>

<pre> # Rexfile
 desc 'Get task options';
 task 'get_task_options', sub {
   my $task_options = shift;
   my $option1 = $task_options-&gt;{option1};
 };
 # command line
 rex get_task_options --option1=yes
</pre> <h2>TAB COMPLETION</h2>
<p>Tab completion scripts are provided for Bash and Zsh in the share &lt;https://metacpan.org/release/Rex/source/share&gt; directory. They provide completions for the available CLI options, hosts, groups, environments and tasks.</p>
