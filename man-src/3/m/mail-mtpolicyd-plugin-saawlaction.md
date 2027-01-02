---
title: "Mail::MtPolicyd::Plugin::SaAwlAction(3)"
name: "mail-mtpolicyd-plugin-saawlaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-saawlaction/"
description: "Mail::MtPolicyd::Plugin::SaAwlAction – mtpolicyd plugin for checking spamassassin AWL reputation"
---

<p>Mail::MtPolicyd::Plugin::SaAwlAction – mtpolicyd plugin for checking spamassassin AWL reputation</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin will execute an action or score based on a previous lookup done with SaAwlLookup plugin.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>result_from (required)</dt> 
<dd>Take the AWL information from the result of this plugin. <p>The plugin in must be executed before this plugin.</p> </dd> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this plugin.</dd> 
<dt>(uc_)mode (default: reject)</dt> 
<dd>If set to 'passive' no action will be returned.</dd> 
<dt>reject_message (default: 'sender address/ip has bad reputation')</dt> 
<dd>Could be used to specify an custom reject message.</dd> 
<dt>score (default: empty)</dt> 
<dd>A score to apply to the message.</dd> 
<dt>score_factor (default: empty)</dt> 
<dd>A factor to apply the SA score to the message. <p>Do not configure a score if you want to use the factor.</p> </dd> 
<dt>min_count (default: 10)</dt> 
<dd>The minimum count of mails/scores spamassassin must have done on this sender/ip before the AWL entry is used. <p>If the count in AWLs auto-whitelist table is below this count the test will be skipped.</p> </dd> 
<dt>threshold (default: 5)</dt> 
<dd>At this threshold the action or score will be applied.</dd> 
<dt>match (default: gt)</dt> 
<dd>The default is to match values greater(&quot;gt&quot;) than the threshold. <p>When configured with 'lt' AWL scores less than the threshold will be matched.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>Check that AWL is active in your SA/amavis configuration:</p>

<pre>  loadplugin Mail::SpamAssassin::Plugin::AWL
  use_auto_whitelist 1
</pre>
<p>Make sure that mtpolicyd has permissions to read the auto-whitelist db:</p>

<pre>  $ usermod -G amavis mtpolicyd
  $ chmod g+rx /var/lib/amavis/.spamassassin
  $ chmod g+r /var/lib/amavis/.spamassassin/auto-whitelist
</pre>
<p>Make sure it stays like this when its recreated in your SA local.cf:</p>

<pre>  auto_whitelist_file_mode 0770
</pre>
<p>Net::Server does not automatically set supplementary groups. You have to do that in mtpolicyd.conf:</p>

<pre>  group=&quot;mtpolicyd amavis&quot;
</pre>
<p>Permissions may be different on your system.</p>
<p>To check that mtpolicyd can access the file try:</p>

<pre>  $ sudo -u mtpolicyd -- head -n0 /var/lib/amavis/.spamassassin/auto-whitelist
</pre>
<p>Now use it in mtpolicyd.conf:</p>

<pre>  &lt;Plugin amavis-reputation&gt;
    module = &quot;SaAwlLookup&quot;
    db_file = &quot;/var/lib/amavis/.spamassassin/auto-whitelist&quot;
  &lt;/Plugin&gt;
</pre>
<p>For whitelisting you may configure it like:</p>

<pre>  &lt;Plugin awl-whitelist&gt;
    module = &quot;SaAwlAction&quot;
    result_from = &quot;amavis-reputation&quot;
    mode = &quot;accept&quot;
    match = &quot;lt&quot;
    threshold = &quot;0&quot;
  &lt;/Plugin&gt;
</pre>
<p>Or apply a score based for bad AWL reputation (score &gt; 5):</p>

<pre>  &lt;Plugin awl-score-bad&gt;
    module = &quot;SaAwlAction&quot;
    result_from = &quot;amavis-reputation&quot;
    mode = &quot;passive&quot;
    match = &quot;gt&quot;
    threshold = 6
    score = 5
  &lt;/Plugin&gt;
</pre>
<p>Or apply the score value from AWL with an factor:</p>

<pre>  &lt;Plugin awl-score-bad&gt;
    module = &quot;SaAwlAction&quot;
    result_from = &quot;amavis-reputation&quot;
    mode = &quot;passive&quot;
    match = &quot;gt&quot;
    threshold = 5
    score_factor = 0.5
  &lt;/Plugin&gt;
</pre>
<p>If the score in AWL is &gt;5 it will apply the score with an factor of 0.5. When the score in AWL is 8 it will apply a score of 4.</p>
<p>Or just reject all mail with a bad reputation:</p>

<pre>  &lt;Plugin awl-reject&gt;
    module = &quot;SaAwlAction&quot;
    result_from = &quot;amavis-reputation&quot;
    mode = &quot;reject&quot;
    match = &quot;gt&quot;
    threshold = 5
    reject_message = &quot;bye bye...&quot;
  &lt;/Plugin&gt;
</pre> <h2>Troubleshooting</h2> <h3>Check content of spamassassin AWL auto-whitelist</h3>
<p>To check the content of the auto-whitelist database use the sa-awl command:</p>

<pre>  $ sa-awl /var/lib/amavis/.spamassassin/auto-whitelist | grep &lt;user&gt;
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Spamassassin AutoWhitelist manual</dt> 
<dd>&lt;http://wiki.apache.org/spamassassin/AutoWhitelist&gt;</dd> 
<dt>Spamassassin AWL plugin reference</dt> 
<dd>&lt;http://spamassassin.apache.org/full/3.1.x/doc/Mail_SpamAssassin_Plugin_AWL.html&gt;</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
