---
title: "Flickr::Upload(3)"
name: "flickr-upload"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-upload/"
description: "Flickr::Upload – Upload images to \"flickr.com\""
---

<p>Flickr::Upload – Upload images to &quot;flickr.com&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>        use Flickr::Upload;
        my $ua = Flickr::Upload-&gt;new(
                {
                        'key' =&gt; '90909354',
                        'secret' =&gt; '37465825'
                });
        $ua-&gt;upload(
                'photo' =&gt; '/tmp/image.jpg',
                'auth_token' =&gt; $auth_token,
                'tags' =&gt; 'me myself eye',
                'is_public' =&gt; 1,
                'is_friend' =&gt; 1,
                'is_family' =&gt; 1
        ) or die "Failed to upload /tmp/image.jpg";</code></pre><h2>DESCRIPTION</h2>
<p>Upload an image to flickr.com.</p> <h2>METHODS</h2> <h3>new</h3>
<dl> 
<dt>Using Flickr Authentication</dt> 
<dd> <pre>        my $ua = Flickr::Upload-&gt;new(
                {
                        'key' =&gt; '90909354',
                        'secret' =&gt; '37465825'
                });
    </pre> </dd> 
<dt>Using OAuth Authentication</dt> 
<dd> <pre>        my $ua = Flickr::Upload-&gt;new(
                {
                        'consumer_key' =&gt; 'your_api_key',
                        'consumer_secret' =&gt; 'your_app_secret',
                });
    </pre> </dd> 
<dt>Retrieve saved configuration (possibly including OAuth access token)</dt> 
<dd> <pre>        my $config_file = &quot;$ENV{HOME}/saved-flickr.st&quot;;
        my $ua = Flickr::Upload-&gt;import_storable_config($config_file);
    </pre> </dd>
</dl>
<p>Instantiates a Flickr::Upload instance, using either the Flickr Authentication or the OAuth Authentication. The &quot;key&quot; or &quot;consumer_key&quot; argument is your API key and the &quot;secret&quot; or &quot;consumer_secret&quot; argument is the API secret associated with it. To get an API key and secret, go to &lt;https://www.flickr.com/services/api/key.gne&gt;.</p>
<p>The resulting Flickr::Upload instance is a subclass of Flickr::API and can be used for any other Flickr API calls. As such, Flickr::Upload is also a subclass of LWP::UserAgent.</p> <h3>upload</h3>
<pre>        my $photoid = $ua-&gt;upload(
                'photo' =&gt; '/tmp/image.jpg',
                'auth_token' =&gt; $auth_token,
                'tags' =&gt; 'me myself eye',
                'is_public' =&gt; 1,
                'is_friend' =&gt; 1,
                'is_family' =&gt; 1
                'async' =&gt; 0,
        );
</pre>
<p>Taking a Flickr::Upload instance $ua as an argument, this is basically a direct interface to the Flickr Photo Upload API. Required parameters are &quot;photo&quot; and, when using Flickr Authentication, &quot;auth_token&quot;. Note that the &quot;auth_token&quot; must have been issued against the API key and secret used to instantiate the uploader.</p>
<p>When using OAuth, &quot;auth_token&quot; is not required, and the Flickr::Upload instance must instead contain a valid Net::OAuth access token which can be added by calling the Flickr::API &quot;oauth_access_token&quot; method.</p>
<p>Returns the resulting identifier of the uploaded photo on success, &quot;undef&quot; on failure. According to the API documentation, after an upload the user should be directed to the page &lt;https://www.flickr.com/tools/uploader_edit.gne?ids=$photoid&gt;.</p>
<p>If the &quot;async&quot; option is non-zero, the photo will be uploaded asynchronously and a successful upload returns a ticket identifier. See &lt;https://www.flickr.com/services/api/upload.async.html&gt;. The caller can then periodically poll for a photo id using the &quot;check_upload&quot; method. Note that photo and ticket identifiers aren't necessarily numeric.</p> <h3>check_upload</h3>
<pre>        my %status2txt = (0 =&gt; 'not complete', 1 =&gt; 'completed', 2 =&gt; 'failed');
        my @rc = $ua-&gt;check_upload( @ticketids );
        for( @rc ) {
                print &quot;Ticket $_-&gt;{id} has $status2txt{$_-&gt;{complete}}\n&quot;;
                print &quot;\tPhoto id is $_-&gt;{photoid}\n&quot; if exists $_-&gt;{photoid};
        }
</pre>
<p>This function will check the status of one or more asynchronous uploads. A list of ticket identifiers are provided (@ticketids) and each is checked. This is basically just a wrapper around the Flickr API &quot;flickr.photos.upload.checkTickets&quot; method.</p>
<p>On success, a list of hash references is returned. Each hash contains a &quot;id&quot; (the ticket id), &quot;complete&quot; and, if completed, &quot;photoid&quot; members. &quot;invalid&quot; may also be returned. Status codes (for &quot;complete&quot;) are as documented at &lt;https://www.flickr.com/services/api/upload.async.html&gt; and, actually, the returned fields are identical to those listed in the &quot;ticket&quot; tag of the response. The returned list isn't guaranteed to be in any particular order.</p>
<p>This function polls a web server, so avoid calling it too frequently.</p> <h3>make_upload_request</h3>
<pre>        my $req = $uploader-&gt;make_upload_request(
                'auth_token' =&gt; '82374523',
                'tags' =&gt; 'me myself eye',
                'is_public' =&gt; 1,
                'is_friend' =&gt; 1,
                'is_family' =&gt; 1
        );
        $req-&gt;header( 'X-Greetz' =&gt; 'hi cal' );
        my $resp = $ua-&gt;request( $req );
</pre>
<p>Creates an HTTP::Request object loaded with all the flick upload parameters. This will also sign the request, which means you won't be able to mess any further with the upload request parameters.</p>
<p>Takes all the same parameters as upload, except that the photo argument isn't required. This in intended so that the caller can include it by messing directly with the HTTP content (via $DYNAMIC_FILE_UPLOAD or the HTTP::Message class, among other things). See &quot;t/&quot; directory from the source distribution for examples.</p>
<p>Returns a standard HTTP::Response POST object. The caller can manually do the upload or just call the upload_request function.</p> <h3>upload_request</h3>
<pre>        my $photoid = upload_request( $ua, $request );
</pre>
<p>Taking (at least) LWP::UserAgent and HTTP::Request objects as arguments, this executes the request and processes the result as a flickr upload. It's assumed that the request looks a lot like something created with make_upload_request. Note that the request must be signed according to the Flickr API authentication rules.</p>
<p>Returns the resulting identifier of the uploaded photo (or ticket for asynchronous uploads) on success, &quot;undef&quot; on failure. According to the API documentation, after an upload the user should be directed to the page &lt;https://www.flickr.com/tools/uploader_edit.gne?ids=$photoid&gt;.</p> <h3>file_length_in_encoded_chunk</h3>
<pre>        $HTTP::Request::Common::DYNAMIC_FILE_UPLOAD = 1;
        my $photo = 'image.jpeg';
        my $photo_size = (stat($photo))[7];
        my $req = $ua-&gt;make_upload_request( ... );
        my $gen = $req-&gt;content();
        die unless ref($gen) eq &quot;CODE&quot;;
        my $state;
        my $size;
        $req-&gt;content(
                sub {
                        my $chunk = &amp;$gen();
                        $size += Flickr::Upload::file_length_in_encoded_chunk(\$chunk, \$state, $photo_size);
                        warn &quot;$size bytes have now been uploaded&quot;;
                        return $chunk;
                }
        );
        $rc = $ua-&gt;upload_request( $req );
</pre>
<p>This subroutine is tells you how much of a chunk in a series of variable size multipart HTTP chunks contains a single file being uploaded given a reference to the current chunk, a reference to a state variable that lives between calls, and the size of the file being uploaded.</p>
<p>It can be used used along with HTTP::Request::Common's $HTTP::Request::Common::DYNAMIC_FILE_UPLOAD facility to implement upload progress bars or other upload monitors, see flickr_upload for a practical example and <i>t/progress_request.t</i> for tests.</p> <h3>photosets_create</h3>
<pre>        Calls Flickr's &quot;flickr.photosets.create&quot; method,
        to create a new Set.
        The set will use the PrimaryPhotoID as the thumbnail photo.
        returns: UNDEF on failure, PhotosetID on success.
        my $photoset_id = $ua-&gt;photosets_create( title =&gt; 'title',
                                       description =&gt; 'description',
                                       primary_photo_id =&gt; ID,
                                       auth_token =&gt; AUTH_TOKEN );
        $ua-&gt;photosets_addphoto ( photoset_id =&gt; $photoset_id,
                                  photo_id =&gt; ID );
</pre> <h3>photosets_addphoto</h3>
<pre>        Calls Flickr's &quot;flickr.photosets.addPhoto&quot; method,
        to add a (existing) photo to an existing set.
        returns: UNDEF on failure, TRUE on success.
        my $photoset_id = $ua-&gt;photosets_create( title =&gt; 'title',
                                       description =&gt; 'description',
                                       primary_photo_id =&gt; ID,
                                       auth_token =&gt; AUTH_TOKEN );
        $ua-&gt;photosets_addphoto ( photoset_id =&gt; $photoset_id,
                                  photo_id =&gt; ID );
</pre> <h2>SEE ALSO</h2>
<p>&lt;https://www.flickr.com/services/api/&gt;</p>
<p>Flickr::API</p> <h2>AUTHORS</h2>
<p>Christophe Beauregard, cpb@cpan.org</p>
<p>Ævar Arnfjörð Bjarmason, &lt;avar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is not an official Flickr.com (or Ludicorp, or Yahoo) service.</p>
<p>Copyright (C) 2004-2008 by Christophe Beauregard and 2008-2009 by Ævar Arnfjörð Bjarmason</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
