---

title: "peardev(1)"
name: "peardev"
section: "1"
letter: "p"
url: "/docs/linux/man/1-peardev/"
description: "pear, pecl, peardev – PEAR installer"
---

<p>pear, pecl, peardev – PEAR installer</p>
 <h2>SYNOPSIS</h2>
<p>pear [ options ] command [command-options] &lt;parameters&gt;</p><p>pecl [ options ] command [command-options] &lt;parameters&gt;</p><p>peardev [ options ] command [command-options] &lt;parameters&gt;</p><h2>DESCRIPTION</h2>
<p><b>PEAR</b> is the PHP Extension and Application Repository, found at <b>http://pear.php.net.</b></p>
<p>The <b>pear</b> command is used to install PEAR extensions.</p>
<p>The <b>pecl</b> command is used to install PECL extensions.</p>
<p>The <b>peardev</b> command is a wrapper for the <b>pear</b> command which removes the normal configured memory limit.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>increase verbosity level (default 1)</dd> 
<dt><b>-q</b></dt> 
<dd>be quiet, decrease verbosity level</dd> 
<dt><b>-c <i>file</i></b></dt> 
<dd>find user configuration in <b>file</b></dd> 
<dt><b>-C <i>file</i></b></dt> 
<dd>find system configuration in <b>file</b></dd> 
<dt><b>-d <i>foo=bar</i></b></dt> 
<dd>set user config variable <b>foo</b> to <b>bar</b></dd> 
<dt><b>-D <i>foo=bar</i></b></dt> 
<dd>set system config variable <b>foo</b> to <b>bar</b></dd> 
<dt><b>-G</b></dt> 
<dd>start in graphical (Gtk) mode</dd> 
<dt><b>-S</b></dt> 
<dd>store system configuration</dd> 
<dt><b>-s</b></dt> 
<dd>store user configuration</dd> 
<dt><b>-y <i>foo</i></b></dt> 
<dd>unset <b>foo</b> in the user configuration</dd> 
<dt><b>-V</b></dt> 
<dd>version information</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>display help/usage  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>build</b></dt> 
<dd>Build an Extension From C Source</dd> 
<dt><b>bundle</b></dt> 
<dd>Unpacks a Pecl Package</dd> 
<dt><b>channel-add</b></dt> 
<dd>Add a Channel</dd> 
<dt><b>channel-alias</b></dt> 
<dd>Specify an alias to a channel name</dd> 
<dt><b>channel-delete</b></dt> 
<dd>Remove a Channel From the List</dd> 
<dt><b>channel-discover</b></dt> 
<dd>Initialize a Channel from its server</dd> 
<dt><b>channel-info</b></dt> 
<dd>Retrieve Information on a Channel</dd> 
<dt><b>channel-login</b></dt> 
<dd>Connects and authenticates to remote channel server</dd> 
<dt><b>channel-logout</b></dt> 
<dd>Logs out from the remote channel server</dd> 
<dt><b>channel-update</b></dt> 
<dd>Update an Existing Channel</dd> 
<dt><b>clear-cache</b></dt> 
<dd>Clear Web Services Cache</dd> 
<dt><b>config-create</b></dt> 
<dd>Create a Default configuration file</dd> 
<dt><b>config-get</b></dt> 
<dd>Show One Setting</dd> 
<dt><b>config-help</b></dt> 
<dd>Show Information About Setting</dd> 
<dt><b>config-set</b></dt> 
<dd>Change Setting</dd> 
<dt><b>config-show</b></dt> 
<dd>Show All Settings</dd> 
<dt><b>convert</b></dt> 
<dd>Convert a package.xml 1.0 to package.xml 2.0 format</dd> 
<dt><b>cvsdiff</b></dt> 
<dd>Run a &quot;cvs diff&quot; for all files in a package</dd> 
<dt><b>cvstag</b></dt> 
<dd>Set CVS Release Tag</dd> 
<dt><b>download</b></dt> 
<dd>Download Package</dd> 
<dt><b>download-all</b></dt> 
<dd>Downloads each available package from the default channel</dd> 
<dt><b>info</b></dt> 
<dd>Display information about a package</dd> 
<dt><b>install</b></dt> 
<dd>Install Package</dd> 
<dt><b>list</b></dt> 
<dd>List Installed Packages In The Default Channel</dd> 
<dt><b>list-all</b></dt> 
<dd>List All Packages</dd> 
<dt><b>list-channels</b></dt> 
<dd>List Available Channels</dd> 
<dt><b>list-files</b></dt> 
<dd>List Files In Installed Package</dd> 
<dt><b>list-upgrades</b></dt> 
<dd>List Available Upgrades</dd> 
<dt><b>login</b></dt> 
<dd>Connects and authenticates to remote server [Deprecated in favor of channel-login]</dd> 
<dt><b>logout</b></dt> 
<dd>Logs out from the remote server [Deprecated in favor of channel-logout]</dd> 
<dt><b>make-rpm-spec</b></dt> 
<dd>Builds an RPM spec file from a PEAR package</dd> 
<dt><b>makerpm</b></dt> 
<dd>Builds an RPM spec file from a PEAR package</dd> 
<dt><b>package</b></dt> 
<dd>Build Package</dd> 
<dt><b>package-dependencies</b></dt> 
<dd>Show package dependencies</dd> 
<dt><b>package-validate</b></dt> 
<dd>Validate Package Consistency</dd> 
<dt><b>pickle</b></dt> 
<dd>Build PECL Package</dd> 
<dt><b>remote-info</b></dt> 
<dd>Information About Remote Packages</dd> 
<dt><b>remote-list</b></dt> 
<dd>List Remote Packages</dd> 
<dt><b>run-scripts</b></dt> 
<dd>Run Post-Install Scripts bundled with a package</dd> 
<dt><b>run-tests</b></dt> 
<dd>Run Regression Tests</dd> 
<dt><b>search</b></dt> 
<dd>Search remote package database</dd> 
<dt><b>shell-test</b></dt> 
<dd>Shell Script Test</dd> 
<dt><b>sign</b></dt> 
<dd>Sign a package distribution file</dd> 
<dt><b>svntag</b></dt> 
<dd>Set SVN Release Tag</dd> 
<dt><b>uninstall</b></dt> 
<dd>Un-install Package</dd> 
<dt><b>update-channels</b></dt> 
<dd>Update the Channel List</dd> 
<dt><b>upgrade</b></dt> 
<dd>Upgrade Package</dd> 
<dt><b>upgrade-all</b></dt> 
<dd>Upgrade All Packages [Deprecated in favor of calling upgrade with no parameters]  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/pear.conf</b></dt> 
<dd>The system configuration file.</dd> 
<dt><b>$HOME/.pearrc</b></dt> 
<dd>The user configuration.  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>To list all options, use</dt> 
<dd> <pre>pear help options
    </pre> </dd> 
<dt>To list all command shortcuts, use</dt> 
<dd> <pre>pear help shortcuts
    </pre> </dd> 
<dt>to get the help for the specified command, use</dt> 
<dd> <pre>pear help <i>command</i>
    </pre> </dd> 
<dt>Documentation for PEAR can be found at</dt> 

</dl>
<p><b>http://pear.php.net/manual/</b></p>
 <h2>VERSION INFORMATION</h2>
<p>This manpage describes <b>PEAR</b>, version 1.10.0.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 1997-2009 Stig Bakken, Gregory Beaver, Helgi Þormar Þorbjörnsson, Tomas V.V.Cox, Martin Jansen.</p>
<p>All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
 <h2>BUGS</h2>
<p>You can view the list of known bugs or report any new bug you found at:</p>
<p><b>http://pear.php.net/bugs/</b></p>
