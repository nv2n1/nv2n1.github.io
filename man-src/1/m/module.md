---

title: "module(1)"
name: "module"
section: "1"
letter: "m"
url: "/docs/linux/man/1-module/"
description: "module – command interface to the Modules package"
---

<p>module – command interface to the Modules package</p> <h2>SYNOPSIS</h2>
<pre><code>module [switches] [sub-command [sub-command-args]]</code></pre><h2>DESCRIPTION</h2>
<p><b>module</b> is a user interface to the Modules package. The Modules package provides for the dynamic modification of the user's environment via <i>modulefiles</i>.</p>
<p>Each <i>modulefile</i> contains the information needed to configure the shell for an application. Once the Modules package is initialized, the environment can be modified on a per-module basis using the <b>module</b> command which interprets <i>modulefiles</i>. Typically <i>modulefiles</i> instruct the <b>module</b> command to alter or set shell environment variables such as <b>PATH</b>, <b>MANPATH</b>, etc. <i>Modulefiles</i> may be shared by many users on a system and users may have their own set to supplement or replace the shared <i>modulefiles</i>.</p>
<p>The <i>modulefiles</i> are added to and removed from the current environment by the user. The environment changes contained in a <i>modulefile</i> can be summarized through the <b>module</b> command as well. If no arguments are given, a summary of the <b>module</b> usage and <i>sub-commands</i> are shown.</p>
<p>The action for the <b>module</b> command to take is described by the <i>sub-command</i> and its associated arguments.</p> <h3>Package Initialization</h3>
<p>The Modules package and the <b>module</b> command are initialized when a shell-specific initialization script is sourced into the shell. The script executes the <b>autoinit</b> sub-command of the <b>modulecmd.tcl</b> program located in <b>/usr/lib/aarch64-linux-gnu</b> for the corresponding shell. The output of this execution is evaluated by shell which creates the <b>module</b> command as either an alias or function and creates Modules environment variables.</p>
<p>During this initialization process, if the Modules environment is found undefined (when both <i>MODULEPATH</i> and <i>LOADEDMODULES</i> are found either unset or empty), the <b>modulespath</b> and <b>initrc</b> configuration files located in <b>/etc/environment-modules</b> are evaluated if present and following this order. <b>modulespath</b> file contains the list of modulepaths to enable during initialization. In this file, the modulepaths are separated by newline or colon characters. <b>initrc</b> is a modulefile that defines during initialization the modulepaths to enable, the modules to load and the <b>module</b> configuration to apply.</p>
<p>During the initialization process, if the Modules environment is found defined a <i>module refresh</i> is automatically applied to restore in the current environment all non-persistent components set by loaded modules.</p>
<p>The <b>module</b> alias or function executes the <b>modulecmd.tcl</b> program and has the shell evaluate the command's output. The first argument to <b>modulecmd.tcl</b> specifies the type of shell.</p>
<p>The initialization scripts are kept in <b>/usr/share/modules/init/&lt;shell&gt;</b> where <i>&lt;shell&gt;</i> is the name of the sourcing shell. For example, a C Shell user sources the <b>/usr/share/modules/init/csh</b> script. The sh, csh, tcsh, bash, ksh, zsh, fish and cmd shells are supported by <b>modulecmd.tcl</b>. In addition, python, perl, ruby, tcl, cmake, r and lisp &quot;shells&quot; are supported which writes the environment changes to stdout as python, perl, ruby, tcl, lisp, r or cmake code.</p>
<p>Initialization may also be performed by directly calling the <b>autoinit</b> sub-command of the <b>modulecmd.tcl</b> program.</p>
<p>A <b>ml</b> alias or function may also be defined at initialization time if enabled (see <i>MODULES_ML</i> section). <b>ml</b> is a handy frontend leveraging all <b>module</b> command capabilities with less character typed. See <i>ml</i> for detailed information.</p>
<p>A <b>mogui</b> alias or function may also be defined at initialization time if <b>mogui-cmd</b> command is found in <b>PATH</b>. <b>mogui</b> is the Graphical User Interface for Modules. Environment changes performed in the GUI is applied onto the shell session that executed <b>mogui</b>.</p> <h3>Examples of initialization</h3>
<p>C Shell initialization (and derivatives):</p> 
<pre>source /usr/share/modules/init/csh
module load modulefile modulefile ...
</pre>
<p>Bourne Shell (sh) (and derivatives):</p> 
<pre>. /usr/share/modules/init/sh
module load modulefile modulefile ...
</pre>
<p>PowerShell (pwsh):</p> 
<pre>. /usr/share/modules/init/pwsh.ps1
envmodule load modulefile modulefile ...
</pre>
<p>Perl:</p> 
<pre>require &quot;/usr/share/modules/init/perl.pm&quot;;
&amp;module('load', 'modulefile', 'modulefile', '...');
</pre>
<p>Python:</p> 
<pre>import os
exec(open(&quot;/usr/share/modules/init/python.py&quot;).read(), globals())
module(&quot;load&quot;, &quot;modulefile&quot;, &quot;modulefile&quot;, &quot;...&quot;)
</pre>
<p>Ruby:</p> 
<pre>require '/usr/share/modules/init/ruby.rb'
ENVModule.module('load', 'modulefile', 'modulefile', '...')
</pre>
<p>Bourne Shell (sh) (and derivatives) with <b>autoinit</b> sub-command:</p> 
<pre>eval &quot;$(/usr/lib/aarch64-linux-gnu/modulecmd.tcl sh autoinit)&quot;
</pre>
<h3>Modulecmd startup</h3>
<p>Upon invocation <b>modulecmd.tcl</b> sources a site-specific configuration script if it exists. Siteconfig script is a Tcl script located at <b>/etc/environment-modules/siteconfig.tcl</b>. It enables to supersede any global variable or procedure definition of <b>modulecmd.tcl</b>. See <i>Site-specific configuration</i> for detailed information.</p>
<p>Afterward, <b>modulecmd.tcl</b> sources rc files which contain global, user and <i>modulefile</i> specific setups. These files are interpreted as <i>modulefiles</i>. See <i>modulefile</i> for detailed information.</p>
<p>Upon invocation of <b>modulecmd.tcl</b> module run-command files are sourced in the following order:</p> <dl> 
<dt>1.</dt> 
<dd>Global RC file(s) as specified by <i>MODULERCFILE</i> variable or <b>/etc/environment-modules/rc</b>. If a path element in <i>MODULERCFILE</i> points to a directory, the <b>modulerc</b> file in this directory is used as a global RC file.</dd> 
<dt>2.</dt> 
<dd>User specific module RC file <b>$HOME/.modulerc</b></dd> 
<dt>3.</dt> 
<dd>All <b>.modulerc</b> and <b>.version</b> files found during modulefile seeking.</dd>
</dl><p>These module run-command files must begins like <i>modulefiles</i> with the <b>#%Module</b> file signature, also called the Modules magic cookie. A version number may be placed after this string. The version number reflects the minimum version of <b>modulecmd.tcl</b> required to interpret the run-command file. If a version number doesn't exist, then <b>modulecmd.tcl</b> will assume the run-command file is compatible. Files without the magic cookie or with a version number greater than the current version of <b>modulecmd.tcl</b> will not be interpreted and an error is reported. Such error does not abort the whole <b>module</b> evaluation. If the <i>mcookie_version_check</i> configuration is disabled the version number set is not checked.</p>
<p><b>NOTE:</b></p> <p>Run-command files are intended to set parameters for modulefiles, not to configure the <b>module</b> command itself.</p><h3>Command line switches</h3>
<p>The <b>module</b> command accepts command line switches as its first parameter. These may be used to control output format of all information displayed and the <b>module</b> behavior in case of locating and interpreting <i>modulefiles</i>.</p>
<p>All switches may be entered either in short or long notation. The following switches are accepted:</p> <dl> 
<dt><b>--all, -a</b></dt> 
<dd>Include hidden modules in search performed with <i>avail</i>, <i>aliases</i>, <i>list</i>, <i>lint</i>, <i>savelist</i>, <i>search</i>, <i>spider</i> or <i>whatis</i> sub-commands. Hard-hidden modules are not affected by this option.</dd>
</dl><dl> 
<dt><b>--auto</b></dt> 
<dd>Enable automated module handling mode on sub-commands that load or unload modulefiles. See also <i>MODULES_AUTO_HANDLING</i> section.</dd>
</dl><dl> 
<dt><b>--color=&lt;WHEN&gt;</b></dt> 
<dd>Colorize the output. <i>WHEN</i> defaults to <b>always</b> or can be <b>never</b> or <b>auto</b>. See also <i>MODULES_COLOR</i> section.</dd>
</dl><dl> 
<dt><b>--contains, -C</b></dt> 
<dd>On <i>avail</i>, <i>list</i>, <i>savelist</i> and <i>spider</i> sub-commands, return modules or collections whose fully qualified name contains search query string.</dd>
</dl><dl> 
<dt><b>--debug, -D, -DD</b></dt> 
<dd>Debug mode. Causes <b>module</b> to print debugging messages about its progress. Multiple <i>-D</i> options increase the debug verbosity. The maximum is 2.</dd>
</dl><dl> 
<dt><b>--default, -d</b></dt> 
<dd>On <i>avail</i> and <i>spider</i> sub-commands, display only the default version of each module name. Default version is the explicitly set default version or also the implicit default version if the configuration option <i>implicit_default</i> is enabled (see <i>Locating Modulefiles</i> section in the <i>modulefile</i> man page for further details on implicit default version).</dd>
</dl><dl> 
<dt><b>--dumpname</b></dt> 
<dd>Report the name of the current implementation of the <b>module</b> command. This option returns <b>Modules</b> for this implementation. The command then terminates without further processing.</dd>
</dl><dl> 
<dt><b>--force, -f</b></dt> 
<dd>On <i>load</i>, <i>unload</i>, <i>switch</i>, <i>load-any</i>, <i>try-load</i>, <i>mod-to-sh</i> and <i>source</i> sub-commands by-pass any unsatisfied modulefile constraint corresponding to the declared <i>prereq</i>, <i>via requirement</i> and <i>conflict</i>. Which means for instance that a <i>modulefile</i> will be loaded even if it comes in conflict with another loaded <i>modulefile</i> or that a <i>modulefile</i> will be unloaded even if it is a requirement of another <i>modulefile</i>. <p>On <i>load</i>, <b>ml</b>, <i>mod-to-sh</i>, <i>purge</i>, <i>reload</i>, <i>switch</i>, <i>try-load</i> and <i>unload</i> sub-commands applies <i>continue on error</i> behavior when an error occurs even if <i>abort_on_error</i> option is enabled.</p> <p>On <b>ml</b>, <i>purge</i>, <i>reload</i>, <i>reset</i>, <i>restore</i>, <i>stash</i>, <i>stashpop</i>, <i>switch</i> and <i>unload</i> sub-commands, unloads modulefile anyway even if an evaluation error occurs.</p> <p>On <i>clear</i> sub-command, skip the confirmation dialog and proceed.</p> <p>On <i>purge</i> sub-command also unload <i>sticky modules</i> and modulefiles that are depended by non-unloadable modules.</p> </dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Give some helpful usage information, and terminates the command.</dd>
</dl><dl> 
<dt><b>--icase, -i</b></dt> 
<dd>Match module specification arguments in a case insensitive manner.</dd>
</dl><dl> 
<dt><b>--ignore-cache</b></dt> 
<dd>Ignore module cache.</dd>
</dl><dl> 
<dt><b>--ignore-user-rc</b></dt> 
<dd>Skip evaluation of user-specific module rc file (<b>$HOME/.modulerc</b>).</dd>
</dl><dl> 
<dt><b>--indepth</b></dt> 
<dd>On <i>avail</i> and <i>spider</i> sub-commands, include in search results the matching modulefiles and directories and recursively the modulefiles and directories contained in these matching directories.</dd>
</dl><dl> 
<dt><b>--json, -j</b></dt> 
<dd>Display <i>avail</i>, <i>list</i>, <i>savelist</i>, <i>search</i>, <i>spider</i>, <i>stashlist</i> and <i>whatis</i> output in JSON format.</dd>
</dl><dl> 
<dt><b>--latest, -L</b></dt> 
<dd>On <i>avail</i> and <i>spider</i> sub-commands, display only the highest numerically sorted version of each module name (see <i>Locating Modulefiles</i> section in the <i>modulefile</i> man page).</dd>
</dl><dl> 
<dt><b>--long, -l</b></dt> 
<dd>Display <i>avail</i>, <i>list</i>, <i>savelist</i>, <i>spider</i> and <i>stashlist</i> output in long format.</dd>
</dl><dl> 
<dt><b>--no-auto</b></dt> 
<dd>Disable automated module handling mode on sub-commands that load or unload modulefiles. See also <i>MODULES_AUTO_HANDLING</i> section.</dd>
</dl><dl> 
<dt><b>--no-indepth</b></dt> 
<dd>On <i>avail</i> and <i>spider</i> sub-commands, limit search results to the matching modulefiles and directories found at the depth level expressed by the search query. Thus modulefiles contained in directories part of the result are excluded.</dd>
</dl><dl> 
<dt><b>--no-pager</b></dt> 
<dd>Do not pipe message output into a pager.</dd>
</dl><dl> 
<dt><b>--no-redirect</b></dt> 
<dd>Do not send message output to stdout. Keep it on stderr.</dd>
</dl><dl> 
<dt><b>--output=LIST, -o LIST</b></dt> 
<dd>Define the content to report in addition to module names. This option is supported by <i>avail</i>, <i>list</i> and <i>spider</i> sub-commands on their regular or terse output modes. Accepted values are a <i>LIST</i> of elements to report separated by colon character (<b>:</b>). The order of the elements in <i>LIST</i> does not matter. <p>Accepted elements in <i>LIST</i> for <i>avail</i> and <i>spider</i> sub-command are: <i>modulepath</i>, <i>alias</i>, <i>provided-alias</i>, <i>dirwsym</i>, <i>indesym</i>, <i>sym</i>, <i>tag</i>, <i>key</i>, <i>hidden</i>, <i>variant</i>, <i>variantifspec</i> and <i>via</i>. <i>via</i> element is not accepted on terse output mode.</p> <p>Accepted elements in <i>LIST</i> for <i>list</i> sub-command are: <i>header</i>, <i>idx</i>, <i>variant</i>, <i>alias</i>, <i>indesym</i>, <i>sym</i>, <i>tag</i>, <i>hidden</i> and <i>key</i>.</p> <p>The order of the elements in <i>LIST</i> does not matter. Module names are the only content reported when <i>LIST</i> is set to an empty value.</p> <p><i>LIST</i> may be prefixed by <b>+</b> or <b>-</b> character to indicate respectively to append it to or subtract it from current configuration option value.</p> <p>See also <i>MODULES_AVAIL_OUTPUT</i>, <i>MODULES_LIST_OUTPUT</i> and <i>MODULES_SPIDER_OUTPUT</i>.</p> </dd>
</dl><dl> 
<dt><b>--paginate</b></dt> 
<dd>Pipe all message output into <b>less</b> (or if set, to the command referred in <i>MODULES_PAGER</i> variable) if error output stream is a terminal. See also <i>MODULES_PAGER</i> section.</dd>
</dl><dl> 
<dt><b>--redirect</b></dt> 
<dd>Send message output to stdout instead of stderr. Only supported on sh, bash, ksh, zsh and fish shells.</dd>
</dl><dl> 
<dt><b>--silent, -s</b></dt> 
<dd>Turn off error, warning and informational messages. <b>module</b> command output result is not affected by silent mode.</dd>
</dl><dl> 
<dt><b>--starts-with, -S</b></dt> 
<dd>On <i>avail</i>, <i>list</i>, <i>savelist</i> and <i>spider</i> sub-commands, return modules or collections whose name starts with search query string.</dd>
</dl><dl> 
<dt><b>--tag=LIST</b></dt> 
<dd>On <i>load</i>, <i>load-any</i>, <i>switch</i> and <i>try-load</i> sub-commands, apply LIST of module tags to the loading <i>modulefile</i>. <i>LIST</i> corresponds to the concatenation of multiple tags separated by colon character (<b>:</b>). <i>LIST</i> should not contain tags inherited from <i>modulefile</i> state or from other modulefile commands. If module is already loaded, tags from <i>LIST</i> are added to the list of tags already applied to this module.</dd>
</dl><dl> 
<dt><b>--terse, -t</b></dt> 
<dd>Display <i>avail</i>, <i>list</i>, <i>savelist</i>, <i>spider</i> and <i>stashlist</i> output in short format.</dd>
</dl><dl> 
<dt><b>--timer</b></dt> 
<dd>Prints at the end of the output an evaluation of the total execution time of the <b>module</b> command. When mixed with a single or multiple <i>--debug</i> options, replaces regular debug messages by reports of the execution time of every internal procedure calls.</dd>
</dl><dl> 
<dt><b>--trace, -T</b></dt> 
<dd>Trace mode. Report details on module searches, resolutions, selections and evaluations in addition to printing verbose messages.</dd>
</dl><dl> 
<dt><b>--verbose, -v, -vv</b></dt> 
<dd>Enable verbose messages during <b>module</b> command execution. Multiple <i>-v</i> options increase the verbosity level. The maximum is 2.</dd>
</dl><dl> 
<dt><b>--version, -V</b></dt> 
<dd>Lists the current version of the <b>module</b> command. The command then terminates without further processing.</dd>
</dl><dl> 
<dt><b>--width=COLS, -w COLS</b></dt> 
<dd>Set the width of the output to <i>COLS</i> columns. See also <i>MODULES_TERM_WIDTH</i> section.</dd>
</dl><h3>Module Sub-Commands</h3> <dl> 
<dt><b>add [options] modulefile...</b></dt> 
<dd>See <i>load</i>.</dd>
</dl><dl> 
<dt><b>add-any [options] modulefile...</b></dt> 
<dd>See <i>load-any</i>.</dd>
</dl><dl> 
<dt><b>aliases [-a]</b></dt> 
<dd>List all available symbolic version-names and aliases in the current <i>MODULEPATH</i>. All directories in the <i>MODULEPATH</i> are recursively searched in the same manner than for the <i>avail</i> sub-command. Only the symbolic version-names and aliases found in the search are displayed.</dd>
</dl><dl> 
<dt><b>append-path [options] variable value...</b></dt> 
<dd>Append <i>value</i> to environment <i>variable</i>. The <i>variable</i> is a colon, or <i>delimiter</i>, separated list. See <i>append-path</i> in the <i>modulefile</i> man page for <i>options</i> description and further explanation. <p>When <i>append-path</i> is called as a module sub-command, the reference counter variable, which denotes the number of times <i>value</i> has been added to environment <i>variable</i>, is not updated unless if the <b>--duplicates</b> option is set.</p> </dd>
</dl><dl> 
<dt><b>apropos [-a] [-j] string</b></dt> 
<dd>See <i>search</i>.</dd>
</dl><dl> 
<dt><b>avail [-d|-L] [-t|-l|-j] [-a] [-o LIST] [-S|-C] [--indepth|--no-indepth] [pattern...]</b></dt> 
<dd>List all available <i>modulefiles</i> in the current <i>MODULEPATH</i>. All directories in the <i>MODULEPATH</i> are recursively searched for files containing the Modules magic cookie. If a <i>pattern</i> argument is given, then each directory in the <i>MODULEPATH</i> is searched for <i>modulefiles</i> whose pathname, symbolic version-name or alias match <i>pattern</i> in a case insensitive manner by default. <i>pattern</i> may contain wildcard characters. Multiple versions of an application can be supported by creating a subdirectory for the application containing <i>modulefiles</i> for each version. <p>Symbolic version-names and aliases found in the search are displayed in the result of this sub-command. Symbolic version-names are displayed next to the <i>modulefile</i> they are assigned to within parenthesis. Aliases are listed in the <i>MODULEPATH</i> section where they have been defined. To distinguish aliases from <i>modulefiles</i> a <b>@</b> symbol is added within parenthesis next to their name. Aliases defined through a global or user specific module RC file are listed under the <b>global/user modulerc</b> section.</p> <p>When colored output is enabled and a specific graphical rendition is defined for module <i>default</i> version, the <b>default</b> symbol is omitted and instead the defined graphical rendition is applied to the relative modulefile. When colored output is enabled and a specific graphical rendition is defined for module alias, the <b>@</b> symbol is omitted. The defined graphical rendition applies to the module alias name. See <i>MODULES_COLOR</i> and <i>MODULES_COLORS</i> sections for details on colored output.</p> <p>Module tags applying to the available <i>modulefiles</i> returned by the <i>avail</i> sub-command are reported along the module name they are associated to (see <i>Module tags</i> section).</p> <p>Module variants and their available values may be reported along the module name they belong to (see <i>Module variants</i> section) if defined in avail output configuration option (see <i>--output</i>/<i>-o</i> option). The <i>Extra match search</i> process is triggered to collect variant information.</p> <p>A <i>Key</i> section is added at the end of the output in case some elements are reported in parentheses or chevrons along module name or if some graphical rendition is made over some output elements. This <i>Key</i> section gives hints on the meaning of such elements.</p> <p>The parameter <i>pattern</i> may also refer to a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>If <i>pattern</i> contains variant specification or <i>Extra specifier</i>, the <i>Extra match search</i> process is triggered to collect command information used in modulefiles. Modules are included in results only if they match <i>pattern</i> variant specification and extra specifier. <i>pattern</i> may be a bare variant specification or extra specifier without mention of a module name.</p> <p>When several <i>patterns</i> are provided all modulefiles matching at least one of these <i>patterns</i> are listed.</p> </dd>
</dl><dl> 
<dt><b>cachebuild [modulepath...]</b></dt> 
<dd>Build module cache file for designated modulepaths. If no argument is provided cache file is built for every modulepath currently enabled. Cache file creation is skipped for modulepaths where user cannot write in. <p>The name and content of every readable modulefiles and rc files are recorded into cache file. Also last modification time of modulefiles and invalid modulefile error messages are recorded. With all these information, the sole cache file is evaluated to know what is available within modulepath.</p> <p>See <i>Module cache</i> section for more details on module cache mechanism.</p> </dd>
</dl><dl> 
<dt><b>cacheclear</b></dt> 
<dd>Delete module cache file in every modulepath currently enabled. If user cannot write in a modulepath directory, cache file deletion is skipped for this modulepath. <p>See <i>Module cache</i> section for more details on module cache mechanism.</p> </dd>
</dl><dl> 
<dt><b>clear [-f]</b></dt> 
<dd>Force the Modules package to believe that no modules are currently loaded. A confirmation is requested if command-line switch <i>-f</i> (or <i>--force</i>) is not passed. Typed confirmation should equal to <b>yes</b> or <b>y</b> in order to proceed.</dd>
</dl><dl> 
<dt><b>config [--dump-state|name [value]|--reset name]</b></dt> 
<dd>Gets or sets <b>modulecmd.tcl</b> options. Reports the currently set value of passed option <i>name</i> or all existing options if no <i>name</i> passed. If a <i>name</i> and a <i>value</i> are provided, the value of option <i>name</i> is set to <i>value</i>. If command-line switch <b>--reset</b> is passed in addition to a <i>name</i>, overridden value for option <i>name</i> is cleared. <p>When a reported option value differs from default value a mention is added to indicate whether the overridden value is coming from a command-line switch (<b>cmd-line</b>) or from an environment variable (<b>env-var</b>). When a reported option value is locked and cannot be altered a (<b>locked</b>) mention is added.</p> <p>If no value is currently set for an option <i>name</i>, the mention <b>&lt;undef&gt;</b> is reported.</p> <p>For options whose value is a colon-separated list, <i>value</i> may be prefixed by <b>+</b> or <b>-</b> character. It indicates respectively to append it to or subtract it from current option value.</p> <p>When command-line switch <b>--dump-state</b> is passed, current <b>modulecmd.tcl</b> state and Modules-related environment variables are reported in addition to currently set <b>modulecmd.tcl</b> options.</p> <p>Existing option <i>names</i> are:</p> </dd>
</dl> <dl> 
<dt><b>abort_on_error</b></dt> 
<dd>List of module sub-commands that abort evaluation sequence when an error is raised by an evaluated module. Evaluations already performed are withdrawn and remaining modules to evaluate are skipped. <p>This configuration option can be changed at installation time with <i>--with-abort-on-error</i> option. The <i>MODULES_ABORT_ON_ERROR</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_ABORT_ON_ERROR</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>advanced_version_spec</b></dt> 
<dd>Advanced module version specification to finely select modulefiles. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-advanced-version-spec</i> option. The <i>MODULES_ADVANCED_VERSION_SPEC</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_ADVANCED_VERSION_SPEC</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>auto_handling</b></dt> 
<dd>Automated module handling mode. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-auto-handling</i> option. The <i>MODULES_AUTO_HANDLING</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--auto</i> and <i>--no-auto</i> command line switches change the value of this configuration option. See <i>MODULES_AUTO_HANDLING</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>avail_indepth</b></dt> 
<dd><i>avail</i> sub-command in depth search mode. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-avail-indepth</i> option. The <i>MODULES_AVAIL_INDEPTH</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--indepth</i> and <i>--no-indepth</i> command line switches change the value of this configuration option. See <i>MODULES_AVAIL_INDEPTH</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>avail_output</b></dt> 
<dd>Content to report in addition to module names on <i>avail</i> sub-command regular output mode. <p>Default value is <b>modulepath:alias:dirwsym:sym:tag:variantifspec:key</b>. It can be changed at installation time with <i>--with-avail-output</i> option. The <i>MODULES_AVAIL_OUTPUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--output</i>/<i>-o</i> command line switches change the value of this configuration option. See <i>MODULES_AVAIL_OUTPUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>avail_terse_output</b></dt> 
<dd>Content to report in addition to module names on <i>avail</i> sub-command terse output mode. <p>Default value is <b>modulepath:alias:dirwsym:sym:tag:variantifspec</b>. It can be changed at installation time with <i>--with-avail-terse-output</i> option. The <i>MODULES_AVAIL_TERSE_OUTPUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--output</i>/<i>-o</i> command line switches change the value of this configuration option. See <i>MODULES_AVAIL_TERSE_OUTPUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>cache_buffer_bytes</b></dt> 
<dd>Size of the buffer used when reading or writing cache files. <p>Default value is <b>32768</b>. Values between 4096 and 1000000 are accepted. The <i>MODULES_CACHE_BUFFER_BYTES</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value.</p> </dd>
</dl>

<dl> 
<dt><b>cache_expiry_secs</b></dt> 
<dd>Number of seconds a cache file is considered valid after being generated. <p>Default value is <b>0</b>. Values between 0 and 31536000 are accepted. The <i>MODULES_CACHE_EXPIRY_SECS</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value.</p> </dd>
</dl>

<dl> 
<dt><b>collection_pin_version</b></dt> 
<dd>Register exact modulefile version in collection. <p>Default value is <b>0</b>. The <i>MODULES_COLLECTION_PIN_VERSION</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_COLLECTION_PIN_VERSION</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>collection_pin_tag</b></dt> 
<dd>Register full tag list applying to modulefiles in collection. <p>Default value is <b>0</b>. The <i>MODULES_COLLECTION_PIN_TAG</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_COLLECTION_PIN_TAG</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>collection_target</b></dt> 
<dd>Collection target which is valid for current system. <p>This configuration option is unset by default. The <i>MODULES_COLLECTION_TARGET</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_COLLECTION_TARGET</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>color</b></dt> 
<dd>Colored output mode. <p>Default value is <b>auto</b>. It can be changed at installation time with <i>--disable-color</i> option. The <i>MODULES_COLOR</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--color</i> command line switches changes the value of this configuration option. See <i>MODULES_COLOR</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>colors</b></dt> 
<dd>Chosen colors to highlight output items. <p>Default value is <b>hi=1:db=2:tr=2:se=2:er=91:wa=93:me=95:in=94:mp=1;94:di=94:al=96:va=93:sy=95:de=4:cm=92:aL=100:L=90;47:H=2:F=41:nF=31;43:S=46:sS=44:kL=30;48;5;109:W=30;43</b>. It can be changed at installation time with <i>--with-dark-background-colors</i> or <i>--with-light-background-colors</i> options in conjunction with <i>--with-terminal-background</i>. The <i>MODULES_COLORS</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_COLORS</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>conflict_unload</b></dt> 
<dd>Automated unload of conflicting modules when loading a module. This mechanism is part of the <i>automated module handling</i> <i>mode</i> and also requires enablement of <i>auto_handling</i> configuration option. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-conflict-unload</i> option. The <i>MODULES_CONFLICT_UNLOAD</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_CONFLICT_UNLOAD</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>contact</b></dt> 
<dd>Modulefile contact address. <p>Default value is <b>root@localhost</b>. The <i>MODULECONTACT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULECONTACT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>extended_default</b></dt> 
<dd>Allow partial module version specification. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-extended-default</i> option. The <i>MODULES_EXTENDED_DEFAULT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_EXTENDED_DEFAULT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>editor</b></dt> 
<dd>Text editor command to open modulefile with through <i>edit</i> sub-command. <p>Default value is <b>vi</b>. It can be changed at installation time with <i>--with-editor</i> option. The <i>MODULES_EDITOR</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_EDITOR</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>extra_siteconfig</b></dt> 
<dd>Additional site-specific configuration script location. See <i>Site-specific configuration</i> section for details. <p>This configuration option is unset by default. The <i>MODULES_SITECONFIG</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_SITECONFIG</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>hide_auto_loaded</b></dt> 
<dd>Tag automatically loaded modules <b>hidden-loaded</b> <p>Default is <b>0</b>. The <i>MODULES_HIDE_AUTO_LOADED</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value.</p> </dd>
</dl>

<dl> 
<dt><b>home</b></dt> 
<dd>Location of Modules package main directory. <p>Default value is <b>/usr/share/modules</b>. It can be changed at installation time with <i>--prefix</i> or <i>--with-moduleshome</i> options. The <i>MODULESHOME</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULESHOME</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>icase</b></dt> 
<dd>Enable case insensitive match. <p>Default value is <b>search</b>. It can be changed at installation time with <i>--with-icase</i> option. The <i>MODULES_ICASE</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--icase</i>/<i>-i</i> command line switches change the value of this configuration option. See <i>MODULES_ICASE</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>ignore_cache</b></dt> 
<dd>Ignore module cache. <p>Default is <b>0</b>. The <i>MODULES_IGNORE_CACHE</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--ignore-cache</i> command line switch changes the value of this configuration option.</p> </dd>
</dl>

<dl> 
<dt><b>ignore_user_rc</b></dt> 
<dd>Skip evaluation of user-specific module rc file (<b>$HOME/.modulerc</b>). <p>Default is <b>0</b>. The <i>MODULES_IGNORE_USER_RC</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--ignore-user-rc</i> command line switch changes the value of this configuration option.</p> </dd>
</dl>

<dl> 
<dt><b>ignored_dirs</b></dt> 
<dd>Directories ignored when looking for modulefiles. <p>Default value is <b>CVS RCS SCCS .svn .git .SYNC .sos</b>. The value of this option cannot be altered.</p> </dd>
</dl>

<dl> 
<dt><b>implicit_default</b></dt> 
<dd>Set an implicit default version for modules. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-implicit-default</i> option. The <i>MODULES_IMPLICIT_DEFAULT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_IMPLICIT_DEFAULT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>implicit_requirement</b></dt> 
<dd>Implicitly define a requirement onto modules specified on <i>module</i> commands in modulefile. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-implicit-requirement</i> option. The <i>MODULES_IMPLICIT_REQUIREMENT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_IMPLICIT_REQUIREMENT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>list_output</b></dt> 
<dd>Content to report in addition to module names on <i>list</i> sub-command regular output mode. <p>Default value is <b>header:idx:variant:sym:tag:key</b>. It can be changed at installation time with <i>--with-list-output</i> option. The <i>MODULES_LIST_OUTPUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--output</i>/<i>-o</i> command line switches change the value of this configuration option. See <i>MODULES_LIST_OUTPUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>list_terse_output</b></dt> 
<dd>Content to report in addition to module names on <i>list</i> sub-command terse output mode. <p>Default value is <b>header</b>. It can be changed at installation time with <i>--with-list-terse-output</i> option. The <i>MODULES_LIST_TERSE_OUTPUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--output</i>/<i>-o</i> command line switches change the value of this configuration option. See <i>MODULES_LIST_TERSE_OUTPUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>locked_configs</b></dt> 
<dd>Configuration options that cannot be superseded. All options referred in <i>locked_configs</i> value are locked, thus their value cannot be altered. <p>This configuration option is set to an empty value by default. It can be changed at installation time with <i>--with-locked-configs</i> option. The value of this option cannot be altered.</p> </dd>
</dl>

<dl> 
<dt><b>logged_events</b></dt> 
<dd>List of the events to log. <p>This configuration option is set to an empty value by default. It can be changed at installation time with <i>--with-logged-events</i> option. The <i>MODULES_LOGGED_EVENTS</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_LOGGED_EVENTS</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>logger</b></dt> 
<dd>Command to log messages. <p>Default value is <b>logger -t modules</b>. It can be changed at installation time with <i>--with-logger</i> and <i>--with-logger-opts</i> options. The <i>MODULES_LOGGER</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_LOGGER</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>mcookie_check</b></dt> 
<dd>Defines if the Modules magic cookie (i.e., <b>#%Module</b> file signature) should be checked to determine if a file is a modulefile. <p>Default value is <b>always</b>. The <i>MODULES_MCOOKIE_CHECK</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_MCOOKIE_CHECK</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>mcookie_version_check</b></dt> 
<dd>Defines if the version set in the Modules magic cookie used in modulefile should be checked against the version of <b>modulecmd.tcl</b> to determine if the modulefile could be evaluated or not. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-mcookie-version-check</i> option. The <i>MODULES_MCOOKIE_VERSION_CHECK</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_MCOOKIE_VERSION_CHECK</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>ml</b></dt> 
<dd>Define <b>ml</b> command at initialization time. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-ml</i> option. The <i>MODULES_ML</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_ML</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>nearly_forbidden_days</b></dt> 
<dd>Set the number of days a module should be considered <i>nearly forbidden</i> prior reaching its expiry date. <p>Default value is <b>14</b>. It can be changed at installation time with <i>--with-nearly-forbidden-days</i> option. The <i>MODULES_NEARLY_FORBIDDEN_DAYS</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_NEARLY_FORBIDDEN_DAYS</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>pager</b></dt> 
<dd>Text viewer to paginate message output. <p>Default value is <b>less -eFKRX</b>. It can be changed at installation time with <i>--with-pager</i> and <i>--with-pager-opts</i> options. The <i>MODULES_PAGER</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_PAGER</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>protected_envvars</b></dt> 
<dd>Prevents any modification of listed environment variables (colon <i>:</i> separator). <p>This configuration option is unset by default. The <i>MODULES_PROTECTED_ENVVARS</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_PROTECTED_ENVVARS</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>quarantine_support</b></dt> 
<dd>Defines if code for quarantine mechanism support should be generated in <b>module</b> shell function definition. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-quarantine-support</i> option. The <i>MODULES_QUARANTINE_SUPPORT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_QUARANTINE_SUPPORT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>rcfile</b></dt> 
<dd>Location of global run-command file(s). <p>This configuration option is unset by default. The <i>MODULERCFILE</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULERCFILE</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>redirect_output</b></dt> 
<dd>Control whether or not the output of module command should be redirected from stderr to stdout. <p>Default value is <b>1</b>. The <i>MODULES_REDIRECT_OUTPUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--redirect</i> and <i>--no-redirect</i> command line switches change the value of this configuration option. See <i>MODULES_REDIRECT_OUTPUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>require_via</b></dt> 
<dd>Consider loaded module enabling a modulepath a requirement for loaded modules stored in this modulepath. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-require-via</i> option. The <i>MODULES_REQUIRE_VIA</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_REQUIRE_VIA</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>reset_target_state</b></dt> 
<dd>Control behavior of <i>reset</i> sub-command. Whether environment should be purged (<b>__purge__</b>), initial environment (<b>__init__</b>) or a named collection (any other value) should restored. <p>Default value is <b>__init__</b>. The <i>MODULES_RESET_TARGET_STATE</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_RESET_TARGET_STATE</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>run_quarantine</b></dt> 
<dd>Environment variables to indirectly pass to <b>modulecmd.tcl</b>. <p>This configuration option is set to an empty value by default. It can be changed at installation time with <i>--with-quarantine-vars</i> option that sets <i>MODULES_RUN_QUARANTINE</i>. This environment variable is also defined by <i>config</i> sub-command when changing this configuration option. See <i>MODULES_RUN_QUARANTINE</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>search_match</b></dt> 
<dd>Module search match style. <p>Default value is <b>starts_with</b>. It can be changed at installation time with <i>--with-search-match</i> option. The <i>MODULES_SEARCH_MATCH</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--contains</i> and <i>--starts-with</i> command line switches change the value of this configuration option. See <i>MODULES_SEARCH_MATCH</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>set_shell_startup</b></dt> 
<dd>Ensure module command definition by setting shell startup file. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-set-shell-startup</i> option. The <i>MODULES_SET_SHELL_STARTUP</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_SET_SHELL_STARTUP</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>shells_with_ksh_fpath</b></dt> 
<dd>Ensure module command is defined in ksh when it is started as a sub-shell from the listed shells. <p>This configuration option is set to an empty value by default. The <i>MODULES_SHELLS_WITH_KSH_FPATH</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_SHELLS_WITH_KSH_FPATH</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>silent_shell_debug</b></dt> 
<dd>Disablement of shell debugging property for the module command. Also defines if code to silence shell debugging property should be generated in <b>module</b> shell function definition. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-silent-shell-debug-support</i> option. The <i>MODULES_SILENT_SHELL_DEBUG</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_SILENT_SHELL_DEBUG</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>siteconfig</b></dt> 
<dd>Primary site-specific configuration script location. See <i>Site-specific configuration</i> section for details. <p>Default value is <b>/etc/environment-modules/siteconfig.tcl</b>. It can be changed at installation time with <i>--prefix</i> or <i>--etcdir</i> options. The value of this option cannot be altered.</p> </dd>
</dl>

<dl> 
<dt><b>source_cache</b></dt> 
<dd>Cache content of files evaluated in modulefile through <b>source(n)</b> Tcl command. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-source-cache</i> option. The <i>MODULES_SOURCE_CACHE</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_SOURCE_CACHE</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>spider_indepth</b></dt> 
<dd><i>spider</i> sub-command in depth search mode. <p>Default value is <b>1</b>. It can be changed at installation time with <i>--disable-spider-indepth</i> option. The <i>MODULES_SPIDER_INDEPTH</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--indepth</i> and <i>--no-indepth</i> command line switches change the value of this configuration option. See <i>MODULES_SPIDER_INDEPTH</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>spider_output</b></dt> 
<dd>Content to report in addition to module names on <i>spider</i> sub-command regular output mode. <p>Default value is <b>modulepath:alias:dirwsym:sym:tag:variantifspec:via:key</b>. It can be changed at installation time with <i>--with-spider-output</i> option. The <i>MODULES_SPIDER_OUTPUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--output</i>/<i>-o</i> command line switches change the value of this configuration option. See <i>MODULES_SPIDER_OUTPUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>spider_terse_output</b></dt> 
<dd>Content to report in addition to module names on <i>spider</i> sub-command terse output mode. <p>Default value is <b>modulepath:alias:dirwsym:sym:tag:variantifspec</b>. It can be changed at installation time with <i>--with-spider-terse-output</i> option. The <i>MODULES_SPIDER_TERSE_OUTPUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--output</i>/<i>-o</i> command line switches change the value of this configuration option. See <i>MODULES_SPIDER_TERSE_OUTPUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>sticky_purge</b></dt> 
<dd>Error behavior when unloading sticky or super-sticky module during a module <i>purge</i>. <p>Raise an <b>error</b> (default) or emit a <b>warning</b> or be <b>silent</b>. It can be changed at installation time with <i>--with-sticky-purge</i> option. The <i>MODULES_STICKY_PURGE</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_STICKY_PURGE</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>tag_abbrev</b></dt> 
<dd>Abbreviations to use to report module tags. <p>Default value is <b>auto-loaded=aL:loaded=L:hidden=H:hidden-loaded=H:forbidden=F:nearly-forbidden=nF:sticky=S:super-sticky=sS:keep-loaded=kL:warning=W</b>. It can be changed at installation time with <i>--with-tag-abbrev</i> option. The <i>MODULES_TAG_ABBREV</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_TAG_ABBREV</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>tag_color_name</b></dt> 
<dd>Tags whose name should be colored instead of module name. <p>This configuration option is set to an empty value by default. It can be changed at installation time with <i>--with-tag-color-name</i> option. The <i>MODULES_TAG_COLOR_NAME</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_TAG_COLOR_NAME</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>tcl_ext_lib</b></dt> 
<dd>Modules Tcl extension library location. <p>Default value is <b>@libdir@/libtclenvmodules.so</b>. It can be changed at installation time with <i>--prefix</i> or <i>--libdir</i> options. The value of this option cannot be altered.</p> </dd>
</dl>

<dl> 
<dt><b>tcl_linter</b></dt> 
<dd>Command to check syntax of modulefiles with through <i>lint</i> sub-command. <p>Default value is <b>nagelfar.tcl</b>. It can be changed at installation time with <i>--with-tcl-linter</i> and <i>--with-tcl-linter-opts</i> options. The <i>MODULES_TCL_LINTER</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_TCL_LINTER</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>term_background</b></dt> 
<dd>Terminal background color kind. <p>Default value is <b>dark</b>. It can be changed at installation time with <i>--with-terminal-background</i> option. The <i>MODULES_TERM_BACKGROUND</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_TERM_BACKGROUND</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>term_width</b></dt> 
<dd>Set the width of the output. <p>Default value is <b>0</b>. The <i>MODULES_TERM_WIDTH</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--width</i>/<i>-w</i> command line switches change the value of this configuration option. See <i>MODULES_TERM_WIDTH</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>unique_name_loaded</b></dt> 
<dd>Only one module loaded per module name. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-unique-name-loaded</i> option. The <i>MODULES_UNIQUE_NAME_LOADED</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_UNIQUE_NAME_LOADED</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>unload_match_order</b></dt> 
<dd>Unload firstly loaded or lastly loaded module matching request. <p>Default value is <b>returnlast</b>. It can be changed at installation time with <i>--with-unload-match-order</i> option. The <i>MODULES_UNLOAD_MATCH_ORDER</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_UNLOAD_MATCH_ORDER</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>variant_shortcut</b></dt> 
<dd>Shortcut characters that could be used to specify or report module variants. <p>This configuration option is set to an empty value by default. It can be changed at installation time with <i>--with-variant-shortcut</i> option. The <i>MODULES_VARIANT_SHORTCUT</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_VARIANT_SHORTCUT</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>verbosity</b></dt> 
<dd>Module command verbosity level. <p>Default value is <b>normal</b>. It can be changed at installation time with <i>--with-verbosity</i> option. The <i>MODULES_VERBOSITY</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. The <i>--debug</i>/<i>-D</i>, <i>--silent</i>/<i>-s</i>, <i>--trace</i>/<i>-T</i> and <i>--verbose</i>/<i>-v</i> command line switches change the value of this configuration option. See <i>MODULES_VERBOSITY</i> description for details.</p> </dd>
</dl>

<dl> 
<dt><b>wa_277</b></dt> 
<dd>Workaround for Tcsh history issue. <p>Default value is <b>0</b>. It can be changed at installation time with <i>--enable-wa-277</i> option. The <i>MODULES_WA_277</i> environment variable is defined by <i>config</i> sub-command when changing this configuration option from its default value. See <i>MODULES_WA_277</i> description for details.</p> </dd>
</dl>
<dl> 
<dt><b>describe [collection]</b></dt> 
<dd>See <i>saveshow</i>.</dd>
</dl><dl> 
<dt><b>disable [collection]</b></dt> 
<dd>See <i>saverm</i>.</dd>
</dl><dl> 
<dt><b>display modulefile...</b></dt> 
<dd>Display information about one or more <i>modulefiles</i>. The display sub-command will list the full path of the <i>modulefile</i> and the environment changes the <i>modulefile</i> will make if loaded. (Note: It will not display any environment changes found within conditional statements.) <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>When several <i>modulefiles</i> are passed, they are evaluated sequentially in the specified order. If one modulefile evaluation raises an error, display sequence continues.</p> </dd>
</dl><dl> 
<dt><b>edit modulefile</b></dt> 
<dd>Open <i>modulefile</i> for edition with text editor command designated by the <i>editor</i> configuration option. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> </dd>
</dl><dl> 
<dt><b>help [modulefile...]</b></dt> 
<dd>Print the usage of each sub-command. If an argument is given, print the Module-specific help information for the <i>modulefile</i>. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>When several <i>modulefiles</i> are passed, they are evaluated sequentially in the specified order. If one modulefile evaluation raises an error, help sequence continues.</p> </dd>
</dl><dl> 
<dt><b>info-loaded modulefile</b></dt> 
<dd>Returns the names of currently loaded modules matching passed <i>modulefile</i>. Returns an empty string if passed <i>modulefile</i> does not match any loaded modules. See <i>module-info loaded</i> in the <i>modulefile</i> man page for further explanation.</dd>
</dl><dl> 
<dt><b>initadd modulefile...</b></dt> 
<dd>Add <i>modulefile</i> to the shell's initialization file in the user's home directory. The startup files checked (in order) are: <p>C Shell</p> </dd>
</dl> <p><b>.modules</b>, <b>.cshrc</b>, <b>.csh_variables</b> and <b>.login</b></p><p>TENEX C Shell</p> <p><b>.modules</b>, <b>.tcshrc</b>, <b>.cshrc</b>, <b>.csh_variables</b> and <b>.login</b></p><p>Bourne and Korn Shells</p> <p><b>.modules</b>, <b>.profile</b></p><p>GNU Bourne Again Shell</p> <p><b>.modules</b>, <b>.bash_profile</b>, <b>.bash_login</b>, <b>.profile</b> and <b>.bashrc</b></p><p>Z Shell</p> <p><b>.modules</b>, <b>.zshrc</b>, <b>.zshenv</b> and <b>.zlogin</b></p><p>Friendly Interactive Shell</p> <p><b>.modules</b>, <b>.config/fish/config.fish</b></p><p>If a <b>module load</b> line is found in any of these files, the <i>modulefiles</i> are appended to any existing list of <i>modulefiles</i>. The <b>module load</b> line must be located in at least one of the files listed above for any of the <i>init</i> sub-commands to work properly. If the <b>module load</b> line is found in multiple shell initialization files, all of the lines are changed.</p><dl> 
<dt><b>initclear</b></dt> 
<dd>Clear all of the <i>modulefiles</i> from the shell's initialization files.</dd>
</dl><dl> 
<dt><b>initlist</b></dt> 
<dd>List all of the <i>modulefiles</i> loaded from the shell's initialization file.</dd>
</dl><dl> 
<dt><b>initprepend modulefile...</b></dt> 
<dd>Does the same as <i>initadd</i> but prepends the given modules to the beginning of the list.</dd>
</dl><dl> 
<dt><b>initrm modulefile...</b></dt> 
<dd>Remove <i>modulefile</i> from the shell's initialization files.</dd>
</dl><dl> 
<dt><b>initswitch modulefile1 modulefile2</b></dt> 
<dd>Switch <i>modulefile1</i> with <i>modulefile2</i> in the shell's initialization files.</dd>
</dl><dl> 
<dt><b>is-avail modulefile...</b></dt> 
<dd>Returns a true value if any of the listed <i>modulefiles</i> exists in enabled <i>MODULEPATH</i>. Returns a false value otherwise. See <i>is-avail</i> in the <i>modulefile</i> man page for further explanation. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> </dd>
</dl><dl> 
<dt><b>is-loaded [modulefile...]</b></dt> 
<dd>Returns a true value if any of the listed <i>modulefiles</i> has been loaded or if any <i>modulefile</i> is loaded in case no argument is provided. Returns a false value otherwise. See <i>is-loaded</i> in the <i>modulefile</i> man page for further explanation. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> </dd>
</dl><dl> 
<dt><b>is-saved [collection...]</b></dt> 
<dd>Returns a true value if any of the listed <i>collections</i> exists or if any <i>collection</i> exists in case no argument is provided. Returns a false value otherwise. See <i>is-saved</i> in the <i>modulefile</i> man page for further explanation.</dd>
</dl><dl> 
<dt><b>is-used [directory...]</b></dt> 
<dd>Returns a true value if any of the listed <i>directories</i> has been enabled in <i>MODULEPATH</i> or if any <i>directory</i> is enabled in case no argument is provided. Returns a false value otherwise. See <i>is-used</i> in the <i>modulefile</i> man page for further explanation.</dd>
</dl><dl> 
<dt><b>keyword [-a] [-j] string</b></dt> 
<dd>See <i>search</i>.</dd>
</dl><dl> 
<dt><b>lint [-a] [modulefile...]</b></dt> 
<dd>Analyze syntax of one or more <i>modulefiles</i> with the linter command designated by the <i>tcl_linter</i> configuration option. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>If no <i>modulefile</i> is specified, all the <i>modulefiles</i> and modulerc available in enabled modulepaths are analyzed as well as global rc, user rc and modulecache files . Hidden modulefiles are also analyzed when <i>--all</i>/<i>-a</i> option is set.</p> <p>When <b>nagelfar.tcl</b> is the selected linter command, a static Tcl syntax analysis is performed. In addition, syntax of modulefile commands are checked in these files based on their kind (global/user rc, modulerc, modulecache or modulefile).</p> </dd>
</dl><dl> 
<dt><b>list [-t|-l|-j] [-a] [-o LIST] [-S|-C] [pattern...]</b></dt> 
<dd>List loaded modules. If a <i>pattern</i> is given, then the loaded modules are filtered to only list those whose name matches this <i>pattern</i>. It may contain wildcard characters. <i>pattern</i> is matched in a case insensitive manner by default. If multiple <i>patterns</i> are given, loaded module has to match at least one of them to be listed. <p>Module tags applying to the loaded modules are reported along the module name they are associated to (see <i>Module tags</i> section).</p> <p>Module variants selected on the loaded modules are reported along the module name they belong to (see <i>Module variants</i> section).</p> <p>A <i>Key</i> section is added at the end of the output in case some elements are reported in parentheses or chevrons along module name or if some graphical rendition is made over some output elements. This <i>Key</i> section gives hints on the meaning of such elements.</p> <p>The parameter <i>pattern</i> may also refer to a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>If <i>pattern</i> contains variant specification, loaded modules are included in results only if they match it. <i>pattern</i> may be a bare variant specification without mention of a module name.</p> </dd>
</dl><dl> 
<dt><b>load [options] modulefile...</b></dt> 
<dd>Load <i>modulefile</i> into the shell environment. <p><i>load</i> command accepts the following options:</p> </dd>
</dl> <ul> <li><b>--auto|--no-auto</b></li> <li><b>-f|--force</b></li> <li><b>--tag=taglist</b></li>
</ul>
<p>Once loaded, the <b>loaded</b> module tag is associated to the loaded module. If module has been automatically loaded by another module, the <b>auto-loaded</b> tag is associated instead (see <i>Module tags</i> section).</p>
<p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p>
<p>When several <i>modulefiles</i> are passed, they are loaded sequentially in the specified order. If one modulefile evaluation raises an error, load sequence continues: loaded modules prior the evaluation error are kept loaded and sequence is resumed with the load of remaining modulefile in list. Conversely, load sequence is aborted and already loaded modulefiles are withdrawn if <i>load</i> sub-command is defined in <i>abort_on_error</i> configuration option and <i>--force</i> option is not set.</p>
<p>The <i>--tag</i> option accepts a list of module tags to apply to <i>modulefile</i> once loaded. If module is already loaded, tags from <i>taglist</i> are added to the list of tags already applied to this module.</p><dl> 
<dt><b>load-any [options] modulefile...</b></dt> 
<dd>Load into the shell environment one of the <i>modulefile</i> specified. Try to load each <i>modulefile</i> specified in list from the left to the right until one got loaded or is found already loaded. Do not complain if <i>modulefile</i> cannot be found. But if its evaluation fails, an error is reported and next modulefile in list is evaluated. <p><i>load-any</i> command accepts the following options:</p> </dd>
</dl> <ul> <li><b>--auto|--no-auto</b></li> <li><b>-f|--force</b></li> <li><b>--tag=taglist</b></li>
</ul>
<p>Once loaded, the <b>loaded</b> module tag is associated to the loaded module. If module has been automatically loaded by another module, the <b>auto-loaded</b> tag is associated instead (see <i>Module tags</i> section).</p>
<p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p>
<p>The <i>--tag</i> option accepts a list of module tags to apply to <i>modulefile</i> once loaded. If module is already loaded, tags from <i>taglist</i> are added to the list of tags already applied to this module.</p><dl> 
<dt><b>mod-to-sh [options] shell modulefile...</b></dt> 
<dd>Evaluate <i>modulefile</i> and report resulting environment changes as code for <i>shell</i>. <p><i>mod-to-sh</i> command accepts the following options:</p> </dd>
</dl> <ul> <li><b>--auto|--no-auto</b></li> <li><b>-f|--force</b></li>
</ul>
<p>An attempt to load <i>modulefile</i> is made to get its environment changes. This evaluation does not change the current shell environment. Like for <i>load</i> sub-command, no evaluation occurs if <i>modulefile</i> is found loaded in current environment.</p>
<p>Changes made on environment variable intended for Modules private use (e.g., <i>LOADEDMODULES</i>, <i>_LMFILES_</i>, <b>__MODULES_*</b>) are ignored.</p>
<p><i>Shell</i> could be any shell name supported by <b>modulecmd.tcl</b>.</p>
<p>Produced <i>shell</i> code is returned on the message output channel by <b>modulecmd.tcl</b>. Thus it is not rendered in current environment by the <b>module</b> shell function.</p>
<p><i>mod-to-sh</i> automatically set <i>verbosity</i> to the <b>silent</b> mode, to avoid messages to mix with the produced shell code. Verbosity is not changed if set to the <b>trace</b> mode or any higher debugging level.</p>
<p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p>
<p>When several <i>modulefiles</i> are passed, they are evaluated sequentially in the specified order. If one modulefile evaluation raises an error, mod-to-sh sequence continues: environment change from modules evaluated prior the error are preserved and sequence is resumed with the evaluation of remaining modulefile in list. Conversely, mod-to-sh sequence is aborted and changes from already evaluated modules are withdrawn if <i>mod-to-sh</i> sub-command is defined in <i>abort_on_error</i> configuration option and <i>--force</i> option is not set.</p><dl> 
<dt><b>path modulefile</b></dt> 
<dd>Print path to <i>modulefile</i>. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> </dd>
</dl><dl> 
<dt><b>paths pattern</b></dt> 
<dd>Print path of available <i>modulefiles</i> matching <i>pattern</i>. <p>The parameter <i>pattern</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>If <i>pattern</i> contains variant specification or <i>Extra specifier</i>, the <i>Extra match search</i> process is triggered to collect command information used in modulefiles. Modules are included in results only if they match <i>pattern</i> variant specification and extra specifier. <i>pattern</i> may be a bare variant specification or extra specifier without mention of a module name.</p> </dd>
</dl><dl> 
<dt><b>prepend-path [options] variable value...</b></dt> 
<dd>Prepend <i>value</i> to environment <i>variable</i>. The <i>variable</i> is a colon, or <i>delimiter</i>, separated list. See <i>prepend-path</i> in the <i>modulefile</i> man page for <i>options</i> description and further explanation. <p>When <i>prepend-path</i> is called as a module sub-command, the reference counter variable, which denotes the number of times <i>value</i> has been added to environment <i>variable</i>, is not updated unless if the <b>--duplicates</b> option is set.</p> </dd>
</dl><dl> 
<dt><b>purge [-f]</b></dt> 
<dd>Unload all loaded <i>modulefiles</i>. <p>When the <i>--force</i> option is set, also unload <i>sticky modules</i>, modulefiles that are depended by non-unloadable modules and modulefiles raising an evaluation error.</p> <p>If one modulefile unload evaluation raises an error, purge sequence continues: unloaded modules prior the evaluation error are kept unloaded and sequence is resumed with the unload of remaining modulefiles. Conversely, purge sequence is aborted and already unloaded modulefiles are restored if <i>purge</i> sub-command is defined in <i>abort_on_error</i> configuration option and <i>--force</i> option is not set.</p> </dd>
</dl><dl> 
<dt><b>refresh</b></dt> 
<dd>Force a refresh of all non-persistent components of currently loaded modules. This should be used on derived shells where shell completions, shell aliases or shell functions need to be reinitialized but the environment variables have already been set by the currently loaded modules. <p>Loaded modules are evaluated in <b>refresh</b> mode following their load order. In this evaluation mode only the <i>complete</i>, <i>set-alias</i>, <i>set-function</i> and <i>puts</i> modulefile commands will produce environment changes. Other modulefile commands that produce environment changes (like <i>setenv</i> or <i>append-path</i>) are ignored during a <b>refresh</b> evaluation as their changes should already be applied.</p> <p>Only the loaded modules defining non-persistent environment changes are evaluated in <b>refresh</b> mode. Such loaded modules are listed in the <i>__MODULES_LMREFRESH</i> environment variable.</p> <p>If one modulefile evaluation raises an error, refresh sequence continues: environment changes from refreshed modules prior the evaluation error are preserved and sequence is resumed with the refresh of remaining modulefiles.</p> </dd>
</dl><dl> 
<dt><b>reload [-f]</b></dt> 
<dd>Unload then load all loaded <i>modulefiles</i>. <p>No unload then load is performed and an error is returned if the loaded <i>modulefiles</i> have unsatisfied constraint corresponding to the <i>prereq</i> and <i>conflict</i> they declare.</p> <p>When the <i>--force</i> option is set, unload modulefiles anyway even if an evaluation error occurs.</p> <p>If one modulefile load or unload evaluation raises an error, reload sequence aborts: environment changes coming from already evaluated modulefiles are withdrawn and remaining modulefile evaluations are skipped. Conversely, if <i>reload</i> is removed from <i>abort_on_error</i> configuration option list or if <i>--force</i> option is set, reload sequence continues: already achieved module evaluations are kept and reload sequence is resumed with the remaining modulefiles.</p> </dd>
</dl><dl> 
<dt><b>remove-path [options] variable value...</b></dt> 
<dd>Remove <i>value</i> from the colon, or <i>delimiter</i>, separated list in environment <i>variable</i>. See <i>remove-path</i> in the <i>modulefile</i> man page for <i>options</i> description and further explanation. <p>When <i>remove-path</i> is called as a module sub-command, the reference counter variable, which denotes the number of times <i>value</i> has been added to environment <i>variable</i>, is ignored and <i>value</i> is removed whatever the reference counter value set.</p> </dd>
</dl><dl> 
<dt><b>reset [-f]</b></dt> 
<dd>Restore initial environment, which corresponds to the loaded state after <i>Modules initialization</i>. <p><i>reset</i> sub-command restores the environment definition found in <i>__MODULES_LMINIT</i> environment variable.</p> <p>When the <i>--force</i> option is set, unload modulefiles anyway even if an evaluation error occurs.</p> <p><i>reset</i> behavior can be changed with <i>reset_target_state</i>. This configuration option is set by default to <b>__init__</b>, which corresponds to the above behavior description. When set to <b>__purge__</b>, <i>reset</i> performs a <i>purge</i> of the environment. When set to any other value, <i>reset</i> performs a <i>restore</i> of corresponding name collection.</p> </dd>
</dl><dl> 
<dt><b>restore [-f] [collection]</b></dt> 
<dd>Restore the environment state as defined in <i>collection</i>. If <i>collection</i> name is not specified, then it is assumed to be the <i>default</i> collection if it exists, <b>__init__</b> special collection otherwise. If <i>collection</i> is a fully qualified path, it is restored from this location rather than from a file under the user's collection directory. If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable is appended to the <i>collection</i> file name to restore. <p>If <i>collection</i> name is <b>__init__</b>, initial environment state defined in <i>__MODULES_LMINIT</i> environment variable is restored.</p> <p>When restoring a <i>collection</i>, the currently set <i>MODULEPATH</i> directory list and the currently loaded <i>modulefiles</i> are unused and unloaded then used and loaded to exactly match the <i>MODULEPATH</i> and loaded <i>modulefiles</i> lists saved in this <i>collection</i> file. The order of the paths and modulefiles set in <i>collection</i> is preserved when restoring. It means that currently loaded modules are unloaded to get the same <i>LOADEDMODULES</i> root than collection and currently used module paths are unused to get the same <i>MODULEPATH</i> root. Then missing module paths are used and missing modulefiles are loaded.</p> <p>If a module, without a default version explicitly defined, is recorded in a <i>collection</i> by its bare name: loading this module when restoring the collection will fail if the configuration option <i>implicit_default</i> is disabled.</p> <p>If one modulefile load or unload evaluation raises an error, restore sequence continues: environment changes from modules unloaded or loaded prior the evaluation error are preserved and sequence is resumed with the unload or load of remaining modulefiles.</p> <p>When the <i>--force</i> option is set, unload modulefiles anyway even if an evaluation error occurs.</p> </dd>
</dl><dl> 
<dt><b>rm [--auto|--no-auto] [-f] modulefile...</b></dt> 
<dd>See <i>unload</i>.</dd>
</dl><dl> 
<dt><b>save [collection]</b></dt> 
<dd>Record the currently set <i>MODULEPATH</i> directory list and the currently loaded <i>modulefiles</i> in a <i>collection</i> file under the user's collection directory <b>$HOME/.module</b>. If <i>collection</i> name is not specified, then it is assumed to be the <b>default</b> collection. If <i>collection</i> is a fully qualified path, it is saved at this location rather than under the user's collection directory. <p>If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable will be appended to the <i>collection</i> file name.</p> <p>By default, if a loaded modulefile corresponds to the explicitly defined default module version, the bare module name is recorded. If the configuration option <i>implicit_default</i> is enabled, the bare module name is also recorded for the implicit default module version. If <i>MODULES_COLLECTION_PIN_VERSION</i> is set to <b>1</b>, module version is always recorded even if it is the default version.</p> <p>By default, only the module tags specifically set with the <i>--tag</i> option or resulting from a specific module state (like <b>auto-loaded</b> and <b>keep-loaded</b> tags) are recorded in collection. If <i>MODULES_COLLECTION_PIN_TAG</i> is set to <b>1</b>, all tags are recorded in collection except <b>nearly-forbidden</b> tag.</p> <p>No <i>collection</i> is recorded and an error is returned if the loaded <i>modulefiles</i> have unsatisfied constraint corresponding to the <i>prereq</i> and <i>conflict</i> they declare.</p> </dd>
</dl><dl> 
<dt><b>savelist [-t|-l|-j] [-a] [-S|-C] [pattern...]</b></dt> 
<dd>List collections that are currently saved under the user's collection directory. If <i>MODULES_COLLECTION_TARGET</i> is set, only collections matching the target suffix will be displayed unless if the <i>--all</i>/<i>-a</i> option is set. <p>If a <i>pattern</i> is given, then the collections are filtered to only list those whose name matches this <i>pattern</i>. It may contain wildcard characters. <i>pattern</i> is matched in a case insensitive manner by default. If multiple <i>patterns</i> are given, collection has to match at least one of them to be listed.</p> <p>Stash collections are not listed unless if the <i>--all</i>/<i>-a</i> option is set. Stash collections can be listed with <i>stashlist</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>saverm [collection]</b></dt> 
<dd>Delete the <i>collection</i> file under the user's collection directory. If <i>collection</i> name is not specified, then it is assumed to be the <i>default</i> collection. If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable will be appended to the <i>collection</i> file name.</dd>
</dl><dl> 
<dt><b>saveshow [collection]</b></dt> 
<dd>Display the content of <i>collection</i>. If <i>collection</i> name is not specified, then it is assumed to be the <i>default</i> collection if it exists, <b>__init__</b> special collection otherwise. If <i>collection</i> is a fully qualified path, this location is displayed rather than a collection file under the user's collection directory. If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable will be appended to the <i>collection</i> file name. <p>If <i>collection</i> name is <b>__init__</b>, initial environment content defined in <i>__MODULES_LMINIT</i> environment variable is displayed.</p> </dd>
</dl><dl> 
<dt><b>search [-a] [-j] string</b></dt> 
<dd>Seeks through the <i>module-whatis</i> information of all <i>modulefiles</i> for the specified <i>string</i>. All <i>module-whatis</i> information matching the <i>string</i> in a case insensitive manner will be displayed. <i>string</i> may contain wildcard characters.</dd>
</dl><dl> 
<dt><b>sh-to-mod shell script [arg...]</b></dt> 
<dd>Evaluate with <i>shell</i> the designated <i>script</i> with defined <i>arguments</i> to find out the environment changes it does. Environment prior and after <i>script</i> evaluation are compared to determine these changes. They are translated into <i>modulefile</i> commands to output the modulefile content equivalent to the evaluation of shell script. <p>Changes on environment variables, shell aliases, shell functions, shell completions and current working directory are tracked.</p> <p>Changes made on environment variable intended for Modules private use (e.g., <i>LOADEDMODULES</i>, <i>_LMFILES_</i>, <b>__MODULES_*</b>) are ignored.</p> <p><i>Shell</i> could be specified as a command name or a fully qualified pathname. The following shells are supported: sh, dash, csh, tcsh, bash, ksh, ksh93, zsh and fish.</p> <p><i>Shell</i> could also be set to <b>bash-eval</b>. In this mode, bash shell <i>script</i> is not sourced but the output resulting from its execution is evaluated to determine the environment changes it does.</p> </dd>
</dl><dl> 
<dt><b>show modulefile...</b></dt> 
<dd>See <i>display</i>.</dd>
</dl><dl> 
<dt><b>source [options] modulefile...</b></dt> 
<dd>Execute <i>modulefile</i> into the shell environment. Once executed <i>modulefile</i> is not marked loaded in shell environment which differ from <i>load</i> sub-command. <p><i>source</i> command accepts the following options:</p> </dd>
</dl> <ul> <li><b>--auto|--no-auto</b></li> <li><b>-f|--force</b></li>
</ul>
<p>If <i>modulefile</i> corresponds to a fully qualified path, this file is executed. Otherwise <i>modulefile</i> is searched among the available modulefiles.</p>
<p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p>
<p>When several <i>modulefiles</i> are passed, they are evaluated sequentially in the specified order. If one modulefile evaluation raises an error, source sequence continues: environment changes from modules sourced prior the evaluation error are preserved and sequence is resumed with the source of remaining modulefile in list.</p><dl> 
<dt><b>spider [-d|-L] [-t|-l|-j] [-a] [-o LIST] [-S|-C] [--indepth|--no-indepth] [pattern...]</b></dt> 
<dd>List all available <i>modulefiles</i> found in enabled modulepaths and recursively found in modulepaths enabled by available <i>modulefiles</i>. <p><i>spider</i> sub-command first performs an <i>Extra match search</i> to get all modulepaths to look at. These modulepaths are collected from the directory arguments set to the <i>module use</i>, <i>append-path MODULEPATH</i> or <i>prepend-path</i> <i>MODULEPATH</i> modulefile commands. Collecting modulepaths is first achieved in the global/user rc section and modulepaths defined in <i>MODULEPATH</i> then in each modulepath collected from modulefiles, and so on. As collecting modulepaths implies evaluating every available modulefiles, it is advised to build and use <i>Module cache</i> to improve search speed.</p> <p>Once modulepaths are gathered, <i>spider</i> proceeds and reports like <i>avail</i> sub-command. The same set of options are supported.</p> <p>If a <i>pattern</i> argument is given, then each collected modulepath is searched for <i>modulefiles</i> whose pathname, symbolic version-name or alias match <i>pattern</i> in a case insensitive manner by default. <i>pattern</i> may contain wildcard characters.i</p> <p>Symbolic version-names and aliases found in the search are displayed in the result of this sub-command. Symbolic version-names are displayed next to the <i>modulefile</i> they are assigned to within parenthesis. Aliases are listed in the modulepath section where they have been defined. To distinguish aliases from <i>modulefiles</i> a <b>@</b> symbol is added within parenthesis next to their name. Aliases defined through a global or user specific module RC file are listed under the <b>global/user modulerc</b> section.</p> <p>When colored output is enabled and a specific graphical rendition is defined for module <i>default</i> version, the <b>default</b> symbol is omitted and instead the defined graphical rendition is applied to the relative modulefile. When colored output is enabled and a specific graphical rendition is defined for module alias, the <b>@</b> symbol is omitted. The defined graphical rendition applies to the module alias name. See <i>MODULES_COLOR</i> and <i>MODULES_COLORS</i> sections for details on colored output.</p> <p>Module tags applying to the available <i>modulefiles</i> returned by the <i>spider</i> sub-command are reported along the module name they are associated to (see <i>Module tags</i> section).</p> <p>Module variants and their available values may be reported along the module name they belong to (see <i>Module variants</i> section) if defined in spider output configuration option (see <i>--output</i>/<i>-o</i> option). The <i>Extra match search</i> process is triggered to collect variant information.</p> <p>A <i>Key</i> section is added at the end of the output in case some elements are reported in parentheses or chevrons along module name or if some graphical rendition is made over some output elements. This <i>Key</i> section gives hints on the meaning of such elements.</p> <p>The parameter <i>pattern</i> may also refer to a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>If <i>pattern</i> contains variant specification or <i>Extra specifier</i>, the <i>Extra match search</i> process is triggered to collect command information used in modulefiles. Modules are included in results only if they match <i>pattern</i> variant specification and extra specifier. <i>pattern</i> may be a bare variant specification or extra specifier without mention of a module name.</p> <p>When several <i>patterns</i> are provided all modulefiles matching at least one of these <i>patterns</i> are listed.</p> </dd>
</dl><dl> 
<dt><b>stash [-f]</b></dt> 
<dd><i>Save</i> current environment in a stash collection then <i>reset</i> to initial environment. <p>A collection is created only if current environment state differs from initial environment. Stash collection is named <i>stash-&lt;unix_millis_timestamp&gt;</i> where <i>&lt;unix_millis_timestamp&gt;</i> is the number of milliseconds between Unix Epoch and when this command is run.</p> <p>If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable will be appended to the stash collection file name.</p> <p>When the <i>--force</i> option is set, unload modulefiles anyway even if an evaluation error occurs.</p> </dd>
</dl><dl> 
<dt><b>stashclear</b></dt> 
<dd>Remove all stash collection files of current <i>collection_target</i>. If no collection target is currently set, remove stash collection files without a target suffix.</dd>
</dl><dl> 
<dt><b>stashlist [-t|-l|-j]</b></dt> 
<dd>List all stash collection files of current <i>collection_target</i>. If no collection target is currently set, list stash collection files without a target suffix.</dd>
</dl><dl> 
<dt><b>stashpop [-f] [stash]</b></dt> 
<dd><i>Restore</i> <i>stash</i> collection then delete corresponding collection file. <p><i>stash</i> is either a full stash collection name (i.e., <i>stash-&lt;unix_millis_timestamp&gt;</i>) or a stash index. Most recent stash collection has index <i>0</i>, <i>1</i> is the one before it. When no <i>stash</i> is given the latest stash collection is assumed (that is stash index <i>0</i>).</p> <p>If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable will be appended to the stash collection file name to restore.</p> <p>When the <i>--force</i> option is set, unload modulefiles anyway even if an evaluation error occurs.</p> </dd>
</dl><dl> 
<dt><b>stashrm [stash]</b></dt> 
<dd><i>Remove</i> <i>stash</i> collection file. <p><i>stash</i> is either a full stash collection name (i.e., <i>stash-&lt;unix_millis_timestamp&gt;</i>) or a stash index. Most recent stash collection has index <i>0</i>, <i>1</i> is the one before it. When no <i>stash</i> is given the latest stash collection is assumed (that is stash index <i>0</i>).</p> <p>If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable will be appended to the stash collection file name to delete.</p> </dd>
</dl><dl> 
<dt><b>stashshow [stash]</b></dt> 
<dd><i>Display</i> the content of <i>stash</i> collection file. <p><i>stash</i> is either a full stash collection name (i.e., <i>stash-&lt;unix_millis_timestamp&gt;</i>) or a stash index. Most recent stash collection has index <i>0</i>, <i>1</i> is the one before it. When no <i>stash</i> is given the latest stash collection is assumed (that is stash index <i>0</i>).</p> <p>If <i>MODULES_COLLECTION_TARGET</i> is set, a suffix equivalent to the value of this variable will be appended to the stash collection file name to display.</p> </dd>
</dl><dl> 
<dt><b>state [name]</b></dt> 
<dd>Gets <b>modulecmd.tcl</b> states. Reports the currently set value of passed state <i>name</i> or all existing states if no <i>name</i> passed.</dd>
</dl><dl> 
<dt><b>swap [options] [modulefile1] modulefile2</b></dt> 
<dd>See <i>switch</i>.</dd>
</dl><dl> 
<dt><b>switch [options] [modulefile1] modulefile2</b></dt> 
<dd>Switch loaded <i>modulefile1</i> with <i>modulefile2</i>. If <i>modulefile1</i> is not specified, it is assumed to be the currently loaded module that shares the same root name as <i>modulefile2</i>. The root name is defined as the initial part of a module name, i.e., all characters preceding the first <b>/</b>. <p><i>switch</i> command accepts the following options:</p> </dd>
</dl> <ul> <li><b>--auto|--no-auto</b></li> <li><b>-f|--force</b></li> <li><b>--tag=taglist</b></li>
</ul>
<p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p>
<p>The <i>--tag</i> option accepts a list of module tags to apply to <i>modulefile</i> once loaded. If module is already loaded, tags from <i>taglist</i> are added to the list of tags already applied to this module.</p>
<p>When the <i>--force</i> option is set, unload modulefiles anyway even if an evaluation error occurs.</p>
<p>If unload evaluation of <i>modulefile1</i> raises an error, switch sequence aborts: no environment change from <i>modulefile1</i> unload is applied and load of <i>modulefile2</i> is skipped. Conversely, if <b>switch_unload</b> value is removed from <i>abort_on_error</i> configuration option list (and <b>switch</b> value is not set there) or if <i>--force</i> option is set, switch sequence continues. If <i>modulefile1</i> is tagged <b>super-sticky</b>, switch sequence aborts in any case.</p>
<p>If load evaluation of <i>modulefile2</i> raises an error, switch sequence continues: environment changes from <i>modulefile1</i> unload are applied but not those from failed <i>modulefile2</i> load. Conversely, whole switch sequence is aborted and unloaded <i>modulefile1</i> is restored if <i>switch</i> sub-command is defined in <i>abort_on_error</i> configuration option and <i>--force</i> option is not set.</p><dl> 
<dt><b>test modulefile...</b></dt> 
<dd>Execute and display results of the Module-specific tests for the <i>modulefile</i>. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>When several <i>modulefiles</i> are passed, they are evaluated sequentially in the specified order. If one modulefile evaluation raises an error, test sequence continues.</p> </dd>
</dl><dl> 
<dt><b>try-add [options] modulefile...</b></dt> 
<dd>See <i>try-load</i>.</dd>
</dl><dl> 
<dt><b>try-load [options] modulefile...</b></dt> 
<dd>Like <i>load</i> sub-command, load <i>modulefile</i> into the shell environment, but do not complain if <i>modulefile</i> cannot be found. If <i>modulefile</i> is found but its evaluation fails, error is still reported. <p><i>try-load</i> command accepts the following options:</p> </dd>
</dl> <ul> <li><b>--auto|--no-auto</b></li> <li><b>-f|--force</b></li> <li><b>--tag=taglist</b></li>
</ul>
<p>Once loaded, the <b>loaded</b> module tag is associated to the loaded module. If module has been automatically loaded by another module, the <b>auto-loaded</b> tag is associated instead (see <i>Module tags</i> section).</p>
<p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p>
<p>The <i>--tag</i> option accepts a list of module tags to apply to <i>modulefile</i> once loaded. If module is already loaded, tags from <i>taglist</i> are added to the list of tags already applied to this module.</p>
<p>When several <i>modulefiles</i> are passed, they are try-loaded sequentially in the specified order. If one modulefile evaluation raises an error, try-load sequence continues: loaded modules prior the evaluation error are kept loaded and sequence is resumed with the load of remaining modulefile in list. Conversely, try-load sequence is aborted and already loaded modulefiles are withdrawn if <i>try-load</i> sub-command is defined in <i>abort_on_error</i> configuration option and <i>--force</i> option is not set.</p><dl> 
<dt><b>unload [--auto|--no-auto] [-f] modulefile...</b></dt> 
<dd>Remove <i>modulefile</i> from the shell environment. <p>The parameter <i>modulefile</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>When the <i>--force</i> option is set, unload modulefiles anyway even if an evaluation error occurs.</p> <p>When several <i>modulefiles</i> are passed, they are unloaded sequentially in the specified order. If one modulefile evaluation raises an error, unload sequence continues: unloaded modules prior the evaluation error are kept unloaded and sequence is resumed with the unload of remaining modulefile in list. Conversely, unload sequence is aborted and already unloaded modulefiles are restored if <i>unload</i> sub-command is defined in <i>abort_on_error</i> configuration option and <i>--force</i> option is not set.</p> </dd>
</dl><dl> 
<dt><b>unuse directory...</b></dt> 
<dd>Remove one or more <i>directories</i> from the <i>MODULEPATH</i> environment variable. <p>If <i>module unuse</i> is called during a modulefile evaluation, the reference counter environment variable <i>__MODULES_SHARE_MODULEPATH</i>, which denotes the number of times <i>directory</i> has been enabled, is checked and <i>directory</i> is removed only if its relative counter is equal to 1 or not defined. Otherwise <i>directory</i> is kept and reference counter is decreased by 1. When <i>module unuse</i> is called from the command-line or within an initialization modulefile script <i>directory</i> is removed whatever the reference counter value set.</p> <p>If <i>directory</i> corresponds to the concatenation of multiple paths separated by colon character, each path is treated separately.</p> </dd>
</dl><dl> 
<dt><b>update [-f]</b></dt> 
<dd>See <i>reload</i>.</dd>
</dl><dl> 
<dt><b>use [-a|--append] directory...</b></dt> 
<dd>Prepend one or more <i>directories</i> to the <i>MODULEPATH</i> environment variable. The <b>--append</b> flag will append the <i>directory</i> to <i>MODULEPATH</i>. <p>When <i>directory</i> is already defined in <i>MODULEPATH</i>, it is not added again or moved at the end or at the beginning of the environment variable.</p> <p>If <i>module use</i> is called during a modulefile evaluation, the reference counter environment variable <i>__MODULES_SHARE_MODULEPATH</i> is also set to increase the number of times <i>directory</i> has been added to <i>MODULEPATH</i>. Reference counter is not updated when <i>module use</i> is called from the command-line or within an initialization modulefile script.</p> <p>A <i>directory</i> that does not exist yet can be specified as argument and then be added to <i>MODULEPATH</i>.</p> </dd>
</dl><dl> 
<dt><b>whatis [-a] [-j] [pattern...]</b></dt> 
<dd>Display the information set up by the <i>module-whatis</i> commands inside <i>modulefiles</i> matching <i>pattern</i>. <i>pattern</i> may contain wildcard characters. If no <i>pattern</i> is specified, all <i>module-whatis</i> lines will be shown. <p>The parameter <i>pattern</i> may also be a symbolic modulefile name or a modulefile alias. It may also leverage a specific syntax to finely select module version (see <i>Advanced module version specifiers</i> section below).</p> <p>If <i>pattern</i> contains variant specification or <i>Extra specifier</i>, the <i>Extra match search</i> process is triggered to collect command information used in modulefiles. Modules are included in results only if they match <i>pattern</i> variant specification and extra specifier. <i>pattern</i> may be a bare variant specification or extra specifier without mention of a module name.</p> </dd>
</dl><h3>Modulefiles</h3>
<p><i>modulefiles</i> are written in the Tool Command Language (Tcl) and are interpreted by <b>modulecmd.tcl</b>. <i>modulefiles</i> can use conditional statements. Thus the effect a <i>modulefile</i> will have on the environment may change depending upon the current state of the environment.</p>
<p>Environment variables are unset when unloading a <i>modulefile</i>. Thus, it is possible to <i>load</i> a <i>modulefile</i> and then <i>unload</i> it without having the environment variables return to their prior state.</p> <h3>Advanced module version specifiers</h3>
<p>When the advanced module version specifiers mechanism is enabled (see <i>MODULES_ADVANCED_VERSION_SPEC</i>), the specification of modulefile passed on Modules sub-commands changes. After the module name a version constraint and variants may be added.</p> <h3>Version specifiers</h3>
<p>After the module name a version constraint prefixed by the <b>@</b> character may be added. It could be directly appended to the module name or separated from it with a space character.</p>
<p>Constraints can be expressed to refine the selection of module version to:</p> <ul> <li>a single version with the <b>@version</b> syntax, for instance <b>foo@1.2.3</b> syntax will select module <b>foo/1.2.3</b></li> <li>a list of versions with the <b>@version1,version2,...</b> syntax, for instance <b>foo@1.2.3,1.10</b> will match modules <b>foo/1.2.3</b> and <b>foo/1.10</b></li> <li>a range of versions with the <b>@version1:</b>, <b>@:version2</b> and <b>@version1:version2</b> syntaxes, for instance <b>foo@1.2:</b> will select all versions of module <b>foo</b> greater than or equal to <b>1.2</b>, <b>foo@:1.3</b> will select all versions less than or equal to <b>1.3</b> and <b>foo@1.2:1.3</b> matches all versions between <b>1.2</b> and <b>1.3</b> including <b>1.2</b> and <b>1.3</b> versions</li>
</ul><p>Advanced specification of single version or list of versions may benefit from the activation of the extended default mechanism (see <i>MODULES_EXTENDED_DEFAULT</i>) to use an abbreviated notation like <b>@1</b> to refer to more precise version numbers like <b>1.2.3</b>. Range of versions on its side natively handles abbreviated versions.</p>
<p>In order to be specified in a range of versions or compared to a range of versions, the version major element should corresponds to a number. For instance <b>10a</b>, <b>1.2.3</b>, <b>1.foo</b> are versions valid for range comparison whereas <b>default</b> or <b>foo.2</b> versions are invalid for range comparison.</p>
<p>Range of versions can be specified in version list, for instance <b>foo@:1.2,1.4:1.6,1.8:</b>. Such specification helps to exclude specific versions, like versions <b>1.3</b> and <b>1.7</b> in previous example.</p>
<p>If the implicit default mechanism is also enabled (see <i>MODULES_IMPLICIT_DEFAULT</i>), a <b>default</b> and <b>latest</b> symbolic versions are automatically defined for each module name (also at each directory level for deep <i>modulefiles</i>). These automatic version symbols are defined unless a symbolic version, alias, or regular module version already exists for these <b>default</b> or <b>latest</b> version names. Using the <b>mod@latest</b> (or <b>mod/latest</b>) syntax ensures highest available version will be selected.</p>
<p>The symbolic version <b>loaded</b> may be used over loaded module name to designate the loaded version of the module with associated selected variants. This version symbol should be specified using the <b>@</b> prefix notation (e.g., <b>foo@loaded</b>). An error is returned if no version of designated module is currently loaded.</p> <h3>Variants</h3>
<p>After the module name, variants can be specified. <i>Module variants</i> are alternative evaluation of the same <i>modulefile</i>. A variant is specified by associating a value to its name. This specification is then transmitted to the evaluating <i>modulefile</i> which instantiates the variant in the <i>ModuleVariant</i> array variable when reaching the <i>variant</i> modulefile command declaring this variant.</p>
<p>Variant can be specified with the <b>name=value</b> syntax where <i>name</i> is the declared variant name and <i>value</i>, the value this variant is set to when evaluating the <i>modulefile</i>.</p>
<p>Boolean variants can be specified with the <b>+name</b> syntax to set this variant on and with the <b>-name</b> or <b>~name</b> syntaxes to set this variant off. The <b>-name</b> syntax is not supported on <i>ml</i> command as the minus sign already means to unload designated module. The <b>~name</b> and <b>+name</b> syntaxes could also be defined appended to another specification word (e.g., the module name, version or another variant specification), whereas <b>-name</b> syntax must be the start of a new specification word.</p>
<p>Boolean variants may also be specified with the <b>name=value</b> syntax. <i>value</i> should be set to <b>1</b>, <b>true</b>, <b>t</b>, <b>yes</b>, <b>y</b> or <b>on</b> to enable the variant or it should be set to <b>0</b>, <b>false</b>, <b>f</b>, <b>no</b>, <b>n</b> or <b>off</b> to disable the variant.</p>
<p>Shortcuts may be used to abbreviate variant specification. The <i>variant_shortcut</i> configuration option associates shortcut character to variant name. With a shortcut defined, variant could be specified with the <b>&lt;shortcut&gt;value</b> syntax. For instance if character <b>%</b> is set as a shortcut for variant <b>foo</b>, the <b>%value</b> syntax is equivalent to the <b>foo=value</b> syntax.</p>
<p>A variant shortcut must be of one character length and must avoid characters used for other concerns or in module names or version specifications (i.e., <i>[-+~/@=:,a-zA-Z0-9]</i>).</p>
<p>Variant <i>name</i> should only be composed of characters part of the <b>A-Za-z0-9_-</b> range. Also, a variant name cannot start with <b>-</b> (minus) character and the overall name cannot just be a number.</p>
<p>Specific characters used in variant specification syntax cannot be used as part of the name or version of a module. These specific characters are <b>+</b>, <b>~</b>, <b>=</b> and all characters set as variant shortcut. Exception is made for <b>+</b> and <b>~</b> characters if string that follows after does not correspond to a valid variant name (e.g., <i>name+</i>, <i>name++</i>, <i>name/version+1</i>).</p> <h3>Extra specifier</h3>
<p>After the module name, extra specifiers can be defined in module search context. Extra specifiers are an extra query to list available modulefiles based on their content definition. They rely on the <i>Extra match search</i> mechanism that collects content of available modulefiles.</p>
<p>Extra specifier can be set with the <b>element:name[,name,...]</b> syntax where <i>element</i> is a Tcl modulefile command and <i>name</i> an item defined by this command. Depending on the kind of Tcl modulefile command, <i>name</i> can refer to an environment variable, a shell alias, a module specification, etc.</p>
<p>Supported extra specifier <i>elements</i> are:</p> <ul> <li><b>variant</b>, <b>complete</b>, <b>uncomplete</b>, <b>set-alias</b>, <b>unset-alias</b>, <b>set-function</b>, <b>unset-function</b>, <b>chdir</b>, <b>tag</b></li> <li><b>setenv</b>, <b>unsetenv</b>, <b>append-path</b>, <b>prepend-path</b>, <b>remove-path</b> and <b>pushenv</b>: these elements related to environment variable handling may also be aliased <b>envvar</b></li> <li><b>family</b> and <b>provide</b>: these elements related to module alias may also be aliases <b>provided-alias</b></li> <li><b>prereq</b>, <b>prereq-any</b>, <b>prereq-all</b>, <b>depends-on</b>, <b>depends-on-any</b>, <b>always-load</b>, <b>load</b>, <b>load-any</b>, <b>try-load</b>, <b>switch</b> and <b>switch-on</b>: these elements related to module requirement definition accept a module specification as value <i>name</i> and may be aliased <b>require</b></li> <li><b>conflict</b>, <b>unload</b>, <b>switch</b> and <b>switch-off</b>: these elements related to module incompatibility definition accept a module specification as value <i>name</i> and may be aliased <b>incompat</b></li> <li><b>use</b></li>
</ul><p>Each of the above supported <i>elements</i> corresponds to a Tcl modulefile command. <b>load</b>, <b>load-any</b>, <b>try-load</b>, <b>switch</b>, <b>unload</b> and <b>use</b> match corresponding module sub-commands. <b>prereq-any</b> is an alias on <b>prereq</b>, <b>depends-on-any</b> and vice versa as both Tcl modulefile commands are the same. Following the same trend <b>prereq-all</b> is an alias on <b>depends-on</b> and vice versa. Regarding <b>switch-off</b> and <b>switch-on</b> elements they correspond respectively to the module to unload (if specified) and the module to load on a <b>module switch</b> command. <b>switch</b> is an alias that matches both <b>switch-off</b> and <b>switch-on</b> elements. <b>require</b> and <b>incompat</b> <i>elements</i> do not match module commands where <b>--not-req</b> option is set. Setting the <b>MODULEPATH</b> environment variable with <b>append-path</b> or <b>prepend-path</b> commands can be queried with <b>use</b> element.</p>
<p>When several <i>names</i> are set on one <i>element</i> criterion (e.g., <b>env:PATH,LD_LIBRARY_PATH</b>), they act as an <i>OR</i> operation. Which means modules listed in result are those matching any of the <i>element</i> <i>names</i> defined.</p>
<p>When several extra specifiers are set on a module search query (e.g., <b>env:PATH env:LD_LIBRARY_PATH</b>), they act as an <i>AND</i> operation. Which means modules listed in result are those matching all extra specifiers defined.</p>
<p>When an extra specifier is prefixed by <b>not:</b> (e.g., <b>not:env:PATH</b>), it acts as a <i>NOT</i> operation. Which means modules listed in result are those not matching the extra specifier defined.</p>
<p>Module specification used as <i>name</i> value for some extra specifier <i>elements</i> may leverage <i>Advanced module version specifiers</i> syntax. However if a module version range or list is implied, it is currently resolved to existing modules. Thus it may not match modulefile definitions targeting modules that do not exist. In addition, module aliases and symbolic versions are not resolved to their target either if set in extra specifier query or in modulefile definition.</p>
<p>Extra specifier can only be set in a module search context (<i>avail</i>, <i>spider</i>, <i>whatis</i> and <i>paths</i> sub-commands). An error is raised if used on a module specification query in another context. An error is also raised if an unknown extra specifier <i>element</i> is defined in search query.</p> <h3>Module tags</h3>
<p>Module tags are piece of information that can be associated to individual modulefiles. Tags could be purely informational or may lead to specific behaviors.</p>
<p>Module tags may be inherited from the module state set by a modulefile command or consequence of a module action. The inherited tags are:</p> <ul> <li><b>auto-loaded</b>: module has been automatically loaded by another module</li> <li><b>forbidden</b>: module has been set <i>forbidden</i> through the use of the <i>module-forbid</i> command and thus this module cannot be loaded.</li> <li><b>hidden</b>: module has been set <i>hidden</i> through the use of the <i>module-hide</i> command and thus it is not reported by default among the result of <i>avail</i> or <i>spider</i> sub-commands.</li> <li><b>hidden-loaded</b>: module has been set <i>hidden once loaded</i> through the use of the <i>module-hide --hidden-loaded</i> command thus it is not reported by default among the result of a <i>list</i> sub-command.</li> <li><b>loaded</b>: module is currently loaded</li> <li><b>nearly-forbidden</b>: module will soon be <i>forbidden</i>, which has been set through the use of the <i>module-forbid</i> command. Thus this module will soon not be able to load anymore.</li> <li><b>warning</b>: a warning message for the use of the module is set through the use of the <i>module-warn</i> command.</li>
</ul><p>Tags may also be associated to modules by using the <i>module-tag</i> modulefile command. Among tags that could be set this way, some have a special meaning:</p> <ul> <li><b>keep-loaded</b>: auto-loaded module cannot be automatically unloaded. This tag is also set through the use of the <i>always-load</i> command.</li> <li><b>sticky</b>: module once loaded cannot be unloaded unless forced or reloaded (see <i>Sticky modules</i> section)</li> <li><b>super-sticky</b>: module once loaded cannot be unloaded unless reloaded, module cannot be unloaded even if forced (see <i>Sticky modules</i> section)</li>
</ul><p>The <i>--tag</i> option helps to apply additional tags to modules. It is available on <i>load</i>, <i>load-any</i>, <i>switch</i> and <i>try-load</i> sub-commands and on <i>always-load</i>, <i>depends-on</i>, <i>depends-on-any</i>, <i>module</i>, <i>prereq</i>, <i>prereq-all</i> and <i>prereq-any</i> modulefile commands. In case the designated module is already loaded, the additional tags are added to the list of tags already applied to this module.</p>
<p>Module tags are reported along the module they are associated to on <i>avail</i>, <i>list</i> and <i>spider</i> sub-command results and also when module's loading, unloading, refreshing or tagging evaluation is mentioned. Tags could be reported either:</p> <ul> <li>along the module name, all tags set within angle brackets, each tag separated from the others with a colon character (e.g., <b>foo/1.2 &lt;tag1:tag2&gt;</b>).</li> <li>graphically rendered over the module name for each tag associated to a Select Graphic Rendition (SGR) code in the color palette (see <i>MODULES_COLORS</i>)</li>
</ul><p>When an abbreviated string is associated to a tag name (see <i>MODULES_TAG_ABBREV</i>), this abbreviation is used to report tag along the module name or the tag is graphically rendered over the module name if a SGR code is associated with tag abbreviation in the color palette. With an abbreviation set, the SGR code associated to the tag full name is ignored thus an SGR code should be associated to the abbreviation to get a graphical rendering of tag. If the abbreviation associated to a tag corresponds to the empty string, tag is not reported.</p>
<p>Graphical rendering is made over the tag name or abbreviation instead of over the module name for each tag name or abbreviation set in the <i>MODULES_TAG_COLOR_NAME</i> environment variable.</p>
<p>When several tags have to be rendered graphically over the same module name, each tag is rendered over a sub-part of the module name. In case more tags need to be rendered than the total number of characters in the module name, the remaining tags are graphically rendered over the tag name instead of over the module name.</p>
<p>When the JSON output mode is enabled (with <i>--json</i>), tags are reported by their name under the <b>tags</b> attribute. Tag abbreviation and color rendering do not apply on JSON output.</p>
<p>Module tags cannot be used in search query to designate a modulefile.</p> <h3>Sticky modules</h3>
<p>Modules are said <i>sticky</i> when they cannot be unloaded (they stick to the loaded environment). Two kind of stickiness can be distinguished:</p> <ul> <li><b>sticky</b> module: cannot be unloaded unless if the unload is forced or if the module is reloaded after being unloaded or if restoring a collection.</li> <li><b>super-sticky</b> module: cannot be unloaded unless if the module is reloaded after being unloaded; super-sticky modules cannot be unloaded even if the unload is forced.</li>
</ul><p>Modules are designated sticky by associating them the <b>sticky</b> or the <b>super-sticky</b> <i>module tag</i> with the <i>module-tag</i> modulefile command.</p>
<p>When stickiness is defined over the generic module name (and not over a specific module version, a version list or a version range), sticky or super-sticky module can be swapped by another version of module. For instance if the <b>sticky</b> tag is defined over <i>foo</i> module, loaded module <i>foo/1.2</i> can be swapped by <i>foo/2.0</i>. Such stickiness definition means one version of module should stay loaded whatever version it is.</p>
<p>When restoring a <i>collection</i> or resetting to the initial environment, sticky modules are unloaded to ensure <i>restore</i> or <i>reset</i> sub-commands fully set the environment in target collection or initial state. Super-sticky modules still cannot be unloaded with <i>restore</i> and <i>reset</i> sub-commands.</p> <h3>Module variants</h3>
<p>Module variants are alternative evaluation of the same <i>modulefile</i>. A variant is specified by associating a value to its name when designating module. Variant specification relies on the <i>Advanced module version specifiers</i> mechanism.</p>
<p>Once specified, variant's value is transmitted to the evaluating <i>modulefile</i> which instantiates the variant in the <i>ModuleVariant</i> array variable when reaching the <i>variant</i> modulefile command declaring this variant. For instance the <b>module load foo/1.2 bar=value1</b> command leads to the evaluation of <i>foo/1.2</i> modulefile with <i>bar=value1</i> variant specification. When reaching the <b>variant bar value1 value2 value3</b> command in modulefile during its evaluation, the <b>ModuleVariant(bar)</b> array element is set to the <b>value1</b> string.</p>
<p>Once variants are instantiated, modulefile's code could check the variant values to adapt the evaluation and define for instance different module requirements or produce different environment variable setup.</p>
<p>Variants are interpreted in contexts where <i>modulefiles</i> are evaluated. Variants specified on module designation are ignored by the <i>is-avail</i> or <i>path</i> sub-commands. On search sub-commands (<i>avail</i>, <i>spider</i>, <i>whatis</i> and <i>paths</i>), variants are interpreted and trigger the <i>Extra match search</i> process to filter results.</p>
<p>When modulefile is evaluated a value should be specified for each variant this modulefile declares. When reaching the <i>variant</i> modulefile command declaring a variant, an error is raised if no value is specified for this variant and if no default value is declared. Specified variant value should match a value from the declared accepted value list if such list is defined otherwise an error is raised. Additionally if a variant is specified but does not correspond to a variant declared in modulefile, an error is raised.</p>
<p>When searching for modules with variants specified in search query, the <i>Extra match search</i> process triggers a specific <i>scan</i> modulefile evaluation. Variants defined in modulefile are collected during this evaluation then compared to the variants specified in search query. If there is a match, module is included in search results otherwise it is withdrawn.</p>
<p>When searching for available modules, if one variant is specified multiple times, matching modules are those providing all specified variant values. For instance <b>bar=value1 bar=value2</b> will return modules defining a <b>bar</b> variant with <b>value1</b> and <b>value2</b> as available values. On a module selection context, only the last specified value is retained. Which means on previous example that <b>bar</b> variant is set to <b>value2</b>.</p>
<p>When searching for available modules, multiple values may be set on one variant criterion, which matches modules that provide any of these variant values. For instance <b>bar=value1,value2</b> will return modules defining a <b>bar</b> variant with either <b>value1</b> or <b>value2</b> as available value.</p>
<p>When searching for available modules, <b>not:</b> prefix may be added on variant criterion, which matches modules that do not provide these variant values. For instance <b>not:bar=value1</b> will return modules not defining a <b>bar</b> variant or defining a <b>bar</b> variant but without <b>value1</b> among available values.</p>
<p>Module variants are reported along the module they are associated to on <i>list</i> sub-command results. They are also reported on <i>avail</i> and <i>spider</i> sub-commands if specified in search query or added to the element to report in sub-command output (see <i>--output</i>/<i>-o</i> option).</p>
<p>Variants are reported within curly braces next to module name, each variant definition separated from the others with a colon character (e.g., <b>foo/1.2{variant1=value:+variant2}</b>). Boolean variants are reported with the <b>+name</b> or <b>-name</b> syntaxes on <i>list</i> sub-command or with the <b>name=on,off</b> syntax on <i>avail</i> and <i>spider</i> sub-commands. When a shortcut character is defined for a variant (see <i>MODULES_VARIANT_SHORTCUT</i>) it is reported with the <b>&lt;shortcut&gt;value</b> syntax. For instance if <b>%</b> character is defined as a shortcut for <i>variant1</i>: <b>foo/1.2{%value:+variant2}</b>.</p>
<p>When the JSON output mode is enabled (with <i>--json</i>), variants are reported under the <b>variants</b> JSON object as name/value pairs. Values of Boolean variant are set as JSON Boolean. Other values are set as JSON strings. Variant shortcut and color rendering do not apply on JSON output.</p> <h3>Extra match search</h3>
<p>Extra match search is a mechanism that evaluates available modulefiles during a module search to find those matching an extra query or to report additional information. After selecting modulefiles that match the module name and version specified in search query, these remaining modulefiles are evaluated to collect their content.</p>
<p>Extra match search is available on the following module search sub-commands: <i>avail</i>, <i>spider</i>, <i>whatis</i> and <i>paths</i>.</p>
<p>Extra match search is triggered when:</p> <ul> <li><i>Module variants</i> and their available values have to be reported in avail and spider outputs (see <i>--output</i>/<i>-o</i> option): extra match search is triggered to collect variant information</li> <li>Provided module aliases have to be reported in avail and spider outputs (see <i>--output</i>/<i>-o</i> option): extra match search is triggered to collect these module aliases defined within modulefiles</li> <li>Module variant is specified in search query: extra match search is triggered to collect variant information then match them against variant specified in query</li> <li><i>Extra specifier</i> is specified in search query: extra match search is triggered to collect commands used in modulefiles or modulercs then match them against extra specifier query</li>
</ul><p>If search query does not contain an extra query and if variant or provided alias information should not be reported, no extra match search is performed. If search query does not contain any module name and version but contains an extra query or if variant information should be reported, extra match search is applied to all available modulefiles. If provided alias information should be reported, extra match search is applied to all available modulefiles even if search query contains a module specification.</p>
<p>During this specific evaluation, modulefiles are interpreted in <i>scan</i> mode. This mode aims to collect the different Tcl modulefile commands used. Special care should be given when writing modulefiles to ensure they cope with such evaluation mode.</p>
<p>Modulefiles tagged <i>forbidden</i> are excluded from extra match search evaluation. Thus they are excluded from result when this mechanism is triggered.</p>
<p>No <i>scan</i> modulefile evaluation is performed if search query is only composed of <b>tag</b> extra specifier. Module tags are defined in modulercs thus no modulefile evaluation is required to get tags applying to a modulefile.</p>
<p>As extra match search implies additional modulefile evaluations, it is advised to build and use <i>Module cache</i> to improve search speed.</p> <h3>Collections</h3>
<p>Collections describe a sequence of <i>module use</i> then <i>module load</i> commands that are interpreted by <b>modulecmd.tcl</b> to set the user environment as described by this sequence.</p>
<p>Collections are generated by the <i>save</i> sub-command that dumps the current user environment state in terms of module paths and loaded modules. By default collections are saved under the <b>$HOME/.module</b> directory.</p> 
<pre>$ module list
Currently Loaded Modulefiles:
 1) foo/1.2   2) bar/2.0   3) qux/3.5
$ module save foo
$ cat $HOME/.module/foo
module use --append /path/to/modulefiles
module load foo
module load bar/2.0
module load qux/3.5
</pre>
<p>The content of a collection can also be displayed with the <i>saveshow</i> sub-command. Note that in the above example, bare module name is recorded for <b>foo</b> modulefile as loaded version is the implicit default. Loaded version recording can be enforced by enabling <i>collection_pin_version</i> configuration option.</p> 
<pre>$ module config collection_pin_version 1
$ module save foo
$ module saveshow foo
-------------------------------------------------------------------
/home/user/.module/foo:
module use --append /path/to/modulefiles
module load foo/1.2
module load bar/2.0
module load qux/3.5
-------------------------------------------------------------------
</pre>
<p>When a collection is activated, with the <i>restore</i> sub-command, module paths and loaded modules are unused or unloaded if they are not part or if they are not ordered the same way as in the collection.</p> 
<pre>$ module list
Currently Loaded Modulefiles:
 1) foo/1.2   2) bar/2.1   3) qux/3.5
$ module restore foo
Unloading qux/3.5
Unloading bar/2.1
Loading bar/2.0
Loading qux/3.5
$ module list
Currently Loaded Modulefiles:
 1) foo/1.2   2) bar/2.0   3) qux/3.5
</pre>
<p>In the above example, second and third module loaded are changed. First loaded module is not changed or reloaded as it is the same module between current environment and collection. As second loaded module was different, this module and all those loaded afterward are unloaded to then load the sequence described by collection. As a result, third loaded module is reloaded, even if is was the same module between current environment and collection.</p>
<p>Existing collections can be listed with <i>savelist</i> sub-command. They can be deleted with <i>saverm</i> sub-command.</p> 
<pre>$ module savelist
Named collection list:
 1) default   2) foo
$ module saverm default
$ module savelist
Named collection list:
 1) foo
</pre>
<p>When no argument is provided to <i>save</i>, <i>restore</i>, <i>saveshow</i> or <i>saverm</i> sub-commands, the <b>default</b> collection is assumed.</p>
<p>Collection can also be specified as a full pathname:</p> 
<pre>$ module save /path/to/collections/bar
$ module saveshow /path/to/collections/bar
-------------------------------------------------------------------
/path/to/collections/bar:
module use --append /path/to/modulefiles
module load foo/1.2
module load bar/2.0
module load qux/3.5
-------------------------------------------------------------------
</pre>
<h3>Initial environment</h3>
<p>Initial environment state, which corresponds to modulepaths enabled and modules loaded during <i>Modules initialization</i>, is referred as the <b>__init__</b> collection. This collection is virtual as its content is stored in the <i>__MODULES_LMINIT</i> and not in a file. It can be displayed with <i>saveshow</i> and restored with <i>restore</i> sub-command.</p> 
<pre>$ module saveshow __init__
-------------------------------------------------------------------
initial environment:
module use --append /path/to/modulefiles
module load foo/1.2
-------------------------------------------------------------------
</pre>
<p>If the <b>default</b> collection does not exist, <i>saveshow</i> and <i>restore</i> sub-commands assume <b>__init__</b> collection when no argument provided to them.</p> 
<pre>$ module list
Currently Loaded Modulefiles:
 1) foo/1.2   2) bar/2.1   3) qux/3.5
$ module savelist
Named collection list:
 1) foo
$ module restore
Unloading qux/3.5
Unloading bar/2.1
</pre>
<p>Initial environment state can also be restored with the <i>reset</i> sub-command. This sub-command behavior can be changed with <i>reset_target_state</i> configuration option to choose to just purge loaded modules or to restore a specific collection.</p> <h3>Collection targets</h3>
<p>A collection target can be defined for current environment session with the <i>collection_target</i> configuration option. When set, available collections are reduced to those suffixed with target name. Which means <i>restore</i>, <i>saveshow</i>, <i>savelist</i> and <i>saverm</i> only find collections matching currently set target.</p> 
<pre>$ module savelist
Named collection list:
 1) foo
$ module config collection_target mytarget
$ module savelist
No named collection (for target &quot;mytarget&quot;).
$ module restore foo
ERROR: Collection foo (for target &quot;mytarget&quot;) cannot be found
</pre>
<p>When saving a new collection, generated file is suffixed with currently set target name.</p> 
<pre>$ module save bar
$ module savelist
Named collection list (for target &quot;mytarget&quot;):
 1) bar
$ ls $HOME/.module
bar.mytarget  foo
</pre>
<p>Collection targets help to distinguish contexts and make collection reachable only from the context they have been made for. For instance the same user account may be used to access different OSes or machine architectures. With a target set, users are ensured to only access collections built for the context they are currently connected to. See also <i>MODULES_COLLECTION_TARGET</i> section.</p> <h3>Stash collections</h3>
<p>Current user environment can be stashed with <i>stash</i> sub-command. When this sub-command is called, current module environment is saved in a stash collection then <i>initial environment</i> is restored.</p> 
<pre>$ module list
Currently Loaded Modulefiles:
 1) foo/1.2   2) qux/4.2
$ module stash
Unloading qux/4.2
</pre>
<p>Specific sub-commands are available to handle stash collections: <i>stashpop</i>, <i>stashlist</i>, <i>stashshow</i>, <i>stashrm</i> and <i>stashclear</i>. A stash collection is restored with <i>stashpop</i> which also deletes the collection once restored.</p> 
<pre>$ module stashlist
Stash collection list (for target &quot;mytarget&quot;):
 0) stash-1667669750191
$ module stashpop
Loading qux/4.2
$ module stashlist
No stash collection (for target &quot;mytarget&quot;).
</pre>
<p>Stash collections have same format and are saved in the same location than other collections. Collection target also applies to stash collection. Creation timestamp is saved in stash collection name.</p>
<p>Stash collection can be designated by their full collection name (i.e., <i>stash-&lt;creation_timestamp&gt;</i>) or a stash index. Most recent stash collection has index <i>0</i>, <i>1</i> is the one before it. When no argument is provided on stash sub-commands, the latest stash collection is assumed (that is stash index <i>0</i>).</p> 
<pre>$ module stashlist
Stash collection list (for target &quot;mytarget&quot;):
 0) stash-1667669750783   1) stash-1667669750253
$ module stashshow 1
-------------------------------------------------------------------
/home/user/.module/stash-1667669750253.mytarget:
module use --append /path/to/modulefiles
module load foo/1.2
module load bar/2.0
-------------------------------------------------------------------
</pre>
<h3>Site-specific configuration</h3>
<p>Siteconfig, the site-specific configuration script, is a way to extend <b>modulecmd.tcl</b>. Siteconfig is a Tcl script. Its location is <b>/etc/environment-modules/siteconfig.tcl</b>.</p>
<p>When <b>modulecmd.tcl</b> is invoked it sources siteconfig script if it exists. Any global variable or procedure of <b>modulecmd.tcl</b> can be redefined in siteconfig.</p>
<p>An additional siteconfig script may be specified through the <i>extra_siteconfig</i> configuration option. The <i>MODULES_SITECONFIG</i> environment variable is defined by <i>config</i> sub-command when setting <i>extra_siteconfig</i>. If it exists the extra siteconfig is sourced by <b>modulecmd.tcl</b> right after main siteconfig script.</p> <h3>Hooks</h3>
<p>Siteconfig relies on the ability of the Tcl language to overwrite previously defined variables and procedures. Sites may deploy their own Tcl code in siteconfig to adapt <b>modulecmd.tcl</b> to their specific needs. The <b>trace</b> Tcl command may especially be used to define hooks that are run when entering or leaving a given procedure, or when a variable is read or written. See <b>trace(n)</b> man page for detailed information. The following example setup a procedure that is executed before each modulefile evaluation:</p> 
<pre>proc beforeEval {cmdstring code result op} {
   # code to run right before each modulefile evaluation
}
trace add execution execute-modulefile enter beforeEval
</pre>
<p>Another possibility is to override the definition of an existing procedure by first renaming its original version then creating a new procedure that will add specific code and rely on the renamed original procedure for the rest. See <b>rename(n)</b> man page for details. As an example, the following code adds a new query option to the <i>module-info</i> modulefile command:</p> 
<pre>rename module-info __module-info
proc module-info {what {more {}}} {
   switch -- $what {
      platform { return myhost-$::tcl_platform(machine) }
      default { return [__module-info $what $more] }
   }
}
</pre>
<p>If a hook procedure needs to execute modulefile commands (for example, to define environment variables), these commands should be run through the current modulefile Tcl interpreter. This ensures that the commands behave consistently with the current modulefile evaluation mode.</p> 
<pre>proc hook_procedure {value} {
    # get the name of the current modulefile Tcl interpreter
    set modfile_interp [getCurrentModfileInterpName]
    # execute a modulefile command in the current interpreter context
    interp eval $modfile_interp setenv MYVAR $value
}
</pre>
<h3>Siteconfig hook variables</h3>
<p>Some Tcl variables can be defined in siteconfig script with special hook meaning. The following variables are recognized:</p> <dl> 
<dt><b>modulefile_extra_vars</b></dt> 
<dd>List of variable names and associated values to setup in modulefile evaluation context. These variables can be accessed when modulefile is executed. In case code in a modulefile changes the value of such variable, its value is reset to the one defined in <i>modulefile_extra_vars</i> prior the evaluation of the next modulefile.</dd>
</dl> 
<pre>set modulefile_extra_vars {myvar 1 othervar {some text}}
</pre>
<p>In the above siteconfig example, <i>modulefile_extra_vars</i> sets the <b>myvar</b> and <b>othervar</b> variables in the modulefile evaluation context with respectively <b>1</b> and <b>some text</b> as value.</p><dl> 
<dt><b>modulefile_extra_cmds</b></dt> 
<dd>List of command and associated local procedure to setup in modulefile evaluation context. These commands can be called from the modulefile to execute associated procedure. In case a modulefile changes the definition of such command, its definition is bound again on the procedure defined in <i>modulefile_extra_cmds</i> prior the evaluation of the next modulefile.</dd>
</dl> 
<pre>proc mycmd {} {
    # Tcl code
}
proc anotherproc {args} {
    # Tcl code
}
set modulefile_extra_cmds {mycmd mycmd othercmd anotherproc}
</pre>
<p>In the above siteconfig example, <i>modulefile_extra_cmds</i> sets the <b>mycmd</b> and <b>othercmd</b> commands in the modulefile evaluation context and bind them respectively to the <b>mycmd</b> and <b>anotherproc</b> procedures defined in siteconfig script.</p><dl> 
<dt><b>modulerc_extra_vars</b></dt> 
<dd>List of variable names and associated values to setup in modulerc evaluation context. These variables can be accessed when modulerc is executed. In case code in a modulerc changes the value of such variable, its value is reset to the one defined in <i>modulerc_extra_vars</i> prior the evaluation of the next modulerc.</dd>
</dl> 
<pre>set modulerc_extra_vars {myvar 1 othervar {some text}}
</pre>
<p>In the above siteconfig example, <i>modulerc_extra_vars</i> sets the <b>myvar</b> and <b>othervar</b> variables in the modulerc evaluation context with respectively <b>1</b> and <b>some text</b> as value.</p><dl> 
<dt><b>modulerc_extra_cmds</b></dt> 
<dd>List of command and associated local procedure to setup in modulerc evaluation context. These commands can be called from the modulerc to execute associated procedure. In case a modulerc changes the definition of such command, its definition is bound again on the procedure defined in <i>modulerc_extra_cmds</i> prior the evaluation of the next modulerc.</dd>
</dl> 
<pre>proc mycmd {} {
    # Tcl code
}
proc anotherproc {args} {
    # Tcl code
}
set modulerc_extra_cmds {mycmd mycmd othercmd anotherproc}
</pre>
<p>In the above siteconfig example, <i>modulerc_extra_cmds</i> sets the <b>mycmd</b> and <b>othercmd</b> commands in the modulerc evaluation context and bind them respectively to the <b>mycmd</b> and <b>anotherproc</b> procedures defined in siteconfig script.</p><h3>Module cache</h3>
<p>To improve module search efficiency, a module cache can be setup in each modulepath. A module cache is represented by a <b>.modulecache</b> file stored at the root of modulepath directory. This file aggregates contents of all valid modulercs and modulefiles and issue description of all non-modulefiles stored in modulepath directory.</p>
<p>When cache file is available, a module search analyzes this file rather walking through the content of modulepath directory to check if files are modulefiles or not. Cache file reduces module search processing time especially when hundreds of modulefiles are available and if these files are located on busy storage systems. Having one file to read per modulepath rather walking through a whole directory content extremely reduces the number of required I/O operations.</p>
<p>When modulefiles or directories in the modulepath are not accessible for everyone, a <i>limited access</i> indication is recorded in cache file rather content of these modulefiles and content of these directories. When cache file containing such indication is processed, the limited access modulefiles are tested to check if they are available to the current running user. Limited access directories are walked down to find all available modulefiles and modulercs.</p>
<p>Cache files are generated with <i>cachebuild</i> sub-command. This command has to be run by someone who owns write access in modulepath directory to create cache file.</p>
<p>Cache files are used any time a module search occurs in modulepaths. They are analyzed for instance during <i>avail</i>, <i>spider</i>, <i>load</i>, <i>display</i> or <i>whatis</i> sub-commands.</p>
<p>Cache files are removed with <i>cacheclear</i> sub-command. This command has to be run by someone who own write access in modulepath directory to effectively delete cache file.</p> <h2>EXIT STATUS</h2>
<p>The <b>module</b> command exits with <b>0</b> if its execution succeed. Otherwise <b>1</b> is returned.</p> <h2>ENVIRONMENT</h2> <dl> 
<dt><b>__MODULES_AUTOINIT_INPROGRESS</b></dt> 
<dd>If set to <b>1</b>, the <b>autoinit</b> sub-command process is skipped. <p>This environment variable is set to <b>1</b> by the <b>autoinit</b> sub-command after checking it is not set. It ensures no nested initialization of Modules occur. At the end of the processing of the <b>autoinit</b> sub-command, <i>__MODULES_AUTOINIT_INPROGRESS</i> is unset.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMALTNAME</b></dt> 
<dd>A colon separated list of the alternative names set through <i>module-version</i> and <i>module-alias</i> statements corresponding to all loaded <i>modulefiles</i>. Each element in this list starts by the name of the loaded <i>modulefile</i> followed by all alternative names resolving to it. The loaded modulefile and its alternative names are separated by the ampersand character. <p>Each alternative name stored in <i>__MODULES_LMALTNAME</i> is prefixed by the <b>al|</b> string if it corresponds to a module alias or prefixed by the <b>as|</b> string if it corresponds to an automatic version symbol. These prefixes help to distinguish the different kind of alternative name.</p> <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the alternative names matching loaded <i>modulefiles</i> in order to keep environment consistent when conflicts or pre-requirements are set over these alternative designations. It also helps to find a match after <i>modulefiles</i> being loaded when <i>unload</i>, <i>is-loaded</i> or <i>info-loaded</i> actions are run over these names.</p> <p>Starting version 4.7 of Modules, <i>__MODULES_LMALTNAME</i> is also used on <i>list</i> sub-command to report the symbolic versions associated with the loaded modules.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMCONFLICT</b></dt> 
<dd>A colon separated list of the <i>conflict</i> statements defined by all loaded <i>modulefiles</i>. Each element in this list starts by the name of the loaded <i>modulefile</i> declaring the conflict followed by the name of all modulefiles it declares a conflict with. These loaded modulefiles and conflicting modulefile names are separated by the ampersand character. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the conflicts declared by the loaded <i>modulefiles</i> in order to keep environment consistent when a conflicting module is asked for load afterward.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMEXTRATAG</b></dt> 
<dd>A colon separated list of the tags corresponding to all loaded <i>modulefiles</i> that have been set through the <i>--tag</i> option. Each element in this list starts by the name of the loaded <i>modulefile</i> followed by all explicitly set tags applying to it. The loaded modulefile and its tags are separated by the ampersand character. <p>This environment variable is intended for <b>module</b> command internal use to distinguish from all tags those that have been specifically set with <i>--tag</i> option.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMINIT</b></dt> 
<dd>A colon separated list describing the modulepaths that have been enabled and the <i>modulefiles</i> that have been loaded with their tags during <i>Modules</i> <i>initialization</i>. Each element in this list corresponds to a <i>collection</i> definition line. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the initial loaded state after initialization.</p> <p>This initial environment state can then be restored with <i>reset</i> sub-command. It can also be restored with <i>restore</i> sub-command when <b>__init__</b> collection name is specified or when no collection name is specified and no <i>default</i> collection exists.</p> <p>The content of the initial environment can be displayed with <i>saveshow</i> sub-command when <b>__init__</b> collection name is specified or when no collection name is specified and no <i>default</i> collection exists.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMPREREQ</b></dt> 
<dd>A colon separated list of the <i>prereq</i> statements defined by all loaded <i>modulefiles</i>. Each element in this list starts by the name of the loaded <i>modulefile</i> declaring the pre-requirement followed by the name of all modulefiles it declares a <i>prereq</i> with. These loaded modulefiles and pre-required modulefile names are separated by the ampersand character. When a <i>prereq</i> statement is composed of multiple modulefiles, these modulefile names are separated by the pipe character. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the pre-requirement declared by the loaded <i>modulefiles</i> in order to keep environment consistent when a pre-required module is asked for unload afterward.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMPREREQPATH</b></dt> 
<dd>A colon separated list of the <i>prereq</i> statements set with a specific <b>--modulepath</b> option defined by all loaded <i>modulefiles</i>. Each element in this list starts by the name of the loaded <i>modulefile</i> declaring the pre-requirement followed by the name of all modulefiles it declares a <i>prereq</i> with and their specific modulepath. These loaded modulefiles, pre-required modulefile names and specific modulepaths set are separated by the ampersand character. When a <i>prereq</i> statement is composed of multiple modulefiles or multiple specific modulepaths, these names are separated by the pipe character. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the pre-requirement declared by the loaded <i>modulefiles</i> in order to keep environment consistent.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMREFRESH</b></dt> 
<dd>A colon separated list of the loaded modules that are qualified for refresh evaluation. Loaded modules listed in this variable are those defining volatile environment changes like shell completion, alias and function.</dd>
</dl><dl> 
<dt><b>__MODULES_LMSOURCESH</b></dt> 
<dd>A colon separated list of the <i>source-sh</i> statements defined by all loaded <i>modulefiles</i>. Each element in this list starts by the name of the loaded <i>modulefile</i> declaring the environment changes made by the evaluation of <i>source-sh</i> scripts. This name is followed by each <i>source-sh</i> statement call and corresponding result achieved in modulefile. The loaded modulefile name and each <i>source-sh</i> statement description are separated by the ampersand character. The <i>source-sh</i> statement call and each resulting modulefile command (corresponding to the environment changes done by sourced script) are separated by the pipe character. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the modulefile commands applied for each <i>source-sh</i> command when loading the modulefile. In order to reverse these modulefile commands when modulefile is unloaded to undo the environment changes.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMSTICKYRULE</b></dt> 
<dd>A colon separated list of the sticky or super-sticky tag definitions applying to loaded <i>modulefiles</i>. Each element in this list starts by the name of the loaded <i>modulefile</i> followed by the sticky tag name and the module specifications on which the tag applies. These loaded modulefiles and sticky tag definitions are separated by the ampersand character. Tag name and module specifications on which it applies are separated by the pipe character. <p>When stickiness applies specifically to the loaded module name and version, sticky rule is not recorded in <b>__MODULES_LMSTICKYRULE</b>.</p> <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the stickiness scope when sticky module is changed.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMTAG</b></dt> 
<dd>A colon separated list of the tags corresponding to all loaded <i>modulefiles</i> that have been set through <i>module-tag</i> statements or from other modulefile statements like <i>module-forbid</i> (that may apply the <i>nearly-forbidden</i> tag in specific situation) (see <i>Module tags</i> section). Each element in this list starts by the name of the loaded <i>modulefile</i> followed by all tags applying to it. The loaded modulefile and its tags are separated by the ampersand character. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the tags applying to loaded <i>modulefiles</i> in order to report these tags on <i>list</i> sub-command output or to apply specific behavior when unloading <i>modulefile</i>.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMUSE</b></dt> 
<dd>A colon separated list of the modulepaths enabled by all loaded <i>modulefiles</i>. Each element in this list starts by the name of the loaded <i>modulefile</i> enabling modulepath followed by all modulepaths it enables. These loaded modulefiles and enabled modulepaths are separated by the ampersand character. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the modulepath enabled by the loaded <i>modulefiles</i> in order to keep environment consistent when unloading these modules whereas modulefiles from the enabled modulepaths are loaded.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_LMVARIANT</b></dt> 
<dd>A colon separated list of the variant instantiated through <i>variant</i> statements by all loaded <i>modulefiles</i> (see <i>Module variants</i> section). Each element in this list starts by the name of the loaded <i>modulefile</i> followed by all the variant definitions set during the load of this module. The loaded modulefile and each of its variant definition are separated by the ampersand character. Each variant definition starts with the variant name, followed by the variant value set, then a flag to know if variant is of the Boolean type and last element in this definition is a flag to know if the chosen value is the default one for this variant and if it has been automatically set or not. These four elements composing the variant definition are separated by the pipe character. <p>This environment variable is intended for <b>module</b> command internal use to get knowledge of the variant value defined by the loaded <i>modulefiles</i> in order to keep environment consistent when requirements are set over a specific variant value or just to report these variant values when listing loaded modules.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_PUSHENV_&lt;VAR&gt;</b></dt> 
<dd>Stack of saved values for <b>&lt;VAR&gt;</b> environment variable. A colon-separated list containing pairs of elements. A pair is formed by a loaded module name followed by the value set to <b>&lt;VAR&gt;</b> in this module with <i>pushenv</i> command. An ampersand character separates the two parts of the pair. <p>First element in list corresponds to the lastly set value of <b>&lt;VAR&gt;</b>. If a value were set to <b>&lt;VAR&gt;</b> prior the first evaluated <i>pushenv</i> command, this value is associated to an empty module name to record it as a pair element in <i>__MODULES_PUSHENV_&lt;VAR&gt;</i>.</p> </dd>
</dl><dl> 
<dt><b>__MODULES_QUAR_&lt;VAR&gt;</b></dt> 
<dd>Value of environment variable <b>&lt;VAR&gt;</b> passed to <b>modulecmd.tcl</b> in order to restore <b>&lt;VAR&gt;</b> to this value once started.</dd>
</dl><dl> 
<dt><b>__MODULES_QUARANTINE_SET</b></dt> 
<dd>If set to <b>1</b>, restore the environment variables set on hold by the quarantine mechanism when starting <b>modulecmd.tcl</b> script. This variable is automatically defined by Modules shell initialization scripts or <b>module</b> shell function when they apply the quarantine mechanism. (see <i>MODULES_QUARANTINE_SUPPORT</i>).</dd>
</dl><dl> 
<dt><b>__MODULES_SHARE_&lt;VAR&gt;</b></dt> 
<dd>Reference counter variable for path-like variable <b>&lt;VAR&gt;</b>. A colon separated list containing pairs of elements. A pair is formed by a path element followed its usage counter which represents the number of times this path has been enabled in variable <b>&lt;VAR&gt;</b>. A colon separates the two parts of the pair. <p>An element of a path-like variable is added to the reference counter variable as soon as it is added more than one time. When an element of a path-like variable is not found in the reference counter variable, it means this element has only be added once to the path-like variable.</p> <p>When an empty string is added as an element in the path-like variable, it is added to the reference counter variable even if added only once to distinguish between an empty path-like variable and a path-like variable containing an empty string as single element.</p> </dd>
</dl><dl> 
<dt><b>_LMFILES_</b></dt> 
<dd>A colon separated list of the full pathname for all loaded <i>modulefiles</i>. <p>This environment variable is generated by <b>module</b> command and should not be modified externally.</p> </dd>
</dl><dl> 
<dt><b>LOADEDMODULES</b></dt> 
<dd>A colon separated list of all loaded <i>modulefiles</i>. <p>This environment variable is generated by <b>module</b> command and should not be modified externally.</p> </dd>
</dl><dl> 
<dt><b>MODULECONTACT</b></dt> 
<dd>Email address to contact in case any issue occurs during the interpretation of modulefiles. <p>This environment variable value supersedes the default value set in the <i>contact</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULEPATH</b></dt> 
<dd>The path that the <b>module</b> command searches when looking for <i>modulefiles</i>. Typically, it is set to the main <i>modulefiles</i> directory, <b>/usr/share/modules/modulefiles</b>, by the initialization script. <i>MODULEPATH</i> can be set using <i>module use</i> or by the module initialization script to search group or personal <i>modulefile</i> directories before or after the main <i>modulefile</i> directory. <p>Path elements registered in the <i>MODULEPATH</i> environment variable may contain reference to environment variables which are converted to their corresponding value by <b>module</b> command each time it looks at the <i>MODULEPATH</i> value. If an environment variable referred in a path element is not defined, its reference is converted to an empty string.</p> </dd>
</dl><dl> 
<dt><b>MODULERCFILE</b></dt> 
<dd>The location of a global run-command file(s) containing <i>modulefile</i> specific setup. See <i>Modulecmd startup</i> section for detailed information. <p>Several global run-command files may be defined in this environment variable by separating each of them by colon character.</p> <p>This environment variable value supersedes the default value set in the <i>rcfile</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_ABORT_ON_ERROR</b></dt> 
<dd>A colon separated list of the module sub-commands that abort their evaluation sequence when an error is raised by an evaluated module. When error occurs, evaluations already done are withdrawn and the remaining modules to evaluate are skipped. <p>Accepted sub-commands that can be set in value list are:</p> </dd>
</dl> <ul> <li><i>load</i></li> <li><b>ml</b></li> <li><i>mod-to-sh</i></li> <li><i>purge</i></li> <li><i>reload</i></li> <li><i>switch</i></li> <li><i>switch_unload</i></li> <li><i>try-load</i></li> <li><i>unload</i></li>
</ul>
<p>Module sub-commands not configured to follow the <i>abort on error</i> behavior, apply the <i>continue on error</i> behavior. In this case if one modulefile evaluation fails, sequence continues with remaining modulefiles. When <i>--force</i> option is used, <i>continue on error</i> behavior applies.</p>
<p>This environment variable value supersedes the default value set in the <i>abort_on_error</i> configuration option. It can be defined with the <i>config</i> sub-command.</p><dl> 
<dt><b>MODULES_ADVANCED_VERSION_SPEC</b></dt> 
<dd>If set to <b>1</b>, enable advanced module version specifiers (see <i>Advanced</i> <i>module version specifiers</i> section). If set to <b>0</b>, disable advanced module version specifiers. <p>This environment variable value supersedes the default value set in the <i>advanced_version_spec</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_AUTO_HANDLING</b></dt> 
<dd>If set to <b>1</b>, enable automated module handling mode. If set to <b>0</b> disable automated module handling mode. Other values are ignored. <p>Automated module handling mode consists in additional actions triggered when loading or unloading a <i>modulefile</i> to satisfy the constraints it declares. When loading a <i>modulefile</i>, following actions are triggered:</p> </dd>
</dl> <ul> <li>Conflict Unload: unload of the <i>modulefiles</i> declared as a <i>conflict</i> of the loading <i>modulefile</i> or if it is the same <i>modulefile</i> than the one loading but with a different set of variant or coming from a different modulepath.</li> <li>Requirement Load: load of the <i>modulefiles</i> declared as a <i>prereq</i> of the loading <i>modulefile</i>.</li> <li>Useless Requirement Unload: unload of the <i>prereq</i> modulefiles that have been automatically loaded for either an unloaded conflicting modulefile or a modulefile part of this useless requirement unloading batch. Modulefiles are added to this unloading batch only if they are not required by any other loaded modulefiles and if they are not tagged <b>keep-loaded</b>, <b>sticky</b> or <b>super-sticky</b>.</li> <li>Dependent Reload: reload of the modulefiles declaring a <i>prereq</i> onto loading <i>modulefile</i> or declaring a <i>prereq</i> or a <i>via</i> <i>requirement</i> onto a <i>modulefile</i> part of this reloading batch.</li>
</ul>
<p>When unloading a <i>modulefile</i>, following actions are triggered:</p> <ul> <li>Dependent Unload: unload of the modulefiles declaring a non-optional <i>prereq</i> or a <i>via requirement</i> onto unloaded modulefile or a modulefile part of this unloading batch. A <i>prereq</i> modulefile is considered optional if the <i>prereq</i> definition order is made of multiple modulefiles and at least one alternative modulefile is loaded.</li> <li>Useless Requirement Unload: unload of the <i>prereq</i> modulefiles that have been automatically loaded for either the unloaded modulefile, an unloaded dependent modulefile or a modulefile part of this useless requirement unloading batch. Modulefiles are added to this unloading batch only if they are not required by any other loaded modulefiles and if they are not tagged <b>keep-loaded</b>, <b>sticky</b> or <b>super-sticky</b>.</li> <li>Dependent Reload: reload of the modulefiles declaring a <i>conflict</i> or an optional <i>prereq</i> onto either the unloaded modulefile, an unloaded dependent or an unloaded useless requirement or declaring a <i>prereq</i> or a <i>via requirement</i> onto a modulefile part of this reloading batch.</li>
</ul>
<p>In case a loaded <i>modulefile</i> has some of its declared constraints unsatisfied (pre-required modulefile not loaded or conflicting modulefile loaded for instance), this loaded <i>modulefile</i> is excluded from the automatic reload actions described above.</p>
<p>For the specific case of the <i>switch</i> sub-command, where a modulefile is unloaded to then load another modulefile. Dependent modulefiles to Unload are merged into the Dependent modulefiles to Reload that are reloaded after the load of the switched-to modulefile. Such process also applies to the Dependent Unload modulefiles of Conflict Unload modules.</p>
<p>The reload phase of all Dependent Reload modulefiles occurs after the evaluation of the main <i>modulefile</i> (either load, unload or switch evaluation).</p>
<p>The reload phase of a Dependent Reload modulefile is skipped if any of the following conditions are met:</p> <ul> <li>The required modules for this modulefile are not loaded.</li> <li>A conflict is detected with the currently loaded environment.</li> <li>The enabled modulepaths have changed, and the modulefile is no longer available.</li>
</ul>
<p>However, reload is always attempted if the modulefile is tagged as <b>super-sticky</b> or <b>sticky</b>, and force mode is not enabled. <i>Abort on</i> <i>error</i> behavior is applied if reload of such module kind fails whatever the value of the <i>abort_on_error</i> configuration option. Dependent Reload modulefiles whose reload has been skipped are treated as Dependent Unload modulefiles.</p>
<p>Conflict Unload mechanism is activated only if <i>conflict_unload</i> configuration option is also enabled.</p>
<p>This environment variable value supersedes the default value set on the <i>auto_handling</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--auto</i> and <i>--no-auto</i> command line switches override this environment variable.</p><dl> 
<dt><b>MODULES_AVAIL_INDEPTH</b></dt> 
<dd>If set to <b>1</b>, enable in depth search results for <i>avail</i> sub-command. If set to <b>0</b> disable <i>avail</i> sub-command in depth mode. Other values are ignored. <p>When in depth mode is enabled, modulefiles and directories contained in directories matching search query are also included in search results. When disabled these modulefiles and directories contained in matching directories are excluded.</p> <p>This environment variable value supersedes the default value set in the <i>avail_indepth</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--indepth</i> and <i>--no-indepth</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_AVAIL_OUTPUT</b></dt> 
<dd>A colon separated list of the elements to report in addition to module names on <i>avail</i> sub-command regular output mode. <p>Accepted elements that can be set in value list are:</p> </dd>
</dl> <ul> <li><b>alias</b>: module aliases.</li> <li><b>provided-alias</b>: show module aliases and evaluate all modulefiles to get aliases provided by them.</li> <li><b>dirwsym</b>: directories associated with symbolic versions.</li> <li><b>hidden</b>: show all hidden modules.</li> <li><b>indesym</b>: symbolic versions reported independently from the module or directory they are attached to.</li> <li><b>key</b>: legend appended at the end of the output to explain it.</li> <li><b>modulepath</b>: modulepath names set as header prior the list of available modules found in them.</li> <li><b>sym</b>: symbolic versions associated with available modules.</li> <li><b>tag</b>: tags associated with available modules.</li> <li><b>variant</b>: variants and their possible values associated with available modules.</li> <li><b>variantifspec</b>: like <b>variant</b> but only if a variant has been specified in search query.</li> <li><b>via</b>: mention next to modulepath name which loaded module enables it if any.</li>
</ul>
<p>The order of the elements in the list does not matter. Module names are the only content reported when <i>LIST</i> is set to an empty value.</p>
<p>In case the <b>modulepath</b> element is missing from value list, the available modules from global/user rc and all enabled modulepaths are reported as a single list.</p>
<p>When <b>indesym</b> element is set, <b>dirwsym</b> and <b>sym</b> elements are disabled.</p>
<p>This environment variable value supersedes the default value set in the <i>avail_output</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--output</i>/<i>-o</i> command line switches override this environment variable.</p><dl> 
<dt><b>MODULES_AVAIL_TERSE_OUTPUT</b></dt> 
<dd>A colon separated list of the elements to report in addition to module names on <i>avail</i> sub-command terse output mode. <p>See <i>MODULES_AVAIL_OUTPUT</i> to get the accepted elements that can be set in value list. Exception for <b>via</b> element which is not accepted for terse output mode.</p> <p>The order of the elements in the list does not matter. Module names are the only content reported when <i>LIST</i> is set to an empty value.</p> <p>This environment variable value supersedes the default value set in the <i>avail_terse_output</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--output</i>/<i>-o</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_CACHE_BUFFER_BYTES</b></dt> 
<dd>Size of the buffer used when reading or writing cache files. Accepted values are integers comprised between 4096 and 1000000.</dd>
</dl><dl> 
<dt><b>MODULES_CACHE_EXPIRY_SECS</b></dt> 
<dd>Number of seconds a cache file is considered valid after being generated. For example, if set to <b>3600</b> it means a cache file expires one hour after being generated and is then ignored. <p>When set to <b>0</b> cache file never expires. Accepted values are integers comprised between 0 (cache files never expire) and 31536000 (equivalent to one year duration).</p> </dd>
</dl><dl> 
<dt><b>MODULES_CMD</b></dt> 
<dd>The location of the active module command script. <p>This environment variable is generated by <b>module</b> command and should not be modified externally.</p> </dd>
</dl><dl> 
<dt><b>MODULES_COLLECTION_PIN_VERSION</b></dt> 
<dd>If set to <b>1</b>, register exact version number of modulefiles when saving a collection. Otherwise modulefile version number is omitted if it corresponds to the explicitly set default version and also to the implicit default when the configuration option <i>implicit_default</i> is enabled. <p>This environment variable value supersedes the default value set in the <i>collection_pin_version</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_COLLECTION_PIN_TAG</b></dt> 
<dd>If set to <b>1</b>, register all tags applying to modulefiles when saving a collection. Otherwise only the extra tags set through the <i>--tag</i> option and tags resulting from specific module states (like <b>auto-loaded</b> and <b>keep-loaded</b> tags) are recorded in collection. Note that the <b>nearly-forbidden</b> tag due to its temporal meaning is not saved in collection even when this configuration option is enabled. <p>This environment variable value supersedes the default value set in the <i>collection_pin_tag</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_COLLECTION_TARGET</b></dt> 
<dd>The collection target that determines what collections are valid thus reachable on the current system. <p>Collection directory may sometimes be shared on multiple machines which may use different modules setup. For instance modules users may access with the same <b>HOME</b> directory multiple systems using different OS versions. When it happens a collection made on machine 1 may be erroneous on machine 2.</p> <p>When a target is set, only the collections made for that target are available to the <i>restore</i>, <i>savelist</i>, <i>saveshow</i>, <i>saverm</i>, <i>stash</i>, <i>stashpop</i>, <i>stashlist</i>, <i>stashshow</i>, and <i>stashrm</i> sub-commands. Saving a collection registers the target footprint by suffixing the collection filename with <b>.$MODULES_COLLECTION_TARGET</b>. The collection target is not involved when collection is specified as file path on the <i>saveshow</i>, <i>restore</i> and <i>save</i> sub-commands.</p> <p>For example, the <i>MODULES_COLLECTION_TARGET</i> variable may be set with results from commands like <b>lsb_release</b>, <b>hostname</b>, <b>dnsdomainname</b>, etc.</p> <p>This environment variable value supersedes the default value set in the <i>collection_target</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_COLOR</b></dt> 
<dd>Defines if output should be colored or not. Accepted values are <b>never</b>, <b>auto</b> and <b>always</b>. <p>When color mode is set to <b>auto</b>, output is colored only if the standard error output channel is attached to a terminal.</p> <p>This environment variable value supersedes the default value set in the <i>color</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--color</i> command line switch overrides this environment variable.</p> <p><b>NO_COLOR</b>, <b>CLICOLOR</b> and <b>CLICOLOR_FORCE</b> environment variables are also honored to define color mode. The <b>never</b> mode is set if <b>NO_COLOR</b> is defined (regardless of its value) or if <b>CLICOLOR</b> equals to <b>0</b>. If <b>CLICOLOR</b> is set to another value, it corresponds to the <b>auto</b> mode. The <b>always</b> mode is set if <b>CLICOLOR_FORCE</b> is set to a value different than <b>0</b>. <b>NO_COLOR</b> variable prevails over <b>CLICOLOR</b> and <b>CLICOLOR_FORCE</b>. Color mode set with these three variables is superseded by mode set with <i>MODULES_COLOR</i> environment variable or with <i>--color</i> command line switch..</p> </dd>
</dl><dl> 
<dt><b>MODULES_COLORS</b></dt> 
<dd>Specifies the colors and other attributes used to highlight various parts of the output. Its value is a colon-separated list of output items associated to a Select Graphic Rendition (SGR) code. It follows the same syntax than <b>LS_COLORS</b>. <p>Output items are designated by keys. Items able to be colorized are: highlighted element (<b>hi</b>), debug information (<b>db</b>), trace information (<b>tr</b>), tag separator (<b>se</b>); Error (<b>er</b>), warning (<b>wa</b>), module error (<b>me</b>) and info (<b>in</b>) message prefixes; Modulepath (<b>mp</b>), directory (<b>di</b>), module alias (<b>al</b>), module variant (<b>va</b>), module symbolic version (<b>sy</b>), module <b>default</b> version (<b>de</b>) and modulefile command (<b>cm</b>).</p> <p><i>Module tags</i> can also be colorized. The key to set in the color palette to get a graphical rendering of a tag is the tag name or the tag abbreviation if one is defined for tag. The SGR code applied to a tag name is ignored if an abbreviation is set for this tag thus the SGR code should be defined for this abbreviation to get a graphical rendering. Each basic tag has by default a key set in the color palette, based on its abbreviated string: auto-loaded (<b>aL</b>), forbidden (<b>F</b>), hidden and hidden-loaded (<b>H</b>), loaded (<b>L</b>), nearly-forbidden (<b>nF</b>), sticky (<b>S</b>), super-sticky (<b>sS</b>), keep-loaded (<b>kL</b>) and warning (<b>W</b>).</p> <p>See the Select Graphic Rendition (SGR) section in the documentation of the text terminal that is used for permitted values and their meaning as character attributes. These substring values are integers in decimal representation and can be concatenated with semicolons. Modules takes care of assembling the result into a complete SGR sequence (<b>\33[...m</b>). Common values to concatenate include <b>1</b> for bold, <b>4</b> for underline, <b>30</b> to <b>37</b> for foreground colors and <b>90</b> to <b>97</b> for 16-color mode foreground colors. See also <i>https://en.wikipedia.org/wiki/ANSI_escape_code#Select_Graphic_Rendition_parameters</i> for a complete SGR code reference.</p> <p>No graphical rendition will be applied to an output item that could normally be colored but which is not defined in the color set. Thus if <i>MODULES_COLORS</i> is defined empty, no output will be colored at all.</p> <p>This environment variable value supersedes the default value set in the <i>colors</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_CONFLICT_UNLOAD</b></dt> 
<dd>If set to <b>1</b>, enable automated unload of conflicting modules when loading a module. If set to <b>0</b>, disable this automated conflict unload mechanism. <p>Conflict Unload is a mechanism part of the <i>automated module handling</i> <i>mode</i>. To activate this mechanism, <i>auto_handling</i> configuration option should also be enabled.</p> <p>This environment variable value supersedes the default value set in the <i>conflict_unload</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_EDITOR</b></dt> 
<dd>Text editor command name or path for use to open modulefile through the <i>edit</i> sub-command. <p>This environment variable value supersedes the default value set in the <i>editor</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> <p>Text editor could also be defined through the <b>VISUAL</b> or <b>EDITOR</b> environment variables. These environment variables are overridden by <i>MODULES_EDITOR</i>.</p> </dd>
</dl><dl> 
<dt><b>MODULES_EXTENDED_DEFAULT</b></dt> 
<dd>If set to <b>1</b>, a specified module version is matched against starting portion of existing module versions, where portion is a substring separated from the rest of the version string by a <b>.</b> character. For example specified modules <b>mod/1</b> and <b>mod/1.2</b> will match existing modulefile <b>mod/1.2.3</b>. <p>In case multiple modulefiles match the specified module version and a single module has to be selected, the explicitly set default version is returned if it is part of matching modulefiles. Otherwise the implicit default among matching modulefiles is returned if defined (see <i>MODULES_IMPLICIT_DEFAULT</i> section)</p> <p>This environment variable value supersedes the default value set in the <i>extended_default</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_FAMILY_&lt;NAME&gt;</b></dt> 
<dd>Module name minus version that provides for the <i>name</i> family in currently loaded environment. This environment variable is defined through the use of the <i>family</i> modulefile command. <p>For instance if loading modulefile <b>foo/1.0</b> defines being member of the <b>bar</b> family, the <i>MODULES_FAMILY_BAR</i> will be set to the <b>foo</b> value.</p> <p>This environment variable is generated by <b>module</b> command and should not be modified externally.</p> </dd>
</dl><dl> 
<dt><b>MODULES_HIDE_AUTO_LOADED</b></dt> 
<dd>If set to <b>1</b>, tag automatically loaded modules <b>hidden-loaded</b>. These modules will not appear on <i>list</i> sub-command unless <i>--all</i> option is set. <p>This environment variable value supersedes the default value set in the <i>hide_auto_loaded</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_ICASE</b></dt> 
<dd>When module specification are passed as argument to module sub-commands or modulefile Tcl commands, defines the case sensitiveness to apply to match them. When <i>MODULES_ICASE</i> is set to <b>never</b>, a case sensitive match is applied in any cases. When set to <b>search</b>, a case insensitive match is applied to the <i>avail</i>, <i>list</i>, <i>whatis</i>, <i>paths</i>, <i>savelist</i> and <i>spider</i> sub-commands. When set to <b>always</b>, a case insensitive match is also applied to the other module sub-commands and modulefile Tcl commands for the module specification they receive as argument. <p>This environment variable value supersedes the default value set in the <i>icase</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--icase</i>/<i>-i</i> command line switches, which correspond to the <b>always</b> mode, override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_IGNORE_CACHE</b></dt> 
<dd>Ignore (if set to <b>1</b>) or not (if set to <b>0</b>) module cache. <p>This environment variable value supersedes the default value set in the <i>ignore_cache</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--ignore-cache</i> command line switch overrides this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_IGNORE_USER_RC</b></dt> 
<dd>Skip evaluation (if set to <b>1</b>) or not (if set to <b>0</b>) of user-specific module rc file (<b>$HOME/.modulerc</b>). <p>This environment variable value supersedes the default value set in the <i>ignore_user_rc</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--ignore-user-rc</i> command line switch overrides this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_IMPLICIT_DEFAULT</b></dt> 
<dd>Defines (if set to <b>1</b>) or not (if set to <b>0</b>) an implicit default version for modules without a default version explicitly defined (see <i>Locating Modulefiles</i> section in the <i>modulefile</i> man page). <p>Without either an explicit or implicit default version defined a module must be fully qualified (version should be specified in addition to its name) to get:</p> </dd>
</dl> <ul> <li>targeted by module <i>load</i>, <i>switch</i>, <i>display</i>, <i>help</i>, <i>test</i> and <i>path</i> sub-commands.</li> <li>restored from a collection, unless already loaded in collection-specified order.</li> <li>automatically loaded by <i>automated module handling</i> <i>mechanisms</i> when declared as module requirement, with <i>prereq</i> or <i>module load</i> modulefile commands.</li>
</ul>
<p>An error is returned in the above situations if either no explicit or implicit default version is defined.</p>
<p>This environment variable value supersedes the default value set in the <i>implicit_default</i> configuration option. It can be defined with the <i>config</i> sub-command. This environment variable is ignored if <i>implicit_default</i> has been declared locked in <i>locked_configs</i> configuration option.</p><dl> 
<dt><b>MODULES_IMPLICIT_REQUIREMENT</b></dt> 
<dd>Defines (if set to <b>1</b>) or not (if set to <b>0</b>) an implicit prereq or conflict requirement onto modules specified respectively on <i>module load</i> or <i>module unload</i> commands in modulefile. When enabled an implicit conflict requirement onto switched-off module and a prereq requirement onto switched-on module are also defined for <i>module switch</i> commands used in modulefile. <p>This environment variable value supersedes the default value set in the <i>implicit_requirement</i> configuration option. It can be defined with the <i>config</i> sub-command. The <b>--not-req</b> option, applied to a <i>module</i> command in a modulefile, overrides this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_LIST_OUTPUT</b></dt> 
<dd>A colon separated list of the elements to report in addition to module names on <i>list</i> sub-command regular output mode. <p>Accepted elements that can be set in value list are:</p> </dd>
</dl> <ul> <li><b>alias</b>: module aliases targeting loaded modules.</li> <li><b>header</b>: sentence to introduce the list of loaded modules or to state that no modules are loaded currently.</li> <li><b>hidden</b>: show hidden loaded modules.</li> <li><b>idx</b>: index position of each loaded module.</li> <li><b>indesym</b>: symbolic versions reported independently from the loaded module they are attached to.</li> <li><b>key</b>: legend appended at the end of the output to explain it.</li> <li><b>variant</b>: variant values selected for loaded modules.</li> <li><b>sym</b>: symbolic versions associated with loaded modules.</li> <li><b>tag</b>: tags associated with loaded modules.</li>
</ul>
<p>The order of the elements in the list does not matter. Module names are the only content reported when <i>LIST</i> is set to an empty value.</p>
<p>This environment variable value supersedes the default value set in the <i>list_output</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--output</i>/<i>-o</i> command line switches override this environment variable.</p><dl> 
<dt><b>MODULES_LIST_TERSE_OUTPUT</b></dt> 
<dd>A colon separated list of the elements to report in addition to module names on <i>list</i> sub-command terse output mode. <p>See <i>MODULES_LIST_OUTPUT</i> to get the accepted elements that can be set in value list.</p> <p>The order of the elements in the list does not matter. Module names are the only content reported when <i>LIST</i> is set to an empty value.</p> <p>This environment variable value supersedes the default value set in the <i>list_terse_output</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--output</i>/<i>-o</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_LOGGED_EVENTS</b></dt> 
<dd>A colon separated list of the events to log. Accepted events that can be set in value list are:</dd>
</dl> <ul> <li><b>auto_eval</b>: log automatically triggered modulefile evaluations</li> <li><b>requested_eval</b>: log modulefile evaluations directly requested by user</li> <li><b>requested_cmd</b>: log module commands directly requested by user</li>
</ul>
<p>This environment variable value supersedes the default value set in the <i>logged_events</i> configuration option. It can be defined with the <i>config</i> sub-command. This environment variable is ignored if <i>logged_events</i> has been declared locked in <i>locked_configs</i> configuration option.</p><dl> 
<dt><b>MODULES_LOGGER</b></dt> 
<dd>Command to log informational messages. The value of this variable is composed of a logger command name or path eventually followed by command-line options. <p>This environment variable value supersedes the default value set in the <i>logger</i> configuration option. It can be defined with the <i>config</i> sub-command. This environment variable is ignored if <i>logger</i> has been declared locked in <i>locked_configs</i> configuration option.</p> <p>If <i>MODULES_LOGGER</i> variable is set to an empty string, logger will not be launched.</p> </dd>
</dl><dl> 
<dt><b>MODULES_MCOOKIE_CHECK</b></dt> 
<dd>If set to <b>eval</b>, the Modules magic cookie (i.e., <b>#%Module</b> file signature) is only checked to determine if a file is a modulefile when evaluating these files. If set to <b>always</b>, the Modules magic cookie is also checked when searching for modules. <p>The <b>eval</b> mode is made to significantly reduce file checks when walking through modulepaths to search for <i>modulefiles</i>. Special care should be given to the content of modulepaths when this <b>eval</b> mode is set as the following kind of files are included in search results:</p> </dd>
</dl> <ul> <li><i>modulefiles</i> with a magic cookie requiring a higher version of <b>modulecmd.tcl</b></li> <li>files not beginning with the magic cookie <b>#%Module</b></li> <li>read-protected files</li>
</ul>
<p>When a <i>module cache</i> file is available for a given modulepath, <b>eval</b> mode is not applied as cache content is generated in <b>always</b> mode.</p>
<p>This environment variable value supersedes the default value set in the <i>mcookie_check</i> configuration option. It can be defined with the <i>config</i> sub-command.</p><dl> 
<dt><b>MODULES_MCOOKIE_VERSION_CHECK</b></dt> 
<dd>If set to <b>1</b>, the version set in the Modules magic cookie in modulefile is checked against the current version of <b>modulecmd.tcl</b> to determine if the modulefile can be evaluated. <p>When a <i>module cache</i> file is available for a given modulepath, version check is considered enabled as cache content is generated in this mode.</p> <p>This environment variable value supersedes the default value set in the <i>mcookie_version_check</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_ML</b></dt> 
<dd>If set to <b>1</b>, define <b>ml</b> command when initializing Modules (see <i>Package Initialization</i> section). If set to <b>0</b>, <b>ml</b> command is not defined. <p>This environment variable value supersedes the default value set in the <i>ml</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> <p>To enable or disable <b>ml</b> command, <i>MODULES_ML</i> should be set prior Modules initialization or the <i>ml</i> configuration option should be set in the <b>initrc</b> configuration file.</p> </dd>
</dl><dl> 
<dt><b>MODULES_NEARLY_FORBIDDEN_DAYS</b></dt> 
<dd>Number of days a module is considered <i>nearly forbidden</i> prior reaching its expiry date set by <i>module-forbid</i> modulefile command. When a <i>nearly</i> <i>forbidden</i> module is evaluated a warning message is issued to inform module will soon be forbidden. If set to <b>0</b>, modules will never be considered <i>nearly forbidden</i>. Accepted values are integers comprised between 0 and 365. <p>This environment variable value supersedes the default value set in the <i>nearly_forbidden_days</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_PAGER</b></dt> 
<dd>Text viewer for use to paginate message output if error output stream is attached to a terminal. The value of this variable is composed of a pager command name or path eventually followed by command-line options. <p>This environment variable value supersedes the default value set in the <i>pager</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> <p>If <i>MODULES_PAGER</i> variable is set to an empty string or to the value <b>cat</b>, pager will not be launched.</p> <p>Pager is never launched if <b>modulecmd.tcl</b> program is run for scripting language rather shells.</p> </dd>
</dl><dl> 
<dt><b>MODULES_PROTECTED_ENVVARS</b></dt> 
<dd>A colon separated list of environment variable names that should not be modified by any modulefile command. <p>Prevents modifications by <i>append-path</i>, <i>prepend-path</i>, <i>remove-path</i>, <i>setenv</i> and <i>unsetenv</i>. When these modulefile commands attempt to modify a protected environment variable, a warning message is emitted and modification is ignored.</p> <p>This environment variable value supersedes the default value set in the <i>protected_envvars</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_QUARANTINE_SUPPORT</b></dt> 
<dd>If set to <b>1</b>, produces the shell code for quarantine mechanism when the <b>autoinit</b> sub-command generates the <b>module</b> shell function. <p>The generated shell code for quarantine mechanism indirectly passes the environment variable defined in <i>MODULES_RUN_QUARANTINE</i> to the <b>modulecmd.tcl</b> script to protect its run-time environment from side-effect coming from the current definition of these variables.</p> <p>To enable quarantine support, <i>MODULES_QUARANTINE_SUPPORT</i> should be set to <b>1</b> prior Modules initialization or the <i>quarantine_support</i> configuration should be set to <b>1</b> in the <b>initrc</b> configuration file.</p> <p>Generated code for quarantine mechanism sets the <i>__MODULES_QUARANTINE_SET</i> environment variable when calling the <b>modulecmd.tcl</b> script to make it restore the environment variable put in quarantine.</p> <p>This environment variable value supersedes the default value set in the <i>quarantine_support</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_REDIRECT_OUTPUT</b></dt> 
<dd>If set to <b>0</b>, the output generated by module command is kept on stderr and not redirected to stdout channel. <p>This environment variable value supersedes the default value set in the <i>redirect_output</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--redirect</i> and <i>--no-redirect</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_REQUIRE_VIA</b></dt> 
<dd>If set to <b>1</b>, consider loaded module that enables a modulepath (through the use of the modulefile commands <i>module use</i>, <i>append-path MODULEPATH</i>, or <i>prepend-path</i> <i>MODULEPATH</i>) a requirement for loaded modules stored in this modulepath. If set to <b>0</b>, no dependency is made between these modules. <p>This environment variable value supersedes the default value set in the <i>require_via</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_RESET_TARGET_STATE</b></dt> 
<dd>Defines behavior of <i>reset</i> sub-command. When set to <b>__init__</b>, initial environment is restored. When set to <b>__purge__</b>, <i>reset</i> performs a <i>purge</i> sub-command. Any other value designates a name collection to <i>restore</i>. <p>This environment variable value supersedes the default value set in the <i>reset_target_state</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_RUN_QUARANTINE</b></dt> 
<dd>A space separated list of environment variable names that should be passed indirectly to <b>modulecmd.tcl</b> to protect its run-time environment from side-effect coming from their current definition. <p>If the quarantine mechanism has been included in <b>module</b> shell function (see <i>MODULES_QUARANTINE_SUPPORT</i>), each variable found in <i>MODULES_RUN_QUARANTINE</i> will have its value emptied or set to the value of the corresponding <i>MODULES_RUNENV_&lt;VAR&gt;</i> variable when defining <b>modulecmd.tcl</b> run-time environment.</p> <p>Original values of these environment variables set in quarantine are passed to <b>modulecmd.tcl</b> via <i>__MODULES_QUAR_&lt;VAR&gt;</i> variables.</p> <p>This environment variable value supersedes the default value set in the <i>run_quarantine</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_RUNENV_&lt;VAR&gt;</b></dt> 
<dd>Value to set to environment variable <b>&lt;VAR&gt;</b> for <b>modulecmd.tcl</b> run-time execution if <b>&lt;VAR&gt;</b> is referred in <i>MODULES_RUN_QUARANTINE</i>.</dd>
</dl><dl> 
<dt><b>MODULES_SEARCH_MATCH</b></dt> 
<dd>When searching for modules with <i>avail</i>, <i>list</i>, <i>spider</i> or collections with <i>savelist</i> sub-commands, defines the way query string should match against available module/collection names. With <b>starts_with</b> value, returned modules/collections are those whose name begins by search query string. When set to <b>contains</b>, any modules/collections whose fully qualified name contains search query string are returned. <p>This environment variable value supersedes the default value set in the <i>search_match</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--starts-with</i> and <i>--contains</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_SET_SHELL_STARTUP</b></dt> 
<dd>If set to <b>1</b>, defines when <b>module</b> command initializes the shell startup file to ensure that the <b>module</b> command is still defined in sub-shells. Setting shell startup file means defining the <b>ENV</b> and <b>BASH_ENV</b> environment variable to the Modules bourne shell initialization script. If set to <b>0</b>, shell startup file is not defined. <p>This environment variable value supersedes the default value set in the <i>set_shell_startup</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> <p>To enable shell startup file, <i>MODULES_SET_SHELL_STARTUP</i> should be set to <b>1</b> prior Modules initialization or the <i>set_shell_startup</i> configuration option should be set to <b>1</b> in the <b>initrc</b> configuration file.</p> </dd>
</dl><dl> 
<dt><b>MODULES_SHELLS_WITH_KSH_FPATH</b></dt> 
<dd>A list of shell on which the <b>FPATH</b> environment variable should be defined at initialization time to point to the <b>ksh-functions</b> directory where the ksh initialization script for module command is located. It enables for the listed shells to get module function defined when starting ksh as sub-shell from there. <p>Accepted values are a list of shell among <i>sh</i>, <i>bash</i>, <i>csh</i>, <i>tcsh</i> and <i>fish</i> separated by colon character (<b>:</b>).</p> <p>This environment variable value supersedes the default value set in the <i>shells_with_ksh_fpath</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> <p>To enable the setup of <b>FPATH</b> for some shells, <i>MODULES_SHELLS_WITH_KSH_FPATH</i> should be set to the list of these shells prior Modules initialization or the <i>shells_with_ksh_fpath</i> configuration option should be set to the list of these shells in the <b>initrc</b> configuration file.</p> </dd>
</dl><dl> 
<dt><b>MODULES_SILENT_SHELL_DEBUG</b></dt> 
<dd>If set to <b>1</b>, disable any <b>xtrace</b> or <b>verbose</b> debugging property set on current shell session for the duration of either the <b>module</b> command or the module shell initialization script. Only applies to Bourne Shell (sh) and its derivatives. <p>This environment variable value supersedes the default value set in the <i>silent_shell_debug</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> <p>To generate the code to silence shell debugging property in the <b>module</b> shell function, <i>MODULES_SILENT_SHELL_DEBUG</i> should be set to <b>1</b> prior Modules initialization or the <i>silent_shell_debug</i> configuration option should be set to <b>1</b> in the <b>initrc</b> configuration file.</p> </dd>
</dl><dl> 
<dt><b>MODULES_SITECONFIG</b></dt> 
<dd>Location of a site-specific configuration script to source into <b>modulecmd.tcl</b>. See <i>Site-specific configuration</i> section for details. <p>This environment variable value supersedes the default value set in the <i>extra_siteconfig</i> configuration option. It can be defined with the <i>config</i> sub-command. This environment variable is ignored if <i>extra_siteconfig</i> has been declared locked in <i>locked_configs</i> configuration option.</p> </dd>
</dl><dl> 
<dt><b>MODULES_SOURCE_CACHE</b></dt> 
<dd>If set to <b>1</b>, cache content of files evaluated in modulefile through <b>source(n)</b> Tcl command. When same file is sourced multiple times, cached content is reused rather reading file again. <p>This environment variable value supersedes the default value set in the <i>source_cache</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_SPIDER_INDEPTH</b></dt> 
<dd>If set to <b>1</b>, enable in depth search results for <i>spider</i> sub-command. If set to <b>0</b> disable <i>spider</i> sub-command in depth mode. Other values are ignored. <p>When in depth mode is enabled, modulefiles and directories contained in directories matching search query are also included in search results. When disabled these modulefiles and directories contained in matching directories are excluded.</p> <p>This environment variable value supersedes the default value set in the <i>spider_indepth</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--indepth</i> and <i>--no-indepth</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_SPIDER_OUTPUT</b></dt> 
<dd>A colon separated list of the elements to report in addition to module names on <i>spider</i> sub-command regular output mode. <p>Accepted elements that can be set in value list are:</p> </dd>
</dl> <ul> <li><b>alias</b>: module aliases.</li> <li><b>provided-alias</b>: show module aliases and evaluate all modulefiles to get aliases provided by them.</li> <li><b>dirwsym</b>: directories associated with symbolic versions.</li> <li><b>hidden</b>: show all hidden modules.</li> <li><b>indesym</b>: symbolic versions reported independently from the module or directory they are attached to.</li> <li><b>key</b>: legend appended at the end of the output to explain it.</li> <li><b>modulepath</b>: modulepath names set as header prior the list of available modules found in them.</li> <li><b>sym</b>: symbolic versions associated with available modules.</li> <li><b>tag</b>: tags associated with available modules.</li> <li><b>variant</b>: variants and their possible values associated with available modules.</li> <li><b>variantifspec</b>: like <b>variant</b> but only if a variant has been specified in search query.</li> <li><b>via</b>: mention next to modulepath name which module enables it if any.</li>
</ul>
<p>The order of the elements in the list does not matter. Module names are the only content reported when <i>LIST</i> is set to an empty value.</p>
<p>In case the <b>modulepath</b> element is missing from value list, the available modules from global/user rc and all enabled modulepaths are reported as a single list.</p>
<p>When <b>indesym</b> element is set, <b>dirwsym</b> and <b>sym</b> elements are disabled.</p>
<p>This environment variable value supersedes the default value set in the <i>spider_output</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--output</i>/<i>-o</i> command line switches override this environment variable.</p><dl> 
<dt><b>MODULES_SPIDER_TERSE_OUTPUT</b></dt> 
<dd>A colon separated list of the elements to report in addition to module names on <i>spider</i> sub-command terse output mode. <p>See <i>MODULES_SPIDER_OUTPUT</i> to get the accepted elements that can be set in value list. Exception for <b>via</b> element which is not accepted for terse output mode.</p> <p>The order of the elements in the list does not matter. Module names are the only content reported when <i>LIST</i> is set to an empty value.</p> <p>This environment variable value supersedes the default value set in the <i>spider_terse_output</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--output</i>/<i>-o</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_STICKY_PURGE</b></dt> 
<dd>When unloading a sticky or super-sticky module during a module <i>purge</i>, raise an <b>error</b> or emit a <b>warning</b> message or be <b>silent</b>. <p>This environment variable value supersedes the default value set in the <i>sticky_purge</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_TAG_ABBREV</b></dt> 
<dd>Specifies the abbreviation strings used to report module tags (see <i>Module</i> <i>tags</i> section). Its value is a colon-separated list of module tag names associated to an abbreviation string (e.g. <i>tagname=abbrev</i>). <p>If a tag is associated to an empty string abbreviation, this tag will not be reported. In case the whole <i>MODULES_TAG_ABBREV</i> environment variable is set to an empty string, tags are reported but not abbreviated.</p> <p>This environment variable value supersedes the default value set in the <i>tag_abbrev</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_TAG_COLOR_NAME</b></dt> 
<dd>Specifies the tag names or abbreviations whose graphical rendering should be applied over themselves instead of being applied over the name of the module they are attached to. Value of <i>MODULES_TAG_COLOR_NAME</i> is a colon-separated list of module tag names or abbreviation strings (see <i>Module</i> <i>tags</i> section). <p>When a select graphic rendition is defined for a tag name or a tag abbreviation string, it is applied over the module name associated with the tag and tag name or abbreviation is not displayed. When listed in <i>MODULES_TAG_COLOR_NAME</i> environment variable, a tag name or abbreviation is displayed and select graphic rendition is applied over it.</p> <p>This environment variable value supersedes the default value set in the <i>tag_color_name</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_TCL_LINTER</b></dt> 
<dd>Command name or path for use to check syntax of modulefile through the <i>lint</i> sub-command. <p>This environment variable value supersedes the default value set in the <i>tcl_linter</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_TERM_BACKGROUND</b></dt> 
<dd>Inform Modules of the terminal background color to determine if the color set for dark background or the color set for light background should be used to color output in case no specific color set is defined with the <i>MODULES_COLORS</i> variable. Accepted values are <b>dark</b> and <b>light</b>. <p>This environment variable value supersedes the default value set in the <i>term_background</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_TERM_WIDTH</b></dt> 
<dd>Specifies the number of columns of the output. If set to <b>0</b>, the output width will be the full terminal width, which is automatically detected by the module command. Accepted values are integers comprised between 0 and 1000. <p>This environment variable value supersedes the default value set in the <i>term_width</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--width</i>/<i>-w</i> command line switches override this environment variable.</p> </dd>
</dl><dl> 
<dt><b>MODULES_UNIQUE_NAME_LOADED</b></dt> 
<dd>If set to <b>1</b>, allows only one module loaded per module name. A conflict is raised when loading a module whose name or alternative names are shared by an already loaded module. <p>This environment variable value supersedes the default value set in the <i>unique_name_loaded</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_UNLOAD_MATCH_ORDER</b></dt> 
<dd>When a module unload request matches multiple loaded modules, unload firstly loaded module or lastly loaded module. Accepted values are <b>returnfirst</b> and <b>returnlast</b>. <p>This environment variable value supersedes the default value set in the <i>unload_match_order</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_VARIANT_SHORTCUT</b></dt> 
<dd>Specifies the shortcut characters that could be used to specify and report module variants (see <i>Module variants</i> section). Its value is a colon-separated list of variant names associated to a shortcut character (e.g., <i>variantname=shortcutchar</i>). <p>A variant shortcut must be of one character length and must avoid characters used for other concerns or in module names or version specifications (i.e., <i>[-+~/@=:,a-zA-Z0-9]</i>).</p> <p>If a shortcut is associated to an empty string or an invalid character, this shortcut definition will be ignored.</p> <p>This environment variable value supersedes the default value set in the <i>variant_shortcut</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><dl> 
<dt><b>MODULES_VERBOSITY</b></dt> 
<dd>Defines the verbosity level of the module command. Available verbosity levels from the least to the most verbose are:</dd>
</dl> <ul> <li><b>silent</b>: turn off error, warning and informational messages but does not affect module command output result.</li> <li><b>concise</b>: enable error and warning messages but disable informational messages.</li> <li><b>normal</b>: turn on informational messages, like a report of the additional module evaluations triggered by loading or unloading modules, aborted evaluation issues or a report of each module evaluation occurring during a <i>restore</i> or <i>source</i> sub-commands.</li> <li><b>verbose</b>: add additional informational messages, like a systematic report of the loading or unloading module evaluations.</li> <li><b>verbose2</b>: report loading or unloading module evaluations of hidden-loaded modules, report if loading module is already loaded or if unloading module is not loaded.</li> <li><b>trace</b>: provide details on module searches, resolutions, selections and evaluations.</li> <li><b>debug</b>: print debugging messages about module command execution.</li> <li><b>debug2</b>: report <b>modulecmd.tcl</b> procedure calls in addition to printing debug messages.</li>
</ul>
<p>This environment variable value supersedes the default value set in the <i>verbosity</i> configuration option. It can be defined with the <i>config</i> sub-command. The <i>--silent</i>, <i>--verbose</i>, <i>--debug</i> and <i>--trace</i> command line switches override this environment variable.</p><dl> 
<dt><b>MODULES_WA_277</b></dt> 
<dd>If set to <b>1</b> prior to Modules package initialization, enables workaround for Tcsh history issue (see <i>https://github.com/envmodules/modules/issues/277</i>). This issue leads to erroneous history entries under Tcsh shell. When workaround is enabled, an alternative <i>module</i> alias is defined which fixes the history mechanism issue. However the alternative definition of the <i>module</i> alias weakens shell evaluation of the code produced by modulefiles. Characters with a special meaning for Tcsh shell (like <b>{</b> and <b>}</b>) may not be used anymore in shell alias definition otherwise the evaluation of the code produced by modulefiles will return a syntax error. <p>This environment variable value supersedes the default value set in the <i>wa_277</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> <p>To enable this workaround, <i>MODULES_WA_277</i> should be set to <b>1</b> prior Modules initialization or the <i>wa_277</i> configuration option should be set to <b>1</b> in the <b>initrc</b> configuration file.</p> </dd>
</dl><dl> 
<dt><b>MODULESHOME</b></dt> 
<dd>The location of the main Modules package file directory containing module command initialization scripts, the executable program <b>modulecmd.tcl</b>, and a directory containing a collection of main <i>modulefiles</i>. <p>This environment variable value supersedes the default value set in the <i>home</i> configuration option. It can be defined with the <i>config</i> sub-command.</p> </dd>
</dl><h2>FILES</h2>
<p><b>/usr/share/modules</b></p> <p>The <i>MODULESHOME</i> directory.</p><p><b>/etc/environment-modules/initrc</b></p> <p>The configuration file evaluated by <b>modulecmd.tcl</b> when it initializes to enable the default modulepaths, load the default modules and set <b>module</b> command configuration.</p><p><b>initrc</b> is a <i>modulefile</i> so it is written as a Tcl script and defines modulepaths to enable with <i>module use</i>, modules to load with <i>module load</i> and configuration to apply with <i>module config</i>. As any modulefile <b>initrc</b> must begin with the Modules magic cookie (i.e., <b>#%Module</b> file signature).</p>
<p><b>initrc</b> is optional. When this configuration file is present it is evaluated after the <b>modulespath</b> configuration file. See the <i>Package Initialization</i> section for details.</p>
<p><b>/etc/environment-modules/modulespath</b></p> <p>The configuration file evaluated by <b>modulecmd.tcl</b> when it initializes to enable the default modulepaths. This file contains the list of modulepaths separated by either newline or colon characters.</p><p><b>modulespath</b> is optional. When this configuration file is present it is evaluated before the <b>initrc</b> configuration file. See the <i>Package Initialization</i> section for details.</p>
<p><b>/etc/environment-modules/siteconfig.tcl</b></p> <p>The site-specific configuration script of <b>modulecmd.tcl</b>. An additional configuration script could be defined using the <i>MODULES_SITECONFIG</i> environment variable. See <i>Site-specific configuration</i> for detailed information.</p><p><b>/etc/environment-modules/rc</b></p> <p>The system-wide modules rc file. The location of this file can be changed using the <i>MODULERCFILE</i> environment variable as described above.</p><p><b>$HOME/.modulerc</b></p> <p>The user specific modules rc file.</p><p><b>$HOME/.module</b></p> <p>The user specific collection directory.</p><p><b>/usr/share/modules/modulefiles</b></p> <p>The directory for system-wide <i>modulefiles</i>. The location of the directory can be changed using the <i>MODULEPATH</i> environment variable as described above.</p><p><b>&lt;modulepath&gt;/.modulerc</b></p> <p>Modulepath-specific module rc file.</p><p><b>&lt;modulepath&gt;/.modulecache</b></p> <p>Modulepath-specific <i>module cache</i> file.</p><p><b>/usr/lib/aarch64-linux-gnu/modulecmd.tcl</b></p> <p>The <i>modulefile</i> interpreter that gets executed upon each invocation of <b>module</b>.</p><p><b>/usr/share/modules/init/&lt;shell&gt;</b></p> <p>The Modules package initialization file sourced into the user's environment.</p><h2>SEE ALSO</h2>
<p><i>ml</i>, <i>modulefile</i>, <i>envml</i></p> <h2>COPYRIGHT</h2>
<p>1996-2025, Modules Contributors</p>
