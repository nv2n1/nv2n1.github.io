---
title: "Mail::MtPolicyd::Plugin::SaAwlLookup(3)"
name: "mail-mtpolicyd-plugin-saawllookup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-saawllookup/"
description: "Mail::MtPolicyd::Plugin::SaAwlLookup – mtpolicyd plugin for querying a spamassassin AWL database for reputation"
---

<p>Mail::MtPolicyd::Plugin::SaAwlLookup – mtpolicyd plugin for querying a spamassassin AWL database for reputation</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin queries the auto_whitelist database used by spamassassins AWL plugin for the reputation of sender ip/address combination.</p>
<p>Based on the AWL score a score or action in mtpolicyd can be applied in combination with the SaAwlAction plugin.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>db_file (default: /var/lib/amavis/.spamassassin/auto-whitelist)</dt> 
<dd>The path to the auto-whitelist database file.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To read reputation from amavis/spamassassin AWL use:</p>

<pre>  &lt;Plugin amavis-awl&gt;
    module = &quot;SaAwlLookup&quot;
    db_file = &quot;/var/lib/amamvis/.spamassassin/auto-whitelist&quot;
  &lt;/Plugin&gt;
</pre>
<p>The location of auto-whitelist may be different on your system. Make sure mtpolicyd is allowed to read the db_file.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
