---

title: "geoipupdate(1)"
name: "geoipupdate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geoipupdate/"
description: "geoipupdate – GeoIP2 and GeoLite2 Update Program"
---

<p>geoipupdate – GeoIP2 and GeoLite2 Update Program</p> <h2>SYNOPSIS</h2>
<pre><code>geoipupdate [-Vvh] [-f CONFIG_FILE] [-d TARGET_DIRECTORY]</code></pre><h2>DESCRIPTION</h2>
<p>geoipupdate automatically updates GeoIP2 and GeoLite2 databases. The program connects to the MaxMind GeoIP Update server to check for new databases. If a new database is available, the program will download and install it.</p>
<p>If you are using a firewall, you must have the DNS and HTTPS ports open.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d, --database-directory</dt> 
<dd>Install databases to a custom directory. This is optional. If provided, it overrides the DatabaseDirectory value from the configuration file and the GEOIPUPDATE_DB_DIR environment variable.</dd> 
<dt>-f, --config-file</dt> 
<dd>The configuration file to use. See GeoIP.conf and its documentation for more information. This is optional. It defaults to the environment variable GEOIPUPDATE_CONF_FILE if it is set, or /etc/GeoIP.conf otherwise.</dd> 
<dt>--parallelism</dt> 
<dd>Set the number of parallel database downloads.</dd> 
<dt>-h, --help</dt> 
<dd>Display help and exit.</dd> 
<dt>--stack-trace</dt> 
<dd>Show a stack trace on any error message. This is primarily useful for debugging.</dd> 
<dt>-V, --version</dt> 
<dd>Display version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Enable verbose mode. Prints out the steps that geoipupdate takes. If provided, it overrides any GEOIPUPDATE_VERBOSE environment variable.</dd> 
<dt>-o, --output</dt> 
<dd>Output download/update results in JSON format.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>geoipupdate returns 0 on success and 1 on error.</p> <h2>NOTES</h2>
<p>Typically you should run geoipupdate at least twice a week. Consult our https://support.maxmind.com/hc/en-us/articles/4408216129947-Download-and-Update-Databases#h_01G3XX402XKD3J1CMWKNKMDYYZ database release schedule for more information.</p>
<p>On most Unix-like systems, this can be achieved by using cron. You can find <a href="https://dev.maxmind.com/geoip/updating-databases#3-run-geoip-update">an example crontab file on our Developer Portal</a>.</p>
<p>To use with a proxy server, update your GeoIP.conf file as specified in the GeoIP.conf man page. Alternatively, set the GEOIPUPDATE_PROXY or http_proxy environment variable.</p> <h2>BUGS</h2>
<p>Report bugs to <a href="mailto:support@maxmind.com">support@maxmind.com</a>.</p> <h2>AUTHORS</h2>
<p>Written by William Storey.</p>
<p>This software is Copyright (c) 2018-2024 by MaxMind, Inc.</p>
<p>This is free software, licensed under the Apache License, Version 2.0 or the MIT License, at your option.</p> <h2>MORE INFORMATION</h2>
<p>Visit <a href="https://www.maxmind.com/en/geoip2-services-and-databases">our website</a> to learn more about the GeoIP2 databases or to sign up for a subscription.</p> <h2>SEE ALSO</h2>
<p>GeoIP.conf(5)</p>
