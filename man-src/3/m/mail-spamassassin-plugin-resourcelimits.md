---
title: "Mail::SpamAssassin::Plugin::ResourceLimits(3)"
name: "mail-spamassassin-plugin-resourcelimits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-resourcelimits/"
description: "Mail::SpamAssassin::Plugin::ResourceLimits – Limit the memory and/or CPU of child spamd processes"
---

<p>Mail::SpamAssassin::Plugin::ResourceLimits – Limit the memory and/or CPU of child spamd processes</p> <h2>SYNOPSIS</h2>
<pre><code>  # This plugin is for admin only and cannot be specified in user config.
  loadplugin     Mail::SpamAssassin::Plugin::ResourceLimits
  # Sets to RLIMIT_CPU from BSD::Resource. The quota is based on max CPU Time seconds.
  resource_limit_cpu 120
  # Sets to RLIMIT_RSS and RLIMIT_AS via BSD::Resource.
  resource_limit_cpu 536870912</code></pre><h2>DESCRIPTION</h2>
<p>This module leverages BSD::Resource to assure your spamd child processes do not exceed specified CPU or memory limit. If this happens, the child process will die. See the BSD::Resource for more details.</p>
<p>NOTE: Because this plugin uses BSD::Resource, it will not function on Windows.</p> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>resource_limit_cpu 120 (default: 0 or no limit)</dt> 
<dd>How many cpu cycles are allowed on this process before it dies.</dd> 
<dt>resource_limit_mem 536870912 (default: 0 or no limit)</dt> 
<dd>The maximum number of bytes of memory allowed both for:</dd>
</dl> <ul> <li>(virtual) address space bytes</li> <li>resident set size</li>
</ul>
