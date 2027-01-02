---
title: "Rex(3)"
name: "rex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex/"
description: "Rex – the friendly automation framework"
---

<p>Rex – the friendly automation framework</p> <h2>DESCRIPTION</h2>
<p>Rex is an automation framework that is friendly to any combinations of local and remote execution, push and pull style of management, or imperative and declarative approach.</p>
<p>Its flexibility makes it a great fit for many different use cases, but most commonly Rex is used to automate application deployment and data center infrastructure management tasks.</p>
<p>See Rex::Commands for a starting point of available built-in commands.</p>
<p>See rex &lt;https://metacpan.org/pod/distribution/Rex/bin/rex&gt; for more information about how to use rex on the command line.</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a Rexfile:
    use Rex -feature =&gt; [qw/1.4/];
    user "root";
    password "ch4ngem3";
    desc "Show system information";
    task "sysinfo", sub {
       say run "uname -a";
    };
    1;
    # On the command line:
    $ rex -H server[01..10] sysinfo</code></pre><h2>CLASS METHODS</h2> <h3>get_current_connection</h3>
<p>This function is deprecated since 0.28! See Rex::Commands::connection.</p>
<p>Returns the current connection as a hashRef.</p>
<dl> 
<dt>server</dt> 
<dd>The server name</dd> 
<dt>ssh</dt> 
<dd>1 if it is a ssh connection, 0 if not.</dd>
</dl> <h3>is_ssh</h3>
<p>Returns 1 if the current connection is a ssh connection. 0 if not.</p> <h3>is_local</h3>
<p>Returns 1 if the current connection is local. Otherwise 0.</p> <h3>is_sudo</h3>
<p>Returns 1 if the current operation is executed within sudo.</p> <h3>get_sftp</h3>
<p>Returns the sftp object for the current ssh connection.</p> <h3>connect</h3>
<p>Use this function to create a connection if you use Rex as a library.</p>

<pre> use Rex;
 use Rex::Commands::Run;
 use Rex::Commands::Fs;
 Rex::connect(
   server    =&gt; &quot;remotehost&quot;,
   user      =&gt; &quot;root&quot;,
   password   =&gt; &quot;f00b4r&quot;,
   private_key =&gt; &quot;/path/to/private/key/file&quot;,
   public_key  =&gt; &quot;/path/to/public/key/file&quot;,
 );
 if(is_file(&quot;/foo/bar&quot;)) {
   print &quot;Do something...\n&quot;;
 }
 my $output = run(&quot;uptime&quot;);
</pre> <h2>FEATURE FLAGS</h2>
<p>Everyone knows the pain if something gets deprecated and one has to port his old (and stable) code to a new version of a library or a framework. There is enough work to do instead of fixing code to work with newer versions of them.</p>
<p>So there is one promise new versions of Rex has to fulfill. They must be backward compatible.</p>
<p>I know this might be impossible in one way or another, but to minimize this danger there is a thing called feature flags. If there is the need to break backward compatibility in favor of a new feature there will be a feature flag for this change. And only if this feature flag gets enabled in the Rexfile it will break compatibility.</p>
<p>So the default is always to remain compatible.</p>
<p>If you have a problem that occurs after an update, it is considered as a bug. Please report this bug in our issue tracker.</p>
<p>Also see the backwards compatibility &lt;https://metacpan.org/release/Rex/source/CONTRIBUTING.md#backwardscompatibility&gt; section of the CONTRIBUTING guide.</p> <h3>How to enable feature flags</h3>
<p>You can enable feature flags in your Rexfile with the following code:</p>

<pre>    use Rex -feature =&gt; ['1.4'];
</pre>
<p>or even multiple ones like this:</p>

<pre>    use Rex -feature =&gt; [qw(1.4 exec_autodie)];
</pre> <h3>List of feature flags</h3>
<dl> 
<dt>1.4</dt> 
<dd>Enable per-task argument parsing (task_chaining_cmdline_args). Furthermore, all features from earlier versions are activated. Available since version 1.4.</dd> 
<dt>no_task_chaining_cmdline_args</dt> 
<dd>Disable per-task argument parsing. Available since version 1.4.</dd> 
<dt>task_chaining_cmdline_args</dt> 
<dd>Enable per-task argument parsing: &quot;rex --rex --args task1 --task1arg=value task2 --task2arg&quot; so task1 only gets &quot;task1arg&quot; and task2 only gets &quot;task2arg&quot;. Available since version 1.4.</dd> 
<dt>1.3</dt> 
<dd>Activating the new template engine by default. Furthermore, all features from earlier versions are activated. Available since version 1.3.</dd> 
<dt>no_template_ng</dt> 
<dd>Disabling the new template engine. Available since version 1.3.</dd> 
<dt>1.0</dt> 
<dd>Disabling usage of a tty. This increases compatibility for remote execution. Furthermore, all features from earlier versions are activated. Available since version 1.0.</dd> 
<dt>no_autodie</dt> 
<dd>Will disable autodie feature. Available since version 1.0.</dd> 
<dt>tty</dt> 
<dd>Enable pty usage for ssh connections. Available since version 1.0.</dd> 
<dt>template_ng</dt> 
<dd>Enabling the new template engine (better error reporting, etc.). Available since version 0.56.</dd> 
<dt>0.56</dt> 
<dd>Will activate autodie feature. Furthermore, all features from earlier versions are activated. Available since version 0.56.</dd> 
<dt>autodie</dt> 
<dd>Will enable autodie feature: die on all failed filesystem commands &lt;https://metacpan.org/pod/Rex::Commands::Fs&gt;. Available since version 1.13.1.</dd> 
<dt>0.55</dt> 
<dd>Will activate using Net::OpenSSH by default if present. Furthermore, all features from earlier versions are activated. Available since version 0.55.</dd> 
<dt>0.54</dt> 
<dd>Will activate checking services for existence before trying to manipulate them, and set() will overwrite already existing values (instead of concatenating). Furthermore, all features from earlier versions are activated. Available since version 0.54.</dd> 
<dt>0.53</dt> 
<dd>Will activate register_cmdb_top_scope. And all things 0.51 and down activated. Available since version 0.53.</dd> 
<dt>register_cmdb_top_scope</dt> 
<dd>Will register all cmdb top scope variables automatically in the templates. Available since version 0.53.</dd> 
<dt>0.51</dt> 
<dd>Will load Rex::Constants and the CMDB by default. And all things 0.47 and down activated. Available since version 0.51.</dd> 
<dt>disable_taskname_warning</dt> 
<dd>Disable warning about invalid task names (they should match &quot;/^[a-zA-Z_][a-zA-Z0-9_]*$/&quot;). Available since version 0.47.</dd> 
<dt>verbose_run</dt> 
<dd>Explicitly output &quot;Successfully executed&quot; or &quot;Error executing&quot; messages for run() commands. Available since version 0.47.</dd> 
<dt>no_cache</dt> 
<dd>Disable caching (like discovery results of remote OS, hardware, shell, etc.). Available since version 0.46.</dd> 
<dt>no_path_cleanup</dt> 
<dd>Controls whether Rex should use the default or explicitly configured &quot;PATH&quot; settings when executing commands or not. See also the path command and the set_path configuration option. Available since version 0.44.</dd> 
<dt>source_profile</dt> 
<dd>Source &quot;$HOME/.profile&quot; before running a command. Available since version 0.44.</dd> 
<dt>source_global_profile</dt> 
<dd>Source &quot;/etc/profile&quot; before running a command. Available since version 0.44.</dd> 
<dt>exec_autodie</dt> 
<dd>If you execute a command with run() Rex will die() if the command returns a &quot;RETVAL != 0&quot;. Available since version 0.44.</dd> 
<dt>exec_and_sleep</dt> 
<dd>Sometimes some commands that fork away didn't keep running. With this flag rex will wait a few ms before exiting the shell. Available since version 0.43.</dd> 
<dt>disable_strict_host_key_checking</dt> 
<dd>Disabling strict host key checking for openssh connection mode. Available since version 0.43.</dd> 
<dt>reporting</dt> 
<dd>Enable reporting. Available since version 0.43.</dd> 
<dt>empty_groups</dt> 
<dd>Enable usage of empty groups. Available since version 0.42.</dd> 
<dt>use_server_auth</dt> 
<dd>Enable the usage of special authentication options for servers. Available since version 0.42.</dd> 
<dt>no_tty</dt> 
<dd>Disable pty usage for ssh connections. Available since version 0.41.</dd> 
<dt>no_local_template_vars</dt> 
<dd>Use global variables in templates. Available since version 0.40.</dd> 
<dt>sudo_without_sh</dt> 
<dd>Run sudo commands directly without the use of 'sh'. This might break things. Available since version 0.40.</dd> 
<dt>sudo_without_locales</dt> 
<dd>Run sudo commands without locales. This will break things if you don't use English locales. Available since version 0.40.</dd> 
<dt>exit_status</dt> 
<dd>This option tells Rex to return a non zero value on exit if a task fails. Available since version 0.39.</dd> 
<dt>0.35</dt> 
<dd>This option enables the features of 0.31 and the possibility to call tasks as a functions without the need to use a hash reference for the parameters. Available since version 0.35.</dd> 
<dt>0.31</dt> 
<dd>To enable special authentication options for a server group. This will overwrite the default authentication options for a task. Available since version 0.31.</dd>
</dl> <h2>CONTRIBUTORS</h2>
<p>Many thanks to the contributors for their work. Please see CONTRIBUTORS &lt;https://metacpan.org/release/Rex/source/CONTRIBUTORS&gt; file for a complete list.</p> <h2>LICENSE</h2>
<p>Rex is a free software, licensed under: The Apache License, Version 2.0, January 2004</p>
