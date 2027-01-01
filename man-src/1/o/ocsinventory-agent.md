---

title: "ocsinventory-agent(1)"
name: "ocsinventory-agent"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocsinventory-agent/"
description: "ocsinventory-agent – Unified client for OCS-Inventory"
---

<p>ocsinventory-agent – Unified client for OCS-Inventory</p> <h2>SYNOPSIS</h2>
<pre><code>ocsinventory-agent [ -fhilpruw ] [ --server server | --local /tmp ]...</code></pre><h2>EXAMPLES</h2>
<pre>    % ocsinventory-agent --server localhost
    # send an inventory to the OCS server
    % ocsinventory-agent --server http://localhost/ocsinventory2
    # send an inventory over http to a server with a non standard
    # virtual directory
    % ocsinventory-agent --server https://localhost/ocsinventory
    # send an inventory over https to the OCS server
    % ocsinventory-agent --local /tmp
    # write an inventory in the /tmp directory
    % ocsinventory-agent --server localhost --user=toto --password=pw --realm=&quot;Restricted Area&quot;
    # send a report to a server protected by a basic authentication
    % ocsinventory-agent --lazy
    # send an inventory only if the a random delay between 0 and PROLOG_FREQ had been run over.
    % ocsinventory-agent --delaytime 60 -d
    # If NO PROLOG_FREQ has been preset, pick a time between execution and --delaytime for the agent to contact the server [default is 3600 seconds]
</pre> <h2>DESCRIPTION</h2>
<p><i>ocsinventory-agent</i> creates inventory and send or write them. This agent is the successor of the former linux_agent which was released with OCS 1.01 and prior. It also replaces the Solaris/AIX/BSD unofficial agents. The detailed list of supported Operating System is available in the Wiki.</p>
<dl> 
<dt><i>GNU/Linux</i></dt> 
 
<dt><i>Solaris</i></dt> 
 
<dt><i>FreeBSD</i></dt> 
 
<dt><i>NetBSD</i></dt> 
 
<dt><i>OpenBSD</i></dt> 
 
<dt><i>AIX</i></dt> 
 
<dt><i>MacOSX</i></dt> 
 
<dt><i>GNU/kFreeBSD</i></dt> 

</dl> <h2>OPTIONS</h2>
<p>Most of the options are available in a <i>short</i> form and a <i>long</i> form. For example, the two lines below are all equivalent:</p>

<pre>    % ocsinventory-agent -s localhost
    % ocsinventory-agent --server localhost
</pre>
<dl> 
<dt><b>--backend-collect-timeout=SECONDS_BEFORE_KILL</b></dt> 
<dd>Time before OCS kills modules processing which don't end before the timeout.</dd> 
<dt><b>--basevardir</b>=<i>DIR</i></dt> 
<dd>Indicate the place where the agent should store its files.</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>Launch ocsinventory-agent in background. Proc::Daemon is needed.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn the debug mode on.</dd> 
<dt><b>--devlib</b></dt> 
<dd>This option is designed for backend module developer. With it enabled, ocsinventry-agent won't try to load the Backend module installed on the system. Instead it will scan the ./lib directory.</dd> 
<dt><b>--delaytime=SECONDS_TO_WAIT</b></dt> 
<dd>This option defaults to waiting a <b>random()</b> time between 0 and 3600 before initially contacting the server assuming NO PROLOG_FREQ has been set. Once PROLOG_FREQ has been set, it uses that number at the top end of it's random setting. Useful for pre-setting a deployed agent's initial start time (so you don't jam the server all at once, but don't have to wait an hour to make sure the deployment worked).</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>The agent will first contact the server during the PROLOG period. If the server doesn't know the machine or has outdated information, it will ask for an inventory. With this option, the agent doesn't run the PROLOG with the server first but directly sends an inventory.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Turn the verbose mode on. The flag is ignored if <b>--debug</b> is enable.</dd> 
<dt><b>--lazy</b></dt> 
<dd>Do not contact the server more than one time during the PROLOG_FREQ and do an exit if there is nothing to do. Useful if you want to start the agent script regulary from the crontab but don't want to overload the server.</dd> 
<dt><b>-l</b>, <b>--local</b>=<i>DIR</i></dt> 
<dd>Write an inventory in the <i>DIR</i> directory. A new file will be created if needed.</dd> 
<dt><b>--logfile</b>=<i>FILE</i></dt> 
<dd>Log message in <i>FILE</i> and turn off STDERR</dd> 
<dt><b>-p</b>, <b>--password</b>=<i>PASSWORD</i></dt> 
<dd>Use <i>PASSWORD</i> for an HTTP identification with the server.</dd> 
<dt><b>-P</b>, <b>--proxy</b>=<i>PROXY</i></dt> 
<dd>Use <i>PROXY</i> to specify a proxy HTTP server. By default, the agent uses HTTP_PROXY environment variable.</dd> 
<dt><b>-r</b>, <b>--realm</b>=<i>REALM</i></dt> 
<dd>Use <i>REALM</i> for an HTTP identification with the server. For example, the value can be 'Restricted Area'. You can find it in the login popup of your Internet browser.</dd> 
<dt><b>-s</b>, <b>--server</b>=<i>URI</i></dt> 
<dd>The uri of the server. If <i>URI</i> doesn't start with http:// or https://, the assume the parameter is a hostname and rewrite it like that:  <pre>    % http://servername/ocsinventory
    </pre> <p>If you want to use https or another virtual directory you need to enter the full path.</p> <p><b>--server</b> is ignored if <b>--local</b> is in use.</p> </dd> 
<dt><b>--stdout</b></dt> 
<dd>Print the inventory on stdout.  <pre>    % ocsinventory-agent --stdout &gt; /tmp/report.xml
    # prepare an inventory and write it in the /tmp/report.xml file.
    # A file will be created.
    </pre> </dd> 
<dt><b>--scan-homedirs</b></dt> 
<dd>Authorized OCS to scan home directories to increase the Virtual Machine inventory. WARNING: beware with user privacy by using this option because it may encounter private data scans (even if it's not designed for !).</dd> 
<dt><b>--ssl</b>=<i>0|1</i></dt> 
<dd>Check SSL communications using a certificate. Set to 0 if you want to disable certificate check or 1 to enable (needs CA certificates file path in this case) . Default is set to 1.</dd> 
<dt><b>--ca</b>=<i>FILE</i></dt> 
<dd>Path to CA certificates file in PEM format, for server SSL certificate validation. Set to &lt;your server configuration directory&gt;/cacert.pem by default.</dd> 
<dt><b>--tag</b>=<i>TAG</i></dt> 
<dd>Mark the machine with the <i>TAG</i> tag. Once the initial inventory is accepted by the server this value is ignored and you've to change the information directly on the server. The server do so in order to centralize the administration of the machine.</dd> 
<dt><b>-u</b> <i>USER</i>, <b>--user</b>=<i>USER</i></dt> 
<dd>Use <i>USER</i> for the server authentication.</dd> 
<dt><b>--version</b>=<i>USER</i></dt> 
<dd>Print the version and exit.</dd> 
<dt><b>-w</b> <i>DURATION</i>, <b>--wait</b>=<i>DURATION</i></dt> 
<dd>Wait before initializing the connexion with the server. If <i>DURATION</i> equal <i>server</i> the agent will use the PROLOG_FREQ of the server to determine the duration of this periode. Exactly like it would had done if it was in --daemon mode. Else if duration is a numerical value, it will be used directly.  <pre>    % ocsinventory-agent --wait 5 --server localhost
    </pre> </dd> 
<dt><b>--nosoftware</b></dt> 
<dd>Do not inventory the software installed on the machine. <b>--nosoft</b> also works but is deperecated.</dd> 
<dt><b>--nolocal</b></dt> 
<dd>Deactivate local mode even if it is set in config file or command line</dd>
</dl> <h2>CONFIG FILE</h2>
<p>The agent try to initialize the settings from the <b>ocsinventory-agent.cfg</b> config file.</p>
<p>It looks for the file in these directories:</p>
<dl> 
<dt>/etc/ocsinventory</dt> 
 
<dt>/usr/local/etc/ocsinventory</dt> 
 
<dt>/etc/ocsinventory-agent</dt> 

</dl> <h2>AUTHORS</h2>
<p>The maintainer is Guillaume PROTET &lt;guillaume.protet@mortheres.info&gt;</p>
<p>Please read the AUTHORS, Changes and THANKS files to see who is behind OCS Inventory Agent.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>OCS-Inventory website,</dt> 
<dd> <pre> http://www.ocsinventory-ng.org/
    </pre> </dd> 
<dt>LaunchPad project page,</dt> 
<dd> <pre> http://launchpad.net/ocsinventory-unix-agent
    </pre> </dd> 
<dt>forum,</dt> 
<dd> <pre> http://forums.ocsinventory-ng.org/
    </pre> </dd> 
<dt>and wiki</dt> 
<dd> <pre> http://wiki.ocsinventory-ng.org/
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please, use the forum as much as possible. You can open your own bug tickets. Patches are welcome. You can also use LaunchPad bugtracker or push your Bazaar branch on LaunchPad and do a merge request.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2016 OCS Inventory contributors</p>

<pre> This program is free software; you can redistribute it and/or modify
 it under the terms of the GNU General Public License as published by
 the Free Software Foundation; either version 2 of the License, or
 (at your option) any later version.
 This program is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 GNU General Public License for more details.
 You should have received a copy of the GNU General Public License
 along with this program; if not, write to the Free Software
 Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA
</pre>
