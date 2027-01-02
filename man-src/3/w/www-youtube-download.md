---
title: "WWW::YouTube::Download(3)"
name: "www-youtube-download"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-youtube-download/"
description: "WWW::YouTube::Download – WWW::YouTube::Download - Very simple YouTube video download interface"
---

<p>WWW::YouTube::Download – WWW::YouTube::Download - Very simple YouTube video download interface</p> <h2>VERSION</h2>
<p>version 0.65</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::YouTube::Download;
  my $client = WWW::YouTube::Download-&gt;new;
  $client-&gt;download($video_id);
  my $video_url = $client-&gt;get_video_url($video_id);
  my $title     = $client-&gt;get_title($video_id);     # maybe encoded utf8 string.
  my $fmt       = $client-&gt;get_fmt($video_id);       # maybe highest quality.
  my $suffix    = $client-&gt;get_suffix($video_id);    # maybe highest quality file suffix</code></pre><h2>DESCRIPTION</h2>
<p>WWW::YouTube::Download is a library to download videos from YouTube. It relies entirely on scraping a video's webpage and does not use YT's /get_video_info URL space.</p> <h2>METHODS</h2>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd> <pre>  $client = WWW::YouTube::Download-&gt;new;
    </pre> <p>Creates a WWW::YouTube::Download instance.</p> </dd> 
<dt><b>download($video_id [, \%args])</b></dt> 
<dd> <pre>  $client-&gt;download($video_id);
  $client-&gt;download($video_id, {
      fmt      =&gt; 37,
      filename =&gt; 'sample.mp4', # save file name
  });
  $client-&gt;download($video_id, {
      filename =&gt; '{title}.{suffix}', # maybe `video_title.mp4`
  });
  $client-&gt;download($video_id, {
      cb =&gt; \&amp;callback,
  });
    </pre> <p>Download the video file. The first parameter is passed to YouTube video url.</p> <p>Allowed arguments:</p> </dd>
</dl> <dl> 
<dt>&quot;cb&quot;</dt> 
<dd>Set a callback subroutine, SEE LWP::UserAgent ':content_cb' for details.</dd> 
<dt>&quot;filename&quot;</dt> 
<dd>Set the filename, possibly using placeholders to be filled with information gathered about the video. <p>&quot;filename&quot; supported format placeholders:</p>  <pre>  {video_id}
  {title}
  {user}
  {fmt}
  {suffix}
  {resolution}
    </pre> <p>Output filename is set to &quot;{video_id}.{suffix}&quot; by default.</p> </dd> 
<dt>&quot;file_name&quot;</dt> 
<dd><b>DEPRECATED</b> alternative for &quot;filename&quot;.</dd> 
<dt>&quot;fmt&quot;</dt> 
<dd>set the format to download. Defaults to the best video quality (inferred by the available resolutions).</dd>
</dl> 
<dl> 
<dt><b>playback_url($video_id, [, \%args])</b></dt> 
<dd> <pre>  $client-&gt;playback_url($video_id);
  $client-&gt;playback_url($video_id, { fmt =&gt; 37 });
    </pre> <p>Return playback URL of the video. This is direct link to the movie file. Function supports only &quot;fmt&quot; option.</p> </dd> 
<dt><b>prepare_download($video_id)</b></dt> 
<dd>Gather data about the video. A hash reference is returned, with the following keys:</dd>
</dl> <dl> 
<dt>&quot;fmt&quot;</dt> 
<dd>the default, suggested format. It is inferred by selecting the alternative with the highest resolution.</dd> 
<dt>&quot;fmt_list&quot;</dt> 
<dd>the list of available formats, as an array reference.</dd> 
<dt>&quot;suffix&quot;</dt> 
<dd>the filename extension associated to the default format (see &quot;fmt&quot; above).</dd> 
<dt>&quot;title&quot;</dt> 
<dd>the title of the video</dd> 
<dt>&quot;user&quot;</dt> 
<dd>the YouTube user owning the video</dd> 
<dt>&quot;video_id&quot;</dt> 
<dd>the video identifier</dd> 
<dt>&quot;video_url&quot;</dt> 
<dd>the URL of the video associated to the default format (see &quot;fmt&quot; above).</dd> 
<dt>&quot;video_url_map&quot;</dt> 
<dd>an hash reference containing details about all available formats.</dd>
</dl> <p>The &quot;video_url_map&quot; has one key/value pair for each available format, where the key is the format identifier (can be used as &quot;fmt&quot; parameter for &quot;download&quot;, for example) and the value is a hash reference with the following data:</p>
<dl> 
<dt>&quot;fmt&quot;</dt> 
<dd>the format specifier, that can be passed to &quot;download&quot;</dd> 
<dt>&quot;resolution&quot;</dt> 
<dd>the resolution as <i>width</i>x<i>height</i></dd> 
<dt>&quot;suffix&quot;</dt> 
<dd>the suffix, providing a hint about the video format (e.g. webm, flv, ...)</dd> 
<dt>&quot;url&quot;</dt> 
<dd>the URL where the video can be found</dd>
</dl> 
<dl> 
<dt><b>ua([$ua])</b></dt> 
<dd> <pre>  $self-&gt;ua-&gt;agent();
  $self-&gt;ua($LWP_LIKE_OBJECT);
    </pre> <p>Sets and gets LWP::UserAgent object.</p> </dd> 
<dt><b>video_id($url)</b></dt> 
<dd>Parses given URL and returns video ID.</dd> 
<dt><b>playlist_id($url)</b></dt> 
<dd>Parses given URL and returns playlist ID.</dd> 
<dt><b>user_id($url)</b></dt> 
<dd>Parses given URL and returns YouTube username.</dd> 
<dt><b>get_video_id($video_id)</b></dt> 
 
<dt><b>get_video_url($video_id)</b></dt> 
 
<dt><b>get_title($video_id)</b></dt> 
 
<dt><b>get_user($video_id)</b></dt> 
 
<dt><b>get_fmt($video_id)</b></dt> 
 
<dt><b>get_fmt_list($video_id)</b></dt> 
 
<dt><b>get_suffix($video_id)</b></dt> 
 
<dt><b>playlist($id,$ref)</b></dt> 
<dd>Fetches a playlist and returns a ref to an array of hashes, where each hash represents a video from the playlist with youtube id, runtime in seconds and title. On playlists with many videos, the method iteratively downloads pages until the playlist is complete. <p>Optionally accepts a second argument, a hashref of options. Currently, you can pass a &quot;limit&quot; value to stop downloading of subsequent pages on larger playlists after x-amount of fetches (a limit of fetches, not playlist items). For example, pass 1 to only download the first page of videos from a playlist in order to &quot;skim&quot; the &quot;tip&quot; of new videos in a playlist. YouTube currently returns 100 videos at max per page.</p> <p>This method is used by the <i>youtube-playlists.pl</i> script.</p> </dd>
</dl> <h2>CONTRIBUTORS</h2>
<p>yusukebe</p> <h2>BUG REPORTING</h2>
<p>Please use github issues: &lt;https://github.com/xaicron/p5-www-youtube-download/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>WWW::YouTube::Info and WWW::YouTube::Info::Simple. WWW::NicoVideo::Download &lt;http://rg3.github.io/youtube-dl/&gt;</p> <h2>AUTHOR</h2>
<p>xaicron &lt;xaicron {@} cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Yuji Shimada.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
