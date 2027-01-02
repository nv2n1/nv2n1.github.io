---
title: "bnetd.conf(5)"
name: "bnetd-conf"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bnetd-conf/"
description: "bnetd.conf – configuration for the Unix Battle.net daemon"
---

<p>bnetd.conf – configuration for the Unix Battle.net daemon</p> <h2>DESCRIPTION</h2>
<p>The file <i>bnetd.conf</i> contains information used by the Unix Battle.net daemon <b>bnetd</b>(1) to obtain system-specific information such as file locations and policies.</p>
<p>The file consists of a list of configuration entries and comments. A comment starts with a pound (#) sign and continues to the end of the line. Blank lines and whitespace are ignored between entries. A configuration entry is composed of two fields separated by an equals (=) sign:</p>
<dl> 
 
<dd><i>directive</i> = <i>value</i></dd>
</dl>
<p>The <i>directive</i> field contains the name of the configuration item you want to set to the value of <i>value</i>. If the value contains spaces it should be surrounded by quotation marks (&quot;). The value may not contain quotation marks. Multiple entries are not allowed on a single line.</p>
<p>If the field is Boolean, any of <b>true</b>, <b>false</b>, <b>yes</b>, <b>no</b>, <b>1</b>, or <b>0</b> may be used. If the field is numeric, it must be in base ten. If the field is an address list, it must be delimited by commas. Each element may contain a hostname (or IP) and a port number. If a port number is given, it must be preceded by a colon (:). A colon by itself may be used to represent the wildcard address. If the field is a file or directory path, use of an absolute pathname is recommended. The values for <b>iconfile</b>, <b>tosfile</b>, and <b>mpqauthfile</b> are not pathnames but just the names of the files. They must be in the <b>filedir</b> directory.</p>
<p>Recognized values for <i>directive</i> include:</p> <dl> 
<dt><b>filedir</b></dt> 
<dd>Specifies the path where downloadable files are stored. These files are include the TOS (terms of service), icons, and ad banners. (Normally &quot;files/&quot;)</dd> 
<dt><b>userdir</b></dt> 
<dd>Specify the path where user accounts are stored. (Normally &quot;users/&quot;)</dd> 
<dt><b>reportdir</b></dt> 
<dd>Specify the path where game reports are stored. (Normally &quot;reports/&quot;)</dd> 
<dt><b>chanlogdir</b></dt> 
<dd>Specify the path where channel logs are stored. (Normally &quot;chanlogs/&quot;)</dd> 
<dt><b>defacct</b></dt> 
<dd>Specify the path of the default account file. This file contains all default account attributes which are used when an attribute is not set on an actual account. (Normally &quot;bnetd_default_user&quot;)</dd> 
<dt><b>motdfile</b></dt> 
<dd>Specify the path of the &quot;message of the day&quot; text file. This is displayed when a user enters the first chat channel. (Normally &quot;bnmotd.txt&quot;)</dd> 
<dt><b>channelfile</b></dt> 
<dd>Specify the path of the permanent channel list. (Normally &quot;channel.list&quot;)</dd> 
<dt><b>newsfile</b></dt> 
<dd>Specify the path of the file that is printed when the /news command is used. If no file is specified or the file doesn't exist then the server prints &quot;No news today&quot; to the user. (Normally &quot;news.txt&quot;)</dd> 
<dt><b>adfile</b></dt> 
<dd>Specify the path of the ad banner list which determines which banners to display at which times. (Normally &quot;ad.list&quot;)</dd> 
<dt><b>ipbanfile</b></dt> 
<dd>Specify the path of the IP ban file which can be used to block connections from certain addresses. (Normally &quot;bnban&quot;)</dd> 
<dt><b>helpfile</b></dt> 
<dd>Specify the path of the chat command help file. (Normally &quot;bnhelp&quot;)</dd> 
<dt><b>transfile</b></dt> 
<dd>Specify the path of the game address translation file which can be used to allow players from behind a NAT firewall to play with those outside of the firewall. (Normally &quot;gametrans&quot;)</dd> 
<dt><b>mpqfile</b></dt> 
<dd>Specify the path of the autoupdate MPQ archive list. It chooses which versions of which clients to update. (Normally &quot;autoupdate&quot;)</dd> 
<dt><b>logfile</b></dt> 
<dd>Specifies the file where the server appends the event messages selected with the <b>loglevels</b> field. (Normally &quot;bnetd.log&quot;)</dd> 
<dt><b>pidfile</b></dt> 
<dd>Specify the path of the file where the server records its process ID. (Normally &quot;bnetd.pid&quot;)</dd> 
<dt><b>fortunecmd</b></dt> 
<dd>The path for the program to be executed when /fortune is used. See <b><a href="/docs/linux/man/6-fortune/">fortune</a></b>(6). (Normally &quot;/usr/games/fortune&quot;)</dd> 
<dt><b>loglevels</b></dt> 
<dd>Specify A comma-delimited list of message levels to log. The avaliable levels are:</dd>
</dl> <dl> 
<dt><b>trace</b></dt> 
<dd>flow tracing statements</dd> 
<dt><b>debug</b></dt> 
<dd>debugging information</dd> 
<dt><b>info</b></dt> 
<dd>potentially useful informational</dd> 
<dt><b>warn</b></dt> 
<dd>potentially serious events</dd> 
<dt><b>error</b></dt> 
<dd>error messages and unexpected events</dd> 
<dt><b>fatal</b></dt> 
<dd>fatal errors</dd>
</dl> <dl> 
<dt><b>iconfile</b></dt> 
<dd>Specify the name of the BNI chat icons file which must be inside of the <b>filedir</b> directory. (Normally &quot;icons.bni&quot;)</dd> 
<dt><b>tosfile</b></dt> 
<dd>Specify the name of the TOS file which must be inside of the <b>filedir</b> directory. (Normally &quot;tos.txt&quot;)</dd> 
<dt><b>allow_autoupdate</b></dt> 
<dd>Enable or disable to automatic client update facility. If you want to allow different client versions to connect, set this to false. If you want to update all clients to the same version, be sure to also download the MPQ auth file, and the update MPQ.</dd> 
<dt><b>mpqauthfile</b></dt> 
<dd>Specify the name of the MPQ authorization file which must be inside of the <b>filedir</b> directory. This file is used to determine the current client version. This is only needed if <b>allow_autoupdate</b> is turned on. (Normally &quot;IX86ver1.mpq&quot;)</dd> 
<dt><b>usersync</b></dt> 
<dd>Specify the time in seconds between account file saves. A value of 0 means to wait until shutdown to save account files and not do do periodic updates.</dd> 
<dt><b>userflush</b></dt> 
<dd>Specify the number of seconds of inactivity before a user is unloaded from memory (only checked during file account updates, see usersync. After the account has been unloaded, it must be read from disk when accessed again.</dd> 
<dt><b>latency</b></dt> 
<dd>How often to send user latency tests to the user, in seconds. These are used to decide how many &quot;lag bars&quot; to print next to users in channels.</dd> 
<dt><b>shutdown_delay</b></dt> 
<dd>Specify the amount of time in seconds to delay shutting down the server when it receives a SIGTERM or SIGINT <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>shutdown_decr</b></dt> 
<dd>You can decrease the amount of time to wait by this value by sending another SIGTERM or SIGINT <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>newaccounts</b></dt> 
<dd>If this value is true then new accounts may be created by users on the system. Administrators can always use the /addacct chat command.</dd> 
<dt><b>kick_oldlogin</b></dt> 
<dd>If this value is true then a second login by the same user will kick off the first, otherwise the second login will get message saying that they are already logged in.</dd> 
<dt><b>ask_new_channel</b></dt> 
<dd>If this value is true, a user using the &quot;Channels&quot; button to join a non-existing channel will be asked if they wish to create it just like Battle.net. Otherwise, the channel will be created silently.</dd> 
<dt><b>report_all_games</b></dt> 
<dd>If this value is true, all games with more than one player lasting for more than 5 minutes will be logged. Otherwise, only ladder games are logged.</dd> 
<dt><b>hide_pass_games</b></dt> 
<dd>If this value is true, private (passworded) games will not be shown in the game list just like Battle.net. Otherwise all games will be listed.</dd> 
<dt><b>hide_started_games</b></dt> 
<dd>If this value is true, games which have already stated will not be sent to the clients. The clients filter these games out for Starcraft and Brood War already.</dd> 
<dt><b>hide_temp_channels</b></dt> 
<dd>If this value is true, private channels will not be shown in the channel list just like Battle.net. Otherwise all channels will be listed.</dd> 
<dt><b>extra_commands</b></dt> 
<dd>If this value is true then all the extended chat commands are enabled, otherwise only those which exist on Battle.net are enabled.</dd> 
<dt><b>disc_is_loss</b></dt> 
<dd>If this value is true then any disconnect will be treated as a loss (regardless of the setting in ladder games).</dd> 
<dt><b>enable_conn_all</b></dt> 
<dd>If this value is true then all users may use the /con and /connections commands. Otherwise only administrators may use them.</dd> 
<dt><b>hide_addr</b></dt> 
<dd>If this value is true then IP addresses will be hidden from non-admins in the output of the /con, /games, /gameinfo, and /netinfo commands.</dd> 
<dt><b>chanlog</b></dt> 
<dd>If this value is true then private channels will be logged to files in the <b>chanlogdir</b> direcotry. The logging of public (permanent) channels is controlled in the <b>channelfile</b> file.</dd> 
<dt><b>track</b></dt> 
<dd>Set this value to 0 to disable sending updates to the tracking server. Any other number will set the number of seconds between tracking packets. Try to use a number above 60 seconds unless you know the tracking server administrator doesn't mind being spammed.</dd> 
<dt><b>trackaddrs</b></dt> 
<dd>Specify a comma-delimited list of addresses of tracking servers to send updates to. The address for the master server is &quot;track.bnetd.org&quot;. A port may be specified after a colon numerically or by name from <b>/etc/services</b>(5). If a port number is not specified, it defaults to 6114.</dd> 
<dt><b>location</b></dt> 
<dd>Give a description of the physical location of the server such as &quot;San Diego, CA, USA&quot;. This is reported to the tracking server.</dd> 
<dt><b>description</b></dt> 
<dd>Give a description of title or role of the server such as &quot;Joe's Spiffy Server&quot;. This is reported to the tracking server.</dd> 
<dt><b>url</b></dt> 
<dd>Give a URL for the homepage or contact for the server such as &quot;http://www.foo.com/joeserv.html&quot;. This is reported to the tracking server.</dd> 
<dt><b>contact_name</b></dt> 
<dd>Give the name of the contact for the server such as &quot;Joe Blockhead&quot;. This is reported to the tracking server.</dd> 
<dt><b>contact_email</b></dt> 
<dd>Give the email address of the contact for the server such as &quot;joe@foo.com&quot;. This is reported to the tracking server.</dd> 
<dt><b>use_keepalive</b></dt> 
<dd>If this value is set to true, the server will enable the TCP keepalive option to allow the system to detect stale connections.</dd> 
<dt><b>servaddrs</b></dt> 
<dd>Specify the comma-delimited list of addresses the server should listen on. A port may be specified after a colon numerically or by name from <b>/etc/services</b>(5). If a port number is not specified, it defaults to 6112.</dd> 
<dt><b>udptest_port</b></dt> 
<dd>The UDP port number which is assumed for clients if they don't send SESSIONADDR packets. If it is set to zero, the server will use the remote TCP port number as the default UDP port number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1)</p> <h2>AUTHOR</h2>
<p>Rob Crittenden (<i>rob@bnetd.org</i>), Ross Combs (<i>ross@bnetd.org</i>)</p>
