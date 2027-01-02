---
title: "Mail::MtPolicyd::Plugin::Stress(3)"
name: "mail-mtpolicyd-plugin-stress"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-stress/"
description: "Mail::MtPolicyd::Plugin::Stress – mtpolicyd plugin for postfix stress mode"
---

<p>Mail::MtPolicyd::Plugin::Stress – mtpolicyd plugin for postfix stress mode</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Will return an action or execute further plugins if postfix signals stress.</p>
<p>See postfix STRESS_README.</p> <h2>PARAMETERS</h2>
<p>An action must be specified:</p>
<dl> 
<dt>action (default: empty)</dt> 
<dd>The action to return when under stress.</dd> 
<dt>Plugin (default: empty)</dt> 
<dd>Execute this plugins when under stress.</dd>
</dl> <h2>EXAMPLE: defer clients when under stress</h2>
<p>To defer clients under stress:</p>

<pre>  &lt;Plugin stress&gt;
    module = &quot;Stress&quot;
    action = &quot;defer please try again later&quot;
  &lt;/Plugin&gt;
</pre>
<p>This will return an defer action and execute no further tests.</p>
<p>You may want to do some white listing for preferred clients before this action.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
