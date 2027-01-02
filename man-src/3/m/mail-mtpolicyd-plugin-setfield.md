---
title: "Mail::MtPolicyd::Plugin::SetField(3)"
name: "mail-mtpolicyd-plugin-setfield"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-setfield/"
description: "Mail::MtPolicyd::Plugin::SetField – mtpolicyd plugin which just sets and key=value in the session"
---

<p>Mail::MtPolicyd::Plugin::SetField – mtpolicyd plugin which just sets and key=value in the session</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin can be used to set key/values within the session.</p> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin set-scanned&gt;
    module = &quot;SetField&quot;
    key=mail-is-scanned
    value=1
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
