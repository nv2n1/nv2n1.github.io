---
title: "Config::Model::Instance(3)"
name: "config-model-instance"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-instance/"
description: "Config::Model::Instance – Instance of configuration tree"
---

<p>Config::Model::Instance – Instance of configuration tree</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 use File::Path ;
 # setup a dummy popcon conf file
 my $wr_dir = '/tmp/etc/';
 my $conf_file = "$wr_dir/popularity-contest.conf" ;
 unless (-d $wr_dir) {
     mkpath($wr_dir, { mode =&gt; 0755 })
       || die "can't mkpath $wr_dir: $!";
 }
 open(my $conf,"&gt; $conf_file" ) || die "can't open $conf_file: $!";
 $conf-&gt;print( qq!MY_HOSTID="aaaaaaaaaaaaaaaaaaaa"\n!,
   qq!PARTICIPATE="yes"\n!,
   qq!USEHTTP="yes" # always http\n!,
   qq!DAY="6"\n!);
 $conf-&gt;close ;
 my $model = Config::Model-&gt;new;
 # PopCon model is provided. Create a new Config::Model::Instance object
 my $inst = $model-&gt;instance (root_class_name   =&gt; 'PopCon',
                              root_dir          =&gt; '/tmp',
                             );
 my $root = $inst -&gt; config_root ;
 print $root-&gt;describe;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object that holds a configuration tree.</p> <h2>CONSTRUCTOR</h2>
<p>An instance object is created by calling instance method on an existing model. This model can be specified by its application name:</p>

<pre> my $inst = $model-&gt;instance (
   # run 'cme list' to get list of applications
   application =&gt; 'foo',
   # optional
   instance_name =&gt; 'test1'
 );
 my $inst = $model-&gt;instance (
   root_class_name =&gt; 'SomeRootClass',
   instance_name =&gt; 'test1'
 );
</pre>
<p>The directory (or directories) holding configuration files is specified within the configuration model. For test purpose you can change the &quot;root&quot; directory with &quot;root_dir&quot; parameter.</p>
<p>Constructor parameters are:</p>
<dl> 
<dt>root_dir</dt> 
<dd>Pseudo root directory where to read <i>and</i> write configuration files (Path::Tiny object or string). Configuration directory specified in model or with &quot;config_dir&quot; option is appended to this root directory</dd> 
<dt>root_path</dt> 
<dd>Path::Tiny object created with &quot;root_dir&quot; value or with current directory if &quot;root_dir&quot; is empty.</dd> 
<dt>config_dir</dt> 
<dd>Directory to read or write configuration file. This parameter must be supplied if not provided by the configuration model. (string)</dd> 
<dt>backend_arg</dt> 
<dd>Specify a backend argument that may be retrieved by some backend. Instance is used as a relay and does not use this data.</dd> 
<dt>check</dt> 
<dd>Specify whether to check value while reading config files. Either:</dd>
</dl> <dl> 
<dt>yes</dt> 
<dd>Check value and throws an error for bad values.</dd> 
<dt>skip</dt> 
<dd>Check value and skip bad value.</dd> 
<dt>no</dt> 
<dd>Do not check.</dd>
</dl> 
<dl> 
<dt>canonical</dt> 
<dd>When true: write config data back using model order. By default, write items back using the order found in the configuration file. This feature is experimental and not supported by all backends.</dd> 
<dt>on_change_cb</dt> 
<dd>Call back this function whenever &quot;notify_change&quot; is called. Called with arguments: &quot;name =&gt; &lt;root node element name&gt;, index =&gt; &lt;index_value&gt;&quot;</dd> 
<dt>on_message_cb</dt> 
<dd>Call back this function when show_message is called. By default, messages are displayed on STDOUT.</dd> 
<dt>error_paths</dt> 
<dd>Returns a list of tree items that currently have an error.</dd> 
<dt>error_messages</dt> 
<dd>Returns a list of error messages from the tree content.</dd>
</dl>
<p>Note that the root directory specified within the configuration model is overridden by &quot;root_dir&quot; parameter.</p>
<p>If you need to load configuration data that are not correct, you can use &quot;force_load =&gt; 1&quot;. Then, wrong data are discarded (equivalent to &quot;check =&gt; 'no'&quot; ).</p> <h2>METHODS</h2> <h3>Manage configuration data</h3> <h3>modify</h3>
<p>Calls &quot;load&quot; and then &quot;save&quot;.</p>
<p>Takes the same parameter as &quot;load&quot; plus:</p>
<dl> 
<dt>&quot;force_write&quot;</dt> 
<dd>Force saving configuration file even if no value was modified (default is 0)</dd> 
<dt>&quot;quiet&quot;</dt> 
<dd>Do no display the changes brought by the modification steps</dd>
</dl> <h3>load</h3>
<p>Load configuration tree with configuration data. See &quot;load&quot; in Config::Model::Loader for parameters. Returns &lt;$self&gt;.</p> <h3>save</h3>
<p>Save the content of the configuration tree to configuration files. (See &quot;write_back&quot; for more details)</p>
<p>Use &quot;force =&gt; 1&quot; option to force saving configuration data.</p> <h3>config_root</h3>
<p>Returns the root object of the configuration tree.</p> <h3>apply_fixes</h3>
<p>Scan the tree and apply fixes that are attached to warning specifications. See &quot;warn_if_match&quot; or &quot;warn_unless_match&quot; in &quot;&quot; in Config::Model::Value.</p> <h3>deep_check</h3>
<p>Scan the tree and deep check on all elements that support this. Currently only hash or list element have this feature.</p> <h3>needs_save</h3>
<p>Returns 1 (or more) if the instance contains data that needs to be saved. I.e some change were done in the tree that needs to be saved.</p> <h3>has_changes</h3>
<p>Returns true if the instance contains unsasved changes.</p> <h3>list_changes</h3>
<p>In list context, returns a array ref of strings describing the changes. In scalar context, returns a big string. Useful to print.</p> <h3>say_changes</h3>
<p>Print all changes on STDOUT and return $self.</p> <h3>clear_changes</h3>
<p>Clear list of changes. Note that changes pending in the configuration tree is not affected. This clears only the list shown to user. Use only for tests.</p> <h3>has_warning</h3>
<p>Returns the number of warning found in the elements of this configuration instance.</p> <h3>update</h3>
<p>Parameters: &quot;( quiet =&gt; (0|1), %args )&quot;</p>
<p>Try to run &quot;update&quot; method on all nodes and leaves of the configuration tree.</p>
<p>Node without &quot;update&quot; method are ignored. &quot;update&quot; prints a message otherwise (unless &quot;quiet&quot; is true). Note that plain Config::Model::Node has no &quot;update&quot; method. Only classes inheriting from Config::Model::Node can have &quot;update&quot; methods.</p>
<p>&quot;update&quot; is called on all leaves. &quot;update&quot; in Config::Model::Values is called as well to update value from external files, like INI or YAML file, according to the user's configuration model.</p>
<p>The goal of the update method is to update configuration data from external data. For instance, update is called on &quot;Config::Model::Dpkg::Copyright&quot; nodes to update copyright data from sources files.</p> <h3>grab</h3>
<p>Use the steps parameter to retrieve and returns an object from the configuration tree. Forwarded to &quot;grab&quot; in Config::Model::Role::Grab</p> <h3>grab_value</h3>
<p>Use the steps parameter to retrieve and returns the value of a leaf object from the configuration tree. Forwarded to &quot;grab_value&quot; in Config::Model::Role::Grab</p> <h3>searcher</h3>
<p>Returns an object dedicated to search an element in the configuration model.</p>
<p>This method returns a Config::Model::Searcher object. See Config::Model::Searcher for details on how to handle a search.</p> <h3>iterator</h3>
<p>This method returns a Config::Model::Iterator object. See Config::Model::Iterator for details.</p>
<p>Arguments are explained in Config::Model::Iterator constructor arguments.</p> <h3>application</h3>
<p>Returns the application name of the instance. (E.g &quot;popcon&quot;, &quot;dpkg&quot; ...)</p> <h3>wizard_helper</h3>
<p>Deprecated. Call &quot;iterator&quot; instead.</p> <h2>Internal methods</h2> <h3>name</h3>
<p>Returns the instance name.</p> <h3>read_check</h3>
<p>Returns which kind of check is performed while reading configuration files. (see &quot;check&quot; parameter in &quot;CONSTRUCTOR&quot; section)</p> <h3>show_message</h3>
<p>Parameters: &quot;( string )&quot;</p>
<p>Display the message on STDOUT unless a custom function was passed to &quot;on_message_cb&quot; parameter.</p> <h3>reset_config</h3>
<p>Destroy current configuration tree (with data) and returns a new tree with data (and annotations) loaded from disk.</p> <h3>config_model</h3>
<p>Returns the model (Config::Model object) of the configuration tree.</p> <h3>annotation_saver</h3>
<p>Returns the object loading and saving annotations. See Config::Model::Annotation for details.</p> <h3>preset_start</h3>
<p>All values stored in preset mode are shown to the user as default values. This feature is useful to enter configuration data entered by an automatic process (like hardware scan)</p> <h3>preset_stop</h3>
<p>Stop preset mode</p> <h3>preset</h3>
<p>Get preset mode</p> <h3>preset_clear</h3>
<p>Clear all preset values stored.</p> <h3>layered_start</h3>
<p>All values stored in layered mode are shown to the user as default values. This feature is useful to enter configuration data entered by an automatic process (like hardware scan)</p> <h3>layered_stop</h3>
<p>Stop layered mode</p> <h3>layered</h3>
<p>Get layered mode</p> <h3>layered_clear</h3>
<p>Clear all layered values stored.</p> <h3>get_data_mode</h3>
<p>Returns 'normal' or 'preset' or 'layered'. Does not take into account initial_load.</p> <h3>initial_load_start</h3>
<p>Start initial_load mode. This mode tracks the first modifications of the tree done with data read from the configuration file.</p>
<p>Instance is built with initial_load as 1. Read backend clears this value once the first read is done.</p>
<p>Other modifications, when initial_load is zero, are assumed to be user modifications.</p> <h3>initial_load_stop</h3>
<p>Stop initial_load mode. Instance is built with initial_load as 1. Read backend clears this value once the first read is done.</p> <h3>initial_load</h3>
<p>Get initial_load mode</p> <h3>data</h3>
<p>This method provides a way to store some arbitrary data in the instance object.</p>
<p>E.g:</p>

<pre>  $instance-&gt;data(foo =&gt; 'bar');
</pre>
<p>Later:</p>

<pre>  my $foo = $instance-&gt;data('foo'); # $foo contains 'bar'
</pre> <h2>Read and write backend features</h2>
<p>Usually, a program based on config model must first create the configuration model, then load all configuration data.</p>
<p>This feature enables you to declare with the model a way to load configuration data (and to write it back). See Config::Model::BackendMgr for details.</p> <h3>backend_arg</h3>
<p>Get cme command line argument that may be used by the backend to get the configuration file. These method is typically used in the read and write method of a backend to know where is the configuration file to edit.</p> <h3>root_dir</h3>
<p>Returns a Path::Tiny object for the root directory where configuration data is read from or written to.</p> <h3>root_path</h3>
<p>Same as &quot;root_dir&quot;</p> <h3>register_write_back</h3>
<p>Parameters: &quot;( node_location )&quot;</p>
<p>Register a node path that is called back with &quot;write_back&quot; method.</p> <h3>notify_change</h3>
<p>Notify that some data has changed in the tree. See &quot;notify_change&quot; in Config::Model::AnyThing for more details.</p> <h3>write_back</h3>
<p>In summary, save the content of the configuration tree to configuration files.</p>
<p>In more details, &quot;write_back&quot; tries to run all subroutines registered with &quot;register_write_back&quot; to write the configuration information. (See Config::Model::BackendMgr for details).</p>
<p>You can specify here another config directory to write configuration data back with &quot;config_dir&quot; parameter. This overrides the model specifications.</p>
<p>&quot;write_back&quot; croaks if no write call-back are known.</p>
<p>Use &quot;force =&gt; 1&quot; option to force saving configuration data. This is useful to write back a file even no change are done at semantic level, i.e. to reformat a file or remove unnecessary data.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Node, Config::Model::Loader, Config::Model::Searcher, Config::Model::Value,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
