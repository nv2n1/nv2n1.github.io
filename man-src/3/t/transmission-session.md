---
title: "Transmission::Session(3)"
name: "transmission-session"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmission-session/"
description: "Transmission::Session – Transmission session"
---

<p>Transmission::Session – Transmission session</p> <h2>DESCRIPTION</h2>
<p>See &quot;4 Session requests&quot; from &lt;https://trac.transmissionbt.com/browser/trunk/extras/rpc-spec.txt&gt;</p>
<p>This class holds data, regarding the Transmission session.</p> <h2>ATTRIBUTES</h2> <h3>stats</h3>
<pre> $stats_obj = $self-&gt;stats;
</pre>
<p>Returns a Transmission::Stats object.</p> <h3>alt_speed_down</h3>
<pre> $number = $self-&gt;alt_speed_down
</pre>
<p>max global download speed (in K/s)</p> <h3>alt_speed_enabled</h3>
<pre> $boolean = $self-&gt;alt_speed_enabled
</pre>
<p>true means use the alt speeds</p> <h3>alt_speed_time_begin</h3>
<pre> $number = $self-&gt;alt_speed_time_begin
</pre>
<p>when to turn on alt speeds (units: minutes after midnight)</p> <h3>alt_speed_time_enabled</h3>
<pre> $boolean = $self-&gt;alt_speed_time_enabled
</pre>
<p>true means the scheduled on/off times are used</p> <h3>alt_speed_time_end</h3>
<pre> $number = $self-&gt;alt_speed_time_end
</pre>
<p>when to turn off alt speeds (units: same)</p> <h3>alt_speed_time_day</h3>
<pre> $number = $self-&gt;alt_speed_time_day
</pre>
<p>what day(s) to turn on alt speeds (look at tr_sched_day)</p> <h3>alt_speed_up</h3>
<pre> $number = $self-&gt;alt_speed_up
</pre>
<p>max global upload speed (in K/s)</p> <h3>blocklist_enabled</h3>
<pre> $boolean = $self-&gt;blocklist_enabled
</pre>
<p>true means enabled</p> <h3>dht_enabled</h3>
<pre> $boolean = $self-&gt;dht_enabled
</pre>
<p>true means allow dht in public torrents</p> <h3>encryption</h3>
<pre> $string = $self-&gt;encryption
</pre>
<p>&quot;required&quot;, &quot;preferred&quot;, &quot;tolerated&quot;</p> <h3>download_dir</h3>
<pre> $string = $self-&gt;download_dir
</pre>
<p>default path to download torrents</p> <h3>peer_limit_global</h3>
<pre> $number = $self-&gt;peer_limit_global
</pre>
<p>maximum global number of peers</p> <h3>peer_limit_per_torrent</h3>
<pre> $number = $self-&gt;peer_limit_per_torrent
</pre>
<p>maximum global number of peers</p> <h3>pex_enabled</h3>
<pre> $boolean = $self-&gt;pex_enabled
</pre>
<p>true means allow pex in public torrents</p> <h3>peer_port</h3>
<pre> $number = $self-&gt;peer_port
</pre>
<p>port number</p> <h3>peer_port_random_on_start</h3>
<pre> $boolean = $self-&gt;peer_port_random_on_start
</pre>
<p>true means pick a random peer port on launch</p> <h3>port_forwarding_enabled</h3>
<pre> $boolean = $self-&gt;port_forwarding_enabled
</pre>
<p>true means enabled</p> <h3>seedRatioLimit</h3>
<pre> $double = $self-&gt;seedRatioLimit
</pre>
<p>the default seed ratio for torrents to use</p> <h3>seedRatioLimited</h3>
<pre> $boolean = $self-&gt;seedRatioLimited
</pre>
<p>true if seedRatioLimit is honored by default</p> <h3>speed_limit_down</h3>
<pre> $number = $self-&gt;speed_limit_down
</pre>
<p>max global download speed (in K/s)</p> <h3>speed_limit_down_enabled</h3>
<pre> $boolean = $self-&gt;speed_limit_down_enabled
</pre>
<p>true means enabled</p> <h3>speed_limit_up</h3>
<pre> $number = $self-&gt;speed_limit_up
</pre>
<p>max global upload speed (in K/s)</p> <h3>speed_limit_up_enabled</h3>
<pre> $boolean = $self-&gt;speed_limit_up_enabled
</pre>
<p>true means enabled</p>  <h2>AUTHOR</h2>
<p>See Transmission::Client</p>
