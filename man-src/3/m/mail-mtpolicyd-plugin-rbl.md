---
title: "Mail::MtPolicyd::Plugin::RBL(3)"
name: "mail-mtpolicyd-plugin-rbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-rbl/"
description: "Mail::MtPolicyd::Plugin::RBL – mtpolicyd plugin for checking the client-address against an RBL"
---

<p>Mail::MtPolicyd::Plugin::RBL – mtpolicyd plugin for checking the client-address against an RBL</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin queries a DNS black/white list.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>domain (required)</dt> 
<dd>The domain of the blacklist to query.</dd> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this check.</dd> 
<dt>(uc_)mode (default: reject)</dt> 

</dl> <dl> 
<dt>reject</dt> 
<dd>Reject the message. (reject)</dd> 
<dt>accept</dt> 
<dd>Stop processing an accept this message. (dunno)</dd> 
<dt>passive</dt> 
<dd>Only apply the score if one is given.</dd>
</dl> 
<dl> 
<dt>reject_message (default: delivery from %IP% rejected %INFO%)</dt> 
<dd>A pattern for the reject message if mode is set to 'reject'.</dd> 
<dt>score (default: empty)</dt> 
<dd>Apply this score if the check matched.</dd>
</dl> <h2>EXAMPLE DNS BLACKLIST</h2>
<pre>  &lt;Plugin sorbs.net&gt;
    module = &quot;RBL&quot;
    mode = &quot;passive&quot;
    domain=&quot;dnsbl.sorbs.net&quot;
    score = 5
  &lt;/Plugin&gt;
</pre> <h2>EXAMPLE DNS WHITELIST</h2>
<pre>  &lt;Plugin dnswl.org&gt;
    module = &quot;RBL&quot;
    mode = &quot;accept&quot; # will stop here
    domain=&quot;list.dnswl.org&quot;
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
