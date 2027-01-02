---
title: "localslackirc(1)"
name: "localslackirc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localslackirc/"
description: "localslackirc – Creates an IRC server running locally, which acts as a gateway to slack for one user."
---

<p>localslackirc – Creates an IRC server running locally, which acts as a gateway to slack for one user.</p>
 <h2>SYNOPSIS</h2>
<pre><code>localslackirc [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command starts an IRC server running on 127.0.0.1:9007 which acts as a gateway to slack for one user. <br/> To connect to multiple instances it is necessary to run multiple instances of this software.</p> <h3>Options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>-p PORT, --port PORT</b></dt> 
<dd>Set the port number. The default is 9007.</dd> 
<dt><b>-i IP, --ip IP</b></dt> 
<dd>Set the IP (Ipv4 only) address to listen to. The default is 127.0.0.1.</dd> 
<dt><b>-t TOKENFILE, --tokenfile TOKENFILE</b></dt> 
<dd>Set the token file. The default is ~/.localslackirc.</dd> 
<dt><b>-c TOKENFILE, --cookiefile TOKENFILE</b></dt> 
<dd>Set the cookie file. This is only used on slack, and is only useful if your token starts with &quot;xoxc&quot;.</dd> 
<dt><b>-u, --nouserlist</b></dt> 
<dd>Don't display userlist in the IRC client.</dd> 
<dt><b>-j, --autojoin</b></dt> 
<dd>Automatically join all remote channels.</dd> 
<dt><b>-o, --override</b></dt> 
<dd>Allow listening on addresses that do not start with 127.* <br/> This is potentially dangerous.</dd> 
<dt><b>--downloads-directory</b></dt> 
<dd>Where to create files for automatic downloads. It defaults to /tmp. <br/> The directory must exist and be writeable. Files will automatically be downloaded in it. <br/> No cleaning is automatically performed on it by localslackirc.</dd> 
<dt><b>--formatted-max-lines</b></dt> 
<dd>Maximum amount of lines in a formatted text to send to the client rather than store in a file. <br/> When people send logs or otherwise long text content as formatted text, the end result is usually hardly readable in IRC, having the username of the sender and the time in each line. <br/> This option sets a limit for formatted content to be sent as text. <br/> When the limit is exceeded, the formatted text will be stored as a .txt file instead and its URL will be shown in the IRC client. <br/> The files will be saved in the path specified by &quot;downloads directory&quot;. <br/> The files are not automatically removed. <br/> Setting to 0 (the default) will send everything to the client and create no text files.</dd> 
<dt><b>-f --status-file</b></dt> 
<dd>Path to the file keeping the status. When this is set, it allows for the history to be loaded on start.</dd> 
<dt><b>--silenced-yellers</b></dt> 
<dd>Comma separated list of nicknames and channels that are prevented from using general mentions (@here, @channel, @everyone, and the likes). <br/> Since some people are greatly abusing the feature, this is to make them less annoying. <br/> Their messages aren't blocked and are shown as &quot;yelling MESSAGE&quot;, but the nickname of the user won't be injected in the message, so the IRC client won't create a notification. <br/> The channels must begin with #. <br/> The threads created from a silenced channel will also be silenced.</dd> 
<dt><b>-d --debug</b></dt> 
<dd>Enables debugging logs.</dd> 
<dt><b>--log-suffix</b></dt> 
<dd>Instead of using localslackirc as ident for syslog, this appends a custom string, separated by a -. <br/> This is useful when running several instances, to be able to distinguish the logs. <br/> The default .service file uses this. Of course journald keeps track of the services but this makes it easier to have the information on text dumps or other logging daemons such as rsyslog.</dd> 
<dt><b>--ignored-channels</b></dt> 
<dd>Comma separated list of channels to ignore and not automatically join on IRC. <br/> It is ignored unless autojoin is set. <br/> If a channel is in this list, the IRC client will not automatically join it, but on slack you will still be inside the channel <br/> This is useful to avoid off topic channels in which coworkers who can't take a hint keep re-inviting. <br/> The ignored channels can be joined again if needed, with a /join #channel command. However the conversation history will not be fetched. <br/> For channel names containing non ascii characters, their ascii representation needs to be used. Use /list to see which that is. <br/> If the user gets personally mentioned in one of the ignored channels, it will be joined anyway. General mentions will be ignored.</dd> 
<dt><b>--no-rejoin-on-mention</b></dt> 
<dd>Normally localslackirc will automatically join channel and threads if someone mentions the user. <br/> When this is set the mentions will be ignored and no channels or threads will be joined upon mention.</dd> 
<dt><b>--control-socket CONTROL_SOCKET</b></dt> 
<dd>When used, localslackirc will create a unix socket in the specified path, that can be used by the various lsi-* commands to interact with localslackirc. <br/> Before an IRC client connects to localslackirc, the process is in a dormant unconnected state and is not connected to slack. For this reason the control socket exists only when an IRC client is connected.</dd>
</dl> <h2>TOKEN</h2>
<p>The easiest way to obtain the COOKIE and the TOKEN, is to login in slack using Firefox, closing Firefox and running lsi-getconf. <br/> It will parse your saved cookies and try to find the values. <br/> If that should fail, the README contains the procedure to manually extract them from the browser.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables are used. They override command line settings. The alternatives to switches must contain &quot;true&quot; to work.</p>
<dl> 
<dt><b>COOKIE</b></dt> 
<dd>Alternative to --cookiefile</dd> 
<dt><b>DOWNLOADS_DIRECTORY</b></dt> 
<dd>Alternative to --downloads-directory</dd> 
<dt><b>FORMATTED_MAX_LINES</b></dt> 
<dd>Alternative to --formatted-max-lines</dd> 
<dt><b>PORT</b></dt> 
<dd>Alternative to --port</dd> 
<dt><b>TOKEN</b></dt> 
<dd>Alternative to --tokenfile</dd> 
<dt><b>PROCESS_OWNER</b></dt> 
<dd>If running as root, this is the name of the user to switch to. If this is not specified, &quot;nobody&quot; will be used. <br/> This is very useful to start localslackirc as a service and configure which user to use in the configuration file.</dd> 
<dt><b>IP_ADDRESS</b></dt> 
<dd>Alternative to --ip</dd> 
<dt><b>OVERRIDE_LOCAL_IP</b></dt> 
<dd>Alternative to --override</dd> 
<dt><b>STATUS_FILE</b></dt> 
<dd>Path to the status file</dd> 
<dt><b>AUTOJOIN</b></dt> 
<dd>Alternative to --autojoin <br/> Set to &quot;true&quot; to enable.</dd> 
<dt><b>NOUSERLIST</b></dt> 
<dd>Alternative to --nouserlist <br/> Set to &quot;true&quot; to enable.</dd> 
<dt><b>DEBUG</b></dt> 
<dd>Alternative to --debug</dd> 
<dt><b>LOG_SUFFIX</b></dt> 
<dd>Alternative to --log-suffix</dd> 
<dt><b>IGNORED_CHANNELS</b></dt> 
<dd>Alternative to --ignored-channels</dd> 
<dt><b>NO_REJOIN_ON_MENTION</b></dt> 
<dd>Alternative to --no-rejoin-on-mention <br/> Set to &quot;true&quot; to enable.</dd> 
<dt><b>SILENCED_YELLERS</b></dt> 
<dd>Alternative to --silenced-yellers</dd> 
<dt><b>CONTROL_SOCKET</b></dt> 
<dd>Alternative to --control-socket</dd>
</dl> <h2>Additional IRC commands</h2>
<p>Some commands are added, to use some additional features that are present in slack but not IRC.</p>
<dl> 
<dt><b>/sendfile destination /path/to/file</b></dt> 
<dd>Sends the specified file to destination. <br/> The destination can be a user or a channel, in which case it must begin with #.</dd> 
<dt><b>/annoy user [duration]</b></dt> 
<dd>The indicated user will be annoyed. <br/> This means that whenever a typing event is received from that user, on any channel, a type event on the same channel will be sent back, making the user think you are about to write something too. <br/> duration is the duration of the annoyance in minutes. It defaults to 10.</dd> 
<dt><b>/autoreact user probability [reaction] [duration]</b></dt> 
<dd>To automate reacting to messages, this nice feature is available. <br/> user is the username of the user that we want to react to. <br/> probability is a number between 0 and 1, to decide how much to react. <br/> reaction is the reaction to use. The default is &quot;thumbsup&quot;. <br/> duration indicates when to stop doing it, in minutes. Defaults to 10. Setting it to -1 makes it never expire.</dd> 
<dt><b>/dropautoreact user</b></dt> 
<dd>Deletes all the automatic reacts for a given user</dd> 
<dt><b>/dropannoy user</b></dt> 
<dd>Stops annoying the given user</dd> 
<dt><b>/listannoy</b></dt> 
<dd>Lists the users that are currently being annoyed</dd> 
<dt><b>/listautoreact</b></dt> 
<dd>Lists the automatic reactions</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lsi-getconf(1),</b>lsi-send<b>(1),</b>lsi-write<b>(1)</b></p>

 <h2>WEB</h2>
<p><b>https://codeberg.org/ltworf/localslackirc</b></p>
 <h2>AUTHOR</h2>
<pre>Salvo &quot;LtWorf&quot; Tomaselli &lt;tiposchi@tiscali.it&gt;</pre>
