---
title: "Glib::Log(3)"
name: "glib-log"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-log/"
description: "Glib::Log – A flexible logging mechanism"
---

<p>Glib::Log – A flexible logging mechanism</p> <h2>METHODS</h2> <h3>scalar = Glib::Log-&gt;<b>set_always_fatal</b> ($fatal_mask)</h3>
<dl> 
<dt>•</dt> 
<dd>$fatal_mask (scalar)</dd>
</dl> <h3>Glib-&gt;<b>critical</b> ($domain, $message)</h3>
<ul> <li>$domain (string or undef)</li> <li>$message (string)</li>
</ul> <h3>Glib-&gt;<b>debug</b> ($domain, $message)</h3>
<ul> <li>$domain (string or undef)</li> <li>$message (string)</li>
</ul> <h3>Glib::Log::default_handler ($log_domain, $log_level, $message, ...)</h3>
<ul> <li>$log_domain (string)</li> <li>$log_level (scalar)</li> <li>$message (string)</li> <li>... (list) possible &quot;userdata&quot; argument ignored</li>
</ul>
<p>The arguments are the same as taken by the function for set_handler or set_default_handler.</p> <h3>prev_log_func = Glib::Log-&gt;<b>set_default_handler</b> ($log_func, $user_data)</h3>
<ul> <li>$log_func (subroutine) handler function or undef</li> <li>$user_data (scalar)</li>
</ul>
<p>Install log_func as the default log handler. log_func is called for anything which doesn't otherwise have a handler (either Glib::Log-&gt;set_handler, or the Glib::xsapi gperl_handle_logs_for),</p>

<pre>    &amp;$log_func ($log_domain, $log_levels, $message, $user_data)
</pre>
<p>where $log_domain is a string, and $log_levels is a Glib::LogLevelFlags of level and flags being reported.</p>
<p>If log_func is \&amp;Glib::Log::default_handler or undef then Glib's default handler is set.</p>
<p>The return value from &quot;set_default_handler&quot; is the previous handler. This is \&amp;Glib::Log::default_handler for Glib's default, otherwise a Perl function previously installed. If the handler is some other non-Perl function then currently the return is undef, but perhaps that will change to some wrapped thing, except that without associated userdata there's very little which could be done with it (it couldn't be reinstalled later without its userdata).</p>
<p>Since: glib 2.6</p> <h3>Glib-&gt;<b>error</b> ($domain, $message)</h3>
<ul> <li>$domain (string or undef)</li> <li>$message (string)</li>
</ul> <h3>scalar = Glib::Log-&gt;<b>set_fatal_mask</b> ($log_domain, $fatal_mask)</h3>
<ul> <li>$log_domain (string)</li> <li>$fatal_mask (scalar)</li>
</ul> <h3>integer = Glib::Log-&gt;<b>set_handler</b> ($log_domain, $log_levels, $log_func, $user_data=undef)</h3>
<ul> <li>$log_domain (string or undef) name of the domain to handle with this callback.</li> <li>$log_levels (Glib::LogLevelFlags) log levels to handle with this callback</li> <li>$log_func (subroutine) handler function</li> <li>$user_data (scalar)</li>
</ul>
<p>$log_func will be called as</p>

<pre>    &amp;$log_func ($log_domain, $log_levels, $message, $user_data);
</pre>
<p>where $log_domain is the name requested and $log_levels is a Glib::LogLevelFlags of level and flags being reported.</p> <h3>Glib-&gt;<b>info</b> ($domain, $message)</h3>
<ul> <li>$domain (string or undef)</li> <li>$message (string)</li>
</ul> <h3>Glib-&gt;<b>log</b> ($log_domain, $log_level, $message)</h3>
<ul> <li>$log_domain (string or undef)</li> <li>$log_level (scalar)</li> <li>$message (string)</li>
</ul> <h3>Glib-&gt;<b>message</b> ($domain, $message)</h3>
<ul> <li>$domain (string or undef)</li> <li>$message (string)</li>
</ul> <h3>Glib::Log-&gt;<b>remove_handler</b> ($log_domain, $handler_id)</h3>
<ul> <li>$log_domain (string or undef)</li> <li>$handler_id (integer) as returned by &quot;set_handler&quot;</li>
</ul> <h3>Glib-&gt;<b>warning</b> ($domain, $message)</h3>
<ul> <li>$domain (string or undef)</li> <li>$message (string)</li>
</ul> <h2>ENUMS AND FLAGS</h2> <h3>flags Glib::LogLevelFlags</h3>
<ul> <li>'recursion' / 'G_LOG_FLAG_RECURSION'</li> <li>'fatal' / 'G_LOG_FLAG_FATAL'</li> <li>'error' / 'G_LOG_LEVEL_ERROR'</li> <li>'critical' / 'G_LOG_LEVEL_CRITICAL'</li> <li>'warning' / 'G_LOG_LEVEL_WARNING'</li> <li>'message' / 'G_LOG_LEVEL_MESSAGE'</li> <li>'info' / 'G_LOG_LEVEL_INFO'</li> <li>'debug' / 'G_LOG_LEVEL_DEBUG'</li> <li>'fatal-mask' / 'G_LOG_FATAL_MASK'</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
