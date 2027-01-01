---
title: "Mail::SpamAssassin::Plugin::Pyzor(3)"
name: "mail-spamassassin-plugin-pyzor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-pyzor/"
description: "Mail::SpamAssassin::Plugin::Pyzor – perform Pyzor check of messages"
---

<p>Mail::SpamAssassin::Plugin::Pyzor – perform Pyzor check of messages</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::Pyzor</code></pre><h2>DESCRIPTION</h2>
<p>Pyzor is a collaborative, networked system to detect and block spam using identifying digests of messages.</p>
<p>See http://pyzor.org/ for more information about Pyzor.</p> <h2>USER SETTINGS</h2>
<dl> 
<dt>use_pyzor (0|1)		(default: 1)</dt> 
<dd>Whether to use Pyzor, if it is available.</dd> 
<dt>pyzor_count_min NUMBER	(default: 5)</dt> 
<dd>This option sets how often a message's body checksum must have been reported to the Pyzor server before SpamAssassin will consider the Pyzor check as matched. <p>As most clients should not be auto-reporting these checksums, you should set this to a relatively low value, e.g. 5.</p> </dd> 
<dt>pyzor_welcomelist_min NUMBER	(default: 10)</dt> 
<dd>Previously pyzor_whitelist_min which will work interchangeably until 4.1. <p>This option sets how often a message's body checksum must have been welcomelisted to the Pyzor server for SpamAssassin to consider ignoring the result. Final decision is made by pyzor_welcomelist_factor.</p> </dd> 
<dt>pyzor_welcomelist_factor NUMBER	(default: 0.2)</dt> 
<dd>Previously pyzor_whitelist_factor which will work interchangeably until 4.1. <p>Ignore Pyzor result if REPORTCOUNT x NUMBER &gt;= pyzor_welcomelist_min. For default setting this means: 50 reports requires 10 welcomelistings.</p> </dd>
</dl> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>pyzor_fork (0|1)		(default: 1)</dt> 
<dd>Instead of running Pyzor synchronously, fork separate process for it and read the results in later (similar to async DNS lookups). Increases throughput. Considered experimental on Windows, where default is 0.</dd> 
<dt>pyzor_perl (0|1) (default: 0)</dt> 
<dd>Instead of running Pyzor client, use a pure Perl client.</dd> 
<dt>pyzor_timeout n		(default: 5)</dt> 
<dd>How many seconds you wait for Pyzor to complete, before scanning continues without the Pyzor results. A numeric value is optionally suffixed by a time unit (s, m, h, d, w, indicating seconds (default), minutes, hours, days, weeks). <p>You can configure Pyzor to have its own per-server timeout. Set this plugin's timeout with that in mind. This plugin's timeout is a maximum ceiling. If Pyzor takes longer than this to complete its communication with all servers, no results are used by SpamAssassin.</p> <p>Pyzor servers do not yet synchronize their servers, so it can be beneficial to check and report to more than one. See the pyzor-users mailing list for alternate servers that are not published via 'pyzor discover'.</p> <p>If you are using multiple Pyzor servers, a good rule of thumb would be to set the SpamAssassin plugin's timeout to be the same or just a bit more than the per-server Pyzor timeout (e.g., 3.5 and 2 for two Pyzor servers). If more than one of your Pyzor servers is always timing out, consider removing one of them.</p> </dd> 
<dt>pyzor_options options</dt> 
<dd>Specify additional options to the <b>pyzor</b>(1) command. Please note that only characters in the range [0-9A-Za-z =,._/-] are allowed for security reasons.</dd> 
<dt>pyzor_path STRING</dt> 
<dd>This option tells SpamAssassin specifically where to find the &quot;pyzor&quot; client instead of relying on SpamAssassin to find it in the current PATH. Note that if <i>taint mode</i> is enabled in the Perl interpreter, you should use this, as the current PATH will have been cleared.</dd> 
<dt>pyzor_server_file FILE</dt> 
<dd>Pyzor servers configuration file path, used by Pyzor Perl implementation. By default Pyzor will connect to public.pyzor.org on port 24441.</dd>
</dl>
