---
title: "Rex::Config(3)"
name: "rex-config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-config/"
description: "Rex::Config – Handles Rex configuration"
---

<p>Rex::Config – Handles Rex configuration</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Config;
 # set a config option
 Rex::Config-&gt;set_exec_autodie(TRUE);
 # get value of a config option
 my $user = Rex::Config-&gt;get_user();</code></pre><h2>DESCRIPTION</h2>
<p>This module holds all configuration options for Rex, and also allows you to specify your own ones for your modules.</p>
<p>Please take a look at Rex::Commands first, which provides convenience wrappers for many of these options.</p>
<p>While it's possible to use the methods below to set a configuration option directly, their main intended purpose is to be used as internal plumbing, and to provide an escape hatch in case there are no better alternatives.</p> <h2>EXPORTED METHODS</h2> <h3>set_autodie</h3> <h3>get_autodie</h3>
<p>Sets and gets the value of the $autodie configuration variable.</p>
<p>This controls whether Rex should die() if there's an error while executing file system commands that are supposed to change the contents.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_use_net_openssh_if_present</h3> <h3>get_use_net_openssh_if_present</h3>
<p>Sets and gets the value of the $use_net_openssh_if_present configuration variable.</p>
<p>This controls whether Rex should use Net::OpenSSH for connections if that is available.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_use_rex_kvm_agent</h3> <h3>get_use_rex_kvm_agent</h3>
<p>Sets and gets the value of the $use_rex_kvm_agent configuration variable.</p>
<p>This controls whether Rex should setup and use a serial device for the experimental Rex KVM agent &lt;https://github.com/RexOps/rex-kvm-agent&gt; for managed VMs.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_use_template_ng</h3> <h3>get_use_template_ng</h3>
<p>Sets and gets the value of the $use_template_ng configuration variable.</p>
<p>This controls whether Rex should use Rex::Template::NG to render templates.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_set_no_append</h3> <h3>get_set_no_append</h3>
<p>Sets and gets the value of the $set_no_append configuration variable.</p>
<p>This controls whether Rex should overwrite or append values of configuration options when using the set command.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_check_service_exists</h3> <h3>get_check_service_exists</h3>
<p>Sets and gets the value of the $check_service_exists configuration variable.</p>
<p>This controls whether Rex should die() early if it is asked to manage a service that doesn't exist.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_register_cmdb_template</h3> <h3>get_register_cmdb_template</h3>
<p>Sets and gets the value of the $register_cmdb_template configuration variable.</p>
<p>This controls whether Rex should make CMDB data available to be used in templates as variables.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_fallback_auth</h3> <h3>get_fallback_auth</h3>
<p>Sets and gets the value of the $fallback_auth configuration variable.</p>
<p>This can be used to define an array of hash references, each of them containing authentication details to be tried during connection attempts when the directly specified ones fail.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_task_call_by_method</h3> <h3>get_task_call_by_method</h3>
<p>Sets and gets the value of the $task_call_by_method configuration variable.</p>
<p>This controls whether calling tasks as a method is allowed or not.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_disable_taskname_warning</h3> <h3>get_disable_taskname_warning</h3>
<p>Sets and gets the value of the $disable_taskname_warning configuration variable.</p>
<p>This controls whether Rex should show or suppress the warning message about task names that can not be used as Perl identifiers.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_task_chaining_cmdline_args</h3> <h3>get_task_chaining_cmdline_args</h3>
<p>Sets and gets the value of the $task_chaining_cmdline_args configuration variable.</p>
<p>This controls whether Rex should parse task arguments on the command line per task, or should pass all arguments to all tasks.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_verbose_run</h3> <h3>get_verbose_run</h3>
<p>Sets and gets the value of the $verbose_run configuration variable.</p>
<p>This controls whether Rex should show verbose output about executed run commands. This means an error message if the command is not found, a warning message if the exit code indicates an error, and an informational message upon success.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_exec_autodie</h3> <h3>get_exec_autodie</h3>
<p>Sets and gets the value of the $exec_autodie configuration variable.</p>
<p>This controls whether Rex should die() or not when the exit code of executed run command indicate an error.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_no_path_cleanup</h3> <h3>get_no_path_cleanup</h3>
<p>Sets and gets the value of the $no_path_cleanup configuration variable.</p>
<p>This controls whether Rex should use either the default or the explicitly configured &quot;PATH&quot; settings (via path or set_path) when executing commands or not.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_source_profile</h3> <h3>get_source_profile</h3>
<p>Sets and gets the value of the $source_profile configuration variable.</p>
<p>This controls whether Rex should source shell-specific profile files before executing commands.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_say_format</h3> <h3>get_say_format</h3>
<p>Sets and gets the value of the $say_format configuration variable.</p>
<p>This controls the output format of the built-in &quot;say&quot; command (see also sayformat).</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_do_reporting</h3> <h3>get_do_reporting</h3>
<p>Sets and gets the value of the $do_reporting configuration variable.</p>
<p>This controls whether Rex should do reporting on executed resources where it is supported. This only affects the data structures returned internally.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_report_type</h3> <h3>get_report_type</h3>
<p>Sets and gets the value of the $report_type configuration variable, which can also be controlled via the &quot;REX_REPORT_TYPE&quot; environment variable.</p>
<p>This selects the reporting type (format) Rex should use, e.g. 'YAML'.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_sleep_hack</h3> <h3>get_sleep_hack</h3>
<p>Sets and gets the value of the $sleep_hack configuration variable.</p>
<p>This controls whether Rex should use or not an extra 10 ns long sleep after executed commands.</p>
<p>This might help working around an issue when Rex runs inside a KVM virtualized host and Net::SSH2/libssh2 &lt;https://www.libssh2.org&gt; is used to connect to another VM on the same hardware.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_cache_type</h3> <h3>get_cache_type</h3>
<p>Sets and gets the value of the $cache_type configuration variable, which can also be controlled via the &quot;REX_CACHE_TYPE&quot; environment variable.</p>
<p>This selects the cache type Rex should use, e.g. 'YAML'.</p>
<p>Default is 'Base'.</p> <h3>set_use_cache</h3> <h3>get_use_cache</h3>
<p>Sets and gets the value of the $use_cache configuration variable.</p>
<p>This controls whether Rex should use caching or not for runtime information like CMDB contents, hardware and operating system information, or the shell type that is being used to execute commands on the managed endpoint.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_openssh_opt</h3> <h3>get_openssh_opt</h3>
<p>Sets and gets the value of the $openssh_opt configuration variable, which holds a hash of the SSH configuration options used for the connection. See the <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5) man page &lt;http://man.openbsd.org/OpenBSD-current/man5/ssh_config.5&gt; for the available options.</p>

<pre>  Rex::Config-&gt;set_openssh_opt( $option =&gt; $value, );
</pre>
<p>There is a custom option named &quot;initialize_options&quot; specific to Rex, which can be used to pass a hash reference describing the constructor parameters &lt;https://metacpan.org/pod/Net::OpenSSH#Net::OpenSSH-&gt;new($host,-%opts)&gt; for the underlying Net::OpenSSH object:</p>

<pre> Rex::Config-&gt;set_openssh_opt( initialize_options =&gt; { $parameter =&gt; $value, } );
</pre>
<p>Default is &quot;undef&quot;.</p> <h3>set_sudo_without_locales</h3> <h3>get_sudo_without_locales</h3>
<p>Sets and gets the value of the $sudo_without_locales configuration variable.</p>
<p>This controls whether Rex should execute sudo commands without setting any locales via the &quot;LC_ALL&quot; environment variable.</p>
<p><b>Warning:</b> if the locale is something else than &quot;C&quot; or &quot;en_US&quot;, then things will break!</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_sudo_without_sh</h3> <h3>get_sudo_without_sh</h3>
<p>Sets and gets the value of the $sudo_without_sh configuration variable.</p>
<p>This controls whether Rex should run sudo commands without &quot;sh&quot;. This might break things.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_executor_for</h3> <h3>get_executor_for</h3>
<p>Sets and gets the keys and values of the %executor_for configuration variable.</p>
<p>This sets the executor for a given file type when using the upload_and_run() function of Rex::Helper::Run module.</p>
<p>Default is:</p>

<pre> (
   perl   =&gt; 'perl',
   python =&gt; 'python',
   ruby   =&gt; 'ruby',
   bash   =&gt; 'bash',
 )
</pre> <h3>set_tmp_dir</h3> <h3>get_tmp_dir</h3>
<p>Sets and gets the value of the $tmp_dir configuration variable.</p>
<p>This controls which directory Rex should use for temporary files.</p>
<p>Default is determined by the following logic:</p>
<ul> <li>try to use what &quot;File::Spec-&gt;tmpdir&quot; would return on the managed endpoint</li> <li>fall back to '/tmp'</li>
</ul> <h3>set_path</h3> <h3>get_path</h3>
<p>Sets and gets the value of the $path configuration variable.</p>
<p>This controls which &quot;PATH&quot; Rex should use when executing commands via the Rex::Commands::Run module.</p>
<p>The value should be set as an array reference, and will be dereferenced as such before returned by &quot;get_path&quot;. The path command is a convenience wrapper for &quot;set_path&quot;, and accepts an array.</p>
<p>Default is</p>

<pre> qw(
   /usr/gnu/bin
   /bin
   /sbin
   /usr/bin
   /usr/sbin
   /usr/local/bin
   /usr/local/sbin
   /usr/pkg/bin
   /usr/pkg/sbin
 )
</pre> <h3>set_user</h3> <h3>get_user</h3>
<p>Sets and gets the value of the $user configuration variable, which also can be set via the &quot;REX_USER&quot; environment variable.</p>
<p>This controls which user Rex should use for authentication.</p>
<p>Default is determined by the following logic:</p>
<ul> <li>value of &quot;REX_USER&quot; environment variable</li> <li>user set by user command</li> <li>user running Rex</li>
</ul> <h3>set_password</h3> <h3>get_password</h3>
<p>Sets and gets the value of the $password configuration variable, which also can be set via the &quot;REX_PASSWORD&quot; environment variable.</p>
<p>This controls what password Rex should use for authentication or as passphrase when using private keys.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_port</h3> <h3>get_port</h3>
<p>Sets and gets the value of the $port configuration variable.</p>
<p>This controls which port Rex should connect to.</p>
<p>&quot;get_port&quot; accepts an optional &quot;server =&gt; $server&quot; argument to return the &quot;port&quot; setting for the given $server as optionally set in group files.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_sudo_password</h3> <h3>get_sudo_password</h3>
<p>Sets and gets the value of the $sudo_password configuration variable, which can also be controlled via the &quot;REX_SUDO_PASSWORD&quot; environment variable.</p>
<p>This controls what sudo password Rex should use.</p>
<p>Default is determined by the following logic:</p>
<ul> <li>value of &quot;REX_SUDO_PASSWORD&quot; environment variable</li> <li>sudo password set by the sudo_password command</li> <li>password set by the password command</li> <li>empty string ('')</li>
</ul> <h3>set_source_global_profile</h3> <h3>get_source_global_profile</h3>
<p>Sets and gets the value of the $source_global_profile configuration variable.</p>
<p>This controls whether Rex should source &quot;/etc/profile&quot; before executing commands.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_max_connect_fails</h3> <h3>get_max_connect_fails</h3>
<p>Sets and gets the value of the $max_connect_fails configuration variable.</p>
<p>This controls how many times Rex should retry to connect before giving up.</p>
<p>&quot;get_max_connect_fails&quot; accepts an optional &quot;server =&gt; $server&quot; argument to &quot;connectionattempts&quot; setting for the given $server as optionally set in group files.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_proxy_command</h3> <h3>get_proxy_command</h3>
<p>Sets and gets the value of the $proxy_command configuration variable.</p>
<p>This controls the SSH ProxyCommand Rex should set for connections when Net::OpenSSH is used.</p>
<p>&quot;get_proxy_command&quot; accepts an optional &quot;server =&gt; $server&quot; argument to return the &quot;proxycommand&quot; setting for the given $server as optionally set in group files.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_timeout</h3> <h3>get_timeout</h3>
<p>Sets and gets the value of the $timeout configuration variable.</p>
<p>This controls how many seconds Rex should wait for connections to succeed when using SSH or Rex::Commands::Rsync.</p>
<p>&quot;get_timeout&quot; accepts an optional &quot;server =&gt; $server&quot; argument to return the &quot;connecttimeout&quot; setting for the given $server as optionally set in group files.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_password_auth</h3> <h3>get_password_auth</h3>
<p>Sets and gets the value of the $password_auth configuration variable, which can also be set by setting the &quot;REX_AUTH_TYPE&quot; environment variable to &quot;pass&quot;.</p>
<p>This controls whether Rex should use the password authentication method.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_key_auth</h3> <h3>get_key_auth</h3>
<p>Sets and gets the value of the $key_auth configuration variable, which can also be set by setting the &quot;REX_AUTH_TYPE&quot; environment variable to &quot;key&quot;.</p>
<p>This controls whether Rex should use the key authentication method.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_krb5_auth</h3> <h3>get_krb5_auth</h3>
<p>Sets and gets the value of the $krb5_auth configuration variable, which can also be set by setting the &quot;REX_AUTH_TYPE&quot; environment variable to &quot;krb5&quot;.</p>
<p>This controls whether Rex should use the Kerberos 5 authentication method.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_public_key</h3> <h3>get_public_key</h3>
<p>Sets and gets the value of the $public_key configuration variable.</p>
<p>This controls which public key Rex should use when using Net::SSH2 for connections.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_private_key</h3> <h3>get_private_key</h3>
<p>Sets and gets the value of the $private_key configuration variable.</p>
<p>This controls which private key Rex should use with Rex::Commands::Rsync or when using Net::SSH2 for connections.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_parallelism</h3> <h3>get_parallelism</h3>
<p>Sets and gets the value of the $parallelism configuration variable.</p>
<p>This controls how many hosts Rex should connect to in parallel.</p>
<p>Default is 1.</p> <h3>set_log_filename</h3> <h3>get_log_filename</h3>
<p>Sets and gets the value of the $log_filename configuration variable.</p>
<p>This controls which file Rex should use for logging.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_log_facility</h3> <h3>get_log_facility</h3>
<p>Sets and gets the value of the $log_facility configuration variable.</p>
<p>This controls which log facility Rex should use when logging to syslog.</p>
<p>Default is 'local0'.</p> <h3>set_environment</h3> <h3>get_environment</h3>
<p>Sets and gets the value of the $environment configuration variable.</p>
<p>This controls which environment Rex should use.</p>
<p>Default is ''.</p> <h3>set_distributor</h3> <h3>get_distributor</h3>
<p>Sets and gets the value of the $distributor configuration variable.</p>
<p>This controls which method Rex should use for distributing tasks for parallel execution.</p>
<p>Default is 'Base'.</p> <h3>set_template_function</h3> <h3>get_template_function</h3>
<p>Sets and gets the value of the $template_function configuration variable.</p>
<p>This controls the function to be used for rendering templates. The value should be a subroutine reference that will be called with passing two scalar references as positional arguments: first is template content, second is template variables.</p>
<p>Default is determined by the following logic:</p>
<ul> <li>if Rex::Template::NG is loadable and use_template_ng is true, use that</li> <li>fall back to Rex::Template otherwise</li>
</ul> <h3>set_no_tty</h3> <h3>get_no_tty</h3>
<p>Sets and gets the value of the $no_tty configuration variable.</p>
<p>This controls whether Rex should request a terminal when using Net::SSH2 or allocate a pseudo-tty for the remote process when using Net::OpenSSH.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_allow_empty_groups</h3> <h3>get_allow_empty_groups</h3>
<p>Sets and gets the value of the $allow_empty_groups configuration variable.</p>
<p>This controls whether Rex should allow empty groups of hosts or not.</p>
<p>Default is 0.</p> <h3>set_use_server_auth</h3> <h3>get_use_server_auth</h3>
<p>Sets and gets the value of the $use_server_auth configuration variable.</p>
<p>This controls whether Rex should use server-specific authentication information from group files.</p>
<p>Default is 0.</p> <h3>set_waitpid_blocking_sleep_time</h3> <h3>get_waitpid_blocking_sleep_time</h3>
<p>Sets and gets the value of the $waitpid_blocking_sleep_time configuration variable.</p>
<p>This controls how many seconds Rex should sleep between checking forks.</p>
<p>Default is 0.1.</p> <h3>set_write_utf8_files</h3> <h3>get_write_utf8_files</h3>
<p>Sets and gets the value of the $write_utf8_files configuration variable.</p>
<p>This controls whether Rex should force &quot;UTF-8&quot; encoding when writing files.</p>
<p>Default is &quot;undef&quot;.</p> <h3>set_default_auth</h3> <h3>get_default_auth</h3>
<p>Sets and gets the value of the $default_auth configuration variable.</p>
<p>This controls whether Rex should attach default authentication info to tasks.</p>
<p>Default is 1.</p> <h3>set_augeas_commands_prepend</h3> <h3>get_augeas_commands_prepend</h3>
<p>Sets and gets the value of the $augeas_commands_prepend configuration variable.</p>
<p>This controls the list of commands Rex should prepend at the beginning of the command file for Augeas operations.</p>
<p>Default is &quot;[]&quot;.</p> <h3>set_local_augeas_backend</h3> <h3>get_local_augeas_backend</h3>
<p>Sets and gets the value of the $local_augeas_backend configuration variable.</p>
<p>This controls which Augeas backend to use for local operations, &quot;augtool&quot; or &quot;Config::Augeas&quot;.</p>
<p>Default is &quot;Config::Augeas&quot;.</p> <h3>register_set_handler($handler_name, $code)</h3>
<p>Register a handler that gets called by <i>set</i>.</p>

<pre> Rex::Config-&gt;register_set_handler(&quot;foo&quot;, sub {
   my ($value) = @_;
   print &quot;The user set foo -&gt; $value\n&quot;;
 });
</pre>
<p>And now you can use this handler in your <i>Rexfile</i> like this:</p>

<pre> set foo =&gt; &quot;bar&quot;;
</pre> <h3>register_config_handler($topic, $code)</h3>
<p>With this function it is possible to register own sections in the users config file (&quot;$HOME/.rex/config.yml&quot;).</p>
<p>Example:</p>

<pre> Rex::Config-&gt;register_config_handler(&quot;foo&quot;, sub {
  my ($param) = @_;
  print &quot;bar is: &quot; . $param-&gt;{bar} . &quot;\n&quot;;
 });
</pre>
<p>And now the user can set this in his configuration file:</p>

<pre> base:
   user: theuser
   password: thepassw0rd
 foo:
   bar: baz
</pre>
