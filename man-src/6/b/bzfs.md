---
title: "bzfs(6)"
name: "bzfs"
section: "6"
letter: "b"
url: "/docs/linux/man/6-bzfs/"
description: "bzfs – BZFlag game server"
---

<p>bzfs – BZFlag game server</p> <h2>SYNOPSIS</h2>
<pre><code>bzfs [-a linear angular] [-adminlagannounce milliseconds] [-admsg message] [-advertise groupname[,groupname]...] [-autoTeam] [-b] [-badwords badwordfile] [-ban ip[,ip]...] [-banfile filename] [-c] [-cache worldCacheURL] [-cacheout filename] [-conf configfile] [-cr] [-d] [-density num] [-disableBots] [+f {good | bad | team | | flag-id}[{count}]] [-f {good | bad | flag-id}] [-fb] [-filterCallsigns] [-filterChat] [-filterSimple] [-g] [-gndtex texture-name] [-groupdb file] [-h] [-handicap] [-help] [-helpmsg file name] [-i interface] [-j] [-jitterdrop warn-count] [-jitterwarn milliseconds] [-lagannounce milliseconds] [-lagdrop warn-count] [-lagwarn milliseconds] [-loadplugin name[,options]] [-masterBanURL URL] [-maxidle seconds] [-mp {count | [rogue-count], [red-count], [green-count], [blue-count], [purple-count], [observer-count]}] [-mps max-score] [-ms shots] [-mts max-score] [-noMasterBanlist] [-noradar] [-noTeamKills] [-offa] [-p port] [-packetlossdrop warn-count] [-packetlosswarn percent] [-passwd password] [-pidfile filename] [-poll variable=value] [-printscore] [-publictitle description] [-publicaddr address[:port]] [-publiclist url] [-publickey key] [-q] [+r] [-rabbit [score | killer | random]] [-recbuf size] [-recbufonly] [-recdir directory] [-replay] [-reportfile filename] [-reportpipe command] [+s flag-count] [-s flag-count] [-sa] [-sb] [-set name value] [-setforced name value] [-sl id num] [-spamtime time] [-spamwarn warnLimit] [-speedtol factor] [-srvmsg message] [-st time] [-sw count] [-synclocation] [-synctime] [-t] [-tftimeout time-limit] [-time {time-limit | ending-time}] [-timemanual] [-tk] [-tkannounce] [-tkkr percent] [-ts [micros]] [-UPnP] [-userdb file] [-vars file] [-version] [-world world-file] [-worldsize world size]</code></pre><h2>DESCRIPTION</h2>
<p><b>Bzfs</b> is the server for <b>BZFlag</b>, and it must be running to play. It can be run on any system on the network (including a player's system or one without graphics). Terminating the server terminates the game in progress.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>linear angular</i></dt> 
<dd>Sets the maximum linear and angular accelerations. The units are somewhat arbitrary so you'll have to experiment to find suitable values. Positive values will set limits to the acceleration and lower they are, greater is the inertia. Zero or negative values disable acceleration limits.</dd> 
<dt><b>-adminlagannounce </b><i>milliseconds</i></dt> 
<dd>Announce players that lag more than <i>milliseconds</i> to admins.</dd> 
<dt><b>-admsg </b><i>message</i></dt> 
<dd>Define a message which will be broadcast to all players every 15 minutes. This option can be used multiple times to define a multiline message.</dd> 
<dt><b>-advertise <i>groupname,groupname,...</i></b></dt> 
<dd>Allows control of who can see this server on the server list. Use: <b>-advertise NONE</b> to make a private server (no one will see the server, but global logins can be used). The default, if -advertise is not specified, is to allow everyone to see the server. Otherwise, your server will only be listed to members of the groups which you specify, eg: <b>-advertise JOE,BOB</b>.</dd> 
<dt><b>-autoTeam</b></dt> 
<dd>Automatically assign players to teams when they connect so that there are an equal number of players on all available teams. Players are placed on teams that have the fewest players; otherwise they will be placed on the weakest team. Weakest team is the team with the lowest combined kill ratio.</dd> 
<dt><b>-b</b></dt> 
<dd>When <b>-c</b> is supplied, this option randomly rotates the buildings.</dd> 
<dt><b>-badwords </b><i>badwordfile</i></dt> 
<dd>Specify a file that contains bad words that will be used when either <b>-filterCallsigns</b> or <b>-filterChat</b> is enabled.</dd> 
<dt><b>-ban <i>ip</i>[,<i>ip</i>]...</b></dt> 
<dd>Prohibits connections from the listed IP addresses. Trailing 255 bytes are treated as mask bytes.</dd> 
<dt><b>-banfile </b><i>filename</i></dt> 
<dd>Specifies the name of a file where bzfs will store the banlist. It will load the banlist from this file when it starts (if the file exists), and write the banlist back to the file when someone gets banned or unbanned. If this option isn't given the banlist will not be saved.</dd> 
<dt><b>-c</b></dt> 
<dd>Enables the capture-the-flag style game. By default this allocates one team flag per team. This can be modified see +f team. By default, the free-for-all style is used.</dd> 
<dt><b>-cache </b><i>worldCacheURL</i></dt> 
<dd>Specifies the URL for the world cache file. This is a binary file that clients will attempt to download before getting the world from the bzfs server.</dd> 
<dt><b>-cacheout </b><i>filename</i></dt> 
<dd>Save the currently specified world into a binary cache file and exit.</dd> 
<dt><b>-conf </b><i>configfilename</i></dt> 
<dd>Specifies the name of a configuration file to be used to set all of the bzfs options, rather than setting them on the command line.</dd> 
<dt><b>-cr</b></dt> 
<dd>Enables the capture-the-flag style game with random map. You can optionally specify a building density by providing a number (default is 5). One team flag per team is provided, but more can be added thru +f team. By default, the free-for-all style is used.</dd> 
<dt><b>-d</b></dt> 
<dd>Increase debugging level. If more -d is given, more debugging info is obtained.</dd> 
<dt><b>-density </b><i>num</i></dt> 
<dd>Specify density for buildings, i.e. the higher the integer number, the more buildings you will get. This applies to automatically generated maps only.</dd> 
<dt><b>-disableBots</b></dt> 
<dd>Disallow clients from using the ROGER autopilot or from using robots.</dd> 
<dt><b>+f</b> {<i>good</i> | <i>bad</i> | <i>team</i><i>flag-id</i>}[<i>{count}</i>]</dt> 
<dd>Forces the existence of the given flag. If specified multiple times for the same <i>flag-id</i>, then that many flags will appear. The <i>good</i> argument is equivalent to specifying <b>+f</b> once for each kind of good flag. Same goes for the <i>bad</i> argument. The <i>team</i> argument adds a team flag to each team, assuming that the game style is capture the flag. The optional <i>{count}</i> parameter allows the specification of multiple flags of the same type. Note that the curly braces are required.</dd> 
<dt><b>-f</b> {<i>good</i> | <i>bad</i> | <i>flag-id</i>}</dt> 
<dd>Disallows random flags of the given type. Required flags given by the <b>+f</b> option are still provided. The <i>bad</i> argument is equivalent to specifying <b>-f</b> once for each kind of bad flag. Same goes for <b>good</b>, but you probably do not want to do that. <br/> An example of running a server with 40 to 50 flags except genocide would be &quot;+s 40 -s 50 -f G&quot;. Similarly, &quot;+f good{40} +f bad{10} -f G{40}&quot; would give you exactly 40 good flags except genocide and 10 of each bad flag.</dd> 
<dt><b>-fb</b></dt> 
<dd>Allow flags on box buildings.</dd> 
<dt><b>-filterCallsigns</b></dt> 
<dd>Turn on the filtering of callsigns and mottos. Callsigns and mottos are compared against bad words provided via <b>-badwords</b>.</dd> 
<dt><b>-filterChat</b></dt> 
<dd>Turn on the filtering of chat messages. Messages that contain words listed via a <b>-badwords</b> file are replaced with !@#$%^&amp;* characters.</dd> 
<dt><b>-filterSimple</b></dt> 
<dd>By default, all filtering is aggressive, matching much more than what is strictly listed in a <b>-badwords</b> file for convenience. Providing this option will make the <b>-filterCallsigns</b> and <b>-filterChat</b> comparisons exact match only.</dd> 
<dt><b>-g</b></dt> 
<dd>Quit after serving one game.</dd> 
<dt><b>-gndtex </b><i>texture-name</i></dt> 
<dd>Specify the name of the ground texture.</dd> 
<dt><b>-groupdb </b><i>file</i></dt> 
<dd>Load groups from file</dd> 
<dt><b>-h</b></dt> 
<dd>Buildings are given random heights.</dd> 
<dt><b>-handicap</b></dt> 
<dd>Players are given a handicap advantage based on their ability in relation to the other players. Handicapped players will have faster tanks and shots. The handicap is determined by the player's score in relation to other players.</dd> 
<dt><b>-help</b></dt> 
<dd>Shows a help page and lists all the valid flag id's.</dd> 
<dt><b>-helpmsg </b><i>file</i> <i>name</i></dt> 
<dd>Provide a message accessible by /help <i>name</i>, which sends no more than the first 50 lines of <i>file</i> to the player.</dd> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Server will listen for and respond to ``pings'' (sent via broadcast) on the given interface. Clients use this to find active servers on the network. This is the TCP/UDP/IP address the server will listen on.</dd> 
<dt><b>-j</b></dt> 
<dd>Allows jumping.</dd> 
<dt><b>-jitterdrop </b><i>warn-count</i></dt> 
<dd>Kicks players after <i>warn-count</i> jitter warnings.</dd> 
<dt><b>-jitterwarn </b><i>milliseconds</i></dt> 
<dd>Send warnings to players that jitter more than <i>milliseconds</i>.</dd> 
<dt><b>-lagannounce </b><i>milliseconds</i></dt> 
<dd>Announce players that lag more than <i>milliseconds</i> in public.</dd> 
<dt><b>-lagdrop </b><i>warn-count</i></dt> 
<dd>Kicks players after <i>warn-count</i> lag warnings.</dd> 
<dt><b>-lagwarn </b><i>milliseconds</i></dt> 
<dd>Send warnings to players that lag more than <i>milliseconds</i>.</dd> 
<dt><b>-loadplugin </b><i>name</i>[<i>,options</i>]</dt> 
<dd>Load the specified plugin. <i>name</i> can either be the name of the plugin, or a path to its library file. Optionally, you can provide any options the plugin requires.</dd> 
<dt><b>-masterBanURL </b><i>URL</i></dt> 
<dd>Specify alternate URLs for the master ban file to be pulled from. This argument may be provided multiple times.</dd> 
<dt><b>-maxidle </b><i>seconds</i></dt> 
<dd>Kick players that did not play longer than <i>seconds</i>. Pausing players are not kicked. If a player uttered a word recently, he will be kicked after thrice the given time.</dd> 
<dt><b>-mp</b> {<i>count</i> | [<i>rogue</i>]<b>,</b>[<i>red</i>]<b>,</b>[<i>green</i>]<b>,</b>[<i>blue</i>]<b>,</b>[<i>purple</i>]<b>,</b>[<i>observer</i>]}</dt> 
<dd>Sets the maximum number of players, total or per team. A single value sets the total number of players allowed. Five comma separated values set the maximum for each team. If a count is left blank then no limit is set for that team, except for the limit on the total number of players. Both forms may be provided. For rabbit chase, the &quot;rogue&quot; value sets the total number of non-observer player, and all other values must be zero.</dd> 
<dt><b>-mps </b><i>max-score</i></dt> 
<dd>Sets a maximum score for individual players. The first player to reach this score is declared the winner and the game is over.</dd> 
<dt><b>-ms </b><i>shots</i></dt> 
<dd>Allows up to <i>shots</i> simultaneous shots for each player. This is 1 by default.</dd> 
<dt><b>-mts </b><i>max-score</i></dt> 
<dd>Sets a maximum score for teams. The first team to reach this score is declared the winner and the game is over.</dd> 
<dt><b>-noMasterBanlist</b></dt> 
<dd>Server will not attempt to load the master ban list from the internet.</dd> 
<dt><b>-noradar</b></dt> 
<dd>Disable the use of the radar.</dd> 
<dt><b>-noTeamKills</b></dt> 
<dd>Players on the same team are immune to each other's shots. Rogue is excepted.</dd> 
<dt><b>-offa</b></dt> 
<dd>Enables the Open-Free-for-All style game. This is a teamless mode, similar to the classic deathmatch in other games.</dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>Listen for game connections on <i>port</i> instead of the default port. Use <b>-help</b> to print the default port, or use <b>-d</b> debug printing.</dd> 
<dt><b>-packetlossdrop </b><i>warn-count</i></dt> 
<dd>Kicks players after <i>warn-count</i> packetloss warnings.</dd> 
<dt><b>-packetlosswarn </b><i>percent</i></dt> 
<dd>Send warnings to players that have more more than <i>percent</i> loss.</dd> 
<dt><b>-passwd </b><i>password</i></dt> 
<dd>Specify a server administrator password for use in remote administration such as /kick, /ban, /mute, etc. messages.</dd> 
<dt><b>-pidfile </b><i>filename</i></dt> 
<dd>Specify a file where the server will write its process ID so it may be used for remote administration.</dd> 
<dt><b>-poll </b><i>variable=value</i></dt> 
<dd>Configure several aspects of the in-game polling system</dd>
</dl> <dl> 
<dt><b>banTime</b></dt> 
<dd>default number of minutes player should be banned (unspecified, the default is 300)</dd> 
<dt><b>vetoTime</b></dt> 
<dd>max seconds authorized user has to abort poll (default is 20)</dd> 
<dt><b>votePercentage</b></dt> 
<dd>percentage of players required to affirm a poll (unspecified, the default is 50.1%)</dd> 
<dt><b>voteRepeatTime</b></dt> 
<dd>minimum seconds required before a player may request another vote (default is 300)</dd> 
<dt><b>votesRequired</b></dt> 
<dd>minimum number of additional votes required to make a vote valid (default is 2)</dd> 
<dt><b>voteTime</b></dt> 
<dd>maximum amount of time player has to vote, in seconds (default is 60)</dd>
</dl> <dl> 
<dt><b>-printscore</b></dt> 
<dd>Write score to stdout whenever it changes</dd> 
<dt><b>-publictitle </b><i>description</i></dt> 
<dd>Advertise this server on the internet with the given <i>description</i>. By default, a server will respond to broadcast queries, allowing clients to find servers running on the standard port on the local subnet. The <b>-publictitle</b> option causes the server to register itself with a list server, which clients can query to get a list of <b>bzfs</b> servers.</dd> 
<dt><b>-publicaddr </b><i>address</i>[:<i>port</i>]</dt> 
<dd>Advertise this server with the given <i>address</i> and <i>port</i>. Normally a server advertises itself at the local address and port. Some servers are not accessible from the internet at this address (for example servers behind a firewall using Network Address Translation). Use this option to specify the address and/or port that internet users should use to access this server.</dd> 
<dt><b>-publiclist </b><i>url</i></dt> 
<dd>Advertise this server on the list servers listed at <i>url</i>. Only has an effect when used with <b>-publictitle</b> and/or <b>-publicaddr</b>. A built-in url is used by default. The <b>BZFlag</b> clients use the same built-in url so, by default, clients will see public servers automatically. This argument may be provided multiple times to publicize a server to multiple list servers.</dd> 
<dt><b>-publickey </b><i>key</i></dt> 
<dd>Advertise this server on the list server(s) using the specified key. Only has an effect when used with <b>-publictitle</b> and/or <b>-publicaddr</b>.</dd> 
<dt><b>-q</b></dt> 
<dd>If specified, the server will not listen for nor respond to ``pings''. <b>BZFlag</b> sends out these pings to give the user a list of available servers. This effectively makes the server private, especially if the <b>-p</b> option is also used.</dd> 
<dt><b>+r</b></dt> 
<dd>Makes most shots ricochet. Super bullets, shock waves, and guided missiles do not.</dd> 
<dt><b>-rabbit</b> [<i>score</i> | <i>killer</i> | <i>random</i>]</dt> 
<dd>Enables the rabbit-chase style game. By default, the free-for-all style is used. You must specify the algorithm used to pick a new rabbit when the old one dies. The <i>score</i> algorithm uses a modified wins/(wins+losses) score and picks the top scoring player to be the new rabbit. The <i>killer</i> algorithm specifies a reverse tag game where whomever kills the rabbit becomes the new rabbit. The <i>random</i> algorithm randomly picks a new rabbit without regard to score. (The <i>score</i> algorithm is the original behavior.)</dd> 
<dt><b>-recbuf <i>size</i></b></dt> 
<dd>Start with the recording buffer active, with the specified size (in megabytes).</dd> 
<dt><b>-recbufonly</b></dt> 
<dd>Disable recording straight to files</dd> 
<dt><b>-recdir <i>directory</i></b></dt> 
<dd>Specify the directory for record and replay files.</dd> 
<dt><b>-replay</b></dt> 
<dd>Start the server in replay mode.</dd> 
<dt><b>-reportfile <i>filename</i></b></dt> 
<dd>Write messages to the server admin written using the <b>/report</b> command to this file. If neither <b>-reportfile</b> or <b>-reportpipe</b> is used the <b>/report</b> command will be disabled.</dd> 
<dt><b>-reportpipe <i>command</i></b></dt> 
<dd>Pipe messages to the server admin written using the <b>/report</b> command to this program or shell command. See <b>-reportfile</b>.</dd> 
<dt><b>+s </b><i>num-flags</i></dt> 
<dd>The server will have an extra <i>num-flags</i> random super flags available at all times. The <b>-f</b> option can be used to restrict which types of flags will be added. Required flags given by the <b>+f</b> option are not included in the <i>num-flags</i> total.</dd> 
<dt><b>-s </b><i>num-flags</i></dt> 
<dd>The server will have up to <i>num-flags</i> random super flags available at any time. The <b>-f</b> option can be used to restrict which types of flags will be added. Required flags given by the <b>+f</b> option are not included in the <i>num-flags</i> total.</dd> 
<dt><b>-sa</b></dt> 
<dd>Antidote flags are provided for players with bad flags.</dd> 
<dt><b>-sb</b></dt> 
<dd>Allow spawns on box buildings.</dd> 
<dt><b>-set <i>name value</i></b></dt> 
<dd>Set BZDB variable <i>name</i> to <i>value</i>.</dd> 
<dt><b>-setforced <i>name value</i></b></dt> 
<dd>Set BZDB variable <i>name</i> to <i>value</i>, even if the variable does not exist.</dd> 
<dt><b>-sl </b><i>id num</i></dt> 
<dd>Restrict flag <i>id</i> to <i>num</i> shots.</dd> 
<dt><b>-spamtime </b><i>time</i></dt> 
<dd>Minimum time between player chat messages that are alike.</dd> 
<dt><b>-spamwarn </b><i>warnLimit</i></dt> 
<dd>Number of warnings a player/spammer gets, who violates -spamtime.</dd> 
<dt><b>-speedtol </b><i>factor</i></dt> 
<dd>Override the default speed auto kick factor. The factor should not be less then 1.0. The factor is a multiplier.</dd> 
<dt><b>-srvmsg </b><i>message</i></dt> 
<dd>Define a server welcome message. This option can be used multiple times to define a multiline message.</dd> 
<dt><b>-st </b><i>time</i></dt> 
<dd>Bad flags are automatically dropped after <i>time</i> seconds.</dd> 
<dt><b>-sw </b><i>count</i></dt> 
<dd>Bad flags are automatically dropped after <i>count</i> wins. Capturing a team flag does not count as a win.</dd> 
<dt><b>-synclocation</b></dt> 
<dd>Forces all clients to use the same location (longitude and latitude).</dd> 
<dt><b>-synctime</b></dt> 
<dd>Forces all clients to use the same time of day. The current time is determined by the server's clock. This disables the + and - keys on the clients.</dd> 
<dt><b>-t</b></dt> 
<dd>Adds teleporters to the game.</dd> 
<dt><b>-tftimeout </b><i>time-limit</i></dt> 
<dd>If the last player in a team leaves while someone else is carrying the team flag, the team flag will not reset until it is captured, or until the player drops it and it is left alone for some time. This option specifies the number of seconds that the flag should be left alone before it is reset. The default value is 30.</dd> 
<dt><b>-time </b>{<i>time-limit</i> | <i>ending-time</i>}</dt> 
<dd>Sets a time limit on the game to <i>time-limit</i> or <i>ending-time</i>. The game will be stopped <i>time-limit</i> seconds after the first player connects, or at <i>ending-time</i>, whichever is given. The <i>ending-time</i> should be given in hh:mm:ss format, but does not need minute and second arguments. If only hour is given, it must end in ':'. Each unspecified argument is set to 0.</dd> 
<dt><b>-timemanual</b></dt> 
<dd>When using <b>-time</b>, the countdown will start when the first player joins. With <b>-timemanual</b>, the countdown has to be started manually using the <i>/countdown</i> command. This is useful for matches.</dd> 
<dt><b>-tk</b></dt> 
<dd>Changes the default behavior where a player dies when he kills a teammate. When using this option, he will just get a -1 score penalty for the kill but not be killed in game.</dd> 
<dt><b>-tkannounce</b></dt> 
<dd>Announce teamkills to the admin channel.</dd> 
<dt><b>-tkkr </b><i>percent</i></dt> 
<dd>Kicks players whose team killing to normal kill ratio is greater than <i>percent</i> [1-100]. A start up grace period is given to players.</dd> 
<dt><b>-ts </b>[<i>micros</i>]</dt> 
<dd>Include timestamp information in DEBUG output — useful for logging. If <i>micros</i> is specified, microseconds will be added to the timestamp.</dd> 
<dt><b>-UPnP</b></dt> 
<dd>If enabled during build, bzfs try to communicate with the Gateway to set Port Forwarding and to supply information not specified with -i (local interface) and -publicaddr</dd> 
<dt><b>-userdb </b><i>file</i></dt> 
<dd>Load group associations from file</dd> 
<dt><b>-vars </b><i>file</i></dt> 
<dd>Loads values for game configurable variables from <i>file</i>. Entries are one per line in the form: <b>set variable value</b>. For a list of variables that are configurable, in the BZFlag client, send a message with <i>/set</i> as the text.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the version number of the executable.</dd> 
<dt><b>-world </b><i>world-file</i></dt> 
<dd>Reads a specific BZFlag <b>.bzw</b> world layout file for the game map.</dd> 
<dt><b>-worldsize </b><i>world-size</i></dt> 
<dd>Changes the size for random maps</dd>
</dl><h3>Notes</h3>
<p>The server uses nearly zero CPU time when nobody is playing, and even during a game the server uses very little CPU, so it's not a burden on the system to leave one running and it won't interfere with a player using the same system (except on Windows 95, which <i>really</i> sucks at multitasking). The server will continue to run until terminated. If a game is in progress when the server goes down, all players will be kicked off and the game will be aborted without warning. The server resets itself when all players have quit. All players must quit to reset the server when a game is over (because of a score or time limit).</p>
<p>The following game styles are recommended starting points.</p> <dl> 
<dt><b>-c</b> [<b>-b</b>]</dt> 
<dd>Basic capture-the-flag game. It teaches teamwork and dogfighting skills.</dd> 
<dt><b>-s -t</b></dt> 
<dd>Free-for-all with superflags and teleporters. Teaches players how to use superflags and teleporters for maximum effect. You may want to allow players to drop bad flags with any of -sa, -st, and -sw.</dd>
</dl> <p>Notice that the maximum number of shots for these styles is one. Having low shot counts can greatly increase general playability and learning speed. However, this is not always true of every game style or game world, and a skilled player will learn to deal with a variety of shot counts. Single shot games have additional disadvantage in WAN games where lag/jitter can cause unfair advantage. Single shot, non-Jump games will teach valuable lessons in dodging, however, and are excellent starting points for the beginner.</p> <h3>Networking</h3>
<p>Communication between the server and clients (i.e. between <b>bzfs</b> and <b>bzflag</b>) during a game is via TCP and UDP. Use the <b>-help</b> option to get the server's default port. If there's a firewall between the server and client, the firewall must accept connections from the client to this port and forward them to the server.</p>
<p>Clients can search for servers by sending broadcast UDP packets. But they must be on the same local area network for this to work. Clients can also find servers advertised using <i>-publictitle</i> by querying list servers.</p>
<p>Game information is relayed through the server. Some communication between clients, such as position and orientation information, is normally sent via UDP packets. Other data, like flag grab and kill messages, are sent to the server via TCP. The server then turns around and broadcasts these packets to all players. Since being in a game implies connection to the server, all players are guaranteed to get all messages sent via TCP. But the UDP packets may be discarded. If other players can see your tank in the game but it never appears to move and shots go through it, chances are high that your UDP connection is not working.</p> <h3>Worlds</h3>
<p>BZFlag worlds come in two varieties, randomly generated ones, and human designed ones. By default, bzfs uses randomly generated world unless you specify the -world command line or configuration file option. The world file specified by the -world option is a text based file that contains a list of world objects. This file can be created using programs found on github, or can be hand edited. See the <a href="/docs/linux/man/5-bzw/">bzw</a>(5) manual page for more details.</p>

 <h2>GENERAL SERVER COMMANDS</h2>
<dl> 
<dt><b>/clientquery [<i>callsign</i>]</b></dt> 
<dd>Retrieve client version info from all users, or just CALLSIGN if given. Example: <pre>/clientquery MrApathyCream
MrApathyCream: Version: BZFlag 1.11.6-20040729-gnu-linux-SDL
    </pre> </dd> 
<dt><b>/date, /time</b></dt> 
<dd> <pre>Responds with the current server local time. /date and /time are exactly the same. Example:
Tuesday September 08 06:45:54 2004
    </pre> </dd> 
<dt><b>/flaghistory</b></dt> 
<dd> <pre>Lists what flags players have grabbed in the past. Example:
MrApathyCream: (&lt;-) (-&gt;) (O) (CB) (M) (B) (JM) (WA)
Gerbol: (L) (GM) (L) (GM) (CL) (ST) (GM) (L)
captain_macgyver: (SB) (SW)
    </pre> </dd> 
<dt><b>/idlestats</b></dt> 
<dd> <pre>Displays the idle time in seconds for each player. A player is idle when
he is dead and has not respawned yet. Example:
MrApathyCream: 0s
Gerbol: 80s
captain_macgyver: 13s
    </pre> </dd> 
<dt><b>/lagstats</b></dt> 
<dd> <pre>Lists network delays, jitter and number of lost resp. out of order packets by player. Example:
MrApathyCream 335 +- 10ms
Gerbol 210 +- 3ms
captain_macgyver 155 +- 0ms  12% lost/ooo
    </pre> </dd> 
<dt><b>/me <i>action</i></b></dt> 
<dd> <pre>This command displays an &quot;action&quot; that is conveyed to another player.  It allows
for a little more expressivity in the game.  For example: &quot;/me is hunting wabbits&quot;
turns into a message like &quot;TimRiker is hunting wabbits&quot; that gets displayed
differently to other players.
    </pre> </dd> 
<dt><b>/msg <i>&quot;callsign&quot;</i> <i>message</i></b></dt> 
<dd> <pre>This command allows a player to send a message to another player.  Similar to using
the &quot;,&quot; and &quot;.&quot; message keys in the game and then selecting your recipient, this
will send some message to particular player.  The quotes are optional.
    </pre> </dd> 
<dt><b>/part [<i>message</i>]</b></dt> 
<dd> <pre>Leave the server with a goodbye message (similar to IRC's /part)
/part Gotta go! bye everyone!
    </pre> </dd> 
<dt><b>/password <i>password</i></b></dt> 
<dd> <pre>Attempt to gain administrator status Example:
/password supersecretpassword
You are now an administrator!
    </pre> </dd> 
<dt><b>/poll &#123;&#123;<i>ban</i> | <i>kick</i>} <i>callsign</i> | vote {<i>yes</i> | <i>no</i>} | veto}</b></dt> 
<dd> <pre>Interact and make requests of the bzflag voting system via the /poll command.
The ban and kick subcommands request a vote to respectively ban or kick some
player.  The playername is expected as the next argument.  The vote and veto
commands behave identical to the /vote and /veto command counterparts,
expecting the same arguments in following.  By default, you must be registered
to request or vote on a poll, and an admin to veto.
    </pre> </dd> 
<dt><b>/quit [<i>message</i>]</b></dt> 
<dd> <pre>Quit the game with a goodbye message (similar to IRC's /quit)
/quit Gotta go! bye everyone!
    </pre> </dd> 
<dt><b>/report <i>message</i></b></dt> 
<dd> <pre>Write a message to the server administrator. Example:
/report I like this map!
    </pre> </dd> 
<dt><b>/uptime</b></dt> 
<dd> <pre>Prints server's current running time in days, hours, mins and secs.
    </pre> </dd> 
<dt><b>/vote {<i>yes</i> | <i>no</i>}</b></dt> 
<dd> <pre>If there is a poll active, this command will place a vote in favor or in
opposition to the poll.  Multiple languages are supported as a vote argument
in addition to &quot;yes&quot; and &quot;no&quot;.  By default, you must be registered to vote on
a poll.
    </pre> </dd>
</dl> <h2>SERVER ADMINISTRATIVE COMMANDS</h2>
<dl> 
<dt><b>/ban {<i>ip</i> | <i>ipList</i> | <i>#slot</i> | <i>&quot;Player Name&quot;</i> | <i>playerName</i>} <i>duration</i> <i>reason</i></b></dt> 
<dd> <p>Ban players using the specified IPs for certain length of time from using this server. &lt;duration&gt; can be: <br/> 'short' or 'default' for the default ban time <br/> 'forever' or 'max' for infinite bans <br/> a time in the format &lt;weeks&gt;W&lt;days&gt;D&lt;hours&gt;H&lt;minutes&gt;M <br/> just a number of minutes</p> <p>Examples:</p> <pre>/ban 35.23.43.66 2 cheating
bans player with specific ip for 2 minutes
/ban 35.23.*.*,47.23.17.* 0 Cheaters
bans all ips in this range forever
/ban 36.37.2.8 2h30m &quot;ShootMe&quot; was abusing players
bans specific ip for 2.5 hours with given reason
/ban #5 60m Rejoining
bans player using slot 5 for 60 minutes with given reason
/ban &quot;Tanker&quot; max cheating
bans the player Tanker forever because cheating
Note: Slots numbers are only displayed in admins clients.
Duration and reason are required.
    </pre> </dd> 
<dt><b>/banlist</b></dt> 
<dd> <pre>List all of the IPs currently banned from this server. Example:
/banlist
IP Ban List
------------
35.23.43.66 (2 minutes) banned by Tankmaster
    reason: Cheaters
47.23.17.* banned by Tankslave
    </pre> </dd> 
<dt><b>/checkip <i>ip</i></b></dt> 
<dd> <pre>Check whether the IP is banned and print the corresponding rule. This does not
cover hostbans. Example:
/checkip 35.23.43.66
35.23.43.66 is banned:
35.23.43.66 banned by Tankmaster
    reason: Cheaters
    </pre> </dd> 
<dt><b>/countdown [<i>seconds</i>]</b></dt> 
<dd> <pre>Starts the countdown sequence for a timed game.  The countdown
sequence length can optionally be specified in seconds.  Examples:
/countdown
/countdown 3
    </pre> </dd> 
<dt><b>/flag reset {<i>all</i>|<i>unused</i>|<i>team</i>|<i>FlagId</i>}</b></dt> 
<dd> <pre>Repositions flags. If <i>unused</i> is specified, flags carried
by tanks are not affected. Using the <i>team</i> option only
resets team flags, whereas specifying a flag id (such as GM) only
repositions flags of this type. If <i>noteam</i> is specified,
team flags will not be reset. Examples:
/flag reset unused noteam
/flag reset G
    </pre> </dd> 
<dt><b>/flag show</b></dt> 
<dd> <pre>Shows all flags with information. Example:
0: p:-1 r:1 g:1 1:V s:1 p:159.1x43.2x0.0
1: p:2 r:1 g:1 1:SW s:1 p:209.1x143.2x10.0
2: p:-1 r:1 g:3 1:L s:1 p:-29.1x301.2x0.0
    </pre> </dd> 
<dt><b>/flag up</b></dt> 
<dd> <pre>Removes all flags from the game
    </pre> </dd> 
<dt><b>/gameover</b></dt> 
<dd> <pre>Ends the current game
    </pre> </dd> 
<dt><b>/handicap</b></dt> 
<dd> <pre>Shows the handicap boost percentage for every player
    </pre> </dd> 
<dt><b>/hostban <i>hostpattern</i> <i>duration</i> <i>reason</i></b></dt> 
<dd> <pre>Ban players using the specified hostnames for a certain length of time from using this server.
Example:
/hostban *.foo.com 2 cheating
bans all players from foo.com for 2 minutes
    </pre> </dd> 
<dt><b>/hostbanlist</b></dt> 
<dd> <pre>List all of the host patterns currently banned from this server.
    </pre> </dd> 
<dt><b>/jitterwarn [<i>time</i>]</b></dt> 
<dd> <pre>Change the maximum allowed jitter time. Example:
/jitterwarn 50
    </pre> </dd> 
<dt><b>/jitterdrop [<i>count</i>]</b></dt> 
<dd> <pre>Change the number of jitter warnings given before a player is kicked. Example:
/jitterdrop 3
    </pre> </dd> 
<dt><b>/kick {<i>&quot;Player Name&quot;</i> | <i>playerName</i> | <i>#slot</i>} <i>reason</i></b></dt> 
<dd> <pre>Kick a player off the server. Example:
/kick Gerbol
You were kicked off the server by MrApathyCream
/kick #1 Team killing
Kick the player using slot 1 because Team Killing
Note: Slots numbers are only displayed in admins clients.
A reason is required
    </pre> </dd> 
<dt><b>/kill {<i>&quot;Player Name&quot;</i> | <i>playerName</i> | <i>#slot</i>} [<i>reason</i>]</b></dt> 
<dd> <pre>Kill a player just like when shooting. Example:
/kill Gerbol
kill the player named Gerbol
/kill #4 teamkilling
Kill the player using slot 4 because teamkilling
    </pre> </dd> 
<dt><b>/lagwarn [<i>time</i>]</b></dt> 
<dd> <pre>Change the maximum allowed lag time. Example:
/lagwarn 300
    </pre> </dd> 
<dt><b>/lagdrop [<i>count</i>]</b></dt> 
<dd> <pre>Change the number of lag warnings given before a player is kicked. Example:
/lagdrop 3
    </pre> </dd> 
<dt><b>/modcount [<i>seconds</i>]</b></dt> 
<dd> <pre>Change the time on the clock by the specified number of seconds. Example:
/modcount +320
    </pre> </dd> 
<dt><b>/mute {<i>#slot</i> | <i>callsign</i>}</b></dt> 
<dd> <pre>Allows a server admin to remove the ability for a player to communicate with
other players. Once muted the player may only talk to admins on the server.
This command removes the TALK permission that is enabled by default for all
players. (disabling TALK by default would let you run a &quot;silent&quot; server)
    </pre> </dd> 
<dt><b>/packetlosswarn [<i>time</i>]</b></dt> 
<dd> <pre>Change the maximum allowed packetloss. Example:
/packetloss 1
    </pre> </dd> 
<dt><b>/packetlossdrop [<i>count</i>]</b></dt> 
<dd> <pre>Change the number of packetloss warnings given before a player is kicked. Example:
/packetloss 3
    </pre> </dd> 
<dt><b>/playerlist</b></dt> 
<dd> <pre>List player names and IP addresses. Example:
/playerlist
[0]MrApathyCream: 35.23.65.44:4808 udp id
[1]Gerbol: 130.123.1.55:4909 udp id
[2]captain_macgyver: 15.32.122.51:3201 udp id
    </pre> </dd> 
<dt><b>/record file <i>filename</i></b></dt> 
<dd> <pre>Start recording directly to a file
    </pre> </dd> 
<dt><b>/record list</b></dt> 
<dd> <pre>List all files in the recordings directory
    </pre> </dd> 
<dt><b>/record rate <i>seconds</i></b></dt> 
<dd> <pre>Set the time between game state updates stored in the recording. This will affect
the granularity of the 'skips' you can do while replaying a file. It will also
make the recording files bigger if it is set to a faster update rate.
    </pre> </dd> 
<dt><b>/record save <i>filename</i> [<i>seconds</i>]</b></dt> 
<dd> <pre>Save the recording buffer into a file. If seconds is specified, then only save
that many previous seconds into the file.
    </pre> </dd> 
<dt><b>/record size <i>megabytes</i></b></dt> 
<dd> <pre>Set the size of the recording memory buffer
    </pre> </dd> 
<dt><b>/record start</b></dt> 
<dd> <pre>Start recording into the memory buffer
    </pre> </dd> 
<dt><b>/record stats</b></dt> 
<dd> <pre>Display the statistics for the current recording (file or buffered)
    </pre> </dd> 
<dt><b>/record stop</b></dt> 
<dd> <pre>Stop recording into the memory buffer
    </pre> </dd> 
<dt><b>/replay list</b></dt> 
<dd> <pre>List all files in the recordings directory
    </pre> </dd> 
<dt><b>/replay load {<i>filename</i> | <i>#index</i>}</b></dt> 
<dd> <pre>Load the specified recording file by name, or by index
(same indices as produced by the 'replay list' command)
    </pre> </dd> 
<dt><b>/replay loop</b></dt> 
<dd> <pre>Start looping the recording. This will oftentimes require that all players connected
to the server rejoin  (to reload the map, etc...)
    </pre> </dd> 
<dt><b>/replay play</b></dt> 
<dd> <pre>Start playing the recording. This will oftentimes require that all players connected
to the server rejoin  (to reload the map, etc...)
    </pre> </dd> 
<dt><b>/replay skip [{<i>+</i> | <i>-</i>} <i>seconds</i>]</b></dt> 
<dd> <pre>If seconds is specified, then skip that amount of time in the recording.
Otherwise, skip forwards until there is activity.
    </pre> </dd> 
<dt><b>/replay stats</b></dt> 
<dd> <pre>Show the current replay status (filename, position, etc...)
    </pre> </dd> 
<dt><b>/say <i>message</i></b></dt> 
<dd> <pre>Generate a public message sent by the server. Example:
/say This is a servermessage
    </pre> </dd> 
<dt><b>/sendhelp {<i>&quot;Player name&quot;</i> | <i>playerName</i> | <i>#slot</i>} <i>help page</i></b></dt> 
<dd> <pre>Send the specified help page to a user
/sendhelp register &quot;Foo&quot;
Send the the help page 'register' to the player Foo
    </pre> </dd> 
<dt><b>/shutdownserver</b></dt> 
<dd> <pre>Stop serving BZFlag on this server
    </pre> </dd> 
<dt><b>/superkill</b></dt> 
<dd> <pre>Kick all players off the server
    </pre> </dd> 
<dt><b>/unmute {<i>#slot</i> | <i>callsign</i>}</b></dt> 
<dd> <pre>Allows a server admin to restore the TALK permission to a previously muted
player.
    </pre> </dd> 
<dt><b>/veto</b></dt> 
<dd> <pre>If there is a poll active, this will cancel the poll.  By default, you must be
an admin to veto a poll.
    </pre> </dd> 
<dt><b>/viewreports</b></dt> 
<dd> <pre>View the server's report file.
    </pre> </dd>
</dl> <h2>USER MANAGEMENT</h2>
<p>Generally, you start with empty files for the user and password databases. These are maintained by the server, and modifiable through server commands. Users in turn belong to groups. Groups are generally customized to perhaps allow administrative control to trusted users.</p>
<p>There are both local and global groups, i.e. groups that are available across the entire BZFlag network. In setting up a server, you may want to specify global groups that will allow already well known and trusted users to police your server and help maintain control against cheaters and abuse.</p>
<p>The server will automatically create three groups: EVERYONE, VERIFIED, and LOCAL.ADMIN. EVERYONE has ACTIONMESSAGE, ADMINMESSAGESEND, CLIENTQUERY, DATE, FLAGHISTORY, IDLESTATS, LAGSTATS, PRIVATEMESSAGE, SHOWMOTTO, SPAWN and TALK by default. VERIFIED has LISTPLUGINS, POLL, POLLKICK, POLLBAN, POLLKICK, POLLSET, POLLFLAGRESET, REPORT and VOTE. The LOCAL.ADMIN group has almost every permission possible (similar to granting admin powers via /password).</p>
<p>Once the server is running, users can register their callsigns and admins can set their group memberships. Users can use any command that their permissions allow. Every user, registered or not, is part of the EVERYONE group. When a user identifies, they become part of the VERIFIED group.</p>
<p>In addition, there are global groups available that persist network-wide. Users that register their callsigns on the BZFlag website at https://forums.bzflag.org/ have the ability to globally authenticate by providing a password from within the client. When they authenticate, bzfs will ask the list server if they belong to any of the groups listed in your group database file that are not prefixed with &quot;LOCAL.&quot;. If they are a member of a group in question, then they are granted the permissions you specify for that group.</p>
<p>A group database file is set up to contain the specific local and global groups you care to have on your server in addition to default groups and exactly which permissions are granted by each. These files are laid out with one line per group, using the following format:</p>
<p>GROUP_NAME: [*Group] [ +| -| !]perm1 [ +| -| !]perm2 ... permN</p>

<p>*Group: inherit permissions from existing group &quot;Group&quot;</p>
<p>+perm: add perm to this group</p>
<p>-perm: remove perm from this group</p>
<p>!perm: forbid perm for this group. makes perm inaccessible whether it's granted from another group or not</p>
<p>If no operator is given with a permission it is handled like +perm. A group line for a previously existing group adds to already granted permissions. That way you can spread a group's definition over several lines:</p>
<p>GROUP_NAME: +perm1 +perm2 <br/> GROUP_NAME: +perm3 +perm4 -perm5</p>
<p>Group names cannot have spaces, quotes, or other special characters in them. This would be a sample line defining a &quot;cop&quot; group:</p>
<p>COPS: +KICK +SHORTBAN +BANLIST</p>
<p>Now a group USERADMIN with all permissions granted to COPS plus some additional could look like this:</p>
<p>USERADMIN: *COPS +BAN +UNBAN</p>
<p>Probably you want to define customized permissions for the default group &quot;VERIFIED&quot; instead of those automatically assigned by the server:</p>
<p>VERIFIED: -ALL +perm1 +perm2 ...</p>
<p>Or you want to disable the /poll command entirely?</p>
<p>EVERYONE: !POLL</p>
<p>To distinguish between a group that is local and one that is global, use the &quot;LOCAL.&quot; prefix as part of the group name, e.g.:</p>
<p>LOCAL.OPERATOR: BANLIST</p>

<p>The available permissions are as follows:</p>

<p>ACTIONMESSAGE	/me <br/> ADMINMESSAGERECEIVE	player receives messages sent to admin channel <br/> ADMINMESSAGESEND	player may send messages on the admin channel <br/> ALL	<b>all</b> permissions available <br/> ANTIBAN	player is immune to /ban <br/> ANTIKICK	player is immune to /kick <br/> ANTIKILL	player is immune to /kill <br/> ANTIPOLL	player is immune to /poll <br/> ANTIPOLLBAN	player is immune to /poll ban <br/> ANTIPOLLKICK	player is immune to /poll kick <br/> ANTIPOLLKILL	player is immune to /poll kill <br/> BAN	/ban /hostban <br/> BANLIST	/banlist /hostbanlist <br/> CLIENTQUERY	/clientquery <br/> COUNTDOWN	/countdown <br/> ENDGAME	/gameover <br/> FLAGHISTORY	/flaghistory <br/> FLAGMASTER	/flag <br/> FLAGMOD	/flag reset /flag show /flag history <br/> HIDEADMIN	player doesn't show the @ sign <br/> IDLESTATS	/idlestats <br/> INFO	not implemented <br/> JITTERWARN	/jitterwarn /jitterdrop <br/> KICK	/kick <br/> LAGSTATS	/lagstats <br/> LAGWARN	/lagwarn /lagdrop <br/> LISTPERMS	not implemented <br/> LISTPLUGINS	/listplugins <br/> MASTERBAN	/masterban <br/> MODCOUNT	/modcount <br/> MUTE	/mute <br/> PACKETLOSSWARN	/packetlosswarn /packetlossdrop <br/> PLAYERLIST	/playerlist <br/> PLUGINS	/listplugins /loadplugin /unloadplugin <br/> POLL	/poll <br/> POLLBAN	/poll ban <br/> POLLFLAGRESET	/poll flagreset <br/> POLLKICK	/poll kick <br/> POLLSET	/poll set <br/> PRIVATEMESSAGE	/msg <br/> RECORD	/record <br/> REJOIN	allows instant rejoin, regardless of _rejoinTime <br/> REMOVEPERMS	/removegroup <br/> REPLAY	/replay <br/> REPORT	/report <br/> REQUIREIDENTIFY	user must use global registration <br/> SAY	/say <br/> SENDHELP	/sendhelp <br/> SETALL	use of all set/remove commands <br/> SETPERMS	/setgroup <br/> SETPASSWORD	not implemented <br/> SETVAR	/set /reset <br/> SHORTBAN	/ban (with a limited duration) <br/> SHOWADMIN	player shows an @ regardless of having 'shortban' perm <br/> SHOWMOTTO	player is allowed to display their motto on the scoreboard <br/> SHOWOTHERS	/showgroup /showperms (on others) <br/> SHUTDOWNSERVER	/shutdownserver <br/> SPAWN	join game as a player. observers don't need this flag. <br/> SUPERKILL	/superkill <br/> TALK	allows all players to send messages <br/> UNBAN	/unban /hostunban <br/> UNMUTE	/unmute <br/> VETO	/veto <br/> VOTE	/vote</p>

<dl> 
<dt><b>/grouplist</b></dt> 
<dd>Lists the available user groups  </dd> 
<dt><b>/groupperms</b></dt> 
<dd>Lists the permissions for each group  </dd> 
<dt><b>/masterban {<i>flush</i> | <i>reload</i>}</b></dt> 
<dd>Forces the server to flush any bans from the master server. If reload is specified instead of flush, also reloads bans from the the internet. Local bans are unaffected. This command requires the UNBAN permission.  </dd> 
<dt><b>/reload</b></dt> 
<dd>Reloads the user, group, and password files (for synchronization between multiple servers on the same machine)  </dd> 
<dt><b>/removegroup <i>callsign</i> <i>group</i></b></dt> 
<dd>Remove a user from a group  </dd> 
<dt><b>/setgroup <i>callsign</i> <i>group</i></b></dt> 
<dd>Add a user to a group  </dd> 
<dt><b>/showgroup <i>callsign</i></b></dt> 
<dd>Lists the groups that a registered user is a member of   </dd>
</dl> <h2>SEE ALSO</h2>
<p>bzflag(6), bzadmin(6), <a href="/docs/linux/man/5-bzw/">bzw</a>(5)</p>
