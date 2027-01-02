---
title: "WebService::YouTube::Util(3)"
name: "webservice-youtube-util"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-youtube-util/"
description: "WebService::YouTube::Util – Utility for WebService::YouTube"
---

<p>WebService::YouTube::Util – Utility for WebService::YouTube</p> <h2>VERSION</h2>
<p>This document describes WebService::YouTube::Util version 1.0.3</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::YouTube::Util;
    
    # Get an URI of RSS
    my $uri = WebService::YouTube::Util-&gt;rss_uri( 'global', 'recently_added' );
    
    # Get an URI of REST API
    my $uri = WebService::YouTube::Util-&gt;rest_uri( $dev_id,
                                                   'youtube.videos.list_by_tag',
                                                   { tag =&gt; 'monkey' }
                                                 );
    
    # Get a downloadable URI
    my $uri = WebService::YouTube::Util-&gt;get_video_uri('rdwz7QiG0lk');
    
    # Get a video which type is .flv
    my $content = WebService::YouTube::Util-&gt;get_video('rdwz7QiG0lk');</code></pre><h2>DESCRIPTION</h2>
<p>This is an utility for WebService::YouTube.</p> <h2>SUBROUTINES/METHODS</h2> <h3>rss_uri( $type, $arg )</h3>
<p>Returns a URI of RSS. $type should be 'global' or 'tag' or 'user'. $arg is required when $type is 'tag' or 'user'.</p> <h3>rest_uri( $dev_id, $method, \%fields )</h3>
<p>Returns a URI of REST API. $dev_id is your developer ID of YouTube. $method is a method name like a 'youtube.*.*'. %fields can contain optional parameter.</p> <h3>get_video_uri( $video, \%args )</h3>
<p>Returns a downloadable URI of $video. $video should be a video ID or a WebService::YouTube::Video object. %args can contain some optional arguments.</p>
<dl> 
<dt>ua</dt> 
<dd>LWP::UserAgent object</dd>
</dl> <h3>get_video( $video, \%args )</h3>
<p>Returns a downloaded content of $video. $video should be a video ID or a WebService::YouTube::Video object. %args can contain some optional arguments.</p>
<dl> 
<dt>ua</dt> 
<dd>LWP::UserAgent object</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>type of ... is not supported</dt> 
<dd>No such RSS. The type should be 'global' or 'tag' or 'user'.</dd> 
<dt>got a page but it is invalid page</dt> 
<dd>Maybe, YouTube is being maintained. :-)</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WebService::YouTube::Util requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>WebService::YouTube, LWP::UserAgent, URI::Escape</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-webservice-youtube@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=WebService-YouTube&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Hironori Yoshida &lt;yoshida@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
