---
title: "youtube-download(1)"
name: "youtube-download"
section: "1"
letter: "y"
url: "/docs/linux/man/1-youtube-download/"
description: "youtube-download.pl – youtube-download – Download video(s) from YouTube"
---

<p>youtube-download.pl – youtube-download - Download video(s) from YouTube</p> <h2>VERSION</h2>
<p>version 0.65</p> <h2>SYNOPSIS</h2>
<pre><code>  $ youtube-download bT8yLWy4B5w
  $ youtube-download http://www.youtube.com/watch?v=bT8yLWy4B5w
  $ youtube-download &lt; video_list_file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-C, --no-colors</dt> 
<dd>Force disable colored output</dd> 
<dt>-o, --output</dt> 
<dd>output filename, supports `{$value}` format (default: {video_id}.{suffix})</dd> 
<dt>-i, --interval</dt> 
<dd>Download interval (default: 1 (sec))</dd> 
<dt>-p</dt> 
<dd>Use the given proxy. Requires LWP::Protocol::socks to be installed for socks proxies. See examples for syntax. (default: no proxy)</dd> 
<dt>-e, --encode</dt> 
<dd>File system encoding (default: utf8)</dd> 
<dt>-s, --skip</dt> 
<dd>Skip downloading a video, if target file exists.</dd> 
<dt>-f, --force</dt> 
<dd>Force overwrite output file (default: disabled)</dd> 
<dt>-n, --dry-run</dt> 
<dd>Do not download any videos, but print their target filenames, as defined by -o option. This option still sends query to Google servers to fetch details about given video.</dd> 
<dt>-F, --fmt</dt> 
<dd>Video quality (SEE ALSO Wikipedia)</dd> 
<dt>-v, --verbose</dt> 
<dd>Turns on chatty output (default: enabled)</dd> 
<dt>-U, --url</dt> 
<dd>Show playback URL of a video, but do not download it</dd> 
<dt>-P, --progress</dt> 
<dd>Show progress bar if you have Term::ProgressBar</dd> 
<dt>-q, --quiet</dt> 
<dd>Turns off the most output</dd> 
<dt>-h, --help</dt> 
<dd>Display help</dd> 
<dt>-m, --man</dt> 
<dd>Display help page</dd> 
<dt>-V, --version</dt> 
<dd>Display version</dd> 
<dt>--user-agent</dt> 
<dd>Supply your own user agent string</dd>
</dl> <h3>supported `{$value}` format</h3>
<p>{video_id} / {user} / {title} / {fmt} / {suffix} / {resolution}</p>

<pre>  Example:
  $ youtube-download -o &quot;[{video_id}] {title}.{suffix}&quot;
  $ youtube-download -p socks://127.0.0.1:4321/ -o &quot;{title} by {user} (youtube {video_id}).{suffix}&quot;
</pre> <h2>AUTHOR</h2>
<p>xaicron &lt;xaicron {@} cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Yuji Shimada.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
