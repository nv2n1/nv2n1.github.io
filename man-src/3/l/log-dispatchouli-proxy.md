---
title: "Log::Dispatchouli::Proxy(3)"
name: "log-dispatchouli-proxy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatchouli-proxy/"
description: "Log::Dispatchouli::Proxy – a simple wrapper around Log::Dispatch"
---

<p>Log::Dispatchouli::Proxy – a simple wrapper around Log::Dispatch</p> <h2>VERSION</h2>
<p>version 3.101</p> <h2>DESCRIPTION</h2>
<p>A Log::Dispatchouli::Proxy object is the child of a Log::Dispatchouli logger (or another proxy) and relays log messages to its parent. It behaves almost identically to a Log::Dispatchouli logger, and you should refer there for more of its documentation.</p>
<p>Here are the differences:</p>
<ul> <li>You can't create a proxy with &quot;-&gt;new&quot;, only by calling &quot;-&gt;proxy&quot; on an existing logger or proxy.</li> <li>&quot;set_debug&quot; will set a value for the proxy; if none is set, &quot;get_debug&quot; will check the parent's setting; &quot;clear_debug&quot; will clear any set value on this proxy</li> <li>&quot;log_debug&quot; messages will be redispatched to &quot;log&quot; (to the 'debug' logging level) to prevent parent loggers from dropping them due to &quot;debug&quot; setting differences</li>
</ul> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
