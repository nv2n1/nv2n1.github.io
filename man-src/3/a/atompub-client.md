---
title: "Atompub::Client(3)"
name: "atompub-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atompub-client/"
description: "Atompub::Client – A client for the Atom Publishing Protocol"
---

<p>Atompub::Client – A client for the Atom Publishing Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    use Atompub::Client;
    my $client = Atompub::Client-&gt;new;
    $client-&gt;username('Melody');
    $client-&gt;password('Nelson');
    #$client-&gt;proxy( $proxy_uri );
    # Get a Service Document
    my $service = $client-&gt;getService($service_uri);
    my @workspaces = $service-&gt;workspaces;
    my @collections = $workspaces[0]-&gt;collections;
    # CRUD an Entry Resource; assuming that the 0-th collection supports
    # Entry Resources
    my $collection_uri = $collections[0]-&gt;href;
    my $name = 'New Post';
    my $entry = XML::Atom::Entry-&gt;new;
    $entry-&gt;title($name);
    $entry-&gt;content('Content of my post.');
    my $edit_uri = $client-&gt;createEntry($collection_uri, $entry, $name);
    my $feed = $client-&gt;getFeed($collection_uri);
    my @entries = $feed-&gt;entries;
    $entry = $client-&gt;getEntry($edit_uri);
    $client-&gt;updateEntry($edit_uri, $entry);
    $client-&gt;deleteEntry($edit_uri);
    # CRUD a Media Resource; assuming that the 1-st collection supports
    # Media Resources
    my $collection_uri = $collections[1]-&gt;href;
    my $name = 'My Photo';
    my $edit_uri = $client-&gt;createMedia($collection_uri, 'sample1.png',
                                        'image/png', $name);
    # Get a href attribute of an "edit-media" link
    my $edit_media_uri = $client-&gt;resource-&gt;edit_media_link;
    my $binary = $client-&gt;getMedia($edit_media_uri);
    $client-&gt;updateMedia($edit_media_uri, 'sample2.png', 'image/png');
    $client-&gt;deleteEntry($edit_media_uri);
    # Access to the requested HTTP::Request object
    my $request  = $client-&gt;request;
    # Access to the received HTTP::Response object
    my $response = $client-&gt;response;
    # Access to the received resource (XML::Atom object or binary data)
    my $resource = $client-&gt;resource;</code></pre><h2>DESCRIPTION</h2>
<p>Atompub::Client implements a client for the Atom Publishing Protocol described at &lt;http://www.ietf.org/rfc/rfc5023.txt&gt;.</p>
<p>The client supports the following features:</p>
<ul> <li>Authentication <p>Atompub::Client supports the Basic and WSSE Authentication described in &lt;http://www.intertwingly.net/wiki/pie/DifferentlyAbledClients&gt;.</p> </li> <li>Service Document <p>Atompub::Client understands Service Documents, in which information of collections are described, such as URIs, acceptable media types, and allowable categories.</p> </li> <li>Media Resource support <p>Media Resources (binary data) as well as Entry Resources are supported. You can create and edit Media Resources such as image and video by using Atompub::Client.</p> </li> <li>Media type check <p>Atompub::Client checks media types of resources before creating and editing them to the collection. Acceptable media types are shown in <i>app:accept</i> elements in the Service Document.</p> </li> <li>Category check <p>Atompub::Client checks categories in Entry Resources before creating and editing them to the collection. Allowable categories are shown in <i>app:categories</i> elements in the Service Document.</p> </li> <li>Cache controll and versioning <p>On-memory cache and versioning, which are controlled by <i>ETag</i> and <i>Last-Modified</i> header, are implemented in Atompub::Client.</p> </li> <li>Naming resources by <i>Slug</i> header <p>The client can specify <i>Slug</i> header when creating a resource, which may be used as part of the resource URI.</p> </li>
</ul> <h2>METHODS</h2> <h3>Atompub::Client-&gt;new([ %options ])</h3>
<p>Creates a new Atompub client object. The options are same as LWP::UserAgent.</p> <h3>$client-&gt;getService($service_uri)</h3>
<p>Retrieves a Service Document at URI $service_uri.</p>
<p>Returns an XML::Atom::Service object on success, false otherwise.</p> <h3>$client-&gt;getCategories($category_uri)</h3>
<p>Retrieves a Category Document at URI $category_uri.</p>
<p>Returns an XML::Atom::Categories object on success, false otherwise.</p> <h3>$client-&gt;getFeed($collection_uri)</h3>
<p>Retrieves a Feed Document from the collection at URI $collection_uri.</p>
<p>Returns an XML::Atom::Feed object, false otherwise.</p> <h3>$client-&gt;createEntry($collection_uri, $entry, [ $slug ])</h3>
<p>Creates a new entry in the collection at URI $collection_uri.</p>
<p>$entry must be an XML::Atom::Entry object.</p>
<p>If $slug is provided, it is set in <i>Slug</i> header and may be used as part of the resource URI.</p>
<p>Returns a <i>Location</i> header, which contains a URI of the newly created resource, or false on error.</p> <h3>$client-&gt;createMedia($collection_uri, $media, $media_type, [ $slug ])</h3>
<p>Creates a new Media Resource and a Media Link Entry in the collection at URI $collection_uri.</p>
<p>If $media is a reference to a scalar, it is treated as the binary. If a scalar, treated as a file containing the Media Resource.</p>
<p>$media_type is the media type of the Media Resource, such as 'image/png'.</p>
<p>$slug is set in the <i>Slug</i> header, and may be used as part of the resource URI.</p>
<p>Returns a <i>Location</i> header, which contains a URI of the newly created resource, or false on error.</p> <h3>$client-&gt;getEntry($edit_uri)</h3>
<p>Retrieves an Entry Document with the given URI $edit_uri.</p>
<p>Returns an XML::Atom::Entry object on success, false otherwise. If the server returns 304 (Not Modified), returns a cache of the Media Resource.</p> <h3>$client-&gt;getMedia($edit_uri)</h3>
<p>Retrieves a Media Resource with the given URI $edit_uri.</p>
<p>Returns binary data of the Media Resource on success, false otherwise. If the server returns 304 (Not Modified), returns a cache of the Media Resource.</p> <h3>$client-&gt;updateEntry($edit_uri, $entry)</h3>
<p>Updates the Entry Document at URI $edit_uri with the new Entry Document $entry, which must be an XML::Atom::Entry object.</p>
<p>Returns true on success, false otherwise.</p> <h3>$client-&gt;updateMedia($edit_uri, $media, $media_type)</h3>
<p>Updates the Media Resource at URI $edit_uri with the $media.</p>
<p>If $media is a reference to a scalar, it is treated as the binary. If a scalar, treated as a file containing the Media Resource.</p>
<p>$media_type is the media type of the Media Resource, such as 'image/png'.</p>
<p>Returns true on success, false otherwise.</p> <h3>$client-&gt;deleteEntry($edit_uri)</h3>
<p>Deletes the Entry Document at URI $edit_uri.</p>
<p>Returns true on success, false otherwise.</p> <h3>$client-&gt;deleteMedia($edit_uri)</h3>
<p>Deletes the Media Resource at URI $edit_uri and related Media Link Entry.</p>
<p>Returns true on success, false otherwise.</p> <h2>Accessors</h2> <h3>$client-&gt;username([ $username ])</h3>
<p>If called with an argument, sets the username for login to $username.</p>
<p>Returns the current username that will be used when logging in to the Atompub server.</p> <h3>$client-&gt;password([ $password ])</h3>
<p>If called with an argument, sets the password for login to $password.</p>
<p>Returns the current password that will be used when logging in to the Atompub server.</p> <h3>$client-&gt;proxy([ $proxy_uri ])</h3>
<p>If called with an argument, sets URI of proxy server like 'http://proxy.example.com:8080'.</p>
<p>Returns the current URI of the proxy server.</p> <h3>$client-&gt;resource</h3> <h3>$client-&gt;rc</h3>
<p>An accessor for Entry or Media Resource, which was retrieved in the previous action.</p> <h3>$client-&gt;request</h3> <h3>$client-&gt;req</h3>
<p>An accessor for an HTTP::Request object, which was used in the previous action.</p> <h3>$client-&gt;response</h3> <h3>$client-&gt;res</h3>
<p>An accessor for an HTTP::Response object, which was used in the previous action.</p> <h2>INTERNAL INTERFACES</h2> <h3>$client-&gt;init</h3> <h3>$client-&gt;ua</h3>
<p>Accessor to the UserAgent.</p> <h3>$client-&gt;info</h3>
<p>An accessor to information of Collections described in a Service Document.</p> <h3>$client-&gt;cache</h3>
<p>An accessor to the resource cache.</p> <h3>$client-&gt;munge_request($req)</h3> <h3>$client-&gt;_clear</h3> <h3>$client-&gt;_get_service(\%args)</h3> <h3>$client-&gt;_get_categories(\%args)</h3> <h3>$client-&gt;_get_feed(\%args)</h3> <h3>$client-&gt;_create_resource(\%args)</h3> <h3>$client-&gt;_get_resource(\%args)</h3> <h3>$client-&gt;_update_resource(\%args)</h3> <h3>$client-&gt;_delete_resource(\%args)</h3> <h2>ERROR HANDLING</h2>
<p>Methods return &quot;undef&quot; on error, and the error message can be retrieved using the <i>errstr</i> method.</p> <h2>SEE ALSO</h2>
<p>XML::Atom XML::Atom::Service Atompub</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
