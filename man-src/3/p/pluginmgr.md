---
title: "pluginmgr(3)"
name: "pluginmgr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pluginmgr/"
description: "pluginmgr – Manage a plugin"
---

<p>pluginmgr – Manage a plugin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pluginmgr ?0.5?</p><p>::pluginmgr objectName ?option value...?</p><p>::pluginmgr::paths objectName name...</p><p>objectName method ?arg arg ...?</p><p>objectName clone</p><p>objectName configure</p><p>objectName configure option</p><p>objectName configure -option value...</p><p>objectName cget -option</p><p>objectName destroy</p><p>objectName do arg...</p><p>objectName interpreter</p><p>objectName plugin</p><p>objectName load string</p><p>objectName unload</p><p>objectName list</p><p>objectName path path</p><p>objectName paths</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands and objects for the generic management of plugins which can be loaded into an application.</p>
<p>To avoid the implementation of yet another system to locate Tcl code the system provides by this package is built on top of the regular package management system. Each plugin is considered as a package and a simple invokation of <b>package require</b> is enough to locate and load it, if it exists. The only time we will need additional paths is when a plugin manager is part of a wrapped application and has to be able to search for plugins existing outside of that application. For this situation the package provides a command to create a general set of such paths based on names for the plugin manager and/or application in question.</p>
<p>The main contribution of this package is a generic framework which allows the easy declaration of</p>
<dl> 
<dt>[1]</dt> 
<dd>How to translate a plugin name to the name of the package implementing it, and vice versa.</dd> 
<dt>[2]</dt> 
<dd>The list of commands a plugin has to provide as API, and also of more complex checks as code.</dd> 
<dt>[3]</dt> 
<dd>The list of commands expected by the plugin from the environment.</dd>
</dl>
<p>This then allows the easy generation of plugin managers customized to particular types of plugins for an application.</p>
<p>It should be noted that all plugin code is considered untrusted and will always be executed within a safe interpreter. The interpreter is enabled enough to allow plugins the loading of all additional packages they may need.</p> <h2>PUBLIC API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>::pluginmgr</b> <i>objectName</i> ?<i>option value</i>...?</dt> 
<dd>This command creates a new plugin manager object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>OBJECT COMMAND</b> and <b>OBJECT METHODS</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise. <p>The options and their values coming after the name of the object are used to set the initial configuration of the mamager object, specifying the applicable plugins and their API.</p> </dd> 
<dt><b>::pluginmgr::paths</b> <i>objectName</i> <i>name</i>...</dt> 
<dd>This utility command adds a set of paths to the specified object, based on the given <i>name</i>s. It will search for:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The environment variable <b></b><i>name</i>_PLUGINS. Its contents will be interpreted as a list of package paths. The entries have to be separated by either <b>:</b> (unix) or <b>;</b> (windows). <p>The name will be converted to upper-case letters.</p> </dd> 
<dt>[2]</dt> 
<dd>The registry entry &quot;HKEY_LOCAL_MACHINE\SOFTWARE\<i>name</i>\PLUGINS&quot;. Its contents will be interpreted as a list of package paths. The entries have to be separated by <b>;</b>. This item is considered only when on Windows (tm). <p>The casing of letters is not changed.</p> </dd> 
<dt>[3]</dt> 
<dd>The registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\<i>name</i>\PLUGINS&quot;. Its contents will be interpreted as a list of package paths. The entries have to be separated by <b>;</b>. This item is considered only when on Windows (tm). <p>The casing of letters is not changed.</p> </dd> 
<dt>[4]</dt> 
<dd>The directory &quot;<i>~/.</i><i>name</i>/plugin&quot;.</dd> 
<dt>[5]</dt> 
<dd>The directory &quot;<i>~/.</i><i>name</i>/plugins&quot;. <p>The casing of letters is not changed.</p> </dd>
</dl> <p>and add all the paths found that way to the list of package paths maintained by the object.</p>
<p>If <i>name</i> is namespaced each item in the list will be repeated per prefix of <i>name</i>, with conversion of :-sequences into the proper separator (underscore for environment variables, backslash for registry entries, and / for directories).</p>
<p>Examples:</p>
 <pre>    ::pluginmgr::paths ::obj docidx
    =&gt; env  DOCIDX_PLUGINS
       reg  HKEY_LOCAL_MACHINE\SOFTWARE\docidx\PLUGINS
       reg  HKEY_CURRENT_USER\SOFTWARE\docidx\PLUGINS
       path ~/.docidx/plugins
    ::pluginmgr::paths ::obj doctools::idx
    =&gt; env  DOCTOOLS_PLUGINS
       env  DOCTOOLS_IDX_PLUGINS
       reg  HKEY_LOCAL_MACHINE\SOFTWARE\doctools\PLUGINS
       reg  HKEY_LOCAL_MACHINE\SOFTWARE\doctools\idx\PLUGINS
       reg  HKEY_CURRENT_USER\SOFTWARE\doctools\PLUGINS
       reg  HKEY_CURRENT_USER\SOFTWARE\doctools\idx\PLUGINS
       path ~/.doctools/plugin
       path ~/.doctools/idx/plugin
</pre> <h3>OBJECT COMMAND</h3>
<p>All commands created by the command <b>::pluginmgr</b> (See section <b>PACKAGE COMMANDS</b>) have the following general form and may be used to invoke various operations on their plugin manager object.</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>OBJECT METHODS</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>clone</b></dt> 
<dd>This method creates a new plugin management object and returns the associated object command. The generated object is a clone of the object the method was invoked on. I.e. the new object will have the same configuration as the current object. With regard to state, if the current object has a plugin loaded then this plugin and all associated state is moved to the generated clone and the current object is reset into the base state (no plugin loaded). In this manner a configured plugin manager is also a factory for loaded plugins.</dd> 
<dt><i>objectName</i> <b>configure</b></dt> 
<dd>The method returns a list of all known options and their current values when called without any arguments.</dd> 
<dt><i>objectName</i> <b>configure</b> <i>option</i></dt> 
<dd>The method behaves like the method <b>cget</b> when called with a single argument and returns the value of the option specified by said argument.</dd> 
<dt><i>objectName</i> <b>configure</b> <b>-option</b> <i>value</i>...</dt> 
<dd>The method reconfigures the specified <b>option</b>s of the object, setting them to the associated <i>value</i>s, when called with an even number of arguments, at least two. <p>The legal options are described in the section <b>OBJECT CONFIGURATION</b>.</p> </dd> 
<dt><i>objectName</i> <b>cget</b> <b>-option</b></dt> 
<dd>This method expects a legal configuration option as argument and will return the current value of that option for the object the method was invoked for. <p>The legal configuration options are described in section <b>OBJECT CONFIGURATION</b>.</p> </dd> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>do</b> <i>arg</i>...</dt> 
<dd>This method interprets its list of arguments as the words of a command and invokes this command in the execution context of the plugin. The result of the invoked command is made the result of the method. The call will fail with an error if no valid plugin has been loaded into the manager object.</dd> 
<dt><i>objectName</i> <b>interpreter</b></dt> 
<dd>This method returns the handle of the safe interpreter the current plugin is loaded into. An empty string as return value signals that the manager currently has no valid plugin loaded.</dd> 
<dt><i>objectName</i> <b>plugin</b></dt> 
<dd>This method returns the name of the plugin currently loaded. An empty string as return value signals that the manager currently has no valid plugin loaded.</dd> 
<dt><i>objectName</i> <b>load</b> <i>string</i></dt> 
<dd>This method loads, validates, and initializes a named plugin into the manager object. <p>The algorithm to locate and load the plugin employed is:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>If the <i>string</i> contains the path to an existing file then this file is taken as the implementation of the plugin.</dd> 
<dt>[2]</dt> 
<dd>Otherwise the plugin name is translated into a package name via the value of the option <b>-pattern</b> and then loaded through the regular package management.</dd> 
<dt>[3]</dt> 
<dd>The load fails.</dd>
</dl> <p>The algorithm to validate and initialize the loaded code is:</p> <dl> 
<dt>[1]</dt> 
<dd>If the option <b>-api</b> is non-empty introspection commands are used to ascertain that the plugin provides the listed commands.</dd> 
<dt>[2]</dt> 
<dd>If the option <b>-check</b> is non-empty the specified command prefix is called.</dd> 
<dt>[3]</dt> 
<dd>If either of the above fails the candidate plugin is unloaded again</dd> 
<dt>[4]</dt> 
<dd>Otherwise all the commands specified via the option <b>-cmds</b> are installed in the plugin.</dd>
</dl> <p>A previously loaded plugin is discarded, but only if the new plugin was found and sucessfully validated and initialized. Note that there will be no intereference between old and new plugin as both will be put into separate safe interpreters.</p>
<dl> 
<dt><i>objectName</i> <b>unload</b></dt> 
<dd>This method unloads the currently loaded plugin. It returns the empty string. The call will be silently ignored if no plugin is loaded at all.</dd> 
<dt><i>objectName</i> <b>list</b></dt> 
<dd>This method uses the contents of the option <b>-pattern</b> to find all packages which can be plugins under the purview of this manager object. It translates their names into plugin names and returns a list containing them.</dd> 
<dt><i>objectName</i> <b>path</b> <i>path</i></dt> 
<dd>This methods adds the specified <i>path</i> to the list of additional package paths to look at when searching for a plugin. It returns the empty string. Duplicate paths are ignored, i.e. each path is added only once. Paths are made absolute, but are not normalized.</dd> 
<dt><i>objectName</i> <b>paths</b></dt> 
<dd>This method returns a list containing all additional paths which have been added to the plugin manager object since its creation.</dd>
</dl> <h3>OBJECT CONFIGURATION</h3>
<p>All plugin manager objects understand the following configuration options:</p>
<dl> 
<dt><b>-pattern</b> <i>string</i></dt> 
<dd>The value of this option is a glob pattern which has to contain exactly one '*'-operator. All packages whose names match this pattern are the plugins recognized by the manager object. And vice versa, the replacement of the '*'-operator with a plugin name will yield the name of the package implementing that plugin. <p>This option has no default, except if option <b>-name</b> was set. It has to be set before attempting to load a plugin, either directly, or through option <b>-name</b>.</p> </dd> 
<dt><b>-api</b> <i>list</i></dt> 
<dd>The value of this option is a list of command names, and any plugin loaded has to provide these commands. Names which are not fully qualified are considered to be rooted in the global namespace. If empty no expectations are made on the plugin. The default value is the empty list.</dd> 
<dt><b>-check</b> <i>cmdprefix</i></dt> 
<dd>The value of this option is interpreted as a command prefix. Its purpose is to perform complex checks on a loaded plugin package to validate it, which go beyond a simple list of provided commands. <p>It is called with the manager object command as the only argument and has to return a boolean value. A value of <b>true</b> will be interpreted to mean that the candidate plugin passed the test. The call will happen if and only if the candidate plugin already passed the basic API check specified through the option <b>-api</b>.</p> <p>The default value is the empty list, which causes the manager object to suppress the call and to assume the candidate plugin passes.</p> </dd> 
<dt><b>-cmds</b> <i>dict</i></dt> 
<dd>The value of this option is a dictionary. It specifies the commands which will be made available to the plugin (as keys), and the trusted commands in the environment which implement them (as values). The trusted commands will be executed in the interpreter specified by the option <b>-cmdip</b>. The default value is the empty dictionary.</dd> 
<dt><b>-cmdip</b> <i>ipspec</i></dt> 
<dd>The value of this option is the path of the interpreter where the trusted commands given to the plugin will be executed in. The default is the empty string, referring to the current interpreter.</dd> 
<dt><b>-setup</b> <i>cmdprefix</i></dt> 
<dd>The value of this option is interpreted as a command prefix. <p>It is called whenever a new safe interpreter for a plugin has been created, but before a plugin is loaded. It is provided with the manager object command and the interpreter handle as its only arguments. Any return value will be ignored.</p> <p>Its purpose is give a user of the plugin management the ability to define commands, packages, etc. a chosen plugin may need while being loaded.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pluginmgr</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>plugin management, plugin search</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
