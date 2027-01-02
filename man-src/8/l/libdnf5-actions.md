---
title: "libdnf5-actions(8)"
name: "libdnf5-actions"
section: "8"
letter: "l"
url: "/docs/linux/man/8-libdnf5-actions/"
description: "libdnf5-actions – Actions Plugin"
---

<p>libdnf5-actions – Actions Plugin</p> <h2>DESCRIPTION</h2>
<p>This plugin allows defining actions to be executed through libdnf5 callback hooks. Each action is hooked to one specific callback. Actions for <b>goal_resolved</b>, <b>pre_transaction</b>, and <b>post_transaction</b> callbacks may define a (glob-like) filtering rule on the package NEVRA or package files, as well as whether the package is incoming or outgoing.</p> <h2>CONFIGURATION</h2>
<p>The plugin does not extend the standard configuration. However, it reads &quot;actions&quot; files.</p>
<p>The actions files are read from the <b>&lt;libdnf5_plugins_config_dir&gt;/actions.d/</b> directory. Only files with a &quot;.actions&quot; extension are read. Action files are read in lexical order (sorted by filename) by comparing character values, ignoring locale.</p> <h2>ACTIONS FILE FORMAT</h2>
<p>Empty lines and lines that start with a '#' character (comment line) are ignored.</p>
<p>Each non-comment line defines an action and consists of five items separated by colons: <b>callback_name:package_filter:direction:options:command</b>.</p>
<p><b>callback_name</b></p> <ul> <li><b>pre_base_setup</b></li> <li><b>post_base_setup</b></li> <li><b>repos_configured</b> (added in version 1.0.0)</li> <li><b>repos_loaded</b> (added in version 1.0.0)</li> <li><b>pre_add_cmdline_packages</b> (added in version 1.0.0)</li> <li><b>post_add_cmdline_packages</b> (added in version 1.0.0)</li> <li><b>goal_resolved</b> (added in version 1.3.0)</li> <li><b>pre_transaction</b></li> <li><b>post_transaction</b></li>
</ul>
<dl> 
<dt><b><b>package_filter</b></b></dt> 
<dd>A (glob-like) filtering rule applied on the package NEVRA (also in the shortened forms) or package files. <p>An empty filter means executing the command once with no information about the package. The &quot;*&quot; filter means executing the command for each package in the transaction that matches the <b>direction</b> filter. The filter can be non-empty only for <b>goal_resolved</b>, <b>pre_transaction</b>, and <b>post_transaction</b> callbacks.</p> </dd> 
<dt><b><b>direction</b></b></dt> 
<dd>Filters packages by their direction (coming into the system/going out of the system) in a transaction. If empty, the filter is not applied. The filter can only be non-empty when combined with a non-empty <b>package_filter</b>.</dd>
</dl> <ul> <li><b>in</b> - packages coming to the system (downgrade, install, reinstall, upgrade)</li> <li><b>out</b> - packages going out of the system (upgraded, downgraded, reinstalled, removed, replaced/obsoleted)</li>
</ul>
<dl> 
<dt><b><b>options</b></b></dt> 
<dd>Options are separated by spaces. A space within an option can be written using escaping.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>enabled=&lt;value&gt;</b> - the <b>&lt;value&gt;</b> specifies when the action is enabled (added in version 0.3.0)</dd>
</dl> <ul> <li><b>1</b> - action is always enabled</li> <li><b>host-only</b> - the action is only enabled for operations on the host</li> <li><b>installroot-only</b> - the action is only enabled for operations in the alternative &quot;installroot&quot;</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>mode=&lt;value&gt;</b> - the <b>&lt;value&gt;</b> specifies the action plugin communication mode (added in version 1.2.0)</dd>
</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>plain</b> - the original and default communication mode. Data is only passed to the process via arguments</b></dt> 
<dd>when it is started. The process can send data to the actions plugin by writing to standard output.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>json</b> - this mode establishes a bidirectional communication channel between the actions plugin and</b></dt> 
<dd>the process, using a request-response model. The process writes requests to standard output and reads responses from standard input. All communication is handled in JSON format (added in version 1.2.0).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>raise_error=&lt;value&gt;</b> - the <b>&lt;value&gt;</b> specifies how action process errors are handled. What happens if the action process did not start, ended with a non-zero exit code, ended abnormally (received a signal), or an error occurred during communication (syntax error, communication interrupt, failed to process the output line in plain communication mode). If the option is not present, <b>raise_error=0</b> for backward compatibility (added in version 1.4.0).</dd>
</dl> <ul> <li><b>0</b> - the errors are logged</li> <li><b>1</b> - an exception is thrown</li>
</ul>
<dl> 
<dt><b><b>command</b></b></dt> 
<dd>Any executable file with arguments. <p>Arguments are separated by spaces. A space within an argument can be written using escaping. Escaping can also be used to prevent substitution and to pass special characters: \a, \b, \f, \n, \r, \t, \v. Unescaping of arguments is done after substitution.</p> <p>The following variables in the command will be substituted:</p> </dd>
</dl> <ul> <li><b>${pid}</b> - process ID</li> <li><b>${plugin.version}</b> - version of the actions plugin (added in version 0.3.0)</li> <li><b>${conf.&lt;option_name&gt;}</b> - option from base configuration</li> <li><b>${conf.&lt;repoid_pattern&gt;.&lt;option_name&gt;[=&lt;value_pattern&gt;]}</b> - list of &quot;repoid.option=value&quot; pairs (added in version 1.1.0)</li> <li><b>${var.&lt;variable_name&gt;}</b> - variable</li> <li><b>${tmp.&lt;actions_plugin_variable_name&gt;}</b> - variable exists only in actions plugin context</li> <li><b>${pkg.&lt;package_attribute_name&gt;}</b> - value of the package attribute</li>
</ul> <ul> <li><b>${pkg.name}</b> - package name</li> <li><b>${pkg.arch}</b> - package arch</li> <li><b>${pkg.version}</b> - package version</li> <li><b>${pkg.release}</b> - package release</li> <li><b>${pkg.epoch}</b> - package epoch</li> <li><b>${pkg.na}</b> - package name.architecture</li> <li><b>${pkg.evr}</b> - package epoch-version-release</li> <li><b>${pkg.nevra}</b> - package nevra (0 epoch is hidden)</li> <li><b>${pkg.full_nevra}</b> - package full nevra (epoch is always present) name-epoch:version-release.arch</li> <li><b>${pkg.repo_id}</b> - package repository id</li> <li><b>${pkg.license}</b> - package license</li> <li><b>${pkg.location}</b> - package relative path/location from repodata</li> <li><b>${pkg.vendor}</b> - package vendor</li> <li><b>${pkg.action}</b> - action performed on the package:</li>
</ul> <ul> <li><b>I</b> - newly installed package</li> <li><b>U</b> - package installed as an upgrade</li> <li><b>D</b> - package installed as a downgrade</li> <li><b>R</b> - package used for reinstallation</li> <li><b>E</b> - erased (removed) package from the system</li> <li><b>O</b> - replaced package (was obsoleted/upgraded/downgraded/reinstalled/removed)</li> <li><b>?</b> - package with changed installation reason</li>
</ul>
<p>The command will be evaluated for each package that matched the <b>package_filter</b> and the <b>direction</b>. However, after variable substitution, any duplicate commands will be removed and each command will only be executed once per transaction. The commands are executed in sequence. There is no parallelism. Argument substitution is performed after the previous command has completed. This allows the substitution to use the results of the previous commands. The order of execution of the commands follows the order in the action files, but may differ from the order of packages in the transaction. In other words, when you define several action lines for the same <b>package_filter</b> and <b>direction</b> these lines will be executed in the order they were defined in the action file when the <b>package_filter</b> and <b>direction</b> matches a package. However, the order of when a particular <b>package_filter</b> is invoked depends on the position of the corresponding package in the transaction.</p>
<p>The <b>repoid.option=value</b> pairs in the list are separated by the ',' character. The ',' character in the value is replaced by the escape sequence <b>&quot;\x2C&quot;</b>. If <b>value_pattern</b> is used, only pairs with the matching value are listed. The <b>repoid_pattern</b> and <b>value_pattern</b> can contain globs.</p><h2>ACTION PROCESS STANDARD OUTPUT FORMAT IN PLAIN COMMUNICATION MODE</h2>
<p>The standard output of each executed action (command) is captured and processed. Each line of output can change the value of a base configuration option, the value of a configuration option in matching repositories, or a variable. It can also set or unset one actions plugin variable. The value of this variable is available for the following commands using the <b>${tmp.&lt;actions_plugin_variable_name&gt;}</b> substitution.</p>
<p>Actions should change the repositories configuration in the <b>repos_configured</b> hook. At this point, the repositories configuration is loaded but not yet applied.</p>
<p>Since version 1.4.0, the output line can write a message to the logger, throw a stop exception and an error exception.</p> <h3>Output line format</h3> <ul> <li><b>tmp.&lt;actions_plugin_variable_name&gt;=&lt;value&gt;</b> - sets the value of action plugins variable &lt;actions_plugin_variable_name&gt;</li> <li><b>tmp.&lt;actions_plugin_variable_name&gt;</b> - removes the action plugins variable if it exists</li> <li><b>conf.&lt;option_name&gt;=&lt;value&gt;</b> - sets the value of option &lt;option_name&gt; in the base configuration</li> <li><b>conf.&lt;repoid_pattern&gt;.&lt;option_name&gt;=&lt;value&gt;</b> - sets the value of option &lt;option_name&gt; in the matching repositories (added in version 1.1.0)</li> <li><b>var.&lt;variable_name&gt;=&lt;value&gt;</b> - sets value of the variable &lt;variable_name&gt;</li> <li><b>stop=&lt;message&gt;</b> - throws a stop exception with &lt;message&gt; (added in version 1.4.0)</li> <li><b>error=&lt;message&gt;</b> - the error &lt;message&gt; is logged or throws an error exception with &lt;message&gt; if <b>raise_error=1</b> (added in version 1.4.0)</li> <li><b>log.&lt;level&gt;=&lt;message&gt;</b> - writes &lt;message&gt; to the logger with priority &lt;level&gt; (added in version 1.4.0)</li>
</ul> <p>Levels: <b>CRITICAL</b>, <b>ERROR</b>, <b>WARNING</b>, <b>NOTICE</b>, <b>INFO</b>, <b>DEBUG</b>, <b>TRACE</b></p><h2>MESSAGES IN JSON COMMUNICATION MODE</h2>
<p>The &quot;json&quot; communication mode establishes a bidirectional communication channel between the actions plugin and the process, using a request-response model. The process writes requests to standard output and reads responses from the actions plugin from standard input. All communication is handled in JSON format.</p>
<p><i>Format of a request message from the process:</i></p> 
<pre>{&quot;op&quot;:&quot;&lt;operation&gt;&quot;, &quot;domain&quot;:&quot;&lt;domain&gt;&quot;, &quot;args&quot;:{}}
</pre>
<p><i>Format of a response:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;&lt;operation_from_request&gt;&quot;, &quot;domain&quot;:&quot;&lt;domain_from_request&gt;&quot;,
  &quot;status&quot;:&quot;OK&quot;, &quot;return&quot;:{}}
</pre>
<p><i>Format of a response with an error message:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;&lt;operation_from_request&gt;&quot;, &quot;domain&quot;:&quot;&lt;domain_from_request&gt;&quot;,
  &quot;status&quot;:&quot;ERROR&quot;, &quot;message&quot;:&quot;&lt;error message&gt;&quot;}
</pre>
<h3>Supported &lt;operation&gt; values</h3> <ul> <li><b>get</b> - request to get values</li> <li><b>set</b> - request to set a value</li> <li><b>new</b> - creates a new repository configuration</li> <li><b>log</b> - writes a message to the logger (added in version 1.4.0)</li> <li><b>stop</b> - throws a stop exception with a message (added in version 1.4.0)</li> <li><b>error</b> - the error message is logged or throws an error exception with a message if <b>raise_error=1</b> (added in version 1.4.0)</li>
</ul><h3>Description of the <b>get</b> operation</h3>
<p>The <b>get</b> operation is defined for several <b>&lt;domain&gt;</b>.</p> <ul> <li><b>conf</b> - request to read the value of a configuration (global or repository configuration)</li> <li><b>vars</b> - request to read the value of variables</li> <li><b>actions_vars</b> - request to read the value of action plugin variables - these variables exist only in the actions plugin context</li> <li><b>actions_attrs</b> - allows getting the process ID and the version of the actions plugin</li> <li><b>packages</b> - request to list available and installed packages</li> <li><b>trans_packages</b> - request to list packages in the transaction</li> <li><b>cmdline_packages_paths</b> - request to list command-line packages</li>
</ul><h3>Reading a configuration value</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;&lt;name&gt;&quot;}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;&lt;repo_id&gt;.&lt;name&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;&lt;repo_id&gt;.&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;&lt;error message&gt;&quot;}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;name&gt;</b> - the name of a global configuration option or a repository configuration option if <b>&lt;repo_id&gt;</b> is specified</li> <li><b>&lt;repo_id&gt;</b> - the repository ID; in a request, it can contain globs, in which case the value of the configuration option is read for all matching repositories</li> <li><b>&lt;value&gt;</b> - the read value of the configuration option</li> <li><b>&lt;error message&gt;</b> - error message</li>
</ul><p>When using <b>&lt;repo_id&gt;</b>, the number of <b>keys_val</b> items in the response depends on the number of matching repositories.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;countme&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;countme&quot;, &quot;value&quot;:&quot;0&quot;}]}}
{&quot;op&quot;: &quot;get&quot;, &quot;domain&quot;: &quot;conf&quot;, &quot;args&quot;: {&quot;key&quot;: &quot;*.enabled&quot;}}
{&quot;op&quot;: &quot;reply&quot;, &quot;requested_op&quot;: &quot;get&quot;, &quot;domain&quot;: &quot;conf&quot;, &quot;status&quot;: &quot;OK&quot;,
  &quot;return&quot;: {
    &quot;keys_val&quot;: [{&quot;key&quot;: &quot;dnf-ci-fedora.enabled&quot;, &quot;value&quot;: &quot;1&quot;},
                 {&quot;key&quot;: &quot;dnf-ci-fedora-updates.enabled&quot;, &quot;value&quot;: &quot;1&quot;},
                 {&quot;key&quot;: &quot;dnf-ci-thirdparty.enabled&quot;, &quot;value&quot;: &quot;0&quot;},
                 {&quot;key&quot;: &quot;test-repo.enabled&quot;, &quot;value&quot;: &quot;0&quot;}]}}
</pre>
<h3>Reading a variable value</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;&lt;name&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[{&quot;name&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;name&gt;</b> - the name of the variable; in a request, it can contain globs, in which case the value of all matching variables will be read</li> <li><b>&lt;value&gt;</b> - the read value of the variable</li>
</ul><p>The number of <b>vars</b> items in the response depends on the number of matching variables.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;test_var*&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[{&quot;name&quot;:&quot;test_var1&quot;, &quot;value&quot;:&quot;value1&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;nonexist_var&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[]}}
</pre>
<h3>Reading an action variable value</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;&lt;name&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;actions_vars&quot;:[{&quot;name&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;name&gt;</b> - the name of the action variable; in a request, it can contain globs, in which case the value of all matching action variables will be read</li> <li><b>&lt;value&gt;</b> - the read value of the action variable</li>
</ul><p>The number of <b>actions_vars</b> items in the response depends on the number of matching action variables.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;test_actions_var*&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;actions_vars&quot;:[{&quot;name&quot;:&quot;test_actions_var1&quot;, &quot;value&quot;:&quot;value1&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;nonexist_var&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;actions_vars&quot;:[]}}
</pre>
<h3>Reading an action attribute value</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_attrs&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;&lt;name&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_attrs&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;actions_attrs&quot;:[{&quot;key&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
</pre>
<p><i>Description:</i></p> <dl> 
<dt>•</dt> 
<dd><b>&lt;name&gt;</b> - the name of the action attribute; in a request, it can contain globs, in which case the value of all matching actions plugin attributes will be read. Currently, two attributes are supported: <b>pid</b> and <b>version</b>.</dd>
</dl> <ul> <li><b>pid</b> - the process ID of the actions plugin</li> <li><b>version</b> - the version of the actions plugin, a string in the format <b>MAJOR.MINOR.MICRO</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>&lt;value&gt;</b> - the read value of the action attribute</dd>
</dl><p>The number of <b>actions_attrs</b> items in the response depends on the number of matching action attributes.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_attrs&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;*&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_attrs&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{
    &quot;actions_attrs&quot;:[{&quot;key&quot;:&quot;pid&quot;, &quot;value&quot;:&quot;523&quot;},
                     {&quot;key&quot;:&quot;version&quot;, &quot;value&quot;:&quot;1.4.0&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_attrs&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;nonexist_attribute&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;actions_attrs&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;actions_attrs&quot;:[]}}
</pre>
<h3>Getting available, installed, and transaction packages</h3>
<p>The <b>packages</b> domain is used to get available and installed packages. The <b>trans_packages</b> domain is used to get packages in the transaction. The <b>trans_packages</b> domain can only be used in <b>goal_resolved</b>, <b>pre_transaction</b>, and <b>post_transaction</b> callbacks.</p>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;],
  &quot;params&quot;:[{&quot;key&quot;:&quot;&lt;param_name&gt;&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;],
  &quot;filters&quot;:[{&quot;key&quot;:&quot;&lt;filter_name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;, &quot;operator&quot;:&quot;&lt;cmp_operator&gt;&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;],
  &quot;params&quot;:[{&quot;key&quot;:&quot;&lt;param_name&gt;&quot;}],
  &quot;filters&quot;:[{&quot;key&quot;:&quot;&lt;filter_name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;, &quot;operator&quot;:&quot;&lt;cmp_operator&gt;&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;],
  &quot;params&quot;:[{&quot;key&quot;:&quot;&lt;param_name&gt;&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;],
  &quot;filters&quot;:[{&quot;key&quot;:&quot;&lt;filter_name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;, &quot;operator&quot;:&quot;&lt;cmp_operator&gt;&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;, &quot;args&quot;:{&quot;output&quot;:[&quot;&lt;pkg_attr&gt;&quot;],
  &quot;params&quot;:[{&quot;key&quot;:&quot;&lt;param_name&gt;&quot;}],
  &quot;filters&quot;:[{&quot;key&quot;:&quot;&lt;filter_name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;, &quot;operator&quot;:&quot;&lt;cmp_operator&gt;&quot;}]}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;packages&quot;:[{&quot;&lt;pkg_attr&gt;&quot;:&quot;&lt;attr_value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;trans_packages&quot;:[{&quot;&lt;pkg_attr&gt;&quot;:&quot;&lt;attr_value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;&lt;error message&gt;&quot;}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;&lt;error message&gt;&quot;}
</pre>
<p><i>Description:</i></p> <dl> 
<dt>•</dt> 
<dd><b>&lt;pkg_attr&gt;</b> - package attribute to return; the array can contain multiple attributes <p>General attributes</p> </dd>
</dl> <ul> <li><b>name</b> - package name</li> <li><b>arch</b> - package arch</li> <li><b>version</b> - package version</li> <li><b>release</b> - package release</li> <li><b>epoch</b> - package epoch</li> <li><b>na</b> - package name.architecture</li> <li><b>evr</b> - package epoch-version-release</li> <li><b>nevra</b> - package nevra (0 epoch is hidden)</li> <li><b>full_nevra</b> - package full nevra (epoch is always present) name-epoch:version-release.arch</li> <li><b>download_size</b> - filesize of package</li> <li><b>install_size</b> - size the package should occupy after installing on disk</li> <li><b>repo_id</b> - package repository id</li> <li><b>license</b> - package license</li> <li><b>location</b> - package relative path/location from repodata</li> <li><b>vendor</b> - package vendor</li>
</ul>
<p>Attributes usable only with the <b>trans_packages</b> domain</p> <dl> 
<dt>•</dt> 
<dd><b>action</b> - action performed on the package</dd>
</dl> <ul> <li><b>I</b> - newly installed package</li> <li><b>U</b> - package installed as an upgrade</li> <li><b>D</b> - package installed as a downgrade</li> <li><b>R</b> - package used for reinstallation</li> <li><b>E</b> - erased (removed) package from the system</li> <li><b>O</b> - replaced package (was obsoleted/upgraded/downgraded/reinstalled/removed)</li> <li><b>?</b> - package with changed installation reason</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>direction</b> - package direction in transaction</dd>
</dl>
 <ul> <li><b>IN</b> - packages coming to the system (downgrade, install, reinstall, upgrade)</li> <li><b>OUT</b> - packages going out of the system (upgraded, downgraded, reinstalled, removed, replaced/obsoleted)</li>
</ul>
<ul> <li><b>&lt;param_name&gt;</b> - one of <b>IGNORE_EXCLUDES</b>, <b>IGNORE_MODULAR_EXCLUDES</b>, <b>IGNORE_REGULAR_EXCLUDES</b>, <b>IGNORE_REGULAR_CONFIG_EXCLUDES</b>, <b>IGNORE_REGULAR_USER_EXCLUDES</b></li> <li><b>&lt;filter_name&gt;</b> - name of package attribute to filter; the array can contain multiple attributes <p>General attributes</p> </li>
</ul> <ul> <li><b>name</b> - filter packages by name, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>arch</b> - filter packages by arch, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>version</b> - filter packages by version, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>release</b> - filter packages by release, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>epoch</b> - filter packages by epoch, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>nevra</b> - filter packages by nevra (0 epoch is hidden), uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>repo_id</b> - filter packages by repository id, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>available</b> - filter available packages</li> <li><b>installed</b> - filter installed packages</li> <li><b>userinstalled</b> - filter user installed packages</li> <li><b>installonly</b> - filter installonly packages</li> <li><b>description</b> - filter packages by description, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>file</b> - filter packages by files they contain, uses <b>&lt;value&gt;</b> and <b>&lt;cmp_operator&gt;</b></li> <li><b>upgradable</b> - filter installed packages for which there are available upgrades</li> <li><b>upgrades</b> - filter available packages that are upgrades to installed packages</li> <li><b>downgradable</b> - filter installed packages for which there are available downgrades</li> <li><b>downgrades</b> - filter available packages that are downgrades to installed packages</li>
</ul>
<p>Attributes usable only with the <b>trans_packages</b> domain</p> <dl> 
<dt>•</dt> 
<dd><b>direction</b> - filters packages by their direction in a transaction, uses <b>&lt;value&gt;</b>; supported values:</dd>
</dl>
 <ul> <li><b>IN</b> - packages coming to the system (downgrade, install, reinstall, upgrade)</li> <li><b>OUT</b> - packages going out of the system (upgraded, downgraded, reinstalled, removed, replaced/obsoleted)</li>
</ul>
<ul> <li><b>&lt;value&gt;</b> - a value used by some filters; the type of comparison depends on the <b>&lt;cmp_operator&gt;</b></li> <li><b>&lt;cmp_operator&gt;</b> - the operator used by the filter to evaluate a match with <b>&lt;value&gt;</b>; if not specified, <b>EQ</b> is assumed</li> <li><b>&lt;attr_value&gt;</b> - the value of the package attribute</li> <li><b>&lt;error message&gt;</b> - error message</li>
</ul><p>The number of <b>packages</b> and <b>trans_packages</b> items in the response depends on the number of matching packages.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;,
  &quot;args&quot;:{
    &quot;params&quot;:[{&quot;key&quot;:&quot;IGNORE_EXCLUDES&quot;}],
    &quot;filters&quot;:[{&quot;key&quot;:&quot;name&quot;, &quot;value&quot;:&quot;lame*&quot;, &quot;operator&quot;:&quot;GLOB&quot;}],
    &quot;output&quot;:[&quot;nevra&quot;]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;status&quot;:&quot;OK&quot;, &quot;return&quot;:{&quot;packages&quot;:[
  { &quot;nevra&quot;:&quot;lame-3.100-5.fc29.src&quot; }, { &quot;nevra&quot;:&quot;lame-3.100-5.fc29.x86_64&quot; },
  { &quot;nevra&quot;:&quot;lame-libs-3.100-5.fc29.x86_64&quot; }, { &quot;nevra&quot;:&quot;lame-3.100-4.fc29.src&quot; },
  { &quot;nevra&quot;:&quot;lame-3.100-4.fc29.x86_64&quot; }, { &quot;nevra&quot;:&quot;lame-libs-3.100-4.fc29.x86_64&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;,
  &quot;args&quot;:{
    &quot;params&quot;:[{&quot;key&quot;:&quot;UNKNOWN&quot;}],
    &quot;filters&quot;:[{&quot;key&quot;:&quot;name&quot;, &quot;value&quot;:&quot;lame*&quot;, &quot;operator&quot;:&quot;GLOB&quot;}],
    &quot;output&quot;:[&quot;nevra&quot;]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;packages&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;Bad key \&quot;UNKNOWN\&quot; for params&quot;}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;,
  &quot;args&quot;:{
    &quot;filters&quot;:[{&quot;key&quot;:&quot;direction&quot;, &quot;value&quot;:&quot;IN&quot;}, {&quot;key&quot;:&quot;arch&quot;, &quot;value&quot;:&quot;x86_64&quot;}],
    &quot;output&quot;:[&quot;action&quot;, &quot;name&quot;, &quot;version&quot;, &quot;repo_id&quot;]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;trans_packages&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{
    &quot;trans_packages&quot;:[
      {&quot;action&quot;:&quot;I&quot;, &quot;name&quot;:&quot;glibc&quot;, &quot;version&quot;:&quot;2.28&quot;, &quot;repo_id&quot;:&quot;dnf-ci-fedora-updates&quot;},
      {&quot;action&quot;:&quot;I&quot;, &quot;name&quot;:&quot;glibc-all-langpacks&quot;, &quot;version&quot;:&quot;2.28&quot;, &quot;repo_id&quot;:&quot;dnf-ci-fedora-updates&quot;},
      {&quot;action&quot;:&quot;I&quot;, &quot;name&quot;:&quot;glibc-common&quot;, &quot;version&quot;:&quot;2.28&quot;, &quot;repo_id&quot;:&quot;dnf-ci-fedora-updates&quot;},
      {&quot;action&quot;:&quot;I&quot;, &quot;name&quot;:&quot;filesystem&quot;, &quot;version&quot;:&quot;3.9&quot;, &quot;repo_id&quot;:&quot;dnf-ci-fedora&quot;}]}}
</pre>
<h3>Getting paths of command-line specified packages</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;cmdline_packages_paths&quot;, &quot;args&quot;:{}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;cmdline_packages_paths&quot;, &quot;args&quot;:{
  &quot;filters&quot;:[{&quot;key&quot;:&quot;path&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;cmdline_packages_paths&quot;, &quot;args&quot;:{
  &quot;filters&quot;:[{&quot;key&quot;:&quot;path&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;, &quot;operator&quot;:&quot;&lt;cmp_operator&gt;&quot;}]}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;cmdline_packages_paths&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;cmdline_packages_paths&quot;:[&quot;&lt;pkg_path&gt;&quot;]}}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;value&gt;</b> - if specified, it will only return paths matching the given pattern; the comparison type depends on <b>&lt;cmp_operator&gt;</b></li> <li><b>&lt;cmp_operator&gt;</b> - the operator to evaluate whether the path matches the pattern in <b>&lt;value&gt;</b>; if not specified, <b>EQ</b> is assumed</li> <li><b>&lt;pkg_path&gt;</b> - the path to the package specified on the command line</li>
</ul><p>The number of <b>cmdline_packages_paths</b> items in the response depends on the number of matching package paths on the command line.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;cmdline_packages_paths&quot;,
  &quot;args&quot;:{&quot;filters&quot;:[{&quot;key&quot;:&quot;path&quot;, &quot;value&quot;:&quot;/local/*&quot;, &quot;operator&quot;:&quot;GLOB&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;get&quot;, &quot;domain&quot;:&quot;cmdline_packages_paths&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;cmdline_packages_paths&quot;:[&quot;/local/packageB.rpm&quot;, &quot;/local/packageC.rpm&quot;]}}
</pre>
<h3>Supported compare operators</h3>
<p>Some <b>get</b> operations support <b>&lt;cmp_operator&gt;</b>. The actions plugin supports the following compare operators:</p> <ul> <li><b>EQ</b> - exact equality of arguments</li> <li><b>IEQ</b> - string equality, case-insensitive comparison</li> <li><b>GT</b> - greater than</li> <li><b>GTE</b> - greater than or equal to</li> <li><b>LT</b> - less than</li> <li><b>LTE</b> - less than or equal to</li> <li><b>CONTAINS</b> - contains a substring</li> <li><b>ICONTAINS</b> - contains a substring, case-insensitive search</li> <li><b>STARTSWITH</b> - starts with a substring</li> <li><b>ISTARTSWITH</b> - starts with a substring, case-insensitive comparison</li> <li><b>ENDSWITH</b> - ends with a substring</li> <li><b>IENDSWITH</b> - ends with a substring, case-insensitive comparison</li> <li><b>REGEX</b> - matches a regular expression</li> <li><b>IREGEX</b> - matches a regular expression, case-insensitive evaluation</li> <li><b>GLOB</b> - matches a glob pattern</li> <li><b>IGLOB</b> - matches a glob pattern, case-insensitive evaluation</li>
</ul><p>The meaning of any operator can be inverted by using the <b>NOT_</b> prefix. Examples: <b>NOT_EQ</b>, <b>NOT_GT</b>.</p> <h3>Description of the <b>set</b> operation</h3>
<p>The <b>set</b> operation is defined for several <b>&lt;domain&gt;</b>.</p> <ul> <li><b>conf</b> - request to set a configuration value (global or repository configuration)</li> <li><b>vars</b> - request to set a variable value</li> <li><b>actions_vars</b> - request to set an action plugin variable - these variables exist only in the actions plugin context</li>
</ul><h3>Setting a configuration value</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}}
{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;&lt;repo_id&gt;.&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;&lt;repo_id&gt;.&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;&lt;error message&gt;&quot;}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;name&gt;</b> - the name of a global configuration option or a repository configuration option if <b>&lt;repo_id&gt;</b> is specified</li> <li><b>&lt;repo_id&gt;</b> - the repository ID; in a request, it can contain globs, in which case the value of the configuration option is set for all matching repositories</li> <li><b>&lt;value&gt;</b> - in the request, the value to be set; in the response, the actual value after being set</li> <li><b>&lt;error message&gt;</b> - error message</li>
</ul><p>When using <b>&lt;repo_id&gt;</b>, the number of <b>keys_val</b> items in the response depends on the number of matching repositories.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;countme&quot;, &quot;value&quot;:&quot;1&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;countme&quot;, &quot;value&quot;:&quot;1&quot;}]}}
{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;args&quot;:{&quot;key&quot;:&quot;dnf-ci-fedora*.enabled&quot;, &quot;value&quot;:&quot;1&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;conf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{
    &quot;keys_val&quot;:[{&quot;key&quot;:&quot;dnf-ci-fedora.enabled&quot;, &quot;value&quot;:&quot;1&quot;},
                {&quot;key&quot;:&quot;dnf-ci-fedora-updates.enabled&quot;, &quot;value&quot;:&quot;1&quot;}]}}
</pre>
<h3>Setting a variable value</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}}
{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;&lt;name&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[{&quot;name&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[{&quot;name&quot;:&quot;&lt;name&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;&lt;error message&gt;&quot;}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;name&gt;</b> - the name of the variable</li> <li><b>&lt;value&gt;</b> - in the request, the value to be set; if not specified, it means the variable should be removed. In the response, the actual value after being set; if not specified, the variable did not exist or was removed</li> <li><b>&lt;error message&gt;</b> - error message</li>
</ul><p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;test_var1&quot;, &quot;value&quot;:&quot;value1&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[{&quot;name&quot;:&quot;test_var1&quot;, &quot;value&quot;:&quot;value1&quot;}]}}
</pre>
<h3>Setting an action variable value</h3>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}}
{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;&lt;name&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[{&quot;name&quot;:&quot;&lt;name&gt;&quot;, &quot;value&quot;:&quot;&lt;value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;vars&quot;:[{&quot;name&quot;:&quot;&lt;name&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;&lt;error message&gt;&quot;}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;name&gt;</b> - the name of the action variable</li> <li><b>&lt;value&gt;</b> - in the request, the value to be set; if not specified, it means the variable should be removed. In the response, the actual value after being set; if not specified, the variable did not exist or was removed</li> <li><b>&lt;error message&gt;</b> - error message</li>
</ul><p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;args&quot;:{&quot;name&quot;:&quot;test_actions_var1&quot;, &quot;value&quot;:&quot;value1&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;set&quot;, &quot;domain&quot;:&quot;actions_vars&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;actions_vars&quot;:[{&quot;name&quot;:&quot;test_actions_var1&quot;, &quot;value&quot;:&quot;value1&quot;}]}}
</pre>
<h3>Description of the <b>new</b> operation</h3>
<p>The <b>new</b> operation creates a new repository configuration. It can be used only in the <b>repos_configured</b> callback.</p>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;new&quot;, &quot;domain&quot;:&quot;repoconf&quot;,
  &quot;args&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;repo_id&quot;, &quot;value&quot;:&quot;&lt;repo_id&gt;&quot;},
                      {&quot;key&quot;:&quot;&lt;repo_opt&gt;&quot;, &quot;value&quot;:&quot;&lt;opt_value&gt;&quot;}]}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;new&quot;, &quot;domain&quot;:&quot;repoconf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{&quot;keys_val&quot;:[{&quot;key&quot;:&quot;repo_id&quot;, &quot;value&quot;:&quot;&lt;repo_id&gt;&quot;},
                        {&quot;key&quot;:&quot;&lt;repo_opt&gt;&quot;, &quot;value&quot;:&quot;&lt;opt_value&gt;&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;new&quot;, &quot;domain&quot;:&quot;repoconf&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;&lt;error_message&gt;&quot;}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;repo_id&gt;</b> - repository ID</li> <li><b>&lt;repo_opt&gt;</b> - any existing repository configuration option</li> <li><b>&lt;opt_value&gt;</b> - the value to be set for the configuration option</li>
</ul><p>The <b>keys_val</b> field must contain at least one element - specifying the <b>repo_id</b> is mandatory. Setting other repository configuration options is optional. If the <b>enabled</b> option is not present, the repository is disabled by default. The response contains the same keys as the request and their actual values.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;new&quot;, &quot;domain&quot;:&quot;repoconf&quot;,
  &quot;args&quot;:{
    &quot;keys_val&quot;:[{&quot;key&quot;:&quot;repo_id&quot;, &quot;value&quot;:&quot;test-repo&quot;},
                {&quot;key&quot;:&quot;name&quot;, &quot;value&quot;:&quot;Test repository&quot;},
                {&quot;key&quot;:&quot;enabled&quot;, &quot;value&quot;:&quot;false&quot;},
                {&quot;key&quot;:&quot;baseurl&quot;, &quot;value&quot;:&quot;https://xyz.com/rpm&quot;}]}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;new&quot;, &quot;domain&quot;:&quot;repoconf&quot;, &quot;status&quot;:&quot;OK&quot;,
  &quot;return&quot;:{
    &quot;keys_val&quot;:[{&quot;key&quot;:&quot;repo_id&quot;, &quot;value&quot;:&quot;test-repo&quot;},
                {&quot;key&quot;:&quot;name&quot;, &quot;value&quot;:&quot;Test repository&quot;},
                {&quot;key&quot;:&quot;enabled&quot;, &quot;value&quot;:&quot;0&quot;},
                {&quot;key&quot;:&quot;baseurl&quot;, &quot;value&quot;:&quot;https://xyz.com/rpm&quot;}]}}
</pre>
<h3>Description of the <b>log</b> operation</h3>
<p>The <b>log</b> operation writes a message to the logger.</p>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;log&quot;, &quot;args&quot;:{&quot;level&quot;:&quot;&lt;level&gt;&quot;, &quot;message&quot;:&quot;&lt;message&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;log&quot;, &quot;domain&quot;:&quot;log&quot;, &quot;status&quot;:&quot;OK&quot;}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;log&quot;, &quot;domain&quot;:&quot;log&quot;, &quot;status&quot;:&quot;ERROR&quot;,
  &quot;message&quot;:&quot;Unknown log level '&lt;level_from_request&gt;'&quot;}
</pre>
<p><i>Description:</i></p> <ul> <li><b>&lt;level&gt;</b> - <b>CRITICAL</b>, <b>ERROR</b>, <b>WARNING</b>, <b>NOTICE</b>, <b>INFO</b>, <b>DEBUG</b>, <b>TRACE</b></li> <li><b>&lt;message&gt;</b> - text to be written to the log</li> <li><b>&lt;level_from_request&gt;</b> - the level from the request, if it contains an unsupported value</li>
</ul><p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;log&quot;, &quot;args&quot;:{&quot;level&quot;:&quot;WARNING&quot;, &quot;message&quot;:&quot;My warning message&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;log&quot;, &quot;domain&quot;:&quot;log&quot;, &quot;status&quot;:&quot;OK&quot;}
</pre>
<h3>Description of the <b>stop</b> operation</h3>
<p>The <b>stop</b> operation throws a stop exception with a message.</p>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;stop&quot;, &quot;args&quot;:{&quot;message&quot;:&quot;&lt;message&gt;&quot;}}
</pre>
<p><i>Description:</i></p> <dl> 
<dt>•</dt> 
<dd><b>&lt;message&gt;</b> - text to be included in the stop exception</dd>
</dl><p>After this request, the application is expected to terminate. The actions plugin does not send a response but closes the communication channel - pipes connected to the standard output and input of the process.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;stop&quot;, &quot;args&quot;:{&quot;message&quot;:&quot;I want to stop the task&quot;}}
</pre>
<h3>Description of the <b>error</b> operation</h3>
<p>The <b>error</b> operation logs the error message or throws an error exception with a message if <b>raise_error=1</b>.</p>
<p><i>Request format:</i></p> 
<pre>{&quot;op&quot;:&quot;error&quot;, &quot;args&quot;:{&quot;message&quot;:&quot;&lt;message&gt;&quot;}}
</pre>
<p><i>Response format:</i></p> 
<pre>{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;error&quot;, &quot;domain&quot;:&quot;error&quot;, &quot;status&quot;:&quot;OK&quot;}
</pre>
<p><i>Description:</i></p> <dl> 
<dt>•</dt> 
<dd><b>&lt;message&gt;</b> - text written to the log or included in the error exception if <b>raise_error=1</b></dd>
</dl><p>If <b>raise_error=1</b>, the application is expected to terminate. The actions plugin does not send a response but closes the communication channel - pipes connected to the standard output and input of the process.</p>
<p><i>Example:</i></p> 
<pre>{&quot;op&quot;:&quot;error&quot;, &quot;args&quot;:{&quot;message&quot;:&quot;Error in action process 1&quot;}}
{&quot;op&quot;:&quot;reply&quot;, &quot;requested_op&quot;:&quot;error&quot;, &quot;domain&quot;:&quot;error&quot;, &quot;status&quot;:&quot;OK&quot;}
</pre>
<h2>AN EXAMPLE ACTIONS FILE:</h2> 
<pre># Prints header with process id
pre_base_setup::::/usr/bin/sh -c echo\ -------------------------------------\ &gt;&gt;/tmp/actions-trans.log
pre_base_setup::::/usr/bin/sh -c date\ &gt;&gt;/tmp/actions-trans.log
pre_base_setup::::/usr/bin/sh -c echo\ libdnf5\ pre_base_setup\ was\ called.\ Process\ ID\ =\ '${pid}'.\ &gt;&gt;/tmp/actions-trans.log
pre_base_setup:::enabled=installroot-only:/usr/bin/sh -c echo\ run\ in\ alternative\ &quot;installroot&quot;:\ installroot\ =\ '${conf.installroot}'\ &gt;&gt;/tmp/actions-trans.log
# Prints the value of the configuration option &quot;defaultyes&quot;.
pre_base_setup::::/usr/bin/sh -c echo\ pre_base_setup:\ conf.defaultyes=${conf.defaultyes}\ &gt;&gt;/tmp/actions.log
# Prints a message that the &quot;post_base_setup&quot; callback was called.
post_base_setup::::/usr/bin/sh -c echo\ libdnf5\ post_base_setup\ was\ called.\ &gt;&gt;/tmp/actions-trans.log
# Executes the &quot;add_new_repo&quot; application with json communication.
# This application, for instance, can add new repository configurations.
repos_configured:::mode=json:/usr/local/bin/add_new_repo
# Prints a list of configured repositories with their enable state.
repos_configured::::/usr/bin/sh -c echo\ Repositories:\ ${conf.*.enabled}\ &gt;&gt;/tmp/repos.log
# Prints a list of repositories that use the http protocol in baseurl.
repos_configured::::/usr/bin/sh -c echo\ &quot;${conf.*.baseurl=*http://*}&quot;\ &gt;&gt;/tmp/baseurl_http.log
# Disables all repositories whose id starts with &quot;rpmfusion&quot;.
repos_configured::::/usr/bin/sh -c echo\ conf.rpmfusion*.enabled=0
# Executes the &quot;check_transaction&quot; application with json communication, terminating if the application encounters an error.
# This application, for instance, can check for forbidden packages within a transaction and send a stop message.
pre_transaction:::mode=json raise_error=1:/usr/local/bin/check_transaction
# Prints the information about the start of the transaction.
# Since package_filter is empty, it executes the commands once.
pre_transaction::::/usr/bin/sh -c echo\ Transaction\ start.\ Packages\ in\ transaction:\ &gt;&gt;/tmp/actions-trans.log
# Logs all packages (package action, full_nevra, repo id) in transaction into a file.
# Uses the shell command &quot;echo&quot; and redirection to a file.
pre_transaction:*:::/usr/bin/sh -c echo\ '${pkg.action}'\ '${pkg.full_nevra}'\ '${pkg.repo_id}'\ &gt;&gt;/tmp/actions-trans.log
# Prints the date and time and information about the end of the transaction.
# Since package_filter is empty, it executes the commands once.
post_transaction::::/usr/bin/sh -c date\ &gt;&gt;/tmp/actions-trans.log
post_transaction::::/usr/bin/sh -c echo\ Transaction\ end.\ Repositories\ used\ in\ the\ transaction:\ &gt;&gt;/tmp/actions-trans.log
# Logs all the repositories from which packages were used in the transaction to install on the system.
# Each repository will be listed only once, even if multiple packages from the same repository were used.
# The same command (after variables substitution) is executed only once per transaction.
post_transaction:*:in::/usr/bin/sh -c echo\ '${pkg.repo_id}'\ &gt;&gt;/tmp/actions-trans.log
# ==============================================================================================
# The next two actions emulate the DNF4 snapper plugin. It uses the &quot;snapper&quot; command-line program.
# Creates a snapshot description and saves it to the &quot;tmp.snapper_descr&quot; variable.
pre_transaction::::/usr/bin/sh -c echo\ &quot;tmp.snapper_descr=$(ps\ -o\ command\ --no-headers\ -p\ '${pid}')&quot;
# Creates pre snapshot before the transaction and stores the snapshot number in the &quot;tmp.snapper_pre_number&quot; variable.
pre_transaction::::/usr/bin/sh -c echo\ &quot;tmp.snapper_pre_number=$(snapper\ create\ -t\ pre\ -p\ -d\ '${tmp.snapper_descr}')&quot;
# If the variable &quot;tmp.snapper_pre_number&quot; exists, it creates post snapshot after the transaction and removes the used variables.
post_transaction::::/usr/bin/sh -c [\ -n\ &quot;${tmp.snapper_pre_number}&quot;\ ]\ &amp;&amp;\ snapper\ create\ -t\ post\ --pre-number\ &quot;${tmp.snapper_pre_number}&quot;\ -d\ &quot;${tmp.snapper_descr}&quot;\ ;\ echo\ tmp.snapper_pre_number\ ;\ echo\ tmp.snapper_descr
</pre>
<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
