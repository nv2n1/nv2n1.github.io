---

title: "condor_config_val(1)"
name: "condor_config_val"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_config_val/"
description: "Query or set a given HTCondor configuration variable"
---

<p>condor_config_val – HTCondor Manual</p>
<p>Query or set a given HTCondor configuration variable</p>
 <h2>SYNOPSIS</h2>
<p>condor_config_val &lt;help option&gt;</p><p>condor_config_val [&lt;location options&gt; ] &lt;edit option&gt;</p><p>condor_config_val [&lt;location options&gt; ] [&lt;view options&gt; ] vars</p><p>condor_config_val use category [:template_name ] [-expand ]</p><h2>DESCRIPTION</h2>
<p><i>condor_config_val</i> can be used to quickly see what the current HTCondor configuration is on any given machine. Given a space separated set of configuration variables with the <i>vars</i> argument, <i>condor_config_val</i> will report what each of these variables is currently set to. If a given variable is not defined, <i>condor_config_val</i> will halt on that variable, and report that it is not defined. By default, <i>condor_config_val</i> looks in the local machine's configuration files in order to evaluate the variables. Variables and values may instead be queried from a daemon specified using a <b>location option</b>.</p>
<p>Raw output of <i>condor_config_val</i> displays the string used to define the configuration variable. This is what is on the right hand side of the equals sign (<b>=</b>) in a configuration file for a variable. The default output is an expanded one. Expanded output recursively replaces any macros within the raw definition of a variable with the macro's raw definition.</p>
<p>Each daemon remembers settings made by a successful invocation of <i>condor_config_val</i>. The configuration file is not modified.</p>
<p><i>condor_config_val</i> can be used to persistently set or unset configuration variables for a specific daemon on a given machine using a <i>-set</i> or <i>-unset</i> <b>edit option</b>. Persistent settings remain when the daemon is restarted. Configuration variables for a specific daemon on a given machine may be set or unset for the time period that the daemon continues to run using a <i>-rset</i> or <i>-runset</i> <b>edit option</b>. These runtime settings will override persistent settings until the daemon is restarted. Any changes made will not take effect until <i>condor_reconfig</i> is invoked.</p>
<p>In general, modifying a host's configuration with <i>condor_config_val</i> requires the <b>CONFIG</b> access level, which is disabled on all hosts by default. Administrators have more fine-grained control over which access levels can modify which settings. See the /admin-manual/security section for more details on security settings. Further, security considerations require proper settings of configuration variables SETTABLE_ATTRS_&lt;PERMISSION-LEVEL&gt; &lt;href=&quot;../admin-manual/configuration/global.html#SETTABLE_ATTRS_&lt;PERMISSION-LEVEL&gt;&quot;&gt;, ENABLE_PERSISTENT_CONFIG &lt;href=&quot;../admin-manual/configuration/global.html#ENABLE_PERSISTENT_CONFIG&quot;&gt;, and ALLOW_CONFIG &lt;href=&quot;../admin-manual/configuration/global.html#ALLOW_*&quot;&gt; in order to use <i>condor_config_val</i> to change any configuration variable.</p>
<p>It is generally wise to test a new configuration on a single machine to ensure that no syntax or other errors in the configuration have been made before the reconfiguration of many machines. Having bad syntax or invalid configuration settings is a fatal error for HTCondor daemons, and they will exit. It is far better to discover such a problem on a single machine than to cause all the HTCondor daemons in the pool to exit. <i>condor_config_val</i> can help with this type of testing.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>(help option) Print usage information and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>(help option) Print the HTCondor version information and exit.</dd> 
<dt><b>-set</b> <i>&quot;var = value&quot;</i></dt> 
<dd>(edit option) Sets one or more persistent configuration file variables. The new value remains if the daemon is restarted. One or more variables can be set; the syntax requires double quote marks to identify the pairing of variable name to value, and to permit spaces.</dd> 
<dt><b>-unset</b> <i>var</i></dt> 
<dd>(edit option) Each of the persistent configuration variables listed reverts to its previous value.</dd> 
<dt><b>-rset</b> <i>&quot;var = value&quot;</i></dt> 
<dd>(edit option) Sets one or more configuration file variables. The new value remains as long as the daemon continues running. One or more variables can be set; the syntax requires double quote marks to identify the pairing of variable name to value, and to permit spaces.</dd> 
<dt><b>-runset</b> <i>var</i></dt> 
<dd>(edit option) Each of the configuration variables listed reverts to its previous value as long as the daemon continues running.</dd> 
<dt><b>-summary[:detected]</b></dt> 
<dd>(view option) For all configuration variables that differ from default value, print out the name and value. The values are grouped by the file that last set the variable, and in the order that they were set in that file. If the <b>detected</b> option is added, then variables such as <b>$(OPSYSANDVER)</b> that are detected at runtime are included in the ouput.</dd> 
<dt><b>-dump</b></dt> 
<dd>(view option) For all configuration variables that match <i>vars</i>, display the variables and their values. If no <i>vars</i> are listed, then display all configuration variables and their values. The values will be raw unless <b>-expand</b>, <b>-default</b>, or <b>-evaluate</b> are used.</dd> 
<dt><b>-default</b></dt> 
<dd>(view option) Default values are displayed.</dd> 
<dt><b>-expand</b></dt> 
<dd>(view option) Expanded values are displayed. This is the default unless -dump is used.</dd> 
<dt><b>-raw</b></dt> 
<dd>(view option) Raw values are displayed.</dd> 
<dt><b>-verbose</b></dt> 
<dd>(view option) Display configuration file name and line number where the variable is set, along with the raw, expanded, and default values of the variable.</dd> 
<dt><b>-trace</b></dt> 
<dd>(view option) Display old configuration file name and line number and value each time the variable is replaced as the configuration is loaded.</dd> 
<dt><b>-debug[:&lt;opts&gt;]</b></dt> 
<dd>(view option) Send output to <b>stderr</b>, overriding a set value of TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-evaluate</b></dt> 
<dd>(view option) Applied only when a <b>location option</b> specifies a daemon. The value of the requested parameter will be evaluated with respect to the ClassAd of that daemon.</dd> 
<dt><b>-used</b></dt> 
<dd>(view option) Applied only when a <b>location option</b> specifies a daemon. Modifies which variables are displayed to only those used by the specified daemon.</dd> 
<dt><b>-unused</b></dt> 
<dd>(view option) Applied only when a <b>location option</b> specifies a daemon. Modifies which variables are displayed to only those not used by the specified daemon.</dd> 
<dt><b>-config</b></dt> 
<dd>(view option) Applied only when the configuration is read from files (the default), and not when applied to a specific daemon. Display the current configuration file that set the variable.</dd> 
<dt><b>-writeconfig[:upgrade]</b> <i>filename</i></dt> 
<dd>(view option) For the configuration read from files (the default), write to file <i>filename</i> all configuration variables. Values that are the same as internal, compile-time defaults will be preceded by the comment character. If the <b>:upgrade</b> <i>o</i> ption is specified, then values that are the same as the internal, compile-time defaults are omitted. Variables are in the same order as the they were read from the original configuration files.</dd> 
<dt><b>-macro[:path]</b></dt> 
<dd>(view option) Macro expand the text in <i>vars</i> as the configuration language would. You can use expansion functions such as <b>$F(&lt;var&gt;)</b>. If the <b>:path</b> <i>o</i> ption is specified, treat the result as a path and return the canonical form.</dd> 
<dt><b>-mixedcase</b></dt> 
<dd>(view option) Applied only when the configuration is read from files (the default), and not when applied to a specific daemon. Print variable names with the same letter case used in the variable's definition.</dd> 
<dt><b>-local-name</b> <i>&lt;name&gt;</i></dt> 
<dd>(view option) Applied only when the configuration is read from files (the default), and not when applied to a specific daemon. Inspect the values of attributes that use local names, which is useful to distinguish which daemon when there is more than one of the particular daemon running.</dd> 
<dt><b>-subsystem</b> <i>&lt;daemon&gt;</i></dt> 
<dd>(view option) Applied only when the configuration is read from files (the default), and not when applied to a specific daemon. Specifies the subsystem or daemon name to query, with a default value of the <b>TOOL</b> subsystem.</dd> 
<dt><b>-address</b> <i>&lt;ip:port&gt;</i></dt> 
<dd>(location option) Connect to the given IP address and port number.</dd> 
<dt><b>-pool</b> <i>centralmanagerhostname[:portnumber]</i></dt> 
<dd>(location option) Use the given central manager and an optional port number to find daemons.</dd> 
<dt><b>-name</b> <i>&lt;machine_name&gt;</i></dt> 
<dd>(location option) Query the specified machine's <i>condor_master</i> daemon for its configuration. Does not function together with any of the options: <b>-dump</b>, <b>-config</b>, or <b>-verbose</b>.</dd> 
<dt><b>-master | -schedd | -startd | -collector | -negotiator</b></dt> 
<dd>(location option) The specific daemon to query.</dd> 
<dt><b>-root-config</b> <i>file</i></dt> 
<dd>(location option) Read configuration starting from <i>file</i> as the root configuration file, rather than the configuration file determined from the environment variable CONDOR_CONFIG or the usual search path. Only applies when <i>condor_config_val</i> is reading the configuration from files; it is ignored when querying a daemon.</dd> 
<dt><b>use</b> <i>category</i> [<i>:set name</i> ] [<b>-expand</b> ]</dt> 
<dd>Display information about configuration templates (see admin-manual/introduction-to-configuration:configuration templates). Specifying only a <i>category</i> will list the <i>template_names</i> available for that category. Specifying a <i>category</i> and a <i>template_name</i> will display the definition of that configuration template. Adding the <b>-expand</b> option will display the expanded definition (with macro substitutions). (<b>-expand</b> has no effect if a <i>template_name</i> is not specified.) Note that there is no dash before <b>use</b> and that spaces are not allowed next to the colon character separating <i>category</i> and <i>template_name</i>.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_config_val</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>EXAMPLES</h2>
<p>Here is a set of examples to show a sequence of operations using <i>condor_config_val</i>. To request the <i>condor_schedd</i> daemon on host perdita to display the value of the MAX_JOBS_RUNNING &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_JOBS_RUNNING&quot;&gt; configuration variable:</p> 
<pre>$ condor_config_val -name perdita -schedd MAX_JOBS_RUNNING
500
</pre>
<p>To request the <i>condor_schedd</i> daemon on host perdita to set the value of the MAX_JOBS_RUNNING &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_JOBS_RUNNING&quot;&gt; configuration variable to the value 10.</p> 
<pre>$ condor_config_val -name perdita -schedd -set &quot;MAX_JOBS_RUNNING = 10&quot;
Successfully set configuration &quot;MAX_JOBS_RUNNING = 10&quot; on
schedd perdita.cs.wisc.edu &lt;192.0.2.32:52067&gt;.
</pre>
<p>A command that will implement the change just set in the previous example.</p> 
<pre>$ condor_reconfig -schedd perdita
Sent &quot;Reconfig&quot; command to schedd perdita.cs.wisc.edu
</pre>
<p>A re-check of the configuration variable reflects the change implemented:</p> 
<pre>$ condor_config_val -name perdita -schedd MAX_JOBS_RUNNING
10
</pre>
<p>To set the configuration variable MAX_JOBS_RUNNING &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_JOBS_RUNNING&quot;&gt; back to what it was before the command to set it to 10:</p> 
<pre>$ condor_config_val -name perdita -schedd -unset MAX_JOBS_RUNNING
Successfully unset configuration &quot;MAX_JOBS_RUNNING&quot; on
schedd perdita.cs.wisc.edu &lt;192.0.2.32:52067&gt;.
</pre>
<p>A command that will implement the change just set in the previous example.</p> 
<pre>$ condor_reconfig -schedd perdita
Sent &quot;Reconfig&quot; command to schedd perdita.cs.wisc.edu
</pre>
<p>A re-check of the configuration variable reflects that variable has gone back to is value before initial set of the variable:</p> 
<pre>$ condor_config_val -name perdita -schedd MAX_JOBS_RUNNING
500
</pre>
<p>Getting a list of template_names for the <b>role</b> configuration template category:</p> 
<pre>$ condor_config_val use role
use ROLE accepts
  CentralManager
  Execute
  Personal
  Submit
</pre>
<p>Getting the definition of <b>role:personal</b> configuration template:</p> 
<pre>$ condor_config_val use role:personal
use ROLE:Personal is
    CONDOR_HOST=127.0.0.1
COLLECTOR_HOST=$(CONDOR_HOST):0
DAEMON_LIST=MASTER COLLECTOR NEGOTIATOR STARTD SCHEDD
RunBenchmarks=0
</pre>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
