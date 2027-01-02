---
title: "Badger::Workspace(3)"
name: "badger-workspace"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-workspace/"
description: "Badger::Workspace – an object representing a project workspace"
---

<p>Badger::Workspace – an object representing a project workspace</p> <h2>DESCRIPTION</h2>
<p>This module implements an object for representing a workspace, for example the directory containing the source, configuration, resources and other files for a web site or some other project. It is a subclass of Badger::Workplace which implements the base functionality.</p>
<p>The root directory for a workspace is expected to contain a configuration directory, called <i>config</i> by default, containing configuration files for the workspace. This is managed by delegation to a Badger::Config::Filesystem object.</p> <h2>CLASS METHODS</h2> <h3>new(\%config)</h3>
<p>This is the constructor method to create a new &quot;Badger::Workspace&quot; object.</p>

<pre>    use Badger::Workspace;
    my $space = Badger::Workspace-&gt;new(
        directory =&gt; '/path/to/workspace',
    );
</pre>
<p><i>CONFIGURATION OPTIONS</i></p>
<p>root / dir / directory</p>
<p>This mandatory parameter must be provided to indicate the filesystem path to the project directory. It can be also specified using any of the names &quot;root&quot;, &quot;dir&quot; or &quot;directory&quot;, as per Badger::Workplace</p>
<p>config_module</p>
<p>The name of the delegate module for managing the files in the configuration directory. This defaults to Badger::Config::Filesystem.</p>
<p>config_dir / config_directory</p>
<p>This optional parameter can be used to specify the name of the configuration direction under the root project directory. The default configuration directory name is &quot;config&quot;.</p>
<p>config_file</p>
<p>This optional parameter can be used to specify the name of the main configuration file (without file extension) that should reside in the config_dir directory under the &quot;root&quot; project directory. The default configuration file name is &quot;workspace&quot;.</p> <h2>PUBLIC METHODS</h2> <h3>config($item)</h3>
<p>When called without any arguments this returns a Badger::Config::Filesystem object which manages the configuration directory for the project.</p>

<pre>    my $cfg = $workspace-&gt;config;
</pre>
<p>When called with a named item it returns the configuration data associated with that item. This will typically be defined in a master configuration file, or in a file of the same name as the item, with an appropriate file extension added.</p>

<pre>    my $name = $workspace-&gt;config('name');
</pre> <h3>inherit_config($item)</h3>
<p>Attempts to fetch an inherited configuration from a parent namespace. The workspace must have a parent defined and must have the &quot;inherit&quot; option set to any true value.</p> <h3>parent_config($item)</h3>
<p>Attempts to fetch the configuration for a named item from a parent workspace. Obviously this requires the workspace to be attached to a parent. Note that this method is not bound by the &quot;inherit&quot; flag and will delegate to any parent regardless.</p> <h3>dir($name)</h3> <h3>dirs(\%dirmap)</h3> <h3>resolve_dir($name)</h3> <h3>file($path)</h3> <h3>attach($parent)</h3>
<p>Attaches the workspace to a parent workspace.</p> <h3><b>detach()</b></h3>
<p>Detaches the workspace from any parent workspace.</p> <h3>parent($n)</h3>
<p>Returns the parent workspace if there is one. If a numerical argument is passed then it indicates a number of parents to skip. e.g. if $n is 1 then it bypasses the parent and returns the grandparent instead. Thus, passing an argument of 0 is the same as passing no argument at all.</p> <h3>ancestors($list)</h3>
<p>Returns a list of the parent, grandparent, great-grandparent and so on, all the way up as far as it can go. A target list reference can be passed as an argument.</p> <h3><b>heritage()</b></h3>
<p>This returns the same items in the ancestors() list but in reverse order, from most senior parent to most junior.</p> <h2>PRIVATE METHODS</h2> <h3>init(\%config)</h3>
<p>This method redefines the default initialisation method. It calls the <b>init_workplace()</b> method inherited from Badger::Workplace and then calls the <b>init_workspace()</b> method to perform any workspace-specific initialisation.</p> <h3>init_workspace(\%config)</h3>
<p>This method performs workspace-specific initialisation. In this module it simply calls <b>init_config()</b>. Subclasses may redefine it to do something different.</p> <h3>init_config(\%config)</h3>
<p>This initialised the Badger::Config::Filesystem object which manages the <i>config</i> configuration directory.</p> <h3>init_dirs(\%config)</h3> <h3>init_parent(\%config)</h3> <h3>write_config_file($uri, $data)</h3>
<p>Delegates to the method of the same name provided by the filesystem config object - see Badger::Config::Filesystem.</p> <h2>TODO</h2>
<p>Inheritance of configuration data between parent and child workspaces.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2014 Andy Wardley. All Rights Reserved.</p>
