---
title: "Mail::MtPolicyd::Plugin::ClearFields(3)"
name: "mail-mtpolicyd-plugin-clearfields"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-clearfields/"
description: "Mail::MtPolicyd::Plugin::ClearFields – mtpolicyd plugin to unset session variables"
---

<p>Mail::MtPolicyd::Plugin::ClearFields – mtpolicyd plugin to unset session variables</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin could be used to reset some session variables.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>fields (default: empty)</dt> 
<dd>A comma separated list of session variables to unset.</dd> 
<dt>fields_prefix (default: empty)</dt> 
<dd>A comma separated list of prefixes. All session variables with this prefixes will be unset.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin cleanup&gt;
    module = &quot;ClearFields&quot;
    fields = &quot;spamhaus-rbl,spamhaus-dbl&quot;
  &lt;/Plugin&gt;
</pre>
<p>Will remove both fields from the session.</p>

<pre>  &lt;Plugin cleanup&gt;
    module = &quot;ClearFields&quot;
    fields_prefix = &quot;spamhaus-&quot;
  &lt;/Plugin&gt;
</pre>
<p>Will also remove both fields and everything else starting with &quot;spamhaus-&quot; from the session.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
