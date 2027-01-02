---
title: "swirc.conf(5)"
name: "swirc-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swirc-conf/"
description: "swirc.conf – swirc configuration file"
---

<p><code>swirc.conf</code> – swirc configuration file</p> <h2>DESCRIPTION</h2>
<p>This manual page describes <code>swirc.conf</code> which is a configuration file for swirc(1) (a curses based irc client). <b>NOTE</b> Certain settings take effect first after program restart while others don't!</p> <h2>SETTING TYPES</h2>
<dl> 
<dt><b>bool</b></dt> 
<dd>Bools are case insensitive and can have one of the following values: <ul> <li>on, true or yes</li> <li>off, false or no</li> </ul> </dd> 
<dt><b>int</b></dt> 
<dd>Integers. <b>swirc</b> implements a min/max value for each integer in order to keep its value safe. The error log will tell if the restrictions for an integer aren't within limits and, if so, that a preprogrammed fallback value is being used instead.</dd> 
<dt><b>string</b></dt> 
<dd>An arbitrary sequence of characters</dd>
</dl> <h2>SETTINGS</h2>
<dl> 
<dt><b>account_notify</b> (<i>bool</i>)</dt> 
<dd>Allows a client to be notified when another client’s accountname changes</dd> 
<dt><b>account_tag</b> (<i>bool</i>)</dt> 
<dd>Turns the IRCv3 account tag extension on/off.</dd> 
<dt><b>alt_nick</b> (<i>string</i>)</dt> 
<dd>Alternative nickname. This nickname is used when processing a connection to a server and the default nickname is busy.</dd> 
<dt><b>auto_op_yourself</b> (<i>bool</i>)</dt> 
<dd>Automatically op yourself on channel join when you're identified as an IRC operator</dd> 
<dt><b>awaymsgs_in_privconv</b> (<i>bool</i>)</dt> 
<dd>Output away messages in private conversations? Away messages are often displayed each time you message the user who's marked as being away which can be annoying if the user isn't really away, i.e. he/she just forgot to unset the status. This setting defaults to YES.</dd> 
<dt><b>away_notify</b> (<i>bool</i>)</dt> 
<dd>Allows a client to specify that it would like to be notified when users are marked/unmarked as away</dd> 
<dt><b>batch</b> (<i>bool</i>)</dt> 
<dd>Enable or disable the IRCv3 batch extension. The batch extension provides a way for servers to mark certain messages as related. swirc(1) takes advantage of this.</dd> 
<dt><b>beeps</b> (<i>bool</i>)</dt> 
<dd>swirc(1) alerts the user by sending a beep in certain cases. However, with the help of this setting, beeps can be turned on/off.</dd> 
<dt><b>chanserv_host</b> (<i>string</i>)</dt> 
<dd>ChanServ hostname</dd> 
<dt><b>chghost</b> (<i>bool</i>)</dt> 
<dd>Allows servers to send a notification when clients change their username or host (IRCv3 feature). Defaults to yes.</dd> 
<dt><b>cipher_suite</b> (<i>string</i>)</dt> 
<dd>Cipher suite. Which can have one of the following values: <ul> <li>secure</li> <li>compat</li> <li>legacy</li> <li>all</li> </ul> </dd> 
<dt><b>cmd_hist_size</b> (<i>int</i>)</dt> 
<dd>Command history size. No more than this number of commands will be stored in the memory.</dd> 
<dt><b>cmd_type_prot</b> (<i>bool</i>)</dt> 
<dd>Command type protection. Detects up to 5 leading spaces followed by a command character preventing a command to be accidentally transmitted as a chat message.</dd> 
<dt><b>connection_timeout</b> (<i>int</i>)</dt> 
<dd>Connection timeout in seconds</dd> 
<dt><b>ctcp_reply</b> (<i>bool</i>)</dt> 
<dd>Reply to CTCP requests? (For example TIME and VERSION.)</dd> 
<dt><b>ctcp_userinfo</b> (<i>string</i>)</dt> 
<dd>A string to return on a CTCP userinfo request.</dd> 
<dt><b>dcc</b> (<i>bool</i>)</dt> 
<dd>Use DCC (Direct Client-to-Client)? swirc(1) implements its own variant of DCC meaning it's incompatible with other IRC clients. Transport Layer Security is forced and for now the DCC feature isn't available in ICB mode.</dd> 
<dt><b>dcc_cipher_suite</b> (<i>string</i>)</dt> 
<dd>DCC cipher suite. Which can have one of the following values: <ul> <li>secure</li> <li>compat</li> <li>legacy</li> <li>all</li> </ul> </dd> 
<dt><b>dcc_own_ip</b> (<i>string</i>)</dt> 
<dd>IPv4 address for incoming DCC connections. If empty swirc(1) attempts to resovle the address automatically.</dd> 
<dt><b>dcc_port</b> (<i>int</i>)</dt> 
<dd>Port number for incoming DCC connections (1024-65535), defaults to 8080. Must not be blocked by a firewall.</dd> 
<dt><b>dcc_upload_dir</b> (<i>string</i>)</dt> 
<dd>Where shall swirc(1) look for DCC uploads? If empty it defaults to <i>uploads</i> in the home dir of Swirc. On OpenBSD this dir is made available with read-only permissions by using unveil(2). However, that is done once at startup. Changing it while Swirc is running will not work.</dd> 
<dt><b>extended_join</b> (<i>bool</i>)</dt> 
<dd>Turns the <i>extended-join</i> IRCv3 feature on/off.</dd> 
<dt><b>ftp_host</b> (<i>string</i>)</dt> 
<dd>FTP hostname.</dd> 
<dt><b>ftp_port</b> (<i>int</i>)</dt> 
<dd>FTP port number (1-65535). Defaults to 21.</dd> 
<dt><b>ftp_user</b> (<i>string</i>)</dt> 
<dd>FTP username. Defaults to anonymous.</dd> 
<dt><b>ftp_pass</b> (<i>string</i>)</dt> 
<dd>FTP password.</dd> 
<dt><b>ftp_upload_dir</b> (<i>string</i>)</dt> 
<dd>FTP upload directory.</dd> 
<dt><b>hostname_checking</b> (<i>bool</i>)</dt> 
<dd>Enable or disable TLS/SSL hostname verification</dd> 
<dt><b>iconv_conversion</b> (<i>bool</i>)</dt> 
<dd>Perform character conversion using GNU libiconv? If having this option set to 'on' causes troubles or if you don't need it, it can safely be switched off. Switching it off boosts the performance of the printtext module significantly.</dd> 
<dt><b>identd</b> (<i>bool</i>)</dt> 
<dd>Use the built-in ident protocol daemon/server? It's automatically started and stopped during the connection process if this option is enabled. During the connection process to an IRC server the IRC server often attempts to send an ident query to port 113 on your computer. You might have seen something like: <pre>*** Processing connection to irc.server.com
*** Looking up your hostname...
*** Checking Ident
*** No Ident response &lt;---
*** Found your hostname</pre> <p>This requires port 113 to be open, i.e. not behind a firewall.</p> </dd> 
<dt><b>identd_fakenames</b> (<i>bool</i>)</dt> 
<dd>Respond to ident queries with fake (randomized) names?</dd> 
<dt><b>identd_port</b> (<i>int</i>)</dt> 
<dd>Which port shall the ident server listen on? In general, on Unix only root can listen on ports below 1024. Since you neither CAN or SHOULD run swirc(1) as root you should specify a different port using this setting and configure your firewall to redirect connections to port 113 to this one. <p>If you're using OpenBSD and <a href="/docs/linux/man/4-pf/">pf</a>(4), pose that you want use port 6500 and that the name of the target interface is vio0. You could then add the following lines to your pf.conf(5):</p> <pre>pass in on vio0 inet  proto tcp from any to any port auth \
    rdr-to 127.0.0.1 port 6500
pass in on vio0 inet6 proto tcp from any to any port auth \
    rdr-to ::1 port 6500</pre> </dd> 
<dt><b>invite_notify</b> (<i>bool</i>)</dt> 
<dd>Allows a client to specify that it would like to be notified when users are invited to channels</dd> 
<dt><b>joins_parts_quits</b> (<i>bool</i>)</dt> 
<dd>Show JOIN/PART/QUIT events?</dd> 
<dt><b>kick_close_window</b> (<i>bool</i>)</dt> 
<dd>If the active user gets kicked out from a channel, should the channel window be terminated?</dd> 
<dt><b>max_chat_windows</b> (<i>int</i>)</dt> 
<dd>Max chat windows that can be open simultaneously</dd> 
<dt><b>mouse</b> (<i>bool</i>)</dt> 
<dd>Use the mouse?</dd> 
<dt><b>mouse_events</b> (<i>string</i>)</dt> 
<dd>Which mouse events shall be reported? <ul> <li>all</li> <li>wheel (default)</li> </ul> </dd> 
<dt><b>multi_prefix</b> (<i>bool</i>)</dt> 
<dd>When requested, the multi-prefix client capability will cause the IRC server to send all possible prefixes which apply to a user in NAMES, WHO and WHOIS output. <p>(These prefixes are in order of ‘rank’, from highest to lowest.)</p> </dd> 
<dt><b>nickname</b> (<i>string</i>)</dt> 
<dd>Online nickname</dd> 
<dt><b>nickname_aliases</b> (<i>string</i>)</dt> 
<dd>A space separated list of nickname aliases which are used, in addition to the default nickname, to highlight a message if it matches any of the aliases given by this setting.</dd> 
<dt><b>nickserv_host</b> (<i>string</i>)</dt> 
<dd>NickServ hostname</dd> 
<dt><b>notifications</b> (<i>bool</i>)</dt> 
<dd>Turns notifications on/off. Takes effect at once.</dd> 
<dt><b>part_message</b> (<i>string</i>)</dt> 
<dd>Message when leaving a channel</dd> 
<dt><b>qbot_host</b> (<i>string</i>)</dt> 
<dd>Q bot hostname. The Q bot is a <a href="https://www.quakenet.org/">QuakeNet</a> service.</dd> 
<dt><b>quit_message</b> (<i>string</i>)</dt> 
<dd>Message when disconnecting from a server</dd> 
<dt><b>real_name</b> (<i>string</i>)</dt> 
<dd>Specifies the real name. But can be set to anything.</dd> 
<dt><b>reconnect_backoff_delay</b> (<i>int</i>)</dt> 
<dd>The number of seconds that should be added to each reconnect attempt (0-99)</dd> 
<dt><b>reconnect_delay</b> (<i>int</i>)</dt> 
<dd>Seconds to consume before the first reconnect attempt (0-999)</dd> 
<dt><b>reconnect_delay_max</b> (<i>int</i>)</dt> 
<dd>Maximum reconnect delay in seconds (0-999). Regardless of the other related reconnect settings.</dd> 
<dt><b>reconnect_retries</b> (<i>int</i>)</dt> 
<dd>If the IRC connection is lost, how many attempts should be performed to get the connection working again before giving up?</dd> 
<dt><b>sasl</b> (<i>bool</i>)</dt> 
<dd>Request SASL authentication on connection to a server?</dd> 
<dt><b>sasl_mechanism</b> (<i>string</i>)</dt> 
<dd>SASL mechanism. Available mechanisms are: <ul> <li>ECDSA-NIST256P-CHALLENGE</li> <li>EXTERNAL</li> <li>PLAIN</li> <li>SCRAM-SHA-1</li> <li>SCRAM-SHA-256</li> <li>SCRAM-SHA-512</li> </ul> <p>Be sure to write them in all uppercase!</p> </dd> 
<dt><b>sasl_password</b> (<i>string</i>)</dt> 
<dd>SASL password. (For mechanism PLAIN and SCRAM-SHA-256.) <p>It is recommended to set this setting using the interactive <b>sasl</b> command. However, if the initial character is a question mark (‘?’) it symbolizes that the password is in plain text/unencrypted; while a hash mark (‘#’) symbolizes that the password is encrypted. The initial character must be either of them and is not interpreted as a part of the password.</p> </dd> 
<dt><b>sasl_username</b> (<i>string</i>)</dt> 
<dd>SASL username</dd> 
<dt><b>sasl_x509</b> (<i>string</i>)</dt> 
<dd>Filename for your certificate chain file. The file shall be located in Swirc's home dir and be in PEM format. <p>The certificate chain file is used for automatic NickServ authentication using the <b>external</b> SASL auth mechanism. A file of this sort can be generated by running the following scripts:</p> <ul> <li>1-root-ca.sh (Create the root CA)</li> <li>4-client-cert.sh (Create the client certificate and sign it with the root CA)</li> </ul> <p>After running the scripts stated above in given order you can set this setting to <i>client.pem</i>.</p> </dd> 
<dt><b>save_backlogs_to_disk</b> (<i>string</i>)</dt> 
<dd>Save backlogs to disk? This setting only makes sense either if you are using <a href="https://znc.in/">ZNC</a>, or if the IRCv3 batch type <i>chathistory</i> is supported by the active IRC server software. The following values are recognized: <ul> <li>no</li> <li>both</li> <li>channels</li> <li>private</li> </ul> </dd> 
<dt><b>server_time</b> (<i>bool</i>)</dt> 
<dd>Enable or disable IRCv3 server time extension. The server time extension is particularly useful if you're using an IRC bouncer like <a href="https://znc.in/">ZNC</a></dd> 
<dt><b>show_ping_pong</b> (<i>bool</i>)</dt> 
<dd>Show ping pong events? The default is NO.</dd> 
<dt><b>skip_motd</b> (<i>bool</i>)</dt> 
<dd>Skip message of the day (MOTD) on connection to a server?</dd> 
<dt><b>socks</b> (<i>bool</i>)</dt> 
<dd>Use the SOCKS proxy client? The SOCKS proxy client is particularly suited for use with Tor. Examples of IRC networks that are accessible via Tor are Libera Chat and OFTC. In order to access Libera Chat or OFTC using the previously mentioned technique you can add the following lines to your <a href="/docs/linux/man/5-torrc/">torrc</a>(5): <pre># Libera Chat
MapAddress palladium.libera.chat libera75jm6of4wxpxt4aynol3xjmbtxgfyjpu34ss4d7r7q2v5zrpyd.onion

# OFTC
MapAddress irc.oftc.net oftcnet6xg6roj6d7id4y4cu6dchysacqj2ldgea73qzdagufflqxrid.onion</pre> <p>After this has been done (and after restarting Tor) you should be able to connect to one of the mapped addresses inside Swirc. The socks host setting should point to the machine where the Tor service is running.</p> </dd> 
<dt><b>socks_atyp</b> (<i>int</i>)</dt> 
<dd>SOCKS address type. Which can have one of the following values: <ul> <li>(0) Fully qualified domain name. The default.</li> <li>(1) IPv4 address</li> <li>(2) IPv6 address</li> </ul> </dd> 
<dt><b>socks_host</b> (<i>string</i>)</dt> 
<dd>SOCKS hostname.</dd> 
<dt><b>socks_port</b> (<i>string</i>)</dt> 
<dd>SOCKS port. The default is 9050 which is used by <a href="https://www.torproject.org/">Tor</a>.</dd> 
<dt><b>spell</b> (<i>bool</i>)</dt> 
<dd>Use spelling?</dd> 
<dt><b>spell_lang</b> (<i>string</i>)</dt> 
<dd>Spelling language. The default is <b>en_US</b>.</dd> 
<dt><b>spell_syswide</b> (<i>bool</i>)</dt> 
<dd>Where shall Swirc look for spelling dictionaries? (System wide or in the program settings dir.)</dd> 
<dt><b>ssl_verify_peer</b> (<i>bool</i>)</dt> 
<dd>Verify peer? Setting it to NO decreases TLS/SSL security significantly, but is a must on servers with trusted self signed certificates.</dd> 
<dt><b>startup_greeting</b> (<i>bool</i>)</dt> 
<dd>Enable or disable <b>swirc</b> startup greeting</dd> 
<dt><b>textbuffer_size_absolute</b> (<i>int</i>)</dt> 
<dd>Max number of elements in a text buffer before head gets removed from scroll back history. Each open window is assigned a buffer with this size, so set a sane value!</dd> 
<dt><b>theme</b> (<i>string</i>)</dt> 
<dd><b>swirc</b> theme.</dd> 
<dt><b>username</b> (<i>string</i>)</dt> 
<dd>User identity. Preferably to be set to the same as the nickname.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.swirc/swirc.conf</dt> 
<dd>swirc configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p>swirc(1), swirc.theme(5)</p>
