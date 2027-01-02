---
title: "Mail::MtPolicyd::Plugin::RBLAction(3)"
name: "mail-mtpolicyd-plugin-rblaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-rblaction/"
description: "Mail::MtPolicyd::Plugin::RBLAction – mtpolicyd plugin for checking the client-address against an RBL"
---

<p>Mail::MtPolicyd::Plugin::RBLAction – mtpolicyd plugin for checking the client-address against an RBL</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin can be used when a more complex evaluation of an RBL result is needed that just match/not-match.</p>
<p>With this plugin you can take the same actions as with the RBL plugin, but it can match the result with a regular expression. This allows one to take action based on the category in combined blacklists.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>result_from (required)</dt> 
<dd>Use the query result of this RBL check.</dd> 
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
<dt>re_match (required)</dt> 
<dd>An regular expression to check the RBL result.</dd> 
<dt>reject_message (default: delivery from %IP% rejected %INFO%)</dt> 
<dd>A pattern for the reject message if mode is set to 'reject'.</dd> 
<dt>score (default: empty)</dt> 
<dd>Apply this score if the check matched.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin spamhaus-rbl&gt;
    module = &quot;RBL&quot;
    mode = &quot;passive&quot;
    domain=&quot;zen.spamhaus.org&quot;
  &lt;/Plugin&gt;
  &lt;Plugin spamhaus-rbl-sbl&gt;
    module = &quot;RBLAction&quot;
    result_from = &quot;spamhaus-rbl&quot;
    mode = &quot;passive&quot;
    re_match = &quot;^127\.0\.0\.[23]$&quot;
    score = 5
  &lt;/Plugin&gt;
  &lt;Plugin spamhaus-rbl-xbl&gt;
    module = &quot;RBLAction&quot;
    result_from = &quot;spamhaus-rbl&quot;
    mode = &quot;passive&quot;
    re_match = &quot;^127\.0\.0\.[4-7]$&quot;
    score = 5
  &lt;/Plugin&gt;
  &lt;Plugin spamhaus-rbl-pbl&gt;
    module = &quot;RBLAction&quot;
    result_from = &quot;spamhaus-rbl&quot;
    mode = &quot;passive&quot;
    re_match = &quot;^127\.0\.0\.1[01]$&quot;
    score = 3
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
