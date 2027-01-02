---
title: "inetsim.conf(5)"
name: "inetsim-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-inetsim-conf/"
description: "inetsim.conf – Configuration file for INetSim"
---

<p>inetsim.conf – Configuration file for INetSim</p> <h2>DESCRIPTION</h2>
<p><i>inetsim.conf</i> is the configuration file for <b>inetsim</b>(1).</p>
<p>The format of <i>inetsim.conf</i> is simple: one option per line, with blank lines and lines starting with # ignored.</p> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><i>start_service SERVICE</i></dt> 
<dd>Start service SERVICE.</dd> 
<dt><i>service_bind_address ADDRESS</i></dt> 
<dd>The IP address to bind services to.</dd> 
<dt><i>service_run_as_user USER</i></dt> 
<dd>User to run services.</dd> 
<dt><i>service_max_childs NUMBER</i></dt> 
<dd>Maximum number of child processes (number of parallel connections) for each service.</dd> 
<dt><i>service_timeout SECONDS</i></dt> 
<dd>Timeout in seconds after which a connection is closed by the service.</dd> 
<dt><i>[servicename]_bind_port PORT</i></dt> 
<dd>PORT number to bind service to.</dd> 
<dt><i>create_reports [YES|NO]</i></dt> 
<dd>Create report with a summary of connections for the session on shutdown.</dd> 
<dt><i>report_language LANGUAGE</i></dt> 
<dd>Set language for reports.</dd> 
<dt><i>include FILENAME</i></dt> 
<dd>Include additional file in configuration. Allowed only in main configuration file.</dd>
</dl> <h2>FAKETIME OPTIONS</h2>
<dl> 
<dt><i>faketime_init_delta SECONDS</i></dt> 
<dd>Initial number of seconds (positive or negative) relative to current date/time for fake time used by all services. If set to '0', current date/time is used.</dd> 
<dt><i>faketime_auto_delay SECONDS</i></dt> 
<dd>Number of seconds to wait before incrementing/decrementing fake time by amount of seconds specified with <b>faketime_auto_increment</b>. Setting to '0' disables this option.</dd> 
<dt><i>faketime_auto_increment SECONDS</i></dt> 
<dd>Number of seconds by which fake time is incremented/decremented at regular intervals specified by <b>faketime_auto_delay</b>. This option only takes effect if <b>faketime_auto_delay</b> is enabled (not set to '0').</dd>
</dl> <h2>ADDITIONAL DNS OPTIONS</h2>
<dl> 
<dt><i>dns_default_ip IP-ADDRESS</i></dt> 
<dd>Default IP address to return in DNS replies.</dd> 
<dt><i>dns_default_hostname HOSTNAME</i></dt> 
<dd>Default hostname to return in DNS replies.</dd> 
<dt><i>dns_default_domainname DOMAINNAME</i></dt> 
<dd>Default domainname to return in DNS replies.</dd> 
<dt><i>dns_static FQDN_HOSTNAME IP-ADDRESS</i></dt> 
<dd>Static mapping for DNS.</dd> 
<dt><i>dns_version STRING</i></dt> 
<dd>Version string to return.</dd>
</dl> <h2>ADDITIONAL HTTP(S) OPTIONS</h2>
<dl> 
<dt><i>http(s)_version</i></dt> 
<dd>Version string to return in HTTP(S) replies.</dd> 
<dt><i>http(s)_post_limit NUMBER</i></dt> 
<dd>Size limit for POST requests in bytes.</dd> 
<dt><i>http(s)_fakemode [YES|NO]</i></dt> 
<dd>Turn HTTP(S) fake mode on or off.</dd> 
<dt><i>http(s)_fakefile EXTENSION FILENAME MIMETYPE</i></dt> 
<dd>The fake files returned in fake mode based on the file extension in the HTTP(S) request.</dd> 
<dt><i>http(s)_default_fakefile FILENAME MIMETYPE</i></dt> 
<dd>The default fake file and MIME type returned in fake mode if the file extension in the HTTP(S) request does not match any of the extensions defined with <b>http(s)_fakefile</b>.</dd> 
<dt><i>http(s)_static_fakefile PATH FILENAME MIMETYPE</i></dt> 
<dd>The fake files returned in fake mode based on the path in the HTTP(S) request.</dd>
</dl> <h2>ADDITIONAL SMTP(S) OPTIONS</h2>
<dl> 
<dt><i>smtp(s)_banner STRING</i></dt> 
<dd>The banner string used in SMTP greeting message.</dd> 
<dt><i>smtp(s)_fqdn_hostname FQDN_HOST</i></dt> 
<dd>The FQDN hostname used for SMTP.</dd> 
<dt><i>smtp(s)_helo_required [YES|NO]</i></dt> 
<dd>Client has to send HELO/EHLO before any other command.</dd> 
<dt><i>smtp(s)_extended_smtp</i></dt> 
<dd>Turn support for 'Extended SMTP' (ESMTP) on or off.</dd> 
<dt><i>smtp(s)_service_extension EXTENSION [PARAMETER(S)]</i></dt> 
<dd>SMTP service extensions offered to client.</dd> 
<dt><i>smtp(s)_auth_reversibleonly [YES|NO]</i></dt> 
<dd>Only offer authentication mechanisms which allow reversing the authentication information sent by a client to clear text username/password.</dd> 
<dt><i>smtp(s)_auth_required [YES|NO]</i></dt> 
<dd>Force the client to authenticate.</dd>
</dl> <h2>ADDITIONAL POP3(S) OPTIONS</h2>
<dl> 
<dt><i>pop3(s)_banner STRING</i></dt> 
<dd>The banner string used in POP3 greeting message.</dd> 
<dt><i>pop3(s)_hostname HOST</i></dt> 
<dd>The hostname used in POP3 greeting message.</dd> 
<dt><i>pop3(s)_mbox_maxmails NUMBER</i></dt> 
<dd>Maximum number of e-mails to select from supplied mbox files for creation of random POP3 mailbox.</dd> 
<dt><i>pop3(s)_mbox_reread NUMBER</i></dt> 
<dd>Re-read supplied mbox files if POP3 service was inactive for &lt;NUMBER&gt; seconds.</dd> 
<dt><i>pop3(s)_mbox_rebuild NUMBER</i></dt> 
<dd>Rebuild random POP3 mailbox if POP3 service was inactive for &lt;NUMBER&gt; seconds.</dd> 
<dt><i>pop3(s)_auth_reversibleonly [YES|NO]</i></dt> 
<dd>Only offer authentication mechanisms which allow reversing the authentication information sent by a client to clear text username/password.</dd> 
<dt><i>pop3(s)_enable_apop [YES|NO]</i></dt> 
<dd>Turn APOP on or off.</dd> 
<dt><i>pop3(s)_enable_capabilities [YES|NO]</i></dt> 
<dd>Turn support for pop3 capabilities on or off.</dd> 
<dt><i>pop3(s)_capability CAPABILITY [PARAMETER(S)]</i></dt> 
<dd>POP3 capabilities offered to client.</dd>
</dl> <h2>ADDITIONAL FTP(S) OPTIONS</h2>
<dl> 
<dt><i>ftp(s)_banner STRING</i></dt> 
<dd>The banner string used in FTP greeting message.</dd> 
<dt><i>ftp(s)_version STRING</i></dt> 
<dd>Version string to return in replies to the STAT command.</dd> 
<dt><i>ftp(s)_recursive_delete [YES|NO]</i></dt> 
<dd>Allow recursive deletion of directories, even if they are not empty.</dd> 
<dt><i>ftp(s)_max_filesize NUMBER</i></dt> 
<dd>Size limit for uploaded files in bytes.</dd>
</dl> <h2>ADDITIONAL TFTP OPTIONS</h2>
<dl> 
<dt><i>tftp_allow_overwrite [YES|NO]</i></dt> 
<dd>Allow overwriting of existing files.</dd> 
<dt><i>tftp_max_filesize NUMBER</i></dt> 
<dd>Size limit for uploaded files in bytes.</dd> 
<dt><i>tftp_enable_options [YES|NO]</i></dt> 
<dd>Turn support for tftp options on or off.</dd> 
<dt><i>tftp_option OPTION PARAMETER(S)</i></dt> 
<dd>TFTP options offered to client.</dd>
</dl> <h2>ADDITIONAL NTP OPTIONS</h2>
<dl> 
<dt><i>ntp_server_ip IP-ADDRESS</i></dt> 
<dd>The IP address to return in NTP replies.</dd> 
<dt><i>ntp_strict_checks [YES|NO]</i></dt> 
<dd>Turn strict checks for client packets on or off.</dd>
</dl> <h2>ADDITIONAL IRC OPTIONS</h2>
<dl> 
<dt><i>irc_fqdn_hostname FQDN_HOST</i></dt> 
<dd>The FQDN hostname used for IRC.</dd> 
<dt><i>irc_version STRING</i></dt> 
<dd>Version string to return.</dd>
</dl> <h2>ADDITIONAL DUMMY OPTIONS</h2>
<dl> 
<dt><i>dummy_banner STRING</i></dt> 
<dd>Banner string sent to client if no data has been received for <b>dummy_banner_wait</b> seconds since the client has established the connection. If set to an empty string (&quot;&quot;), only CRLF will be sent. This option only takes effect if <b>dummy_banner_wait</b> is not set to '0'.</dd> 
<dt><i>dummy_banner_wait NUMBER</i></dt> 
<dd>Number of seconds to wait for client sending any data after establishing a new connection. If no data has been received within this amount of time, <b>dummy_banner</b> will be sent to the client. Setting to '0' disables sending of a banner string.</dd>
</dl> <h2>REDIRECT OPTIONS</h2>
<dl> 
<dt><i>redirect_enabled [YES|NO]</i></dt> 
<dd>Turn connection redirection on or off.</dd> 
<dt><i>redirect_unknown_services [YES|NO]</i></dt> 
<dd>Redirect connection attempts to unbound ports to dummy service.</dd> 
<dt><i>redirect_external_address IP-ADDRESS</i></dt> 
<dd>IP address used as source address if <b>INetSim</b> acts as a router for redirecting packets to external networks. This option only takes effect if static rules for redirecting packets to external networks are defined (see <b>redirect_static_rule</b>).</dd> 
<dt><i>redirect_static_rule PROTOCOL IP-ADDRESS:PORT IP-ADDRESS:PORT</i></dt> 
<dd>Static mappings for connection redirection.</dd> 
<dt><i>redirect_change_ttl [YES|NO]</i></dt> 
<dd>Change the time-to-live header field to a random value in outgoing IP packets.</dd> 
<dt><i>redirect_exclude_port PROTOCOL:PORT</i></dt> 
<dd>Connections to &lt;service_bind_address&gt; on this port are not redirected.</dd> 
<dt><i>redirect_ignore_bootp [YES|NO]</i></dt> 
<dd>If set to 'yes', BOOTP (DHCP) broadcasts will not be redirected (UDP packets with source address 0.0.0.0, port 68 and destination address 255.255.255.255, port 67 or vice versa).</dd> 
<dt><i>redirect_ignore_netbios [YES|NO]</i></dt> 
<dd>If set to 'yes', NetBIOS broadcasts will not be redirected (UDP packets with source/destination port 137/138 and destination address x.x.x.255 on the local network).</dd> 
<dt><i>redirect_icmp_timestamp [MS|SEC|NO]</i></dt> 
<dd>If set to 'ms', ICMP Timestamp requests will be answered with number of milliseconds since midnight UTC according to faketime. If set to 'sec', ICMP Timestamp requests will be answered with number of seconds since epoch (high order bit of the timestamp will be set to indicate non-standard value). Setting to 'no' disables manipulation of ICMP Timestamp requests.</dd>
</dl> <h2>SSL OPTIONS</h2>
<dl> 
<dt><i>[servicename]_ssl_keyfile FILENAME</i></dt> 
<dd>Name of the SSL private key PEM file. The key MUST NOT be encrypted!</dd> 
<dt><i>[servicename]_ssl_certfile FILENAME</i></dt> 
<dd>Name of the SSL certificate file.</dd> 
<dt><i>[servicename]_ssl_dhfile FILENAME</i></dt> 
<dd>Name of the Diffie-Hellman parameter PEM file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>inetsim</b>(1)</p> <h2>AUTHOR</h2>
<p>Matthias Eckert &lt;me@inetsim.org&gt;, Thomas Hungenberg &lt;th@inetsim.org&gt;</p>
