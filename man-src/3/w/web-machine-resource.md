---
title: "Web::Machine::Resource(3)"
name: "web-machine-resource"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-machine-resource/"
description: "Web::Machine::Resource – A base resource class"
---

<p>Web::Machine::Resource – A base resource class</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  package HelloWorld::Resource;
  use strict;
  use warnings;
  use parent 'Web::Machine::Resource';
  sub content_types_provided { [{ 'text/html' =&gt; 'to_html' }] }
  sub to_html {
      q{&lt;html&gt;
          &lt;head&gt;
              &lt;title&gt;Hello World Resource&lt;/title&gt;
          &lt;/head&gt;
          &lt;body&gt;
              &lt;h1&gt;Hello World&lt;/h1&gt;
          &lt;/body&gt;
       &lt;/html&gt;}
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the core representation of the web resource in Web::Machine. It is this object which is interrogated through the state machine. It is important not to think of this as an instance of a single object, but as a web representation of a resource: there is a big difference.</p>
<p>For now I am keeping the documentation short, but much more needs to be written here. Below you will find a description of each method this object provides and what is expected of it. Your resource classes should extend the base Web::Machine::Resource class, overriding its methods as necessary. Sane defaults are provided for most methods, but you will want to create a &quot;content_types_provided&quot; method, as without this your resource will not be able to return any useful content.</p>
<p>The documentation was lovingly stolen from the ruby port of webmachine.</p> <h2>METHODS</h2>
<p>Keep in mind that the methods may be called more than once per request, so your implementations should be idempotent.</p>
<dl> 
<dt>init( \%args )</dt> 
<dd>This method is called right after the object is blessed and it is passed a reference to the original %args that were given to the constructor. By default, these will include &quot;request&quot; (Plack::Request) and &quot;response&quot; (Plack::Response) arguments. <p>If your resource is instantiated via Web::Machine then the contents of its &quot;resource_args&quot; parameter will be appended to the Web::Machine::Resource constructor arguments and made available to &quot;init&quot;:</p>  <pre>    use strict;
    use warnings;
    use Web::Machine;
    {
        package HelloWorld::Resource;
        use strict;
        use warnings;
        use JSON::XS qw[ encode_json ];
        use parent 'Web::Machine::Resource';
        sub init {
            my $self = shift;
            my $args = shift;
            # Plack::Request
            # my $request = $args-&gt;{request};
            # Plack::Response
            # my $response = $args-&gt;{response};
            $self-&gt;{json}
                = exists $args-&gt;{json}
                ? $args-&gt;{json}
                : {};
        }
        sub content_types_provided { [ { 'application/json' =&gt; 'to_json' } ] }
        sub to_json {
            my $self = shift;
            encode_json( $self-&gt;{json} );
        }
    }
    Web::Machine-&gt;new(
        resource      =&gt; 'HelloWorld::Resource',
        resource_args =&gt; [
            json =&gt; {
                message =&gt; 'Hello World!',
            },
        ],
    )-&gt;to_app;
    </pre> </dd> 
<dt>&quot;request&quot;</dt> 
<dd>Returns the Plack::Request (or subclass) request object for the current request.</dd> 
<dt>&quot;response&quot;</dt> 
<dd>Returns the Plack::Response (or subclass) response object for the current request.</dd> 
<dt>&quot;resource_exists&quot;</dt> 
<dd>Does the resource exist? <p>Returning a false value will result in a '404 Not Found' response.</p> <p>Defaults to true.</p> </dd> 
<dt>&quot;service_available&quot;</dt> 
<dd>Is the resource available? <p>Returning a false value will result in a '503 Service Not Available' response.</p> <p>Defaults to true.</p> <p>If the resource is only temporarily not available, add a 'Retry-After' response header in the body of the method.</p> </dd> 
<dt>&quot;is_authorized ( ?$authorization_header )&quot;</dt> 
<dd>Is the client or request authorized? <p>Parameter $authorization_header is the contents of the 'Authorization' header sent by the client, if present.</p> <p>Returning anything other than 1 will result in a '401 Unauthorized' response. If a string is returned, it will be used as the value in the 'WWW-Authenticate' response header, which can also be set manually.</p> <p>Defaults to true.</p> </dd> 
<dt>&quot;forbidden&quot;</dt> 
<dd>Is the request or client forbidden? <p>Returning a true value will result in a '403 Forbidden' response.</p> <p>Defaults to false.</p> </dd> 
<dt>&quot;allow_missing_post&quot;</dt> 
<dd>If the resource accepts POST requests to nonexistent resources, then this should return true. <p>Defaults to false.</p> </dd> 
<dt>&quot;malformed_request&quot;</dt> 
<dd>If the request is malformed, this should return true, which will result in a '400 Malformed Request' response. <p>Defaults to false.</p> </dd> 
<dt>uri_too_long( $uri )</dt> 
<dd>If the URI is too long to be processed, this should return true, which will result in a '414 Request URI Too Long' response. <p>Defaults to false.</p> </dd> 
<dt>known_content_type( $content_type )</dt> 
<dd>If the 'Content-Type' on PUT or POST is unknown, this should return false, which will result in a '415 Unsupported Media Type' response. <p>The value of $content_type is derived from the Plack::Request object and will therefore be an instance of the HTTP::Headers::ActionPack::MediaType class.</p> <p>Defaults to true.</p> </dd> 
<dt>valid_content_headers( $content_headers )</dt> 
<dd>Parameter $content_header is a HASH ref of the Request headers that begin with prefix 'Content-'. It will contain instances of HTTP::Headers::ActionPack::MediaType, HTTP::Headers::ActionPack::MediaTypeList and HTTP::Headers::ActionPack::PriorityList based on the headers included. See HTTP::Headers::ActionPack for details of the mappings. <p>If the request includes any invalid Content-* headers, this should return false, which will result in a '501 Not Implemented' response.</p> <p>Defaults to true.</p> </dd> 
<dt>valid_entity_length( $length )</dt> 
<dd>Parameter $length is a number indicating the size of the request body. <p>If the entity length on PUT or POST is invalid, this should return false, which will result in a '413 Request Entity Too Large' response.</p> <p>Defaults to true.</p> </dd> 
<dt>&quot;options&quot;</dt> 
<dd>If the OPTIONS method is supported and is used, this method should return a HASH ref of headers that should appear in the response. <p>Defaults to {}.</p> </dd> 
<dt>&quot;allowed_methods&quot;</dt> 
<dd>HTTP methods that are allowed on this resource. This must return an ARRAY ref of strings in all capitals. <p>Defaults to &quot;['GET','HEAD']&quot;.</p> </dd> 
<dt>&quot;known_methods&quot;</dt> 
<dd>HTTP methods that are known to the resource. Like &quot;allowed_methods&quot;, this must return an ARRAY ref of strings in all capitals. One could override this callback to allow additional methods, e.g. WebDAV. <p>Default includes all standard HTTP methods, &quot;['GET', 'HEAD', 'POST', 'PUT', 'DELETE', 'TRACE', 'CONNECT', 'OPTIONS']&quot;.</p> </dd> 
<dt>&quot;delete_resource&quot;</dt> 
<dd>This method is called when a DELETE request should be enacted, and should return true if the deletion succeeded. <p>Defaults to false.</p> </dd> 
<dt>&quot;delete_completed&quot;</dt> 
<dd>This method is called after a successful call to &quot;delete_resource&quot; and should return false if the deletion was accepted but cannot yet be guaranteed to have finished. <p>Defaults to true.</p> </dd> 
<dt>&quot;post_is_create&quot;</dt> 
<dd>If POST requests should be treated as a request to put content into a (potentially new) resource as opposed to a generic submission for processing, then this method should return true. If it does return true, then &quot;create_path&quot; will be called and the rest of the request will be treated much like a PUT to the path returned by that call. <p>Default is false.</p> </dd> 
<dt>&quot;create_path&quot;</dt> 
<dd>This will be called on a POST request if post_is_create? returns true. The path returned should be a valid URI part following the dispatcher prefix.</dd> 
<dt>&quot;create_path_after_handler&quot;</dt> 
<dd>This changes the behavior of &quot;create_path&quot; so that it will fire <i>after</i> the content handler has processed the request body. This allows the creation of paths that are more tightly tied to the newly created entity. <p>Default is false.</p> </dd> 
<dt>&quot;base_uri&quot;</dt> 
<dd>This will be called after &quot;create_path&quot; but before setting the Location response header, and is used to determine the root URI of the new resource. <p>Default is nil, which uses the URI of the request as the base.</p> </dd> 
<dt>&quot;process_post&quot;</dt> 
<dd>If post_is_create? returns false, then this will be called to process any POST request. If it succeeds, it should return true.</dd> 
<dt>&quot;content_types_provided&quot;</dt> 
<dd>This should return an ARRAY of HASH ref pairs where the key is the name of the media type and the value is a CODE ref (or name of a method) which can provide a resource representation in that media type. <p>For example, if a client request includes an 'Accept' header with a value that does not appear as a first element in any of the return pairs, then a '406 Not Acceptable' will be sent.</p> <p>The order of HASH ref pairs in the ARRAY is important. If no specific content type is requested (the client does not send an &quot;Accept&quot; header) then the first content type in the ARRAY will be used as the default.</p> <p>Default is an empty ARRAY ref.</p> </dd> 
<dt>&quot;content_types_accepted&quot;</dt> 
<dd>Similarly to content_types_provided, this should return an ARRAY of mediatype/handler pairs, except that it is for incoming resource representations -- for example, PUT requests. Handler functions usually want to use &quot;$request-&gt;body&quot; to access the incoming entity.</dd> 
<dt>&quot;charsets_provided&quot;</dt> 
<dd>This specifies the charsets that your resource support. Returning a value from this method enables content negotiation based on the client's Accept-Charset header. <p>The return value from this method must be an ARRAY ref. Each member of that array can be either a string or a HASH ref pair value. If the member is a string, it must be a valid character set name for the Encode module. Web::Machine will call encode() on the body using this character set if you set a body.</p>  <pre>  sub charsets_provided {
      return [ qw( UTF-8 ISO-8859-1 shiftjis ) ];
  }
    </pre> <p>If you return a HASHREF pair, the key must be a character set name and the value must be a CODE ref. This CODE ref will be called <i>as a method</i> on the resource object. It will receive a single parameter, a string to be encoded. It is expected to return a scalar containing <b>bytes</b>, not characters. This will be used to encode the body you provide.</p>  <pre>  sub charsets_provided {
      return [
          {
              'UTF-8' =&gt; sub {
                  my $self   = shift;
                  my $string = shift;
                  return make_some_bytes($string),;
              },
          },
          {
              'ISO-8859-1' =&gt; sub {
                  my $self   = shift;
                  my $string = shift;
                  return strip_non_ascii($string),;
              },
          },
      ];
  }
    </pre> <p>The character set name will be appended to the Content-Type header returned the client.</p> <p>If a client specifies the same preference for two or more character sets that your resource provides, then Web::Machine chooses the first character set in the returned ARRAY ref.</p> <p><b>CAVEAT:</b> Note that currently &quot;Web::Machine&quot; does not support the use of encodings when the body is returned as a CODE ref. This is a bug to be remedied in the future.</p> <p>Default is an empty list.</p> </dd> 
<dt>&quot;default_charset&quot;</dt> 
<dd>If the client does not provide an Accept-Charset header, this sub is called to provide a default charset. The return value must be either a string or a hashref consisting of a single pair, where the key is a character set name and the value is a subroutine. <p>This works just like the charsets_provided() method, except that you can only return a single value.</p> </dd> 
<dt>&quot;languages_provided&quot;</dt> 
<dd>This should return a list of language tags provided by the resource. Default is the empty Array, in which the content is in no specific language.</dd> 
<dt>&quot;encodings_provided&quot;</dt> 
<dd>This should return a HASH of encodings mapped to encoding methods for Content-Encodings your resource wants to provide. The encoding will be applied to the response body automatically by &quot;Web::Machine&quot;. <p><b>CAVEAT:</b> Note that currently &quot;Web::Machine&quot; does not support the use of encodings when the body is returned as a CODE ref. This is a bug to be remedied in the future.</p> <p>Default includes only the 'identity' encoding.</p> </dd> 
<dt>&quot;variances&quot;</dt> 
<dd>If this method is implemented, it should return a list of strings with header names that should be included in a given response's Vary header. The standard content negotiation headers (Accept, Accept-Encoding, Accept-Charset, Accept-Language) do not need to be specified here as &quot;Web::Machine&quot; will add the correct elements of those automatically depending on resource behavior. <p>Default is [].</p> </dd> 
<dt>&quot;is_conflict&quot;</dt> 
<dd>If this returns true, the client will receive a '409 Conflict' response. This is only called for PUT requests. <p>Default is false.</p> </dd> 
<dt>&quot;multiple_choices&quot;</dt> 
<dd>If this returns true, then it is assumed that multiple representations of the response are possible and a single one cannot be automatically chosen, so a 300 Multiple Choices will be sent instead of a 200. <p>Default is false.</p> </dd> 
<dt>&quot;previously_existed&quot;</dt> 
<dd>If this resource is known to have existed previously, this method should return true. <p>Default is false.</p> </dd> 
<dt>&quot;moved_permanently&quot;</dt> 
<dd>If this resource has moved to a new location permanently, this method should return the new location as a String or URI. <p>Default is to return false.</p> </dd> 
<dt>&quot;moved_temporarily&quot;</dt> 
<dd>If this resource has moved to a new location temporarily, this method should return the new location as a String or URI. <p>Default is to return false.</p> </dd> 
<dt>&quot;last_modified&quot;</dt> 
<dd>This method should return the last modified date/time of the resource which will be added as the Last-Modified header in the response and used in negotiating conditional requests. This should be in the form of an instance of HTTP::Headers::ActionPack::DateHeader. <p>Default is undef.</p> </dd> 
<dt>&quot;expires&quot;</dt> 
<dd>If the resource expires, this method should return the date/time it expires. This should be in the form of an instance of HTTP::Headers::ActionPack::DateHeader. <p>Default is nil.</p> </dd> 
<dt>&quot;generate_etag&quot;</dt> 
<dd>If this returns a value, it will be used as the value of the ETag header and for comparison in conditional requests. <p>Default is undef.</p> </dd> 
<dt>finish_request( $metadata )</dt> 
<dd>This method is called just before the final response is constructed and sent. It is passed the collected $metadata from the FSM, which may or may not have information in it. <p>The return value is ignored, so any effect of this method must be by modifying the response.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>bugs may be submitted through &lt;https://github.com/houseabsolute/webmachine-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
