---
title: "wd_identify(8)"
name: "wd_identify"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wd_identify/"
description: "wd_identify – get watchdog driver identity"
---

<p>wd_identify – get watchdog driver identity</p> <h2>SYNOPSIS</h2>
<pre><code>wd_identify [-c filename|--config-file filename] [-v|--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>This utility opens <i>/dev/watchdog</i> and gets the identification string from the watchdog which then is printed. The device is closed afterwards.</p>
<p>An exit code of zero indicates success in getting the driver identity, while a non-zero exit code indicates an error (not configured in the config file, no device driver loaded, or driver failed to respond to ioctl request).</p>
<p>The wd_identify tool can only be used without causing a reboot if your kernel is not compiled with the <i>CONFIG_WATCHDOG_NOWAYOUT</i> option enabled.</p>
<p>Note that the <b>watchdog</b> and/or <b>wd_keepalive</b> daemons may have to be stopped to make sure that <b>wd_identify</b> can access the watchdog device.</p> <h2>OPTIONS</h2>
<p>Available command line options are the following:</p>
<dl> 
<dt><b>-c</b> <i>config-file</i>, <b>--config-file</b> <i>config-file</i></dt> 
<dd>Use <i>config-file</i> as the configuration file instead of the default <i>/etc/watchdog.conf</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print more diagnostic messages. This covers parsing of the config file and also causes the program to read-back the current watchdog time-out value (if successful in opening the device).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/dev/watchdog</i></dt> 
<dd>The watchdog device.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-watchdog-conf/">watchdog.conf</a></b>(5)</p>
<dl> 
<dt><b><a href="/docs/linux/man/8-watchdog/">watchdog</a></b>(8)</dt> 

</dl>
