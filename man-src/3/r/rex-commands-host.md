---
title: "Rex::Commands::Host(3)"
name: "rex-commands-host"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-host/"
description: "Rex::Commands::Host – Edit /etc/hosts"
---

<p>Rex::Commands::Host – Edit /etc/hosts</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage the host entries in /etc/hosts.</p> <h2>SYNOPSIS</h2>
<pre><code> task "create-host", "remoteserver", sub {
   create_host "rexify.org" =&gt; {
    ip    =&gt; "88.198.93.110",
    aliases =&gt; ["www.rexify.org"],
   };
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>host_entry($name, %option)</h3>
<p>Manages the entries in /etc/hosts.</p>

<pre> host_entry &quot;rexify.org&quot;,
   ensure    =&gt; &quot;present&quot;,
   ip        =&gt; &quot;88.198.93.110&quot;,
   aliases   =&gt; [&quot;www.rexify.org&quot;],
   on_change =&gt; sub { say &quot;added host entry&quot;; };
  host_entry &quot;rexify.org&quot;,
    ensure    =&gt; &quot;absent&quot;,
    on_change =&gt; sub { say &quot;removed host entry&quot;; };
</pre> <h3>create_host($)</h3>
<p>Update or create a /etc/hosts entry.</p>

<pre> create_host &quot;rexify.org&quot;, {
   ip    =&gt; &quot;88.198.93.110&quot;,
   aliases =&gt; [&quot;www.rexify.org&quot;, ...]
 };
</pre> <h3>delete_host($host)</h3>
<p>Delete a host from /etc/hosts.</p>

<pre> delete_host &quot;www.rexify.org&quot;;
</pre> <h3>get_host($host)</h3>
<p>Returns the information of $host in /etc/hosts.</p>

<pre> my @host_info = get_host &quot;localhost&quot;;
 say &quot;Host-IP: &quot; . $host_info[0]-&gt;{&quot;ip&quot;};
</pre>
