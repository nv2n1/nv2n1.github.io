---

title: "anyremote(1)"
name: "anyremote"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anyremote/"
description: "anyremote – control PC with Bluetooth/Wi-Fi cell phone"
---

<p>anyremote – control PC with Bluetooth/Wi-Fi cell phone</p> <h2>SYNOPSIS</h2>
<p>anyremote [-f file] [-s peer[,peer ...]] [-log] [-a]</p><p>[-fe port] [-u username] [-name SDP service name] [-password]</p><p>anyremote -h|-v</p><h2>DESCRIPTION</h2>
<p>anyRemote is remote control software for applications using WiFi or Bluetooth.</p>
<p>anyRemote was developed as thin &quot;communication&quot; layer between device with WiFi or Bluetooth support (which can be cell phone or tablet computer) and Linux PC.</p>
<p>In theory anyRemote could be configured to manage almost any kind of software.</p>
<p>anyRemote is console application, but in addition there are GUI frontends for Gnome and KDE.</p> <h2>OPTIONS</h2> <h3>-h</h3>
<p>print short help and exit</p> <h3>-v</h3>
<p>print version number and exit</p> <h3>-f /path/to/configuration/file</h3>
<p>By default anyremote will try to find and use $HOME/.anyremote.cfg, then ./.anyremote.cfg. It is possible to specify configuration file directly with -f option.</p> <h3>-s peer[,peer ...]</h3>
<p>where peer can be one of:</p>
<p>	tcp:_port_	 (Server mode - TCP/IP connection)</p>
<p>	bluetooth:_channel_ (Server mode - bluetooth connection)</p>
<p>	web:_port_	 (Server mode - Web interface)</p>
<p>	cmxml:_port_	 (Server mode - XML services interface)</p>
<p>	local:/dev/ircommX (Server mode - IR connection)</p>
<p>	rfcomm:XX:XX:XX:XX:XX:XX:CC (AT mode - bluetooth connection,</p>
<p> <br/> where XX:XX:XX:XX:XX:XX is bluetooth device address and</p>
<p> <br/> CC is channel number - integer from 1 to 32)</p>
<p>	/dev/ttyACM#	 (AT mode - cable connection)</p>
<p>	/dev/ircomm#	 (AT mode - IR connection)</p>
<p>	ilirc:_AF_LOCAL socket file_ (use with inputlircd)</p>
<p>	stdin</p>
<p>	avahi - register SDP service using Avahi</p>
<p>Default peer value is bluetooth,tcp:5197,web:5080,avahi</p>
<p>It is possible to specify several peers for Server mode configuration files only.</p>
<p>It is possible to specify only single peer of web: or cmxml: type.</p> <h3>-log</h3>
<p>print verbose logging information to $HOME/.anyRemote/anyremote.log</p> <h3>-a</h3>
<p>reconnect automatically in case of connection failure, used only in AT mode</p> <h3>-fe _port_</h3>
<p>Work as backend for GUI frontend. Use specified port to connect to frontend.</p> <h3>-name SDP_service_name</h3>
<p>if bluetooth or TCP/IP connection is used, allows one to specify SDP service name.</p>
<p>Default value for SDP service name is &quot;anyRemote&quot;</p> <h3>-password</h3>
<p>If this option is specified, then anyRemote will ask the client for the password.</p>
<p>Password phrase should be stored in $HOME/.anyRemote/password file in a plain text.</p> <h3>-cfgdir _directory_</h3>
<p>override default location of directory with configuration files</p> <h3>-tmpdir _directory_</h3>
<p>override default location of directory to store temporary files</p> <h3>-u|--user _username_</h3>
<p>if started from root, allows one to set effective user ID to specified user</p>
 <h2>AUTHORS</h2>
<p>Mikhail Fedotov <i>anyremote@mail.ru</i></p>
<p><i>http://anyremote.sf.net</i>	 <br/>
</p> <h2>BUGS</h2>
<p>If you find any bugs, please report to <i>anyremote@mail.ru</i></p> <h2>LICENCE</h2>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License v3+<i>http://www.gnu.org/licenses/gpl-3.0.html</i>. There is NO WARRANTY, to the extent permitted by law.</p>
