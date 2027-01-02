---
title: "Mail::MtPolicyd::Plugin::Eval(3)"
name: "mail-mtpolicyd-plugin-eval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-eval/"
description: "Mail::MtPolicyd::Plugin::Eval – mtpolicyd plugin to capture the output of plugins"
---

<p>Mail::MtPolicyd::Plugin::Eval – mtpolicyd plugin to capture the output of plugins</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin executes a list of configured plugins but will not return the action back to mtpolicyd. Instead it writes the output of the plugins to a variable within the session.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>store_in (required)</dt> 
<dd>The name of the key in the session to store the result of the eval'ed checks.</dd> 
<dt>Plugin (required)</dt> 
<dd>A list of checks to execute.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin eval-spf&gt;
    module = &quot;Eval&quot;
    # store result in spf_action
    store_in=&quot;spf_action&quot;
    &lt;Plugin proxy-spf&gt;
      module = &quot;Proxy&quot;
      host = &quot;localhost:10023&quot;
    &lt;/Plugin&gt;
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
