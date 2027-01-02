---
title: "lemonldap-ng-cli(1)"
name: "lemonldap-ng-cli"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lemonldap-ng-cli/"
description: "lemonldap-ng-cli – Command-line manager for Lemonldap::NG web-SSO system."
---

<p>lemonldap-ng-cli – Command-line manager for Lemonldap::NG web-SSO system.</p> <h2>DESCRIPTION</h2>
<p>lemonldap-ng-cli is a command line interface to interact with Lemonldap::NG configuration. It can be used to read or update configuration variables programmatically, or perform global operations on the configuration.</p> <h2>SYNOPSIS</h2>
<p>Usage: lemonldap-ng-cli [options] ACTION [parameters ...]</p><p>Available actions:</p><pre><code> help                            : print the full documentation
 info                            : get currentconfiguration info
 update-cache                    : force configuration cache to be updated
 test-email DESTINATION          : send a test email
 get KEY                         : get values of parameters
 set KEY VALUE                   : set parameter(s) value(s)
 del KEY                         : delete parameters
 addKey KEY SUBKEY VALUE         : add or set a subkey in a parameter
 delKey KEY SUBKEY               : delete subkey of a parameter
 addPostVars HOST URI KEY VALUE  : add post vars for form replay
 delPostVars HOST URI KEY        : delete post vars for form replay
 merge FILE [FILE ...]           : merge JSON/YAML files with existing configuration
 purge [PURGE OPTIONS]           : delete old configurations
 save                            : export configuration to STDOUT
 restore -                       : import configuration from STDIN
 restore FILE                    : import configuration from file
 rollback                        : restore previous configuration</code></pre><p>Options:</p><pre><code> -yes 0|1                     : accept confirmation prompt automatically
 -log msg                     : set configuration log message
 -safe 1|0                    : fail in case the requested configuration is invalid (default)
 -unsafe 0|1                  : don't fail in case the requested configuration is invalid
 -force 0|1                   : allow overwrite of existing config number
 -cfgNum NUM                  : set new configuration number (requires -force 1)
 -sep CHAR                    : separator of hierarchical values (by default: /)
 -iniFile FILE                : path to an alternate lemonldap-ng.ini file
 -json                        : print result in JSON format</code></pre><p>Additional options:</p><pre><code> --user=USER    : change user running the script
 --group=GROUP  : change group running the script</code></pre><h2>EXAMPLES</h2>
<p>Get information about current configuration</p>

<pre>  $ lemonldap-ng-cli info
</pre>
<p>Update local configuration cache</p>

<pre>  $ lemonldap-ng-cli update-cache
</pre>
<p>Send a test email</p>

<pre>  $ lemonldap-ng-cli test-email dwho@badwolf.org
</pre>
<p>Save configuration</p>

<pre>  $ lemonldap-ng-cli save &gt;conf.json
  $ lemonldap-ng-cli -cfgNum 19 save &gt;conf-19.json
</pre>
<p>Restore configuration</p>

<pre>  $ lemonldap-ng-cli restore conf.json
  # OR
  $ lemonldap-ng-cli restore - &lt;conf.json
</pre>
<p>Cancel the last configuration change</p>

<pre>  $ lemonldap-ng-cli rollback
</pre>
<p>Get a configuration parameter value</p>

<pre>  $ lemonldap-ng-cli get portal domain cookieName
</pre>
<p>Set some values</p>

<pre>  $ lemonldap-ng-cli set portal http://auth.e.com/ domain e.com
  # add or set a key
  $ lemonldap-ng-cli addKey macro fullname '$givenName.&quot; &quot;.$lastName'
  # without changing the version number
  $ lemonldap-ng-cli -force 1 -cfgNum 1 set portal http://auth.e.com/ domain e.com
  # without asking for confirmation
  $ lemonldap-ng-cli -yes 1 set portal http://auth.e.com/ domain e.com
</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>Print configuration metadata, such as number, author, date and log</dd> 
<dt><b>update-cache</b></dt> 
<dd>Update the local configuration cache, this command only affects the server on which it is run</dd> 
<dt><b>test-email </b><b><i>DESTINATION</i></b></dt> 
<dd>Sends a test email to the specified <i>DESTINATION</i>, this lets you check your SMTP settings</dd> 
<dt><b>get </b><b><i>KEY</i></b><b> [ </b><b><i>KEY</i></b><b> ... ]</b></dt> 
<dd>Print the specified <i>KEY</i> from configuration. Multiple keys may be given</dd> 
<dt><b>set </b><b><i>KEY</i></b><b> </b><b><i>VALUE</i></b><b> [</b><b><i>KEY</i></b><b> </b><b><i>VALUE</i></b><b> ...]</b></dt> 
<dd>Set the specified <i>KEY</i> to the specified <i>VALUE</i>. Multiple key-value pairs may be given. <p>The configuration number is increased once all given key-value pairs have been processesed.</p> </dd> 
<dt><b>delete </b><b><i>KEY</i></b><b> [ </b><b><i>KEY</i></b><b> ... ]</b></dt> 
<dd>Delete the specified <i>KEY</i> from configuration. Multiple keys can be given. <p>The configuration number is increased once all keys have been deleted.</p> </dd> 
<dt><b>addKey </b><b><i>KEY</i></b><b> </b><b><i>SUBKEY</i></b><b> </b><b><i>VALUE</i></b><b> [</b><b><i>KEY</i></b><b> </b><b><i>SUBKEY</i></b><b> </b><b><i>VALUE</i></b><b> ...]</b></dt> 
<dd>This action can be used to set a sub-key inside a composite configuration key (such as globalStorageOptions, locationRules, etc.) <p>Multiple key-subkey-value triplets may be given.</p> <p>The configuration number is increased once all given triplets have been processesed.</p> </dd> 
<dt><b>delKey </b><b><i>KEY</i></b><b> </b><b><i>SUBKEY</i></b><b> [</b><b><i>KEY</i></b><b> </b><b><i>SUBKEY</i></b><b> ...]</b></dt> 
<dd>This action can be used to delete a sub-key from a composite configuration key (such as globalStorageOptions, locationRules, etc.) <p>Multiple key-subkey pairs may be given.</p> <p>The configuration number is increased once all given pairs have been processesed.</p> </dd> 
<dt><b>addPostVars </b><b><i>HOST</i></b><b> </b><b><i>URI</i></b><b> </b><b><i>KEY</i></b><b> </b><b><i>VALUE</i></b></dt> 
<dd>This action lets you add a new POST var in a form replay configuration.</dd> 
<dt><b>delPostVars </b><b><i>HOST</i></b><b> </b><b><i>URI</i></b><b> </b><b><i>KEY</i></b></dt> 
<dd>This action lets you delete a new POST var in a form replay configuration.</dd> 
<dt><b>merge </b><b><i>FILE</i></b><b> [</b><b><i>FILE</i></b><b> ...]</b></dt> 
<dd>This action iterates through the given JSON or YAML files and merges the existing configuration with the keys contained in those files</dd> 
<dt><b>save</b></dt> 
<dd>Dump the entire LemonLDAP::NG configuration to standard output, in JSON format. <p>The resulting dump can be imported into the manager's interface, or restored with the <b>restore</b> command.</p> </dd> 
<dt><b>restore </b><b><i>FILE</i></b></dt> 
<dd>Replace the existing configuration with the content of the provided JSON-formatted <i>FILE</i>. If <i>FILE</i> is the <i>-</i> string, configuration will be read from standard input.</dd> 
<dt><b>rollback</b></dt> 
<dd>This command can be used to cancel the latest configuration change. The previous configuration is fetched from configuration history and saved under a new configuration number. <p>This action is meant to be a convenient wrapper around <b>save</b> and <b>restore</b>, and does not handle rolling back to an arbitrary version. Rolling back to an arbitrary version can be done manually with <b>save</b> and <b>restore</b></p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-yes </b><b><i>0|1</i></b></dt> 
<dd>Skip confirmation prompt (default: 0)</dd> 
<dt><b>-log </b><b><i>MESSAGE</i></b></dt> 
<dd>Allows you to set the log message that will be displayed in the manager</dd> 
<dt><b>--safe</b>, <b>-unsafe</b> <i>(0|1)</i></dt> 
<dd>With <b>--unsafe</b> the configuration change will be stored even if it contains errors. By default <i>(</i><b><i>--safe</i></b><i>)</i>, invalid configuration are rejected.</dd> 
<dt><b>-force </b><b><i>0|1</i></b></dt> 
<dd>Allows you to force overwriting an existing configuration number (default: 0)</dd> 
<dt><b>-cfgNum </b><b><i>NUMBER</i></b></dt> 
<dd>Choose a particular configuration number (default: latest)</dd> 
<dt><b>-sep </b><b><i>CHARACTER</i></b></dt> 
<dd>Allows you to define hierarchical separator</dd> 
<dt><b>-iniFile </b><b><i>FILE</i></b></dt> 
<dd>Allows you to set an alternative ini file</dd> 
<dt><b>-u </b><b><i>USER</i></b><b>, --user=</b><b><i>USER</i></b></dt> 
<dd>Run the script under the <i>USER</i> system user identity</dd> 
<dt><b>-g </b><b><i>GROUP</i></b><b>, --group=</b><b><i>GROUP</i></b></dt> 
<dd>Run the script under the <i>GROUP</i> system group identity</dd> 
<dt><b>-json</b></dt> 
<dd>Display result in JSON format</dd>
</dl> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Manager::Cli, Lemonldap::NG::Common::Cli &lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Clement Oudot, &lt;clement@oodo.net&gt;</dt> 
 
<dt>Xavier Guimard, &lt;yadd@debian.org&gt;</dt> 
 
<dt>Maxime Besson, &lt;maxime.besson@worteks.com&gt;</dt> 
 
<dt>Christophe Maudoux, &lt;chrmdx@gmail.com&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://release.ow2.org/lemonldap/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2016 by Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 
 
<dt>Copyright (C) 2016 by Clément Oudot, &lt;clem.oudot@gmail.com&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
