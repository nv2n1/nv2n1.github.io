---
title: "bot-basicbot-pluggable(1)"
name: "bot-basicbot-pluggable"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bot-basicbot-pluggable/"
description: "bot-basicbot-pluggable – A standard Bot::BasicBot::Pluggable script"
---

<p>bot-basicbot-pluggable – A standard Bot::BasicBot::Pluggable script</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>DESCRIPTION</h2>
<p>This script acts as standard interface for Bot::BasicBot::Pluggable, a generic framework for writing pluggable IRC bots in perl. It enables the user to administrate a full-fledged bot without writing any perl code.</p> <h2>SYNOPSIS</h2>
<pre><code>  bot-basicbot-pluggable --nick MyBot --server irc.perl.org</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--server</dt> 
<dd>The server to connect to. Defaults to <i>localhost</i>.</dd> 
<dt>--configfile FILE</dt> 
<dd>Read config options from specified FILE. For a discussion of possible value and format refer to the section CONFIGFILE. The default to read the configfile found by Config::Find.</dd> 
<dt>--logconfig FILE</dt> 
<dd>The logging configuration will be read from the specified file. Please refer to Log::Log4perl::Config for its format. The parameter loglevel will be ignored if this options is supplied.</dd> 
<dt>--loglevel LEVEL</dt> 
<dd>Sets the bots loglevel to one of the following levels in decreasing order of output: trace, debug, info, warn, error or fatal. Defaults to warn.</dd> 
<dt>--nick NICKNAME</dt> 
<dd>Nickname to use. Defaults to <i>basicbot</i>.</dd> 
<dt>--channel CHANNELNAME</dt> 
<dd>Channel to connect to. This parameter may be provided several times. You do not have to prefix the channel name with a hash symbol, which would have to be escaped in shell. It's automatically added for you.</dd> 
<dt>--password</dt> 
<dd>Sets the admin password of the <i>Auth</i> module. This also loads the <i>Auth</i> module implicitly. Please be warned that this password will probably been seen on any process listing as on <i>ps</i> or <i>top</i>.</dd> 
<dt>--module</dt> 
<dd>Modules to load. This parameter may be provided several times. You can call --list-modules to get a list of all available modules. If you do not define any module via this option, <i>Auth</i> and <i>Loader</i> are loaded by default.</dd> 
<dt>--list-modules</dt> 
<dd>Lists all installed modules and exits afterwards. No bot is started.</dd> 
<dt>--list-stores</dt> 
<dd>Lists all installed storage modules and exits afterwards. No bot is started.</dd> 
<dt>--store</dt> 
<dd>Defines which storage module is used to save module settings. The default is <i>Memory</i>, which does not save any settings between sessions but does neither leave any files nor need any special settings. <p>This options take a string in the form <i>key</i>=<i>value</i> and can be specified multiple times. The value of the key <i>type</i> define which storage backend to load, all other parameters are passed to the object constructor as hash reference.</p> <p>For example:</p>  <pre>  ./bot --store type=Deep --store file=foo.deep
    </pre> <p>That command will create an Bot::BasicBot::Pluggable::Store::Deep object and pass &quot;file =&gt; 'foo.deep'&quot; to its constructor.</p> </dd> 
<dt>--charset</dt> 
<dd>Charset to use for the bot. Defaults to <i>utf8</i>, but you can use any encoding listed in Encode. The IRC protocol doesn't define a specific character-set to use. This presents a big problem, because if you do not use the same as everybody else in the channel you just receive garbage.</dd> 
<dt>--port</dt> 
<dd>Port to connect to on target host. This defaults to the irc standard port 6667. You won't need to define this in most cases.</dd> 
<dt>--command-line</dt> 
<dd>The bot does not connect to any irc server, but will wait on stdin on commands from the user. This mode won't actually work with a lot of irc related modules like ChanOp.</dd>
</dl> <h2>CONFIGFILE</h2>
<p>The bot read a configfile either found by Config::Find (usually named ~/.bot-basicbot-pluggable.yaml) or specified on the command line via <i>--configfile</i> on startup. The file should be a syntactical correct yaml file with a hash as its first level element. It understands every option listed above and the special settings parameter, which is a hash, where the keys are module names and the value is a hash of configurable module settings. Easier to show than to explain:</p>

<pre> ---
 server: host
 nick: bot
 settings:
   Karma:
     self_ignore: 0
 store:
   type: Deep
   file: foo.deep
</pre>
<p>All modules listed under settings are also loaded on startup.</p>
<p>Please remember that you have to escape hash (or pound) signs in YAML:</p>

<pre> ---
 channel:
   - '#botzone'
</pre> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Bot::BasicBot::Pluggable</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2009 Mario Domgoergen.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<ul> <li>the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or</li> <li>the Artistic License version 2.0.</li>
</ul>
