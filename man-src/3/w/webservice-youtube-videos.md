---
title: "WebService::YouTube::Videos(3)"
name: "webservice-youtube-videos"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-youtube-videos/"
description: "WebService::YouTube::Videos – Perl interface to youtube.videos.*"
---

<p>WebService::YouTube::Videos – Perl interface to youtube.videos.*</p> <h2>VERSION</h2>
<p>This document describes WebService::YouTube::Videos version 1.0.3</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::YouTube::Videos;
    
    my $api = WebService::YouTube::Videos-&gt;new( { dev_id =&gt; YOUR_DEV_ID } );
    
    # Call API youtube.videos.list_featured
    my @videos = $api-&gt;list_featured;
    foreach my $video (@videos) {
        # $video-&gt;isa('WebService::YouTube::Video');
    }
    
    # Call other APIs
    my @videos = $api-&gt;list_by_user($user);
    my @videos = $api-&gt;list_by_tag($tag);
    
    my $video = $api-&gt;get_details($video_id);
    
    # Parse XML
    my @video = $api-&gt;parse_xml($xml);    # when $xml contains &lt;video_list&gt;
    my $video = $api-&gt;parse_xml($xml);    # when $xml contains &lt;video_details&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl interface to YouTube REST API.</p>
<p>See <b>Developer APIs</b> &lt;http://youtube.com/dev&gt; and <b>Developer API -- REST Interface</b> &lt;http://youtube.com/dev_rest&gt; for details.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new(\%fields)</h3>
<p>Creates and returns a new WebService::YouTube::Videos object. %fields can contain parameters enumerated in &quot;ACCESSORS&quot; section.</p> <h3>parse_xml($xml)</h3>
<p>Parses XML and returns the result. $xml should be an object that XML::Simple can understand.</p> <h3>get_details( $video_id )</h3>
<p>Returns a WebService::YouTube::Video object. $video_id is an ID of the video which you want to get details.</p>
<p>See &lt;http://youtube.com/dev_api_ref?m=youtube.videos.get_details&gt; for details.</p> <h3>list_by_tag( $tag, \%fields )</h3>
<p>Returns an array of WebService::YouTube::Video object. $tag is a keyword string separated by a space. %fields can contain the optional parameters.</p>
<dl> 
<dt>page</dt> 
<dd>1 &lt;= page</dd> 
<dt>per_page</dt> 
<dd>per_page &lt;= 100 (default 20)</dd>
</dl>
<p>See &lt;http://youtube.com/dev_api_ref?m=youtube.videos.list_by_tag&gt; for details.</p> <h3>list_by_user( $user )</h3>
<p>Returns an array of WebService::YouTube::Video object. $tag is a keyword string separated by a space. %fields can contain optional parameters.</p>
<p>See &lt;http://youtube.com/dev_api_ref?m=youtube.videos.list_by_user&gt; for details.</p> <h3>list_featured( )</h3>
<p>Returns an array of WebService::YouTube::Video object.</p>
<p>See &lt;http://youtube.com/dev_api_ref?m=youtube.videos.list_featured&gt; for details.</p> <h3>ACCESSORS</h3>
<p><i>dev_id</i></p>
<p>Developer ID</p>
<p><i>ua</i></p>
<p>LWP::UserAgent object</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>dev_id is required</dt> 
<dd>Developer ID is required when you call API of YouTube.</dd> 
<dt>invalid XML</dt> 
<dd>The XML is not a YouTube's XML.</dd> 
<dt>unknown response</dt> 
<dd>The ut_response is neither &lt;video_list&gt; nor &lt;video_details&gt;.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WebService::YouTube::Videos requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Class::Accessor::Fast, LWP::UserAgent, XML::Simple, WebService::YouTube::Util, WebService::YouTube::Video</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-webservice-youtube@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=WebService-YouTube&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Hironori Yoshida &lt;yoshida@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
