---
title: "WebService::YouTube::Video(3)"
name: "webservice-youtube-video"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-youtube-video/"
description: "WebService::YouTube::Video – Video class for YouTube."
---

<p>WebService::YouTube::Video – Video class for YouTube.</p> <h2>VERSION</h2>
<p>This document describes WebService::YouTube::Video version 1.0.3</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::YouTube::Video;
    my $video = WebService::YouTube::Video-&gt;new( { ... } );</code></pre><h2>DESCRIPTION</h2>
<p>This is a video class for YouTube.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new(\%fields)</h3>
<p>Creates and returns a new WebService::YouTube::Video object. %fields can contain parameters enumerated in &quot;ACCESSORS&quot; section.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>id</dt> 
 
<dt>author</dt> 
 
<dt>comment_count</dt> 
 
<dt>description</dt> 
 
<dt>length_seconds</dt> 
 
<dt>rating_avg</dt> 
 
<dt>rating_count</dt> 
 
<dt>tags</dt> 
 
<dt>thumbnail_url</dt> 
 
<dt>title</dt> 
 
<dt>upload_time</dt> 
 
<dt>url</dt> 
 
<dt>view_count</dt> 

</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WebService::YouTube::Video requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>WebService::YouTube, Class::Accessor::Fast</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-webservice-youtube@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=WebService-YouTube&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Hironori Yoshida &lt;yoshida@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
