---
title: "Mail::MtPolicyd::Plugin::DBL(3)"
name: "mail-mtpolicyd-plugin-dbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-dbl/"
description: "Mail::MtPolicyd::Plugin::DBL – mtpolicyd plugin for checking helo,sender domain,rdns against an DBL"
---

<p>Mail::MtPolicyd::Plugin::DBL – mtpolicyd plugin for checking helo,sender domain,rdns against an DBL</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Will check the sender, helo and reverse_client_name against an domain black list.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>domain (required)</dt> 
<dd>The domain of the blacklist to query.</dd> 
<dt>enabled (default: on)</dt> 
<dd>Set to 'off' to disable plugin. <p>Possible values: on,off</p> </dd> 
<dt>uc_enabled (default: empty)</dt> 
<dd>If specified the give variable within the session will overwrite the value of 'enabled' if set.</dd> 
<dt>(uc_)sender_mode (default: reject), (uc_)helo_name_mode (default: passive), (uc_)reverse_client_name_mode (default: reject)</dt> 
<dd>Should the plugin return an reject if the check matches (reject) or just add an score (passive). <p>Possible values: reject, passive</p> </dd> 
<dt>sender_score (default: 5)</dt> 
 
<dt>helo_name_score (default: 1)</dt> 
 
<dt>reverse_client_name_score (default: 2.5)</dt> 
<dd>Add the given score if check matched.</dd> 
<dt>score_field (default: score)</dt> 
<dd>Name of the session variable the score is stored in. Could be used if multiple scores are needed.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Only the sender and the reverse_client_name check will cause an action to be executed (mode). The helo check will only add an score.</p>

<pre>  &lt;Plugin sh_dbl&gt;
    module = &quot;RBL&quot;
    #enabled = &quot;on&quot;
    uc_enabled = &quot;spamhaus&quot;
    domain=&quot;dbl.spamhaus.org&quot;
    # do not reject based on helo
    #helo_name_mode=passive
    #helo_name_score=1
    #sender_mode=reject
    #sender_score=5
    #reverse_client_name_mode=reject
    #reverse_client_name_score=2.5
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
