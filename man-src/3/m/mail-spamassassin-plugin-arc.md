---
title: "Mail::SpamAssassin::Plugin::ARC(3)"
name: "mail-spamassassin-plugin-arc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-arc/"
description: "Mail::SpamAssassin::Plugin::ARC – perform ARC verification tests"
---

<p>Mail::SpamAssassin::Plugin::ARC – perform ARC verification tests</p> <h2>SYNOPSIS</h2>
<pre><code> loadplugin Mail::SpamAssassin::Plugin::ARC [/path/to/ARC.pm]
 full   ARC_SIGNED            eval:check_arc_signed()
 full   ARC_VALID             eval:check_arc_valid()
 full   ARC_TRUSTED           eval:check_arc_trusted()</code></pre><h2>DESCRIPTION</h2>
<p>This SpamAssassin plugin implements ARC (Authenticated Received Chain) verification as described by RFC 8617.</p>
<p>If the &quot;AuthRes&quot; plugin is loaded and has parsed &quot;arc=&quot; results from Authentication-Results headers, those results will be re-used and native verification is skipped. Otherwise, the plugin performs its own cryptographic verification using the &quot;Mail::DKIM::ARC::Verifier&quot; module (version 0.50 or later required).</p> <h2>SEE ALSO</h2>
<p>&quot;Mail::DKIM&quot; <b>Mail::SpamAssassin::Plugin</b>(3)</p>

<pre>  https://www.rfc-editor.org/rfc/rfc8617
</pre> <h2>USER SETTINGS</h2>
<dl> 
<dt>arc_timeout n (default: 5)</dt> 
<dd>Timeout in seconds for ARC signature verification. If Mail::DKIM cannot complete verification within this time, the ARC check will be aborted.</dd> 
<dt>arc_trusted_sealers domain1 domain2 ...</dt> 
<dd>Specify domains that are trusted as ARC sealers. When the ARC chain is cryptographically valid, the plugin will parse ARC-Authentication-Results headers from trusted sealers and make them available to other plugins (such as DMARC) via &quot;$pms-&gt;{arc_auth_results}&quot;. ARC instances sealed by untrusted domains are ignored. <p>If no trusted sealers are configured, ARC-Authentication-Results headers will not be parsed.</p> <p>Can be specified multiple times, additional entries are appended.</p>  <pre>  arc_trusted_sealers google.com microsoft.com
  arc_trusted_sealers yahoo.com
    </pre> </dd>
</dl>
