---
title: "Mail::MtPolicyd::Plugin::Action(3)"
name: "mail-mtpolicyd-plugin-action"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-action/"
description: "Mail::MtPolicyd::Plugin::Action – mtpolicyd plugin which just returns an action"
---

<p>Mail::MtPolicyd::Plugin::Action – mtpolicyd plugin which just returns an action</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin just returns the specified string as action.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>action (required)</dt> 
<dd>A string with the action to return.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin reject-all&gt;
    module = &quot;action&quot;
    # any postfix action will do
    action=reject no reason
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
