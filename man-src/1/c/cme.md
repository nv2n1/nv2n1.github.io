---
title: "cme(1)"
name: "cme"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cme/"
description: "cme – Check or edit configuration data with Config::Model"
---

<p>cme – Check or edit configuration data with Config::Model</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>  # general synopsis
  cme [ global_options ] command application [ options ] [ file ] [ modification_instructions ]
  # edit dpkg config with GUI (and Config::Model::Dpkg)
  cme edit dpkg
  # read data from arbitrary file (for model read from alternate file)
  cme check dpkg-copyright -file path/to/file
  # edit /etc/sshd_config (with Config::Model::OpenSsh)
  sudo cme edit sshd
  # edit ~/.ssh/config (with Config::Model::OpenSsh)
  cme edit ssh
  # check validity
  cme check dpkg
  # check dpkg files, update deprecated parameters and save
  cme migrate dpkg
  # like migrate, but also apply all suggested fixes
  cme fix dpkg
  # modify configuration with command line
  cme modify dpkg source 'format="(3.0) quilt"'
  # likewise with an application that accepts file override
  cme modify dpkg-copyright 'Comment="Modified with cme"'
  # map conf data to a fuse file system
  cme fusefs dpkg-copyright -d fuse_dir
  $ ls -l fuse_dir/License/LGPL-2.1+/text
  -rw-r--r-- 1 domi domi 391 30 Jan 19:00 fuse_dir/License/LGPL-2.1+/text
  $ fusermount -u fuse_dir
  # list all available applications (depends on your installation)
  cme list</code></pre><h2>DESCRIPTION</h2>
<p>Depending on the command described below, &quot;cme&quot; program will use Config::Model configuration descriptions to check or modify or fix configuration files.</p>
<p>The 3rd parameter specify the application you want to work on. Most of the time, the relevant configuration file(s) will be found by cme. This is the most simple case. For instance:</p>

<pre>  sudo cme check popcon
</pre>
<p>Some application like the late &quot;multistrap&quot; have no constraint on the configuration file name and will require you to specify your configuration file name:</p>

<pre>  cme check multistrap raspbian.conf
</pre>
<p>or</p>

<pre>  cme check multistrap -file raspbian.conf
</pre> <h2>Configuration file specification</h2>
<p>The configuration of an application can take different forms. Either several files (like debian packages), a single file with a predefined file (popcon), or a single file with an arbitrary file name (like the late multistrap).</p>
<p>When needed the configuration file name is specified as the 3rd command argument, i.e. &quot;cme command application file_name&quot;. This applies if the application requires a configuration file name to edit, or if the application allows configuration file override.</p> <h2>Main commands</h2>
<p>This section describes the main commands shipped with cme. Other Config::Model extensions can bring more command. Run &quot;cme help&quot; to get the list of available commands on your system.</p> <h3>list</h3>
<p>Show a list all applications where a model is available. This list depends on installed Config::Model modules.</p> <h3>edit</h3>
<p>Edit a configuration. By default, a Tk GUI will be opened If Config::Model::TkUI is installed. See App::Cme::Command::edit.</p> <h3>shell</h3>
<p>Edit the configuration with a shell like interface. See App::Cme::Command::shell.</p> <h3>check</h3>
<p>Checks the content of the configuration file of an application. See App::Cme::Command::check.</p> <h3>migrate</h3>
<p>Update deprecated parameters (old value are saved to new parameters) and save the new configuration. See App::Cme::Command::migrate.</p> <h3>fix</h3>
<p>Migrate data and fix warnings. See App::Cme::Command::fix.</p> <h3>modify</h3>
<p>Modify a configuration file with the values passed on the command line. See App::Cme::Command::modify.</p> <h3>update</h3>
<p>Update the content of the configuration file from external data. Currently, only dpkg-copyright model support update sub command. See App::Cme::Command::update.</p> <h3>search</h3>
<p>Search configuration data for a specific string. See App::Cme::Command::search.</p> <h3>fusefs</h3>
<p>Map the configuration file content to a FUSE virtual file system on a directory specified with option &quot;-fuse-dir&quot;. Modifications done in the fuse file system are saved to the configuration file when the &quot;fusermount -u&quot; is run.</p> <h2>Global options</h2>
<p>The following options are available for all commands:</p>
<dl> 
<dt>-create</dt> 
<dd>Perform the operation even if the configuration file is missing. This may be used to create a minimal configuration file. This option is disabled by default as a missing configuration file often indicates an error during the installation of the application.</dd> 
<dt>-file</dt> 
<dd>For model that support it, specify an alternate file to read and write the configuration. <p>You can use this option for model that require the target file to be specified (e.g. the late multitrap model). A file can also be specified with the 4th command argument. E.g. these 2 commands have the same effect:</p>  <pre>  cme check multistrap foo.conf
  cme check multistrap -file foo.conf
    </pre> </dd> 
<dt>-force-load</dt> 
<dd>Load file even if errors are found in data. Bad data is discarded</dd> 
<dt>-canonical</dt> 
<dd>Write config data back using model order. By default, write items back using the order found in the configuration file. This feature is experimental and not supported by all backends.</dd> 
<dt>-backup</dt> 
<dd>Create a backup of configuration files before saving. By default, &quot;old&quot; will be appended to the backup file. I.e. &quot;foo.conf&quot; will be backed up as &quot;foo.conf.old&quot;. You can specify an alternate suffix. For instance &quot;-backup dpkg-old&quot;.</dd> 
<dt>-save</dt> 
<dd>Force a save even if no change was done. Useful to reformat the configuration file.</dd> 
<dt>-strict</dt> 
<dd>When set, cme will exit 1 if warnings are found during check (of left after fix)</dd> 
<dt>-verbose</dt> 
<dd>Show more information about what's going on.</dd> 
<dt>-quiet</dt> 
<dd>Suppress all output except error messages.</dd>
</dl> <h2>Advanced options</h2>
<dl> 
<dt>-model-dir</dt> 
<dd>Specify an alternate directory to find model files. Mostly useful for tests.</dd> 
<dt>-root-dir</dt> 
<dd>Specify a pseudo root directory to read and write the configuration files. (Actual default directory and file names depends on the model (See &quot;-model&quot; option). For instance, if you specify &quot;~/mytest&quot;, the &quot;/etc/ssh/sshd_config&quot; files will be written in &quot;~/mytest/etc/ssh/&quot; directory.</dd> 
<dt>-stack-trace</dt> 
<dd>Provides a full stack trace when exiting on error.</dd> 
<dt>-try-app-as-model</dt> 
<dd>When set, try to load a model using directly the application name specified as 3rd parameter on the command line. Experimental.</dd>
</dl> <h2>Embedding cme</h2>
<p>You can use cme from another program by using &quot;-ui simple&quot; option. This way you will be able to send command on the standard input of &quot;cme&quot; and get the results from the standard output.</p> <h2>Logging</h2>
<p>All Config::Model logging is now based on Log::Log4perl. Logging can be configured in the following files:</p>
<ul> <li>   <pre> ~/.log4config-model
    </pre> </li> <li>   <pre> /etc/log4config-model.conf
    </pre> </li>
</ul>
<p>A sample of a &quot;.log4config-model&quot; is provided in contrib directory in &quot;Config::Model&quot; distribution of on github &lt;https://github.com/dod38fr/config-model/blob/master/contrib/log4config-model&gt;</p>
<p>Without these files, the following Log4perl config is used:</p>

<pre> log4perl.rootLogger=WARN, Screen
 log4perl.logger.Model.Legacy = INFO, SimpleScreen
 log4perl.additivity.Model.Legacy = 0
 log4perl.appender.Screen        = Log::Log4perl::Appender::Screen
 log4perl.appender.Screen.stderr = 0
 log4perl.appender.Screen.layout = Log::Log4perl::Layout::PatternLayout
 log4perl.appender.Screen.layout.ConversionPattern = %M %m (line %L)%n
 log4perl.appender.SimpleScreen        = Log::Log4perl::Appender::Screen
 log4perl.appender.SimpleScreen.stderr = 0
 log4perl.appender.SimpleScreen.layout = Log::Log4perl::Layout::PatternLayout
 log4perl.appender.SimpleScreen.layout.ConversionPattern = %p: %m%n
 log4perl.oneMessagePerAppender = 1
</pre>
<p>Log4perl uses the following categories:</p>
<dl> 
<dt>Anything</dt> 
 
<dt>Anything::Change</dt> 
<dd>Trace change notification through configuration tree and instance.</dd> 
<dt>Backend</dt> 
 
<dt>Backend::Debian::Dpkg</dt> 
 
<dt>Backend::Debian::Dpkg::Control</dt> 
 
<dt>Backend::Debian::Dpkg::Copyright</dt> 
 
<dt>Backend::Fstab</dt> 
 
<dt>Backend::IniFile</dt> 
 
<dt>Backend::PlainFile</dt> 
 
<dt>Backend::ShellVar</dt> 
 
<dt>Backend::Yaml</dt> 
 
<dt>FuseUI</dt> 
 
<dt>Instance</dt> 
 
<dt>Loader</dt> 
 
<dt>Model::Searcher</dt> 
 
<dt>Tree::Element::CheckList</dt> 
 
<dt>Tree::Element::Id</dt> 
 
<dt>Tree::Element::Id::Hash</dt> 
 
<dt>Tree::Element::Id::List</dt> 
 
<dt>Tree::Element::Value</dt> 
 
<dt>Tree::Element::Value::Dependency</dt> 
 
<dt>Tree::Node</dt> 
 
<dt>Tree::Node::Warped</dt> 
 
<dt>ValueComputer</dt> 
 
<dt>Warper</dt> 
 
<dt>Iterator</dt> 
 
<dt>Model</dt> 

</dl>
<p>More categories will come.</p> <h2>EXIT CODE</h2>
<p>cme exits 0 when no errors are found. Exit 1 otherwise.</p> <h2>BUGS</h2> <h3>Files may be re-ordered</h3>
<p>&quot;cme&quot; imposes a specific ordering of the parameters of a configuration file. This ordering is derived from the documentation of the configuration, like ssh_confg. &quot;cme&quot; writes back files using this ordering.</p>
<p>Thus, the diff between the original configuration files and the new version of the file may be more important than expected when &quot;cme&quot; is used the first time.</p> <h3>Comments may be dropped</h3>
<p>Comments are not supported in some applidations (like the one that use YAML in configuration files). Comments are dropped when using &quot;cme&quot; to edit or modify such files. For more details, see Available backend &lt;https://github.com/dod38fr/config-model/wiki/Available-models-and-backends#Available_backend&gt; page.</p> <h3>Configuration models can lag behind the target application</h3>
<p>If a configuration model is not up-to-date, you will get errors complaining about unknown parameters. In such a case, please file a bug on github &lt;https://github.com/dod38fr/cme-perl/issues&gt; or fix the model and send a pull request. You can see this example from OpenSsh &lt;https://github.com/dod38fr/config-model/wiki/New-parameter-for-openssh-example&gt; to learn how to fix a model.</p> <h2>FOR MORE INFORMATION</h2>
<p>For more information, please check:</p>
<ul> <li>config-model wiki: &lt;http://github.com/dod38fr/config-model/wiki&gt;</li> <li>Blogs about this project: &lt;https://ddumont.wordpress.com/category/perl/configmodel/&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<p>In alphabetical order:</p>

<pre> Ross Vandegrift
</pre> <h2>FEEDBACKS</h2>
<p>Feedback from users are highly desired. If you find this module useful, please share your use cases, success stories with the author.</p> <h2>SEE ALSO</h2>
<p>Config::Model::Model, Config::Model::Instance, Config::Model::Node, Config::Model::HashId, Config::Model::ListId, Config::Model::WarpedNode, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
