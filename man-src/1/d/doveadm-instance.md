---

title: "doveadm-instance(1)"
name: "doveadm-instance"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-instance/"
description: "doveadm-instance – Manage the list of running Dovecot instances"
---

<p><b>doveadm-instance</b> - Manage the list of running Dovecot instances</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] instance list [-c] [name]</p><p>doveadm [GLOBAL OPTIONS] instance remove name</p><h2>DESCRIPTION</h2>
<p>The <b>doveadm instance</b> commands are used to manage the list of Dovecot instances running on the server. In most installations there is only one Dovecot instance, but in some cases is may be useful to have more (e.g. running proxy and backend in the same server).</p>
<p>Instances are added to the list automatically when Dovecot is started. Each instance is uniquely identified by its <i>base_dir</i> setting. Instances can be named by setting <i>instance_name</i> in each instance's <i>dovecot.conf</i>. When an instance is named, it can be accessed easily by giving <b>-i</b> <i>instance_name</i> command line parameter for Dovecot binaries (e.g. doveadm).</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-f</b> <i>formatter</i></p> <p>Specifies the <i>formatter</i> for formatting the output. Supported formatters are:</p>
<p><b>flow</b></p> <p>prints each line with <i>key</i><b>=</b><i>value</i> pairs.</p> 
<p><b>json</b></p> <p>prints a JSON array of JSON objects.</p> 
<p><b>pager</b></p> <p>prints each <i>key</i>: <i>value</i> pair on its own line and separates records with form feed character (<b>^L</b>).</p> 
<p><b>tab</b></p> <p>prints a table header followed by tab separated value lines.</p> 
<p><b>table</b></p> <p>prints a table header followed by adjusted value lines.</p> 

 <h2>ARGUMENTS</h2>
<p><i>name</i></p> <p>The value of an instance's <i>instance_name</i> setting. Each instance can also be uniquely identified by its <i>base_dir</i> setting.</p> 
 <h2>COMMANDS</h2> <h3>instance list</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] instance list [<b>-c</b>] [<i>name</i>]</p>
<p>This command lists the seen Dovecot instances.</p>
<p><b>-c</b></p> <p>Output the config path instead of instance information.</p> 
 <h3>instance remove</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] instance remove <i>name</i></p>
<p>This command removes the specified instance.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
