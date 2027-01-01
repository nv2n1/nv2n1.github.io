---
title: "IM::Alias(3)"
name: "im-alias"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-alias/"
description: "IM::Alias – mail and host alias looking up package"
---

<p>IM::Alias – mail and host alias looking up package</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Alias;
 alias_read(mail_alias_files, addrbook_files);
 $result = alias_lookup(user_name);
 alias_print(alias);
 hosts_read(hosts_alias_files);
 $result = hosts_completion(mail_address);
 hosts_print(alias);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Alias</i> module handles mail and host aliases.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre> alias_read(&quot;$HOME/.im/Aliases&quot;, &quot;$HOME/.im/Addrbook&quot;);
 hosts_read(&quot;$HOME/.hostaliases&quot;);
 $result = alias_lookup('u');
 print &quot;$result\n&quot; if ($result);
 $result = hosts_completion('u@h');
 print &quot;$result\n&quot; if ($result);
 alias_print(&quot;a&quot;) displays mail addresses whose alias is &quot;a&quot;.
 hosts_print(&quot;&quot;) displays all host aliases.
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
