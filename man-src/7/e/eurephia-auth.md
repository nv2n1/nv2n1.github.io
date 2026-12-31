---
title: "eurephia-auth(7)"
name: "eurephia-auth"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephia-auth/"
description: "eurephia-auth – The eurephia OpenVPN authentication plug-in"
---

<p><b>eurephia-auth</b> - The eurephia OpenVPN authentication plug-in</p> <h2>DESCRIPTION</h2>
<p>The <b>eurephia-auth.so</b> is a plug-in for OpenVPN. It is loaded by providing the <b>--plugin</b> option in the OpenVPN configuration.</p>
<p>The syntax for OpenVPN and eurephia-auth is:</p>
<dl> 
 
<dd>plugin eurephia-auth.so &quot;&lt;plugin args&gt; -- &lt;DB args&gt;&quot;</dd>
</dl>
<p>Please notice the quotes and the double dash. They are important markers so that the eurephia-auth module receives all arguments (the quotes) and that it knows when to pass on the rest of the arguments to the defined database driver, separated by the double dash. This manual page will only look at the <b>&lt;plugin args&gt;</b> options. For the <b>&lt;DB args&gt;</b> options, refer to the corresponding database driver you are using.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--log-destination</b> | <b>-l</b></dt> 
<dd>This defines how eurephia will do its logging. It can take a filename to log to a file. If the string is <b>openvpn:</b> it will pass the log data over to OpenVPN, which will combine the OpenVPN and eurephia logs. You can also log via syslog, by indicating <b>syslog:</b>. The last possible special value is <b>none:</b> which will disable logging completely.</dd>
<dd>With syslog: you can also define which syslog facility the logging will go to. The default is to log to the user facility. Other supported facilities are authpriv, daemon and local0 to local7. To send log data to the daemon the --log-destination argument need to be</dd> 
 
<dd>--log-destination syslog:daemon</dd></dl>
<dl> 
<dt><b>--log-level</b> | <b>-L</b></dt> 
<dd>This defines how verbose the eurephia logging will be. The required argument to this option must be a numeric value, where 0 indicates as little logging as possible - only giving informative messages, or a high value like 50 to give really verbose logging. In general a log level less than 4 should be more than enough under normal circumstances.</dd>
<dd><b>NOTICE:</b> The highest log level is 10, unless the eurephia-auth modules have been compiled with debug features.</dd></dl>
<dl> 
<dt><b>--database-interface</b> | <b>-i</b></dt> 
<dd>This argument must have a full path to the eurephia database driver module. This defines which database interface eurephia will use.</dd>
</dl> <h2>OPENVPN CLIENTS</h2>
<p>The only change the OpenVPN clients needs to do is to add</p>
<dl> 
 
<dd>auth-user-pass</dd>
</dl>
<p>to their configuration file. This instructs the OpenVPN client to ask for user name and password when starting the connection.</p> <h2>SEE ALSO</h2>
<p><b>eurephia-sqlite</b>(8), <b>eurephia_init</b>(8)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
