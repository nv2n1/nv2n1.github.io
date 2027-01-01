---
title: "Mail::SpamAssassin::Plugin::SPF(3)"
name: "mail-spamassassin-plugin-spf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-spf/"
description: "Mail::SpamAssassin::Plugin::SPF – perform SPF verification tests"
---

<p>Mail::SpamAssassin::Plugin::SPF – perform SPF verification tests</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::SPF</code></pre><h2>DESCRIPTION</h2>
<p>This plugin checks a message against Sender Policy Framework (SPF) records published by the domain owners in DNS to fight email address forgery and make it easier to identify spams.</p>
<p>SPF results are obtained using the following priority:</p>
<p>1. Results from the AuthRes plugin (if loaded and SPF results available) 2. Received-SPF headers from internal hosts 3. DNS lookups via Mail::SPF (last resort)</p>
<p>It's recommended to use MTA filter (pypolicyd-spf / spf-engine etc), so this plugin can reuse existing results. Otherwise throughput could suffer, DNS lookups done by this plugin are not asynchronous.</p> <h2>USER SETTINGS</h2>
<dl> 
<dt>welcomelist_from_spf user@example.com</dt> 
<dd>Previously whitelist_from_spf which will work interchangeably until 4.1. <p>Works similarly to welcomelist_from, except that in addition to matching a sender address, a check against the domain's SPF record must pass. The first parameter is an address to welcomelist, and the second is a string to match the relay's rDNS.</p> <p>Just like welcomelist_from, multiple addresses per line, separated by spaces, are OK. Multiple &quot;welcomelist_from_spf&quot; lines are also OK.</p> <p>The headers checked for welcomelist_from_spf addresses are the same headers used for SPF checks (Envelope-From, Return-Path, X-Envelope-From, etc).</p> <p>Since this welcomelist requires an SPF check to be made, network tests must be enabled. It is also required that your trust path be correctly configured. See the section on &quot;trusted_networks&quot; for more info on trust paths.</p> <p>e.g.</p>  <pre>  welcomelist_from_spf joe@example.com fred@example.com
  welcomelist_from_spf *@example.com
    </pre> </dd> 
<dt>def_welcomelist_from_spf user@example.com</dt> 
<dd>Previously def_whitelist_from_spf which will work interchangeably until 4.1. <p>Same as &quot;welcomelist_from_spf&quot;, but used for the default welcomelist entries in the SpamAssassin distribution. The welcomelist score is lower, because these are often targets for spammer spoofing.</p> </dd> 
<dt>unwelcomelist_from_spf user@example.com</dt> 
<dd>Previously unwhitelist_from_spf which will work interchangeably until 4.1. <p>Used to remove a &quot;welcomelist_from_spf&quot; or &quot;def_welcomelist_from_spf&quot; entry. The specified email address has to match exactly the address previously used.</p> <p>Useful for removing undesired default entries from a distributed configuration by a local or site-specific configuration or by &quot;user_prefs&quot;.</p> </dd>
</dl> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>spf_timeout n		(default: 5)</dt> 
<dd>How many seconds to wait for an SPF query to complete, before scanning continues without the SPF result. A numeric value is optionally suffixed by a time unit (s, m, h, d, w, indicating seconds (default), minutes, hours, days, weeks).</dd> 
<dt>ignore_received_spf_header (0|1)	(default: 0)</dt> 
<dd>By default, to avoid unnecessary DNS lookups, the plugin will try to use the SPF results found in any &quot;Received-SPF&quot; headers it finds in the message that could only have been added by an internal relay. <p>Set this option to 1 to ignore any &quot;Received-SPF&quot; headers present and to have the plugin perform the SPF check itself.</p> <p>Note that unless the plugin finds an &quot;identity=helo&quot;, or some unsupported identity, it will assume that the result is a mfrom SPF check result. The only identities supported are &quot;mfrom&quot;, &quot;mailfrom&quot; and &quot;helo&quot;.</p> </dd> 
<dt>use_newest_received_spf_header (0|1)	(default: 0)</dt> 
<dd>By default, when using &quot;Received-SPF&quot; headers, the plugin will attempt to use the oldest (bottom most) &quot;Received-SPF&quot; headers, that were added by internal relays, that it can parse results from since they are the most likely to be accurate. This is done so that if you have an incoming mail setup where one of your primary MXes doesn't know about a secondary MX (or your MXes don't know about some sort of forwarding relay that SA considers trusted+internal) but SA is aware of the actual domain boundary (internal_networks setting) SA will use the results that are most accurate. <p>Use this option to start with the newest (top most) &quot;Received-SPF&quot; headers, working downwards until results are successfully parsed.</p> </dd> 
<dt>has_check_for_spf_errors</dt> 
<dd>Adds capability check for &quot;if <b>can()</b>&quot; for check_for_spf_permerror, check_for_spf_temperror, check_for_spf_helo_permerror and check_for_spf_helo_permerror</dd> 
<dt>has_check_spf_skipped_noenvfrom</dt> 
<dd>Adds capability check for &quot;if <b>can()</b>&quot; for check_spf_skipped_noenvfrom</dd>
</dl> <dl> 
<dt>check_spf_skipped_noenvfrom</dt> 
<dd>Checks if SPF checks have been skipped because EnvelopeFrom cannot be determined.</dd>
</dl>
