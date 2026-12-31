---
title: "postgrey(8)"
name: "postgrey"
section: "8"
letter: "p"
url: "/docs/linux/man/8-postgrey/"
description: "postgrey – Postfix Greylisting Policy Server"
---

<p>postgrey – Postfix Greylisting Policy Server</p> <h2>SYNOPSIS</h2>
<p>postgrey [options...]</p><pre><code> -h, --help              display this help and exit
     --version           output version information and exit
 -v, --verbose           increase verbosity level
     --syslog-facility   Syslog facility to use (default mail)
 -q, --quiet             decrease verbosity level
 -u, --unix=PATH         listen on unix socket PATH
     --socketmode=MODE   unix socket permission (default 0666)
 -i, --inet=[HOST:]PORT  listen on PORT, localhost if HOST is not specified
 -d, --daemonize         run in the background
     --pidfile=PATH      put daemon pid into this file
     --user=USER         run as USER (default: postgrey)
     --group=GROUP       run as group GROUP (default: postgrey)
     --dbdir=PATH        put db files in PATH (default: /var/lib/postgrey)
     --delay=N           greylist for N seconds (default: 300)
     --max-age=N         delete entries older than N days since the last time
                         that they have been seen (default: 35)
     --retry-window=N    allow only N days for the first retrial (default: 2)
                         append 'h' if you want to specify it in hours
     --greylist-action=A if greylisted, return A to Postfix (default: DEFER_IF_PERMIT)
     --greylist-text=TXT response when a mail is greylisted
                         (default: Greylisted + help url, see below)
     --lookup-by-subnet  strip the last N bits from IP addresses, determined by ipv4cidr and ipv6cidr (default)
     --ipv4cidr=N        What cidr to use for the subnet on IPv4 addresses when using lookup-by-subnet (default: 24)
     --ipv6cidr=N        What cidr to use for the subnet on IPv6 addresses when using lookup-by-subnet (default: 64)
     --lookup-by-host    do not strip the last 8 bits from IP addresses
     --privacy           store data using one-way hash functions
     --hostname=NAME     set the hostname (default: `hostname`)
     --exim              don't reuse a socket for more than one query (exim compatible)
     --whitelist-clients=FILE     default: /etc/postgrey/whitelist_clients
     --whitelist-recipients=FILE  default: /etc/postgrey/whitelist_recipients
     --auto-whitelist-clients=N   whitelist host after first successful delivery
                                  N is the minimal count of mails before a client is 
                                  whitelisted (turned on by default with value 5)
                                  specify N=0 to disable.
     --listen-queue-size=N        allow for N waiting connections to our socket
     --x-greylist-header=TXT      header when a mail was delayed by greylisting
                                  default: X-Greylist: delayed &lt;seconds&gt; seconds by postgrey-&lt;version&gt; at &lt;server&gt;; &lt;date&gt;
 Note that the --whitelist-x options can be specified multiple times,
 and that per default /etc/postgrey/whitelist_clients.local and
 /etc/postgrey/whitelist_recipients.local are also read, so that you can put
 there local entries.</code></pre><h2>DESCRIPTION</h2>
<p>Postgrey is a Postfix policy server implementing greylisting.</p>
<p>When a request for delivery of a mail is received by Postfix via SMTP, the triplet &quot;CLIENT_IP&quot; / &quot;SENDER&quot; / &quot;RECIPIENT&quot; is built. If it is the first time that this triplet is seen, or if the triplet was first seen less than <i>delay</i> seconds (300 is the default), then the mail gets rejected with a temporary error. Hopefully spammers or viruses will not try again later, as it is however required per RFC.</p>
<p>Note that you shouldn't use the --lookup-by-host option unless you know what you are doing: there are a lot of mail servers that use a pool of addresses to send emails, so that they can change IP every time they try again. That's why without this option postgrey will strip the last byte of the IP address when doing lookups in the database.</p> <h3>Installation</h3>
<ul> <li>Create a &quot;postgrey&quot; user and the directory where to put the database <i>dbdir</i> (default: &quot;/var/lib/postgrey&quot;)</li> <li>Write an init script to start postgrey at boot and start it. Like this for example:  <pre> postgrey --inet=10023 -d
    </pre> <p><i>contrib/postgrey.init</i> in the postgrey source distribution includes a LSB-compliant init script by Adrian von Bidder for the Debian system.</p> </li> <li>Put something like this in /etc/main.cf:  <pre> smtpd_recipient_restrictions =
               permit_mynetworks
               ...
               reject_unauth_destination
               check_policy_service inet:127.0.0.1:10023
    </pre> </li> <li>Install the provided whitelist_clients and whitelist_recipients in /etc/postgrey.</li> <li>Put in /etc/postgrey/whitelist_recipients users that do not want greylisting.</li>
</ul> <h3>Whitelists</h3>
<p>Whitelists allow you to specify client addresses or recipient address, for which no greylisting should be done. Per default postgrey will read the following files:</p>

<pre> /etc/postgrey/whitelist_clients
 /etc/postgrey/whitelist_clients.local
 /etc/postgrey/whitelist_recipients
 /etc/postgrey/whitelist_recipients.local
</pre>
<p>You can specify alternative paths with the --whitelist-x options.</p>
<p>Postgrey whitelists follow similar syntax rules as Postfix access tables. The following can be specified for <b>recipient addresses</b>:</p>
<dl> 
<dt>domain.addr</dt> 
<dd>&quot;domain.addr&quot; domain and subdomains.</dd> 
<dt>name@</dt> 
<dd>&quot;name@.*&quot; and extended addresses &quot;name+blabla@.*&quot;.</dd> 
<dt>name@domain.addr</dt> 
<dd>&quot;name@domain.addr&quot; and extended addresses.</dd> 
<dt>/regexp/</dt> 
<dd>anything that matches &quot;regexp&quot; (the full address is matched).</dd>
</dl>
<p>The following can be specified for <b>client addresses</b>:</p>
<dl> 
<dt>domain.addr</dt> 
<dd>&quot;domain.addr&quot; domain and subdomains.</dd> 
<dt>IP1.IP2.IP3.IP4</dt> 
<dd>IP address IP1.IP2.IP3.IP4. You can also leave off one number, in which case only the first specified numbers will be checked.</dd> 
<dt>IP1.IP2.IP3.IP4/MASK</dt> 
<dd>CIDR-syle network. Example: 192.168.1.0/24</dd> 
<dt>/regexp/</dt> 
<dd>anything that matches &quot;regexp&quot; (the full address is matched).</dd>
</dl> <h3>Auto-whitelisting clients</h3>
<p>With the option --auto-whitelist-clients a client IP address will be automatically whitelisted if the following conditions are met:</p>
<ul> <li>At least 5 successful attempts of delivering a mail (after greylisting was done). That number can be changed by specifying a number after the --auto-whitelist-clients argument. Only one attempt per hour counts.</li> <li>The client was last seen before --max-age days (35 per default).</li>
</ul> <h3>Greylist Action</h3>
<p>To set the action to be returned to postfix when a message fails postgrey's tests and should be deferred, use the --greylist-action=ACTION option.</p>
<p>By default, postgrey returns DEFER_IF_PERMIT, which causes postfix to check the rest of the restrictions and defer the message only if it would otherwise be accepted. A delay action of 451 causes postfix to always defer the message with an SMTP reply code of 451 (temp fail).</p>
<p>See the postfix manual page <b><a href="/docs/linux/man/5-access/">access</a></b>(5) for a discussion of the actions allowed.</p> <h3>Greylist Text</h3>
<p>When a message is greylisted, an error message like this will be sent at the SMTP-level:</p>

<pre> Greylisted, see http://postgrey.schweikert.ch/help/example.com.html
</pre>
<p>Usually no user should see that error message and the idea of that URL is to provide some help to system administrators seeing that message or users of broken mail clients which try to send mails directly and get a greylisting error. Note that the default help-URL contains the original recipient domain (example.com), so that domain-specific help can be presented to the user (on the default page it is said to contact postmaster@example.com)</p>
<p>You can change the text (and URL) with the <b>--greylist-text</b> parameter. The following special variables will be replaced in the text:</p>
<dl> 
<dt>%s</dt> 
<dd>How many seconds left until the greylisting is over (300).</dd> 
<dt>%r</dt> 
<dd>Mail-domain of the recipient (example.com).</dd>
</dl> <h3>Greylist Header</h3>
<p>When a message is greylisted, an additional header can be prepended to the header section of the mail:</p>

<pre> X-Greylist: delayed %t seconds by postgrey-%v at %h; %d
</pre>
<p>You can change the text with the <b>--x-greylist-header</b> parameter. The following special variables will be replaced in the text:</p>
<dl> 
<dt>%t</dt> 
<dd>How many seconds the mail has been delayed due to greylisting.</dd> 
<dt>%v</dt> 
<dd>The version of postgrey.</dd> 
<dt>%d</dt> 
<dd>The date.</dd> 
<dt>%h</dt> 
<dd>The host.</dd>
</dl> <h3>Privacy</h3>
<p>The --privacy option enable the use of a SHA1 hash function to store IPs and emails in the greylisting database. This will defeat straight forward attempts to retrieve mail user behaviours.</p> <h3>SEE ALSO</h3>
<p>See &lt;http://www.greylisting.org/&gt; for a description of what greylisting is and &lt;http://www.postfix.org/SMTPD_POLICY_README.html&gt; for a description of how Postfix policy servers work.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2007 by ETH Zurich. All rights reserved. Copyright (c) 2007 by Open Systems AG. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>David Schweikert &lt;david@schweikert.ch&gt;</p>
