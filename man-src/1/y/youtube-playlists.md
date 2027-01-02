---
title: "youtube-playlists(1)"
name: "youtube-playlists"
section: "1"
letter: "y"
url: "/docs/linux/man/1-youtube-playlists/"
description: "youtube-playlists.pl – Find YouTube video URLs from playlist(s)"
---

<p>youtube-playlists.pl – Find YouTube video URLs from playlist(s)</p> <h2>VERSION</h2>
<p>version 0.65</p> <h2>SYNOPSIS</h2>
<pre><code>  # print the list of video URLs
  $ youtube-playlists https://www.youtube.com/playlist?list=PLB199169FA7413767
  $ youtube-playlists PLB199169FA7413767
  # pipe result to youtube-download
  $ youtube-playlists PLB199169FA7413767 | youtube-download
  # with socks proxy
  $ youtube-playlists -p socks://&lt;some IP&gt;:&lt;some port&gt;/ PLB199169FA7413767</code></pre><h2>DESCRIPTION</h2>
<p>For each given argument <b>youtube-playlists</b> generates a list of YouTube video URLs. Arguments can be URL to playlist or to favorite list, or only IDs of a playlist or a favorite list.</p>
<p>In the spirit of the whole <i>WWW::YouTube::Download</i> distribution, playlist extraction relies solely on scraping common YouTube pages and requires no API key.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C, --no-colors</dt> 
<dd>Force disable colored output</dd> 
<dt>-i, --video-id</dt> 
<dd>Print only video IDs, not full URLs</dd> 
<dt>-n, --normalize</dt> 
<dd>Print only normalized playlist IDs, but do not fetch anything. You can call it also dry run.</dd> 
<dt>-p, --proxy</dt> 
<dd>Use the given proxy. Note that using a socks proxy requires LWP::protocol::socks to be installed.</dd> 
<dt>-u, --users</dt> 
<dd>Parses given parameters as YouTube usernames and lists their uploaded videos.</dd> 
<dt>--user-agent</dt> 
<dd>Supply your own user agent string</dd> 
<dt>--limit</dt> 
<dd>Limit how many fetches the script is allowed to make while scraping playlist items.</dd> 
<dt>-v, --verbose</dt> 
<dd>turns on chatty output</dd> 
<dt>-h, --help</dt> 
<dd>display help</dd> 
<dt>-V, --version</dt> 
<dd>display version</dd>
</dl> <h2>AUTHOR</h2>
<p>xaicron &lt;xaicron {@} cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Yuji Shimada.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
