---
title: "Mail::SpamAssassin::Plugin::WLBLEval(3)"
name: "mail-spamassassin-plugin-wlbleval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-wlbleval/"
description: "Mail::SpamAssassin::Plugin::WLBLEval – SpamAssassin plugin for blocklist and welcomelist evaluation"
---

<p>Mail::SpamAssassin::Plugin::WLBLEval – SpamAssassin plugin for blocklist and welcomelist evaluation</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin Mail::SpamAssassin::Plugin::WLBLEval
  # In your rules:
  header   FROM_IN_BLOCKLIST   eval:check_from_in_blocklist()
  header   TO_IN_WELCOMELIST   eval:check_to_in_welcomelist()</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides functions for blocklists and welcomelists for sender and recipient addresses, as well as URI host lists. It supports matching by address, domain, and relay information.</p> <h2>METHODS</h2>
<dl> 
<dt><b>check_from_in_blocklist()</b></dt> 
<dd>Checks if the sender address is in the blocklist.</dd> 
<dt><b>check_to_in_blocklist()</b></dt> 
<dd>Checks if the recipient address is in the blocklist.</dd> 
<dt><b>check_to_in_welcomelist()</b></dt> 
<dd>Checks if the recipient address is in the welcomelist.</dd> 
<dt><b>check_to_in_more_spam()</b></dt> 
<dd>Checks if the recipient address is in the more_spam_to list.</dd> 
<dt><b>check_to_in_all_spam()</b></dt> 
<dd>Checks if the recipient address is in the all_spam_to list.</dd> 
<dt>check_from_in_list($list)</dt> 
<dd>Checks if the sender address is in the specified list.</dd> 
<dt>check_replyto_in_list($list)</dt> 
<dd>Checks if the Reply-To address is in the specified list.</dd> 
<dt>check_wb_list($params)</dt> 
<dd>Checks if an address is in a welcomelist or blocklist, based on parameters.</dd> 
<dt>check_to_in_list($list)</dt> 
<dd>Checks if the recipient address is in the specified list.</dd> 
<dt><b>check_from_in_welcomelist()</b></dt> 
<dd>Checks if the sender address is in the welcomelist.</dd> 
<dt><b>check_forged_in_welcomelist()</b></dt> 
<dd>Checks if the sender address is forged with respect to the welcomelist.</dd> 
<dt><b>check_from_in_default_welcomelist()</b></dt> 
<dd>Checks if the sender address is in the default welcomelist.</dd> 
<dt><b>check_forged_in_default_welcomelist()</b></dt> 
<dd>Checks if the sender address is forged with respect to the default welcomelist.</dd> 
<dt><b>check_mailfrom_matches_rcvd()</b></dt> 
<dd>Checks if the envelope sender domain matches the relay domain.</dd> 
<dt><b>check_uri_host_in_blocklist()</b></dt> 
<dd>Checks if any URI host is in the blocklist.</dd> 
<dt><b>check_uri_host_in_welcomelist()</b></dt> 
<dd>Checks if any URI host is in the welcomelist.</dd> 
<dt>check_uri_host_listed($subname)</dt> 
<dd>Checks if any URI host is listed in the specified list.</dd>
</dl>
