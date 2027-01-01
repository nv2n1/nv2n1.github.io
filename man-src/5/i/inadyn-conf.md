---
title: "inadyn.conf(5)"
name: "inadyn-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-inadyn-conf/"
description: "inadyn.conf – inadyn DDNS client configuration file"
---

<p><code>inadyn.conf</code> – inadyn DDNS client configuration file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>/etc/inadyn.conf</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>inadyn</code> is configured using a simple configuration file. The “#” character marks start of a comment to end of line. The \ character can be used as an escape character.</p>
<dl> 
<dt><code>verify-address = &lt;true</code> | <code>false&gt;</code></dt> 
<dd>By default <code>inadyn</code> verifies both IPv4 and IPv6 addresses, making sure the address is a valid Internet address. Invalid addresses are, e.g., link local, loopback, multicast and known experimental addresses. For more information, see RFC3330. <p>IP address validation can be disabled by setting this option to <code>false</code>.</p> </dd> 
<dt><code>fake-address = &lt;true</code> | <code>false&gt;</code></dt> 
<dd>When using SIGUSR1, to do a forced update, this option can be used to fake an address update with a “random” address in the 203.0.113.0/24 range, example address range from RFC5737, before updating with the actual IP address. This is completely outside spec., but can be useful for people who very rarely, if ever, get an IP address change. Because some DDNS service providers will not register even a forced update if the IP is the same. As a result the user could be deregistered as an inactive user.</dd> 
<dt><code>allow-ipv6 = &lt;true</code> | <code>false&gt;</code></dt> 
<dd><code>Inadyn</code> can get an IPv6 address from an interface, or with an external checkip script. This option controls if IPv6 addresses should be allowed or discarded. By default this option is <var>false</var>, i.e. any IPv6 addresses found are discarded.</dd> 
<dt><code>iface = IFNAME</code></dt> 
<dd>Use network interface <code>IFNAME</code> as source of IP address changes instead of querying an external server. With this option is enabled, the external IP check is disabled and <code>inadyn</code> will send DDNS updates using the IP address of the <code>IFNAME</code> network interface to <i>all</i> DDNS providers listed in the configuration file. This can be useful to register LAN IP addresses, or, when connected directly to a public IP address, to speed up the IP check if the DDNS provider's check-ip servers are slow to respond. <p>This option can also be given as a command line option to <a href="/docs/linux/man/8-inadyn/">inadyn</a>(8), both serve a purpose, use whichever one works for you.</p> </dd> 
<dt><code>iterations = &lt;NUM</code> | <code>0&gt;</code></dt> 
<dd>Set the number of DNS updates. The default is <var>0</var>, which means infinity.</dd> 
<dt><code>period = SEC</code></dt> 
<dd>How often the IP is checked, in seconds. Default: apxrox. 1 minute. Max: 10 days.</dd> 
<dt><code>forced-update = SEC</code></dt> 
<dd>How often the IP should be updated even if it is not changed. The time should be given in seconds. Default is equal to 30 days.</dd> 
<dt><code>secure-ssl = &lt; true</code> | <code>false &gt;</code></dt> 
<dd>If the HTTPS certificate validation fails for a provider <code>inadyn</code> aborts the DDNS update before sending any credentials. When this setting is disabled, i.e. <var>false</var>, then <code>inadyn</code> will only issue a warning. By default this setting is enabled, because security matters.</dd> 
<dt><code>broken-rtc = &lt; true</code> | <code>false &gt;</code></dt> 
<dd>HTTPS certificates are only valid within specified time windows, so on systems without hardware real-time clock and default bootup time far in the past, false-positive validation fail is expected. When this setting is enabled, i.e. <var>true</var>, then <code>inadyn</code> will only issue a warning that the certificate is not valid yet. By default this setting is disabled, because security matters.</dd> 
<dt><code>ca-trust-file = FILE</code></dt> 
<dd>By default <code>inadyn</code> uses the built-in path to the system's trusted CA certificates, both GnuTLS and Open/LibreSSL support this. As a fall-back, in case the API's to load CA certificates from the built-in path fails, <code>inadyn</code> also supports common default paths to Debian and RedHat CA bundles. <p>This setting overrides the built-in paths and fallback locations and provides a way to specify the path to a trusted set of CA certificates, in PEM format, bundled into one file.</p> </dd> 
<dt><code>user-agent = STRING</code></dt> 
<dd>Specify the User-Agent string to send to the DDNS provider on checkip and update requests. Some providers require this field to be set to a specific string, some may be OK with &quot;Mozilla/4.0&quot;. The default is to send &quot;inadyn/VERSION SUPPORTURL&quot;, where VERSION is the current <code>inadyn</code> version, and SUPPORTURL is the upstream support URL. <p>This can also be set on a per-provider basis, see below custom and provider section description.</p> </dd> 
<dt><code>custom some@identifier {}</code></dt> 
<dd>The <code>custom{}</code> and <code>provider{}</code> sections are very similar, except that the custom section allows customizing the DDNS update server details. For more details, see the description for <code>provider{}</code>, below.</dd> 
<dt><code>provider email@ddns-service.tld[:ID] {}</code></dt> 
<dd>The <code>custom{}</code> and <code>provider{}</code> sections are very similar, except that the custom section allows customizing the DDNS update server details. See below list for supported DDNS providers and their <code>email@ddns-service.tld</code> identifiers. <p>To support multiple users of the same DDNS provider, append [:ID] to the provider name. The ID can be any free form string or number as long as the combination is unique.</p> <p>Common settings in custom{} and provider{} sections are:</p> <dl> 
<dt><code>include(&quot;/path/to/file&quot;)</code></dt> 
<dd>Include settings from another file, supports tilde expansion, e.g. ~/.freedns.pw. Any custom{} or provider{} setting can be included, and any amount of include statements may be used.</dd> 
<dt><code>ssl = &lt;true</code> | <code>false&gt;</code></dt> 
<dd>Use HTTPS, both when checking for IP changes and updating the DNS record. Default is to use HTTPS (true).</dd> 
<dt><code>username = USERNAME.</code></dt> 
<dd>The username, if applicable. This might be referred to as hash by some providers.</dd> 
<dt><code>password = PASSWORD</code></dt> 
<dd>The password, if applicable.</dd> 
<dt><code>iface = IFNAME</code></dt> 
<dd>Same as the global setting, but only for this provider. For more information, see above.</dd> 
<dt><code>checkip-server = &lt;default</code> | <code>checkip.example.com[:port]&gt;</code></dt> 
<dd>This setting allows overriding the provider's default checkip server. The <code>default</code> keyword resolves to the built-in default, <code>http://ifconfig.me/ip</code>, which affect not only this setting, but also <code>checkip-path</code> and <code>checkip-ssl</code>. Any other value is the server name to query periodically for IP address changes. The optional :port argument defaults to <var>443</var>, see <code>checkip-ssl</code> for details. <p>This is an optional setting. For <code>provider{}</code> sections it defaults to a pre-defined <code>checkip-server</code> and <code>checkip-path</code> for the given DDNS provider. For <code>custom()</code> DDNS setups it defaults to the built-in default (abvove).</p> </dd> 
<dt><code>checkip-path = /some/checkip/url</code></dt> 
<dd>Optional server path for check IP server, defaults to &quot;/&quot;. When the <code>checkip-server</code> is set to <code>default</code>, this setting is ignored.</dd> 
<dt><code>checkip-ssl = &lt;true</code> | <code>false&gt;</code></dt> 
<dd>This setting usually follows the <code>ssl</code> setting, but can be used to disable HTTPS for the IP address check. This might be needed for some providers that only support HTTPS for the DNS record update. <p>However, when a custom <code>checkip-server</code> is defined for a provider, this setting does <i>not</i> follow the <code>ssl</code> setting. Default is to use HTTPS (true).</p> </dd> 
<dt><code>checkip-command = /path/to/shell/command [optional args]</code></dt> 
<dd>Shell command, or script, for IP address update checking. The command must output a text with the IP address to its standard output. The following environment variables are set: <dl> 
<dt>INADYN_PROVIDER</dt> 
<dd>contains the DDNS provider's full name in form <code>email@ddns-service.tld</code></dd> 
<dt>INADYN_USER</dt> 
<dd>contains user's name</dd> </dl> <p>Example:</p> <pre>checkip-command = &quot;/sbin/ifconfig eth0 | grep 'inet addr'&quot;</pre> <p><code>Inadyn</code> will use the first occurrence in the command's output that looks like an address. Both IPv4 and IPv6 addresses are supported.</p> </dd> 
<dt><code>hostname = HOSTNAME</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>hostname = { HOSTNAME1.name.tld</code>, <code>HOSTNAME2.name.tld }</code></dt> 
<dd>Your hostname alias. To list multiple names, use the second form.</dd> 
<dt><code>user-agent = STRING</code></dt> 
<dd>Same as the global setting, but only for this provider. If omitted it defaults to the global setting, which if unset uses the default <code>inadyn</code> user agent string. For more information, see above.</dd> 
<dt><code>wildcard = &lt;true</code> | <code>false&gt;</code></dt> 
<dd>Enable domain name wildcarding of your domain name, for DDNS providers that support this, e.g. easydns.com and loopia.com. This means that anything typed before your hostname, e.g. www. or ftp., is also updated when your IP changes. Default: disabled. For <code>inadyn</code> &lt; 1.96.3 wildcarding was enabled by default.</dd> 
<dt><code>ttl = SEC</code></dt> 
<dd>Time to live of your domain name. Only works with supported DDNS providers, e.g. cloudflare.com.</dd> 
<dt><code>proxied = &lt;true</code> | <code>false&gt;</code></dt> 
<dd>Proxy DNS origin via provider's CDN network. Only works with supported DDNS providers, e.g. cloudflare.com. Default: false</dd> </dl> </dd> 
<dt><code>provider [email@]ddns-service[.tld] {}</code></dt> 
<dd>Either a unique substring matching the provider, or or one of the exact matches to the following unique provider names:  <dl> 
<dt><code>default@freedns.afraid.org</code></dt> 
<dd>⟨https://freedns.afraid.org⟩</dd> 
<dt><code>ipv4@nsupdate.info</code></dt> 
<dd>⟨https://nsupdate.info⟩</dd> 
<dt><code>default@duckdns.org</code></dt> 
<dd>⟨https://duckdns.org⟩</dd> 
<dt><code>default@freemyip.com</code></dt> 
<dd>⟨https://freemyip.com⟩</dd> 
<dt><code>default@loopia.com</code></dt> 
<dd>⟨https://www.loopia.com⟩</dd> 
<dt><code>default@dyndns.org</code></dt> 
<dd>Connect to ⟨https://www.dyndns.org⟩, i.e., ⟨https://dyn.com⟩</dd> 
<dt><code>default@noip.com</code></dt> 
<dd>⟨https://www.noip.com⟩</dd> 
<dt><code>default@no-ip.com</code></dt> 
<dd>Handled by <code>default@noip.com</code> plugin.</dd> 
<dt><code>default@easydns.com</code></dt> 
<dd>⟨https://www.easydns.com⟩</dd> 
<dt><code>default@dnsomatic.com</code></dt> 
<dd>⟨https://www.dnsomatic.com⟩</dd> 
<dt><code>dyndns@he.net</code></dt> 
<dd>⟨https://dns.he.net⟩</dd> 
<dt><code>default@tunnelbroker.net</code></dt> 
<dd>IPv6 ⟨https://www.tunnelbroker.net⟩ by Hurricane Electric.</dd> 
<dt><code>default@sitelutions.com</code></dt> 
<dd>⟨https://www.sitelutions.com⟩</dd> 
<dt><code>default@dnsexit.com</code></dt> 
<dd>⟨https://www.dnsexit.com⟩</dd> 
<dt><code>default@zoneedit.com</code></dt> 
<dd>⟨https://zoneedit.com⟩</dd> 
<dt><code>default@changeip.com</code></dt> 
<dd>⟨https://www.changeip.com⟩</dd> 
<dt><code>default@dhis.org</code></dt> 
<dd>⟨https://www.dhis.org⟩</dd> 
<dt><code>default@domains.google.com</code></dt> 
<dd>⟨https://domains.google⟩</dd> 
<dt><code>default@ovh.com</code></dt> 
<dd>⟨https://www.ovh.com⟩</dd> 
<dt><code>default@gira.de</code></dt> 
<dd>⟨https://giradns.com⟩</dd> 
<dt><code>default@duiadns.net</code></dt> 
<dd>⟨https://www.duiadns.net⟩</dd> 
<dt><code>default@ddnss.de</code></dt> 
<dd>⟨https://ddnss.de⟩</dd> 
<dt><code>default@dynv6.com</code></dt> 
<dd>⟨https://dynv6.com⟩</dd> 
<dt><code>default@ipv4.dynv6.com</code></dt> 
<dd>⟨https://ipv4.dynv6.com⟩</dd> 
<dt><code>default@spdyn.de</code></dt> 
<dd>⟨https://spdyn.de⟩</dd> 
<dt><code>default@strato.com</code></dt> 
<dd>⟨https://www.strato.com⟩</dd> 
<dt><code>default@cloudxns.net</code></dt> 
<dd>⟨https://www.cloudxns.net⟩</dd> 
<dt><code>dyndns@3322.org</code></dt> 
<dd>⟨https://www.3322.org⟩</dd> 
<dt><code>default@dnspod.cn</code></dt> 
<dd>⟨https://www.dnspod.cn⟩</dd> 
<dt><code>default@dynu.com</code></dt> 
<dd>⟨https://www.dynu.com⟩</dd> 
<dt><code>default@selfhost.de</code></dt> 
<dd>⟨https://www.selfhost.de⟩</dd> 
<dt><code>default@pdd.yandex.ru</code></dt> 
<dd>⟨https://connect.yandex.ru⟩</dd> 
<dt><code>default@cloudflare.com</code></dt> 
<dd>⟨https://www.cloudflare.com⟩</dd> 
<dt><code>default@goip.de</code></dt> 
<dd>⟨https://www.goip.de⟩</dd> </dl> </dd> 
<dt><code>custom some@identifier {}</code></dt> 
<dd>Specific to the custom provider section are the following settings: <dl> 
<dt><code>ddns-server = update.example.com</code></dt> 
<dd>DDNS server name, not the full URL.</dd> 
<dt><code>ddns-path = /update?domain=</code></dt> 
<dd>DDNS server path. By default the hostname is appended to the path, unless <code>append-myip=true</code> is set. Alternatively, <a href="/docs/linux/man/3-printf/">printf</a>(3) like format specifiers may be used for a fully customizable HTTP GET update request. The following format specifiers are currently supported:  <dl> 
<dt><code>%u</code></dt> 
<dd>username</dd> 
<dt><code>%p</code></dt> 
<dd>password, if HTTP basic auth is not used</dd> 
<dt><code>%h</code></dt> 
<dd>hostname</dd> 
<dt><code>%i</code></dt> 
<dd>IP address</dd> </dl> <p>With the following example:</p> <pre>username  = myuser
password  = mypass
ddns-path = &quot;/update?user=%u&amp;password=%p&amp;domain=%h&amp;myip=%i&quot;
hostname  = YOURDOMAIN.TLD</pre> <p>the resulting update URL would be expanded to</p> <pre>/update?user=myuser&amp;password=mypass&amp;domain=YOURDOMAIN.TLD&amp;myip=1.2.3.4</pre> <p>However, the password is usually never sent in clear text in the HTTP GET URL. Most DDNS providers instead rely on HTTP basic auth., which <code>inadyn</code> always relays to the server in the HTTP header of update requests. <code>inadyn.conf</code> v2.1 and later defaults to HTTPS to protect your credentials, but some providers still do not support HTTPS.</p> </dd> 
<dt><code>append-myip = true</code></dt> 
<dd>Append your current IP to the the DDNS server update path. By default this setting is false and the hostname is appended. Unless the <code>ddns-path</code> is given with format specifiers, in which case this setting is unused.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Worth noting below is how two different user accounts can use the same DDNS provider, No-IP.com, by using the concept of instances ':N'.</p> <pre>period         = 300

# Dyn.com
provider dyndns.org {
    username   = account1
    password   = secret1
    hostname   = { &quot;my.example.com&quot;, &quot;other.example.org&quot; }
}

# FreeDNS. Remember the username must be in lower case
# and password (max 16 chars) is case sensitive.
provider freedns {
    username   = lower-case-username
    password   = case-sensitive-pwd
    hostname   = some.example.com
}

# No-IP.com #1
# With multiple usernames at the same provider, index with :#
provider no-ip.com:1 {
    checkip-server = &quot;dynamic.zoneedit.com&quot;
    checkip-path   = &quot;/checkip.html&quot;
    checkip-ssl    = false
    username       = account21
    password       = secret21
    hostname       = example.no-ip.com
}

# No-IP.com #2
provider no-ip.com:2 {
    username   = account22
    password   = secret22
    hostname   = another.no-ip.com
}

# Google Domains - notice use of '@' to update root entry
provider domains.google.com:1 {
    hostname = @.mydomain.com
    username = your_username
    password = your_password
}
# Wildcard subdomains - notice the quoutes (required!)
provider domains.google.com:2 {
    hostname = &quot;*.mydomain.com&quot;
    username = your_username
    password = your_password
}

# Loopia
provider loopia.com {
    wildcard   = true
    username   = account3
    password   = secret3
    hostname   = example.com
}

# ddnss.de
provider ddnss.de {
    username   = your_username
    password   = your_password
    hostname   = your_host.ddnss.de
}

# spdyn.de
provider spdyn.de {
    username   = your_username
    password   = your_password
    hostname   = your_host.spdyn.de
}

# www.strato.com
provider strato.com {
    username   = your_username
    password   = your_password
    hostname   = example.com
}

# dynv6.com update using a custom checkip-command, which works
# if you have access to an Internet-connected interface.  Make
# sure to verify the command works on your system first
allow-ipv6 = true                # required option for IPv6 atm.
provider default@dynv6.com {
    username   = your_token
    password   = not_used
    hostname = { my.dynv6.net }  # second host with comma
    checkip-command = &quot;/sbin/ip -6 addr | grep inet6 | awk -F '[ ]+|/' '{print $3}' | grep -v ^::1 | grep -v ^fe80&quot;
}

# IPv6 account at https://tunnelbroker.net
provider tunnelbroker.net {
    username   = xyzzy
    password   = update-key-in-advanced-tab
    hostname   = tunnel-id
}

# www.freemyip.com
provider freemyip.com {
    password = your_token
    hostname = your_hostname.freemyip.com
}

# www.cloudxns.net
provider cloudxns.net {
    username = your_api_key
    password = your_secret_key
    hostname = yourhost.example.com
}

# www.dnspod.cn
provider dnspod.cn {
    username = your_api_id
    password = your_api_token
    hostname = yourhost.example.com
}

# www.cloudflare.com
provider cloudflare.com {
    username = zone.name
    password = api_token # Create a unique custom api token with the following permissions: Zone.Zone - Read, Zone.DNS - Edit.
    hostname = hostname.zone.name
    ttl = 1 # optional, value of 1 is 'automatic'.
    proxied = false # optional.
}

# www.goip.de
provider goip.de {
    username = username
    password = password
    hostname = hostname.goip.de
}

# www.namecheap.com
custom namecheap {
    username    = YOURDOMAIN.TLD
    password    = mypass
    ddns-server = dynamicdns.park-your-domain.com
    ddns-path   = &quot;/update?domain=%u&amp;password=%p&amp;host=%h&quot;
    hostname    = { &quot;@&quot;, &quot;www&quot;, &quot;test&quot; }
}

# Generic example, check all details for your provider!
custom example {
    username       = myuser
    password       = mypass
    checkip-server = checkip.example.com
    checkip-path   = /
    checkip-ssl    = false
    ddns-server    = update.example.com
    ddns-path      = &quot;/update?hostname=&quot;
    hostname       = myhostname.example.net
}</pre> <p>As of Inadyn 1.99.14 the generic plugin can also be used with providers that require the client's IP in the update request, which for example ⟨https://dyn.com⟩ requires:</p> <pre># This emulates dyndns.org
custom dyn.com {
    username     = DYNUSERNAME
    password     = DYNPASSWORD
    ddns-server  = members.dyndns.org
    ddns-path    = &quot;/nic/update?hostname=YOURHOST.dyndns.org&amp;myip=&quot;
    append-myip  = true
    hostname     = YOURHOST
}</pre> <p>Notice the use of <code>append-myip</code> which differs from above previous examples. Without this option set the default (backwards compatible) behavior is to append the hostname.</p>
<p>An alternative, and perhaps more intuitive approach introduced in Inadyn v2.0, is to use the <a href="/docs/linux/man/3-printf/">printf</a>(3) like format specifiers mentioned previously. The same example look like this:</p> <pre># This emulates dyndns.org
custom dyn.com {
    ssl          = false
    username     = DYNUSERNAME
    password     = DYNPASSWORD
    ddns-server  = members.dyndns.org
    ddns-path    = &quot;/nic/update?hostname=%h.dyndns.org&amp;myip=%i&quot;
    hostname     = YOURHOST
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-inadyn/">inadyn</a>(8)</p>
<p>The <code>inadyn</code> home page is ⟨https://github.com/troglobit/inadyn⟩</p> <h2>AUTHORS</h2>
<p>This manual page was initially written for the <i>Debian GNU/Linux</i> system by Shaul Karl ⟨mailto:shaul@debian.org⟩. Currently maintained by Joachim Wiberg ⟨mailto:troglobit@gmail.com⟩.</p>
