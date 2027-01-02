---
title: "Mail::MtPolicyd::Plugin::ScoreAction(3)"
name: "mail-mtpolicyd-plugin-scoreaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-scoreaction/"
description: "Mail::MtPolicyd::Plugin::ScoreAction – mtpolicyd plugin for running an action based on the score"
---

<p>Mail::MtPolicyd::Plugin::ScoreAction – mtpolicyd plugin for running an action based on the score</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Returns a action based on the score.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>threshold (required)</dt> 
<dd>If the score is higher than this value the action will be executed.</dd> 
<dt>match (default: gt)</dt> 
<dd>If it should match if the score if &gt;= or &lt;= the threshold. <p>Possible values: gt, lt</p> </dd> 
<dt>uc_threshold (default: undef)</dt> 
<dd>If set the value for threshold will be fetched from this user-config value if defined.</dd> 
<dt>score_field (default: score)</dt> 
<dd>Specifies the name of the field the score is stored in. Could be set if you need multiple scores.</dd> 
<dt>action (default: empty)</dt> 
<dd>The action to be executed. <p>The following patterns in the string will be replaced:</p>  <pre>  %IP%, %SCORE%, %SCORE_DETAIL%
    </pre> </dd> 
<dt>Plugin (default: empty)</dt> 
<dd>Execute this plugins when the condition matched.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Reject everything with a score &gt;= 15. and do greylisting for the remaining request with a score &gt;=5.</p>

<pre>  &lt;Plugin ScoreReject&gt;
    module = &quot;ScoreAction&quot;
    threshold = 15
    action = &quot;reject sender ip %IP% is blocked (score=%SCORE%%SCORE_DETAIL%)&quot;
  &lt;/Plugin&gt;
  &lt;Plugin ScoreGreylist&gt;
    module = &quot;ScoreAction&quot;
    threshold = 5
    &lt;Plugin greylist&gt;
      module = &quot;Greylist&quot;
      score = -5
      mode = &quot;passive&quot;
    &lt;/Plugin&gt;
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
