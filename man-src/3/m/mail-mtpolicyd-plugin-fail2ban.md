---
title: "Mail::MtPolicyd::Plugin::Fail2Ban(3)"
name: "mail-mtpolicyd-plugin-fail2ban"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-fail2ban/"
description: "Mail::MtPolicyd::Plugin::Fail2Ban – mtpolicyd plugin to block an address with fail2ban"
---

<p>Mail::MtPolicyd::Plugin::Fail2Ban – mtpolicyd plugin to block an address with fail2ban</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin can be used to block an ip with iptable thru the fail2ban daemon.</p>
<p>For more information abount fail2ban read:</p>
<p>http://www.fail2ban.org/</p>
<p>This plugin will directly talk to the daemon thru the unix domain socket and execute an banip command:</p>

<pre>  set &lt;JAIL&gt; banip &lt;IP&gt;
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>socket (default: /var/run/fail2ban/fail2ban.sock)</dt> 
<dd>Path to the fail2ban unix socket. <p>Make sure mtpolicyd is allowed to write to this socket!</p> </dd> 
<dt>jail (default: postfix)</dt> 
<dd>The jail in which the ip should be banned.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Execute a ban on all client-ips which send a mail with a score of &gt;=15:</p>

<pre>  &lt;Plugin ScoreBan&gt;
    module = &quot;ScoreAction&quot;
    threshold = 15
    &lt;Plugin ban-ip&gt;
      module = &quot;Fail2Ban&quot;
      socket = &quot;/var/run/fail2ban/fail2ban.sock&quot;
      jail = &quot;postfix&quot;
    &lt;/Plugin&gt;
  &lt;/Plugin&gt;
</pre> <h2>FAIL2BAN CONFIGURATION</h2>
<p>To allow mtpolicyd to access fail2ban you must make sure fail2ban can write to the fail2ban unix socket.</p>

<pre>  chgrp mtpolicyd /var/run/fail2ban/fail2ban.sock
  chmod g+rwx /var/run/fail2ban/fail2ban.sock
</pre>
<p>You may want to add this to the fail2ban startup script.</p>
<p>You may want to use the predefined postfix jail. To activate it create /etc/fail2ban/jail.local and enable the postfix fail by setting enabled=true.</p>

<pre>  [postfix]
  enabled = true
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
