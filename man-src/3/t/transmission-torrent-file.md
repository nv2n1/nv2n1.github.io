---
title: "Transmission::Torrent::File(3)"
name: "transmission-torrent-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmission-torrent-file/"
description: "Transmission::Torrent::File – file within a Transmission torrent"
---

<p>Transmission::Torrent::File – file within a Transmission torrent</p> <h2>ATTRIBUTES</h2> <h3>id</h3>
<pre> $int = $self-&gt;id;
</pre>
<p>This file index in the files list.</p> <h3>length</h3>
<pre> $num = $self-&gt;length;
</pre>
<p>File size in bytes.</p> <h3>name</h3>
<pre> $str = $self-&gt;name;
</pre> <h3>bytes_completed</h3>
<pre> $num = $self-&gt;bytes_completed;
</pre>
<p>Bytes downloaded.</p> <h3>wanted</h3>
<pre> $bool = $self-&gt;wanted;
</pre>
<p>Flag which decides if this file will be downloaded or not.</p> <h3>priority</h3>
<pre> $int = $self-&gt;priority;
</pre>
<p>Low, Normal or High, with the respectable values: -1, 0 and 1.</p> <h2>METHODS</h2> <h3>BUILDARGS</h3>
<pre> $hash_ref = $class-&gt;BUILDARGS(\%args);
</pre>
<p>Convert keys in %args from &quot;CamelCase&quot; to &quot;camel_case&quot;.</p>  <h2>AUTHOR</h2>
<p>See Transmission::Client</p>
