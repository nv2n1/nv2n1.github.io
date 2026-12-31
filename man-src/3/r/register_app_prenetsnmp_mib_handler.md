---
title: "register_app_prenetsnmp_mib_handler(3)"
name: "register_app_prenetsnmp_mib_handler"
section: "3"
letter: "r"
url: "/docs/linux/man/3-register_app_prenetsnmp_mib_handler/"
description: "register_app_prenetsnmp_mib_handler – netsnmp_config_api functions"
---

<p>register_config_handler, register_const_config_handler, register_prenetsnmp_mib_handler, unregister_config_handler, register_mib_handlers, unregister_all_config_handlers, register_app_config_handler, register_app_prenetsnmp_mib_handler, unregister_app_config_handler, read_configs, read_premib_configs, read_config_print_usage, config_perror, config_pwarn - netsnmp_config_api functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net-snmp/config_api.h&gt;</code></pre><h3>Config Handlers</h3><pre><code>struct config_line *
register_config_handler(const char *filePrefix,
const char *token,
void (*parser)(const char *, char *),
void (*releaser)(void),
const char *usageLine);
struct config_line *
register_const_config_handler(const char *filePrefix,
const char *token,
void (*parser)(const char *, const char *),
void (*releaser)(void),
const char *usageLine);
struct config_line *
register_prenetsnmp_mib_handler(const char *filePrefix,
const char *token,
void (*parser)(const char *, char *),
void (*releaser)(void),
const char *usageLine);
void unregister_config_handler(const char *filePrefix,
const char *token);
void register_mib_handlers(void);
void unregister_all_config_handlers(void);</code></pre><h3>Application Handlers</h3><pre><code>struct config_line *
register_app_config_handler(const char *token,
void (*parser)(const char *, char *),
void (*releaser)(void),
const char *usageLine);
struct config_line *
register_app_prenetsnmp_mib_handler(const char *token,
void (*parser)(const char *, char *),
void (*releaser)(void),
const char *usageLine);
void unregister_app_config_handler(const char *token);</code></pre><h3>Reading Configuration Files</h3><pre><code>void read_premib_configs(void);
void read_configs(void);</code></pre><h3>Help Strings and Errors</h3><pre><code>void read_config_print_usage(char *lead);
void config_pwarn(const char *string);
void config_perror(const char *string);</code></pre><h2>DESCRIPTION</h2>
<p>The functions are a fairly extensible system of parsing various configuration files at the run time of an application. The configuration file flow is broken into the following phases:</p> <dl> 
<dt>1.</dt> 
<dd>Registration of handlers.</dd> 
<dt>2.</dt> 
<dd>Reading of the configuration files for pre-MIB parsing requirements.</dd> 
<dt>3.</dt> 
<dd>Reading and parsing of the textual MIB files.</dd> 
<dt>4.</dt> 
<dd>Reading of the configuration files for configuration directives.</dd> 
<dt>5.</dt> 
<dd>Optionally re-reading the configuration files at a future date.</dd>
</dl> <p>The idea is that the calling application is able to register <i>handlers</i> for certain <i>tokens</i> specified in certain named <i>configuration files.</i> The <b>read_configs()</b> function can then be called to look for all relevant configuration files, match the first word on each line against the list of registered tokens and pass the remainder of the line to the appropriate registered handler.</p> <h2>REGISTERING A HANDLER</h2>
<dl> 
<dt><b>register_config_handler()</b></dt> 
<dd>Registers a configuration handler routine, which should be called to process configuration directives starting with the specified token. For example:</dd>
</dl>
 <p>register_config_handler(&quot;snmp&quot;, &quot;exampleToken&quot;, example_handler, NULL, &quot;ARG1 [ARG2]&quot;);</p> <dl> 
 
<dd>would register the <b>example_handler()</b> function so that it will get called every time the first word of a line in the <i>snmp.conf</i> configuration file(s) matches &quot;exampleToken&quot;. <br/> Calling the appropriate handlers to process the configuration file directives is the responsibility of <b>read_configs()</b> (see below).</dd>
</dl>
<dl> 
<dt><b>register_const_config_handler()</b></dt> 
<dd>Similar to the <b>register_config_handler()</b> function, but the parser routine is explicitly constrained to not modify the string being parsed.</dd> 
<dt><b>register_prenetsnmp_mib_handler()</b></dt> 
<dd>Similar to the <b>register_config_handler()</b> function, but the registered handler routine will be called <i>before</i> the textual MIBs are read in. This is typically used for tokens that will affect the configuration of the MIB parser, and will normally only be used within the SNMP library itself.</dd> 
<dt><b>register_mib_handlers()</b></dt> 
<dd>Initialisation routine to register the internal SNMP library configuration handlers.</dd> 
<dt><b>unregister_config_handler()</b></dt> 
<dd>Removes the registered configuration handler for the specified <i>filePrefix</i> and <i>token</i>.</dd> 
<dt><b>unregister_all_config_handlers()</b></dt> 
<dd>Removes all registered configuration handlers.  </dd>
</dl> <h3>Token Handlers</h3>
<p>Handler functions should have the following signature:</p>

<p><b>void handler(const char *</b><i>token</i><b>, char *</b><i>line</i><b>);</b>
<br/>
or
<br/>
<b>void handler(const char *</b><i>token</i><b>, const char *</b><i>line</i><b>);</b> br (if registered using <i>register_const_config_handler</i>)</p>
<p>The function will be called with two arguments, the first being the token that triggered the call to this function (i.e. the token used when registering the handler), and the second being the remainder of the configuration file line (i.e. everything following the white space following the matched token).</p>
 <h3>Freeing Handlers</h3>
<p>If the token handler function dynamically allocates resources when processing a configuration entry, then these may need to be released before re-reading the configuration files. If the fourth parameter ( <i>releaser</i> ) passed to <b>register_config_handler</b> is non-NULL, then this specifies a function to be called before re-reading the configuration files. This function should free any resources allocated by the token handler function and reset its notion of the configuration to its default. The token handler function can then safely be called again. No arguments are passed to the resource-freeing function. <br/> Note that this function is not called when the handler is unregistered individually (but <i>is</i> called as part of <b>unregister_all_config_handlers()</b> ).</p>
 <h3>Application Handlers</h3>
<dl> 
<dt><b>register_app_config_handler()</b></dt> 
 
<dt><b>register_app_prenetsnmp_mib_handler()</b></dt> 
 
<dt><b>unregister_app_config_handler()</b></dt> 
<dd>These functions are analogous to <b>register_config_handler()</b>, <b>register_prenetsnmp_mib_handler()</b> and <b>unregister_config_handler()</b> but do not require the file type argument (which is filled in by the application). It is intended that MIB modules written for the agent use these functions to allow the agent to have more control over which configuration files are read (typically the <i>snmpd.conf</i> files).</dd>
</dl> <h2>READING CONFIGURATION FILES</h2>
<dl> 
<dt><b>read_premib_configs()</b></dt> 
 
<dt><b>read_configs()</b></dt> 
<dd>These routines process the configuration files found in the configuration search path (see below). For each entry, the handler registered for that configuration token is called.</dd>
</dl>
<p><b>read_premib_configs()</b> is run before the MIB files are read in, and processes those configuration tokens registered using <b>register_prenetsnmp_mib_handler()</b> (or <b>register_app_prenetsnmp_mib_handler()</b> ). All other entries are ignored.</p>
<p><b>read_configs()</b> is run after the MIB files have been read in, and processes those configuration tokens registered using <b>register_config_handler()</b> (or <b>register_app_config_handler()</b> ). If it encounters a configuration token for which no handler has been registered (either pre- or post-mib), then it will display a warning message, and continue processing with the next line of the configuration file.</p> <h3>Configuration Search Path</h3>
<p>The configuration files to be read are found by searching a list of configuration directories for appropriately named files. In each such directory, the library will look for files named <i> snmp.conf</i>, <i> snmp.local.conf</i>, <i> app</i><i>.conf</i>, <i> app</i><i>.local.conf</i>, <br/> (where <i>app</i> is the application-specific filePrefix used to register configuration handlers). It is not necessary for any or all of these files to be present in each directory. Missing files will be silently skipped. <br/> The idea behind the two different suffixes is that the first file can be shared (via rdist or an NFS mount) across a large number of machines and the second file can be used to configure local settings for one particular machine.</p>
<p>The default list of directories to search is <i> /etc/snmp</i>, followed by <i> /usr/share/snmp</i>, followed by <i> /usr/lib/aarch64-linux-gnu/snmp</i>, followed by <i> $HOME/.snmp</i>. This list can be changed by setting the environmental variable <i>SNMPCONFPATH</i> to be a (colon-separated) list of directories to search. <br/>
</p> <h3>init_snmp()</h3>
<p>The normal mode of operation would be to register the application-specific configuration handlers, and then invoke <b>init_snmp()</b>. This would call the routines listed above to register the internal library configuration handlers, process any configuration tokens registered with <b>register_prenetsnmp_mib_handler(),</b> read in the textual MIB files using <b>init_mib(),</b> and finally, parse the configuration file tokens registered with <b>register_config_handler()</b>.</p>
<p>If the <b>init_snmp()</b> function is used, none of these functions need to be explicitly called by the application.</p> <h2>HELP STRINGS AND ERRORS</h2>
<p>The <i>usageLine</i> parameter passed to <b>register_config_handler()</b> and similar calls is used to display help information when the <b>read_config_print_usage()</b> function is called. This function is used by all of the applications when the <b>-H</b> flag is passed on the command line. It prints a summary of all of the configuration file lines, and the associated files, that the configuration system understands. The <i>usageLine</i> parameter should be a list of arguments expected after the token, and not a lengthy description (which should go into a manual page instead). The <i>lead</i> prefix will be prepended to each line that the function prints to stderr, where it displays its output.</p>
<p>The <b>init_snmp()</b> function should be called before the <b>read_config_print_usage()</b> function is called, so that the library can register its configuration file directives as well for the <b>read_config_print_usage()</b> function to display.</p> <h3>Error Handling Functions</h3>
<p>The two functions <b>config_pwarn()</b> and <b>config_perror()</b> both take an error string as an argument and print it to stderr along with the file and line number that caused the error. A call to the second function will also force <b>read_configs()</b> to eventually return with an error code indicating to its calling function that it should abort the operation of the application.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>SNMPCONFPATH</dt> 
<dd>A colon-separated list of directories to search for configuration files in. Default <br/> /etc/snmp:/usr/share/snmp:/usr/lib/aarch64-linux-gnu/snmp:$HOME/.snmp</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-netsnmp_mib_api/">netsnmp_mib_api</a>(3), <a href="/docs/linux/man/3-snmp_api/">snmp_api</a>(3)</p>
