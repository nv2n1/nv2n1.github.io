---
title: "Transmission::Stats(3)"
name: "transmission-stats"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmission-stats/"
description: "Transmission::Stats – Transmission session statistics"
---

<p>Transmission::Stats – Transmission session statistics</p> <h2>DESCRIPTION</h2>
<p>See &quot;4.2 Sesion statistics&quot; from &lt;https://trac.transmissionbt.com/browser/trunk/extras/rpc-spec.txt&gt;</p> <h2>ATTRIBUTES</h2> <h3>active_torrent_count</h3>
<pre> $num = $self-&gt;active_torrent_count;
</pre> <h3>download_speed</h3>
<pre> $num = $self-&gt;download_speed;
</pre> <h3>paused_torrent_count</h3>
<pre> $num = $self-&gt;paused_torrent_count;
</pre> <h3>torrent_count</h3>
<pre> $num = $self-&gt;torrent_count;
</pre> <h3>upload_speed</h3>
<pre> $num = $self-&gt;upload_speed;
</pre> <h2>METHODS</h2> <h3>read_all</h3>
<p>Initialize/update stats attributes using Transmission RPC (&quot;session-stats&quot;). Also returns all attributes as a hash reference (named as per the attributes of the class).</p>  <h2>AUTHOR</h2>
<p>See Transmission::Client</p>
