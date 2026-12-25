---
title: "trivial-rewrite(8)"
name: "trivial-rewrite"
section: "8"
letter: "t"
url: "/docs/linux/man/8-trivial-rewrite/"
description: "trivial-rewrite – Postfix address rewriting and resolving daemon"
---

<p>trivial-rewrite – Postfix address rewriting and resolving daemon</p> <h2>SYNOPSIS</h2>
<pre><code>trivial-rewrite [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) daemon processes three types of client service requests:</p>
<dl> 
<dt><b>rewrite </b><i>context address</i></dt> 
<dd>Rewrite an address to standard form, according to the address rewriting context:</dd>
</dl> <dl> 
<dt><b>local</b></dt> 
<dd>Append the domain names specified with <b>$myorigin</b> or <b>$mydomain</b> to incomplete addresses; do <b>swap_bangpath</b> and <b>allow_percent_hack</b> processing as described below, and strip source routed addresses (<i>@site,@site:user@domain</i>) to <i>user@domain</i> form.</dd> 
<dt><b>remote</b></dt> 
<dd>Append the domain name specified with <b>$remote_header_rewrite_domain</b> to incomplete addresses. Otherwise the result is identical to that of the <b>local</b> address rewriting context. This prevents Postfix from appending the local domain to spam from poorly written remote clients.</dd>
</dl> <dl> 
<dt><b>resolve </b><i>sender</i> <i>address</i></dt> 
<dd>Resolve the address to a (<i>transport</i>, <i>nexthop</i>, <i>recipient</i>, <i>flags</i>) quadruple. The meaning of the results is as follows:</dd>
</dl> <dl> 
<dt><i>transport</i></dt> 
<dd>The delivery agent to use. This is the first field of an entry in the <b>master.cf</b> file.</dd> 
<dt><i>nexthop</i></dt> 
<dd>The host to send to and optional delivery method information.</dd> 
<dt><i>recipient</i></dt> 
<dd>The envelope recipient address that is passed on to <i>nexthop</i>.</dd> 
<dt><i>flags</i></dt> 
<dd>The address class, whether the address requires relaying, whether the address has problems, and whether the request failed.</dd>
</dl> <dl> 
<dt><b>verify </b><i>sender</i> <i>address</i></dt> 
<dd>Resolve the address for address verification purposes.</dd>
</dl> <h2>SERVER PROCESS MANAGEMENT</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) servers run under control by the Postfix <a href="/docs/linux/man/8-master/">master</a>(8) server. Each server can handle multiple simultaneous connections. When all servers are busy while a client connects, the master creates a new server process, provided that the trivial-rewrite server process limit is not exceeded. Each trivial-rewrite server terminates after serving at least <b>$max_use</b> clients of after <b>$max_idle</b> seconds of idle time.</p> <h2>STANDARDS</h2>
<pre></pre>
<p>None. The command does not interact with the outside world.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) daemon is not security sensitive. By default, this daemon does not talk to remote or local users. It can run at a fixed low privilege in a chrooted environment.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>On busy mail systems a long time may pass before a <b>main.cf</b> change affecting <b><a href="/docs/linux/man/8-trivial-rewrite/">trivial-rewrite</a></b>(8) is picked up. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>COMPATIBILITY CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>resolve_dequoted_address (yes)</b></dt> 
<dd>Resolve a recipient address safely instead of correctly, by looking inside quotes.</dd>
</dl>
<p>Available with Postfix version 2.1 and later:</p>
<dl> 
<dt><b>resolve_null_domain (no)</b></dt> 
<dd>Resolve an address that ends in the &quot;@&quot; null domain as if the local hostname were specified, instead of rejecting the address as invalid.</dd>
</dl>
<p>Available with Postfix version 2.3 and later:</p>
<dl> 
<dt><b>resolve_numeric_domain (no)</b></dt> 
<dd>Resolve &quot;user@ipaddress&quot; as &quot;user@[ipaddress]&quot;, instead of rejecting the address as invalid.</dd>
</dl>
<p>Available with Postfix version 2.5 and later:</p>
<dl> 
<dt><b>allow_min_user (no)</b></dt> 
<dd>Allow a sender or recipient address to have `-' as the first character.</dd>
</dl> <h2>ADDRESS REWRITING CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>myorigin ($myhostname)</b></dt> 
<dd>The domain name that locally-posted mail appears to come from, and that locally posted mail is delivered to.</dd> 
<dt><b>allow_percent_hack (yes)</b></dt> 
<dd>Enable the rewriting of the form &quot;user%domain&quot; to &quot;user@domain&quot;.</dd> 
<dt><b>append_at_myorigin (yes)</b></dt> 
<dd>With locally submitted mail, append the string &quot;@$myorigin&quot; to mail addresses without domain information.</dd> 
<dt><b>append_dot_mydomain (Postfix &gt;= 3.0: no, Postfix &lt; 3.0: yes)</b></dt> 
<dd>With locally submitted mail, append the string &quot;.$mydomain&quot; to addresses that have no &quot;.domain&quot; information.</dd> 
<dt><b>recipient_delimiter (empty)</b></dt> 
<dd>The set of characters that can separate an email address localpart, user name, or a .forward file name from its extension.</dd> 
<dt><b>swap_bangpath (yes)</b></dt> 
<dd>Enable the rewriting of &quot;site!user&quot; into &quot;user@site&quot;.</dd>
</dl>
<p>Available in Postfix 2.2 and later:</p>
<dl> 
<dt><b>remote_header_rewrite_domain (empty)</b></dt> 
<dd>Rewrite or add message headers in mail from remote clients if the remote_header_rewrite_domain parameter value is non-empty, updating incomplete addresses with the domain specified in the remote_header_rewrite_domain parameter, and adding missing headers.</dd>
</dl> <h2>ROUTING CONTROLS</h2>
<pre></pre>
<p>The following is applicable to Postfix version 2.0 and later. Earlier versions do not have support for: virtual_transport, relay_transport, virtual_alias_domains, virtual_mailbox_domains or proxy_interfaces.</p>
<dl> 
<dt><b>local_transport (local:$myhostname)</b></dt> 
<dd>The default mail delivery transport and next-hop destination for final delivery to domains listed with mydestination, and for [ipaddress] destinations that match $inet_interfaces or $proxy_interfaces.</dd> 
<dt><b>virtual_transport (virtual)</b></dt> 
<dd>The default mail delivery transport and next-hop destination for final delivery to domains listed with $virtual_mailbox_domains.</dd> 
<dt><b>relay_transport (relay)</b></dt> 
<dd>The default mail delivery transport and next-hop destination for the relay domain address class: recipient domains that match $relay_domains.</dd> 
<dt><b>default_transport (smtp)</b></dt> 
<dd>The default mail delivery transport and next-hop destination for the default domain class: recipient domains that do not match $mydestination, $inet_interfaces, $proxy_interfaces, $virtual_alias_domains, $virtual_mailbox_domains, or $relay_domains.</dd> 
<dt><b>parent_domain_matches_subdomains (see 'postconf -d' output)</b></dt> 
<dd>A list of Postfix features where the pattern &quot;example.com&quot; also matches subdomains of example.com, instead of requiring an explicit &quot;.example.com&quot; pattern.</dd> 
<dt><b>relayhost (empty)</b></dt> 
<dd>The next-hop destination(s) for non-local mail; takes precedence over non-local domains in recipient addresses.</dd> 
<dt><b>transport_maps (empty)</b></dt> 
<dd>Optional lookup tables with mappings from recipient address to (message delivery transport, next-hop destination).</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>sender_dependent_relayhost_maps (empty)</b></dt> 
<dd>A sender-dependent override for the global relayhost parameter setting.</dd>
</dl>
<p>Available in Postfix version 2.5 and later:</p>
<dl> 
<dt><b>empty_address_relayhost_maps_lookup_key (&lt;&gt;)</b></dt> 
<dd>The sender_dependent_relayhost_maps search string that will be used instead of the null sender address.</dd>
</dl>
<p>Available in Postfix version 2.7 and later:</p>
<dl> 
<dt><b>empty_address_default_transport_maps_lookup_key (&lt;&gt;)</b></dt> 
<dd>The sender_dependent_default_transport_maps search string that will be used instead of the null sender address.</dd> 
<dt><b>sender_dependent_default_transport_maps (empty)</b></dt> 
<dd>A sender-dependent override for the global default_transport parameter setting.</dd>
</dl> <h2>ADDRESS VERIFICATION CONTROLS</h2>
<pre></pre>
<p>Postfix version 2.1 introduces sender and recipient address verification. This feature is implemented by sending probe email messages that are not actually delivered. By default, address verification probes use the same route as regular mail. To override specific aspects of message routing for address verification probes, specify one or more of the following:</p>
<dl> 
<dt><b>address_verify_local_transport ($local_transport)</b></dt> 
<dd>Overrides the local_transport parameter setting for address verification probes.</dd> 
<dt><b>address_verify_virtual_transport ($virtual_transport)</b></dt> 
<dd>Overrides the virtual_transport parameter setting for address verification probes.</dd> 
<dt><b>address_verify_relay_transport ($relay_transport)</b></dt> 
<dd>Overrides the relay_transport parameter setting for address verification probes.</dd> 
<dt><b>address_verify_default_transport ($default_transport)</b></dt> 
<dd>Overrides the default_transport parameter setting for address verification probes.</dd> 
<dt><b>address_verify_relayhost ($relayhost)</b></dt> 
<dd>Overrides the relayhost parameter setting for address verification probes.</dd> 
<dt><b>address_verify_transport_maps ($transport_maps)</b></dt> 
<dd>Overrides the transport_maps parameter setting for address verification probes.</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>address_verify_sender_dependent_relayhost_maps ($sender_dependent_relayhost_maps)</b></dt> 
<dd>Overrides the sender_dependent_relayhost_maps parameter setting for address verification probes.</dd>
</dl>
<p>Available in Postfix version 2.7 and later:</p>
<dl> 
<dt><b>address_verify_sender_dependent_default_transport_maps ($sender_dependent_default_transport_maps)</b></dt> 
<dd>Overrides the sender_dependent_default_transport_maps parameter setting for address verification probes.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>empty_address_recipient (MAILER-DAEMON)</b></dt> 
<dd>The recipient of mail addressed to the null address.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>relocated_maps (empty)</b></dt> 
<dd>Optional lookup tables with new contact information for users or domains that no longer exist.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>show_user_unknown_table_name (yes)</b></dt> 
<dd>Display the name of the recipient table in the &quot;User unknown&quot; responses.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix version 2.0 and later:</p>
<dl> 
<dt><b>helpful_warnings (yes)</b></dt> 
<dd>Log warnings about problematic configuration settings, and provide helpful suggestions.</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postconf(5), configuration parameters
transport(5), transport table format
relocated(5), format of the &quot;user has moved&quot; table
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ADDRESS_CLASS_README, Postfix address classes howto
ADDRESS_VERIFICATION_README, Postfix address verification</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
