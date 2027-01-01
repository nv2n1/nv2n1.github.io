---
title: "bitlbee(8)"
name: "bitlbee"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bitlbee/"
description: "BitlBee – IRC gateway to IM chat networks"
---

<p>BitlBee – IRC gateway to IM chat networks</p> <h2>SYNOPSIS</h2>
<p>bitlbee [-I] [-c configuration file] [-d configuration directory]</p><p>bitlbee -D [-i address] [-p port number] [-n] [-v] [-c configuration file] [-d configuration directory]</p><p>bitlbee -h</p><h2>DESCRIPTION</h2>
<p>BitlBee is an IRC daemon that can talk to instant messaging networks and acts as a gateway. Users can connect to the server with any normal IRC client and see their 'buddy list' in &amp;bitlbee.</p>
<p><b>bitlbee</b> is normally started as a system service (with init scripts, systemd units or equivalent). It can also be run as an <b>inetd</b>(8) / <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8) service or a stand-alone daemon with the options below.</p>
<p>To use it, connect to it with an IRC client with a command such as &quot;/connect localhost&quot;</p>
 <h2>RUN MODES</h2>
<dl> 
<dt>-I</dt> 
<dd>Run in <b>inetd</b>(8) mode. This is the default setting for historical reasons, but not the recommended one (See ForkDaemon below).</dd> 
<dt>-D</dt> 
<dd>Run in <b>Daemon</b> mode. In this mode, BitlBee forks to the background and waits for new connections. All clients will be served from one process. This mode is also useful for debugging.</dd> 
<dt>-F</dt> 
<dd>Run in <b>ForkDaemon</b> mode. This is similar to ordinary daemon mode, but every client gets its own process. Easier to set up than inetd mode, and without the possible stability issues. This is the recommended runmode for most use cases.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-i <i>address</i></dt> 
<dd>When running in daemon mode, specifies the network interface (identified by IP address) to which the daemon should attach. Use this if you don't want BitlBee to listen on every interface (which is the default behaviour).</dd> 
<dt>-p <i>port number</i></dt> 
<dd>When running in daemon mode, specifies the port number on which BitlBee should listen for connections. 6667 is the default value.</dd> 
<dt>-n</dt> 
<dd>Wehn running in daemon mode, this option prevents BitlBee from forking into the background.</dd> 
<dt>-v</dt> 
<dd>Be more verbose. This only works together with the <b>-n</b> flag.</dd> 
<dt>-c <i>path to other configuration file</i></dt> 
<dd>Use a different configuration file.</dd> 
<dt>-d <i>path to user settings directory</i></dt> 
<dd>BitlBee normally saves every user's settings in <b>/var/lib/bitlbee/</b>. If you want the settings to be stored somewhere else (for example, if you don't have write permissions in the default location), use this option.</dd> 
<dt>-h</dt> 
<dd>Show help information.</dd>
</dl> <h2>COMMANDS</h2>
<p>To get a complete list of commands, please use the <b>help commands</b> command in the &amp;bitlbee channel after connecting to bitlbee.</p> <h2>SEE ALSO</h2>
<p><b>inetd</b>(8), <b>inetd.conf</b>(5)</p>
<p><b>http://www.bitlbee.org/</b></p>
<p>For more information on using BitlBee, once connected, you should use the <b>help</b> command in the &amp;bitlbee channel.</p> <h2>BUGS</h2>
<p>Of course there are bugs. If you find some, please report them at <b>http://bugs.bitlbee.org/</b>.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but <b>WITHOUT ANY WARRANTY</b>; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple PLace, Suite 330, Boston, MA 02111-1307 USA</p> <h2>AUTHORS</h2><p> Wilmer van der Gaast &lt;wilmer@gaast.net&gt;</p>
