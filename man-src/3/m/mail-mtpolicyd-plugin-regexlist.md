---
title: "Mail::MtPolicyd::Plugin::RegexList(3)"
name: "mail-mtpolicyd-plugin-regexlist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-regexlist/"
description: "Mail::MtPolicyd::Plugin::RegexList – mtpolicyd plugin for regex matching"
---

<p>Mail::MtPolicyd::Plugin::RegexList – mtpolicyd plugin for regex matching</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Plugin regex-whitelist&gt;
    module = "RegexList"
    key = "request:client_name"
    regex = "^mail-[a-z][a-z]0-f[0-9]*\.google\.com$"
    regex = "\.bofh-noc\.de$"
    # file = "/etc/mtpolicyd/regex-whitelist.txt"
    action = "accept"
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This plugin matches a value against a list of regular expressions and executes an action if it matched.</p> <h3>PARAMETERS</h3>
<p>The module takes the following parameters:</p>
<dl> 
<dt>(uc_)enabled (default: &quot;on&quot;)</dt> 
<dd>Could be set to 'off' to deactivate check. Could be used to activate/deactivate check per user.</dd> 
<dt>key (default: &quot;request:client_address&quot;)</dt> 
<dd>Field to query.</dd> 
<dt>invert (default: 0)</dt> 
<dd>If set to 1 the logic will be inverted.</dd> 
<dt>regex (default: empty)</dt> 
<dd>One or more regular expressions</dd> 
<dt>file (default: empty)</dt> 
<dd>A file to load regular expressions from. <p>One regex per line. Empty lines and lines starting with # will be ignored.</p> </dd>
</dl>
<p>By default the plugin will do nothing. One of the following actions should be specified:</p>
<dl> 
<dt>action (default: empty)</dt> 
<dd>If given this action will be returned to the MTA if the SQL query matched.</dd> 
<dt>score (default: empty)</dt> 
<dd>If given this score will be applied to the session.</dd> 
<dt>Plugin (default: empty)</dt> 
<dd>Execute this plugins when the condition matched.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
