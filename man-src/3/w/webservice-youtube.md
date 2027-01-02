---
title: "WebService::YouTube(3)"
name: "webservice-youtube"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-youtube/"
description: "WebService::YouTube – Perl interface to YouTube"
---

<p>WebService::YouTube – Perl interface to YouTube</p> <h2>VERSION</h2>
<p>This document describes WebService::YouTube version 1.0.3</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::YouTube;
    
    my $youtube = WebService::YouTube-&gt;new( { dev_id =&gt; 'YOUR_DEV_ID' } );
    
    # Get videos via REST API
    my @videos = $youtube-&gt;videos-&gt;list_featured;
    
    # Get videos via RSS Feed
    my @videos = $youtube-&gt;feeds-&gt;recently_added;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl interface to YouTube API and RSS. See Developers Page &lt;http://youtube.com/dev&gt; and About RSS &lt;http://www.youtube.com/rssls&gt; for details.</p>
<p><b></b><b><i>This module support only Legacy API, does not support YouTube Data API based on Google data protocol.</i></b><b></b> See YouTube Data API Overview &lt;http://code.google.com/apis/youtube/overview.html&gt; for details.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new(\%fields)</h3>
<p>Creates and returns a new WebService::YouTube object. %fields can contain parameters enumerated in &quot;ACCESSORS&quot; section.</p> <h3>videos( )</h3>
<p>Returns a WebService::YouTube::Videos object.</p> <h3>feeds( )</h3>
<p>Returns a WebService::YouTube::Feeds object.</p> <h3>ACCESSORS</h3>
<p><i>dev_id</i></p>
<p>Developer ID</p>
<p><i>ua</i></p>
<p>LWP::UserAgent object</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WebService::YouTube requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Class::Accessor::Fast, WebService::YouTube::Videos, WebService::YouTube::Feeds</p> <h2>INCOMPATIBILITIES</h2>
<p>WWW::YouTube</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-webservice-youtube@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=WebService-YouTube&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Hironori Yoshida &lt;yoshida@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
