---
title: "raddebug(8)"
name: "raddebug"
section: "8"
letter: "r"
url: "/docs/linux/man/8-raddebug/"
description: "raddebug – Display debugging output from a running server."
---

<p>raddebug – Display debugging output from a running server.</p> <h2>SYNOPSIS</h2>
<pre><code>raddebug [-c condition] [-d config_directory] [-D dictionary_directory] [-n name] [-i ipv4-address] [-I ipv6-address] [-f socket_file] [-t timeout] [-u user-name]</code></pre><h2>DESCRIPTION</h2>
<p><b>raddebug</b> is a shell script wrapper around <b>radmin</b> that automates the process of obtaining debugging output from a running server. It does this without impacting service availability, unlike using <b>radiusd -X</b>. There are a number of prerequisites that are required for its proper operation:</p>
<p> <br/> * <b>radmin</b> must be available in the PATH. <br/> * The user running <b>raddebug</b> must have permission to connect to <br/> the server control socket. <br/> * The control socket must be configured. For instructions, see <br/> raddb/sites-available/control-socket <br/> * The control socket must be marked as &quot;mode = rw&quot;. <br/> * The user running <b>raddebug</b> must have permission to read and <br/> write files in the &quot;logdir&quot; directory. This is usually <br/> /var/log/radiusd. <br/>
</p>
<p>For a number of reasons, the debugging output is placed in an intermediate file, rather than being sent directly to standard output. In order to prevent this file from growing too large, the <b>raddebug</b> program is automatically terminated after 10 seconds. This timeout can be changed via the &quot;-t&quot; parameter.</p>
<p>When the script exits, debug mode in the server is disabled, and the intermediate file is deleted.</p>
<p>Debug output from a live server can be redirected to only one location. If a second instance of <i>raddebug</i> is started while the first one is still running, the later one will over-ride the first one, and the first will stop producing output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c <i>condition</i></dt> 
<dd>Set a specific debug condition. The format of the condition is as specified in the CONDITIONS section of the <i>unlang</i> manual page.</dd> 
<dt>-f <i>socket_file</i></dt> 
<dd>The path to the control socket. See the <i>radmin</i> manual page for more description of this option.</dd> 
<dt>-i <i>ipv4-address</i></dt> 
<dd>Show debug output for the client having the given IPv4 address. This option is equivalent to using: <br/> <br/> -c '(Packet-Src-IP-Address == ipv4-address)'</dd> 
<dt>-d <i>config directory</i></dt> 
<dd>The radius configuration directory, usually /etc/freeradius/3.0. See the <i>radmin</i> manual page for more description of this option.</dd> 
<dt>-D <i>dictionary directory</i></dt> 
<dd>Set main dictionary directory. Defaults to <i>/usr/share/freeradius</i>.</dd> 
<dt>-n <i>mname</i></dt> 
<dd>Read <i>raddb/name.conf</i> instead of <i>raddb/radiusd.conf</i>.</dd> 
<dt>-I <i>ipv6-address</i></dt> 
<dd>Show debug output for the client having the given IPv6 address. This option is equivalent to using: <br/> <br/> -c '(Packet-Src-IPv6-Address == ipv6-address)'</dd> 
<dt>-t <i>timeout</i></dt> 
<dd>Stop printing debug output after &quot;timeout&quot; seconds. The default timeout is sixty (60) seconds. Use &quot;-t 0&quot; to print debugging output forever, or until the script exits.</dd> 
<dt>-u <i>name</i></dt> 
<dd>Show debug output for users having the given name. This option is equivalent to using: <br/> <br/> -c '(User-Name == name)'</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-radmin/">radmin</a>(8), raddb/sites-available/control-socket, <a href="/docs/linux/man/5-unlang/">unlang</a>(5), <a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a>(5)</p> <h2>AUTHORS</h2>
<p>Alan DeKok &lt;aland@freeradius.org&gt;</p>
