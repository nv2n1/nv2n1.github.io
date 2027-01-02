---
title: "Mail::MtPolicyd::Plugin::AddScoreHeader(3)"
name: "mail-mtpolicyd-plugin-addscoreheader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-addscoreheader/"
description: "Mail::MtPolicyd::Plugin::AddScoreHeader – mtpolicyd plugin for adding the score as header to the mail"
---

<p>Mail::MtPolicyd::Plugin::AddScoreHeader – mtpolicyd plugin for adding the score as header to the mail</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Adds an header with the current score and score details to the mail.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>(uc_)spam_score (default: 5)</dt> 
<dd>If the score is higher than this value it'll be tagged as 'YES'. Otherwise 'NO'.</dd> 
<dt>score_field (default: score)</dt> 
<dd>Specifies the name of the field the score is stored in. Could be set if you need multiple scores.</dd> 
<dt>header_name (default: X-MtScore)</dt> 
<dd>The name of the header to set.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin add-score-header&gt;
    module = &quot;AddScoreHeader&quot;
    # score_field = &quot;score&quot;
    # header_name = &quot;X-MtScore&quot;
    spam_score = 5
  &lt;/Plugin&gt;
</pre>
<p>Will return an action like:</p>

<pre>  X-MtScore: YES score=7.5 [CTIPREP_TEMP=2.5, spamhaus-rbl=5]
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
