---
title: "App::Alice(3)"
name: "app-alice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-alice/"
description: "App::Alice – an Altogether Lovely Internet Chatting Experience"
---

<p>App::Alice – an Altogether Lovely Internet Chatting Experience</p> <h2>SYNPOSIS</h2>
<pre>    arthur:~ leedo$ alice
    Location: http://localhost:8080/
</pre> <h2>DESCRIPTION</h2>
<p>Alice is an IRC client that is viewed in the web browser. Alice runs in the background maintaining connections and collecting messages. When a browser connects, it will display the 100 most recent messages for each channel, and update with any new messages as they arrive.</p>
<p>Alice also logs messages to an SQLite database. These logs are searchable through the web interface.</p> <h2>USAGE</h2>
<p>Installation will add a new `alice` command to start the alice server. When the command is run it will start the daemon and print the URL to load in your browser.</p> <h3>COMMANDLINE OPTIONS</h3>
<dl> 
<dt>-d --debug</dt> 
<dd>Print out additional debug information. Useful for development or finding out if something is wrong.</dd> 
<dt>-p --port</dt> 
<dd>This will change the port that the HTTP server listens on. The default port is 8080.</dd> 
<dt>-a --address</dt> 
<dd>This will change the IP address that the HTTP server listens on. The default address is 127.0.0.1. That means alice only accepts local connections by default. If you want to connect to alice remotely you should change it to the IP you want to listen on, or 0.0.0.0 to listen on all addresses.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Most of alice can be configured through the web interface. There are two windows that can be used to alter the configuration, Connections and Preferences. To bring up either of these windows click the gear icon in the bottom right hand corner of the page.</p>
<p>This <b>should</b> bring up the new window. Some browsers (specifically Chrome) will block this popup by default. If it doesn't appear make sure that you allow popups!</p> <h3>CONNECTION WINDOW</h3>
<p>The connection window is used to add or remove servers. It should be familiar if you have ever used an IRC client (and I assume you have.)</p>
<p>The only difference of note is the &quot;Avatar&quot; field. In reality, this field just sets the <b>realname</b>. Alice abuses this field to get avatars for users. If a user has an image URL or an email address as their realname, alice will display the image next too their messages. This feature can be disabled in the Preferences window.</p> <h3>PREFERENCES WINDOW</h3>
<p>The Preferences window can be used to set configuration options that are not connection specific. You can toggle the use of avatars, timestamps, and notifications. You can also edit a list of highlightable terms.</p> <h3>HTTP AUTHENTICATION</h3>
<p>Some configuration options do not have a UI yet. The most notable of these options is HTTP authentication. If you would like to use HTTP authentication, you will have to edit your configuration file by hand. You can find this file at ~/.alice/config.</p>
<p>The config is simply a perl hash. So, if you are familiar with perl it should not be too intimidating. If you do not know perl, sorry! :)</p>
<p>You will need to add &quot;user&quot; and &quot;pass&quot; values to the &quot;auth&quot; hash. The resulting section of configuration might look like this:</p>

<pre>    'auth' =&gt; {
      'user' =&gt; 'lee',
      'pass' =&gt; 'mypassword',
    },
</pre> <h2>COMMANDS</h2>
<dl> 
<dt>/j[oin] [-network] $channel</dt> 
<dd>Takes a channel name as an argument, and an optional network flag. If no network flag is provided, it will use the network of the current tab.</dd> 
<dt>/close</dt> 
<dd>Closes the current tab. If used in a channel it will also part the channel. <p><b>/wc</b> and <b>/part</b> are aliases for /close</p> </dd> 
<dt>/clear</dt> 
<dd>This will clear the current tab's messages from your browser. It will also clear the tab's message buffer so when you refresh your browser the messages won't re-appear.</dd> 
<dt>/msg [-network] &lt;nick&gt; [&lt;msg&gt;]</dt> 
<dd>Takes a nick as an argument and an optional network flag. If no network flag is provided, it will use the network of the current tab. A third argument may be used for the message text. If no message text is provided, a blank tab will be opened. <p><b>/query</b> is an alias for /msg</p> </dd> 
<dt>/whois [-force] &lt;nick&gt;</dt> 
<dd>Takes a nick as an argument and an optional force flag. This will print some information about the supplied user. If the force flag is provided, the information will be refreshed from the server.</dd> 
<dt>/quote &lt;command&gt;</dt> 
<dd>Sends a string as a raw message to the server. <p><b>/raw</b> is an alias for /quote</p> </dd> 
<dt>/t[opic] [&lt;topic&gt;]</dt> 
<dd>Takes an optional topic string. This will display the topic for the current tab. If a string is supplied, it will attempt to update the channel's topic. Only works in a channel.</dd> 
<dt>/n[ames] [-avatars]</dt> 
<dd>This will print a table of all of the nicks in the current tab. An optional avatars flag can be provided to include avatars.</dd> 
<dt>/me &lt;action&gt;</dt> 
<dd>Sends a string as an action to the channel. <p>e.g. * lee hits clint with a large trout</p> </dd> 
<dt>/w[indow] &lt;number&gt;</dt> 
<dd>Focus the provided tab number. Also accepts &quot;next&quot; or &quot;prev&quot;. The space after the w can be ommited (e.g. /w4 to focus window 4.)</dd> 
<dt>/connect &lt;network&gt;</dt> 
<dd>Connect to a network. The network must be the name of a server from the Connections window. If you are already connected to the network it will do nothing.</dd> 
<dt>/disconnect &lt;network&gt;</dt> 
<dd>Disconnect from a network. The network must be the name of a server from the Connections window. This command will also stop any reconnect timers for that network.</dd> 
<dt>/ignore &lt;nick&gt;</dt> 
<dd>Ignore any nick that matches the one provided. <b>This applies across</b> <b>all networks.</b></dd> 
<dt>/ignores</dt> 
<dd>List all active ignored nicks.</dd> 
<dt>/unignore &lt;nick&gt;</dt> 
<dd>Unignore a nick.</dd>
</dl> <h2>NOTIFICATIONS</h2>
<p>If you get a message with your nick in the body while no browsers are connected, a notification will be sent using either Growl (if running on OS X) or libnotify (on Linux.)</p>
<p>You can add additional patterns to highlight in the Preferences window.</p>
<p>If you are using Fluid.app (a SSB for OS X) or Chrome you can also get notifications when the window is unfocused.</p> <h2>MOBILE INTERFACE</h2>
<p>Alice has an iPhone style sheet, but it may work in other mobile browsers as well. Any help or bug reports would be much appreciated.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 by Lee Aylward &lt;leedo@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
