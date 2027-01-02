---
title: "Audio::Scrobbler(3)"
name: "audio-scrobbler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-scrobbler/"
description: "Audio::Scrobbler – Perl interface to audioscrobbler.com/last.fm"
---

<p>Audio::Scrobbler – Perl interface to audioscrobbler.com/last.fm</p> <h2>SYNOPSIS</h2>
<pre><code>  use Audio::Scrobbler;
  $scrob = new Audio::Scrobbler(cfg =&gt; { ... });
  $scrob-&gt;handshake();
  $scrob-&gt;submit(artist =&gt; "foo", album =&gt; "hello", track =&gt; "world",
    length =&gt; 180);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Audio::Scrobbler&quot; module provides a Perl interface to the track submission API of Last.fm's AudioScrobbler - http://www.audioscrobbler.com/. So far, only track submissions are handled; the future plans include access to the various statistics.</p> <h2>METHODS</h2>
<p>The &quot;Audio::Scrobbler&quot; class defines the following methods:</p>
<ul> <li>new ( cfg =&gt; { ... } ) <p>Create a new &quot;Audio::Scrobbler&quot; object and initialize it with the provided configuration parameters. The parameters themselves are discussed in the description of the handshake and submit methods below.</p> </li> <li>err (message) <p>Retrieves or sets the description of the last error encountered in the operation of this &quot;Audio::Scrobbler&quot; object.</p> </li> <li>handshake () <p>Perfors a handshake with the AudioScrobbler API via a request to http://post.audioscrobbler.com/ or a different service like libre.fm (http://turtle.libre.fm).</p> <p>This method requires that the following configuration parameters be set:</p> </li>
</ul> <ul> <li>progname <p>The name of the program (or plug-in) performing the AudioScrobbler handshake.</p> </li> <li>progver <p>The version of the program (or plug-in).</p> </li> <li>username <p>The username of the user's AudioScrobbler registration.</p> </li>
</ul> <p>Optional parameter:</p>
<dl> 
<dt>•</dt> 
<dd>service <p>The URL of the AudioScrobbler service to use, defaults to http://post.audioscrobbler.com/. http://turtle.libre.fm or other libre.fm instances should also work.</p> </dd>
</dl> <p>If the handshake is successful, the method returns a true value, and the submit method may be invoked. Otherwise, an appropriate error message may be retrieved via the err method.</p>
<p>If the <b>fake</b> configuration parameter is set, the handshake method does not actually perform the handshake with the AudioScrobbler API, just simulates a successful handshake and returns a true value.</p>
<p>If the <b>verbose</b> configuration parameter is set, the handshake method reports its progress with diagnostic messages to the standard output.</p> <dl> 
<dt>•</dt> 
<dd>submit ( info ) <p>Submits a single track to the AudioScrobbler API. This method may only be invoked after a successful handshake. The track information is contained in the hash referenced by the <b>info</b> parameter; the following elements are used:</p> </dd>
</dl> <ul> <li>title <p>The track's title.</p> </li> <li>artist <p>The name of the artist performing the track.</p> </li> <li>length <p>The duration of the track in seconds.</p> </li> <li>album <p>The name of the album (optional).</p> </li>
</ul> <p>Also, the submit method requires that the following configuration parameters be set for this &quot;Audio::Scrobbler&quot; object:</p>
<ul> <li>username <p>The username of the user's AudioScrobbler registration.</p> </li> <li>password <p>The password for the AudioScrobbler registration.</p> </li>
</ul> <p>If the submission is successful, the method returns a true value. Otherwise, an appropriate error message may be retrieved via the err method.</p>
<p>If the <b>fake</b> configuration parameter is set, the submit method does not actually submit the track information to the AudioScrobbler API, just simulates a successful submission and returns a true value.</p>
<p>If the <b>verbose</b> configuration parameter is set, the submit method reports its progress with diagnostic messages to the standard output.</p> <p>There are also several methods and functions for the module's internal use:</p>
<ul> <li>get_ua () <p>Creates or returns the cached &quot;LWP::UserAgent&quot; object used by the &quot;Audio::Scrobbler&quot; class for access to the AudioScrobbler API.</p> </li> <li>URLDecode (string) <p>Decode a URL-encoded string.</p> <p>Obtained from http://glennf.com/writing/hexadecimal.url.encoding.html</p> </li> <li>URLEncode (string) <p>Return the URL-encoded representation of a string.</p> <p>Obtained from http://glennf.com/writing/hexadecimal.url.encoding.html</p> </li>
</ul> <h2>TODO</h2>
<ul> <li>Do something with UPDATE responses to the handshake.</li> <li>Honor INTERVAL in some way.</li> <li>Figure out a way to cache unsuccesful submissions for later retrying.</li> <li>Web services - stats!</li>
</ul> <h2>SEE ALSO</h2>
<p><b></b><b>scrobbler-helper</b><b>(1)</b></p>
<ul> <li>http://www.last.fm/</li> <li>http://www.audioscrobbler.com/</li> <li>http://www.audioscrobbler.net/</li>
</ul>
<p>The home site of the &quot;Audio::Scrobbler&quot; module is http://devel.ringlet.net/audio/Audio-Scrobbler/</p> <h2>AUTHOR</h2>
<p>Peter Pentchev, &lt;roam@ringlet.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005, 2006 by Peter Pentchev.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
<p>$Id: Scrobbler.pm 88 2006-01-02 09:16:32Z roam $</p>
