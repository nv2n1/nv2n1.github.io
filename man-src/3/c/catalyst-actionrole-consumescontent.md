---
title: "Catalyst::ActionRole::ConsumesContent(3)"
name: "catalyst-actionrole-consumescontent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actionrole-consumescontent/"
description: "Catalyst::ActionRole::ConsumesContent – Match on HTTP Request Content-Type"
---

<p>Catalyst::ActionRole::ConsumesContent – Match on HTTP Request Content-Type</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Web::Controller::MyController;
    use base 'Catalyst::Controller';
    sub start : POST Chained('/') CaptureArg(0) { ... }
      sub is_json       : Chained('start') Consumes('application/json') { ... }
      sub is_urlencoded : Chained('start') Consumes('application/x-www-form-urlencoded') { ... }
      sub is_multipart  : Chained('start') Consumes('multipart/form-data') { ... }
      ## Alternatively, for common types...
      sub is_json       : Chained('start') Consume(JSON) { ... }
      sub is_urlencoded : Chained('start') Consumes(UrlEncoded) { ... }
      sub is_multipart  : Chained('start') Consumes(Multipart) { ... }
      ## Or allow more than one type
      sub is_more_than_one
        : Chained('start')
        : Consumes('application/x-www-form-urlencoded')
        : Consumes('multipart/form-data')
      {
        ## ...
      }
      1;</code></pre><h2>DESCRIPTION</h2>
<p>This is an action role that lets your Catalyst::Action match on the content type of the incoming request.</p>
<p>Generally when there's a PUT or POST request, there's a request content body with a matching MIME content type. Commonly this will be one of the types used with classic HTML forms ('application/x-www-form-urlencoded' for example) but there's nothing stopping you specifying any valid content type.</p>
<p>For matching purposes, we match strings but the casing is insensitive.</p> <h2>REQUIRES</h2>
<p>This role requires the following methods in the consuming class.</p> <h3>match</h3> <h3>match_captures</h3>
<p>Returns 1 if the action matches the existing request and zero if not.</p> <h2>METHODS</h2>
<p>This role defines the following methods</p> <h3>match</h3> <h3>match_captures</h3>
<p>Around method modifier that return 1 if the request content type matches one of the allowed content types (see &quot;http_methods&quot;) and zero otherwise.</p> <h3>allowed_content_types</h3>
<p>An array of strings that are the allowed content types for matching this action.</p> <h3>can_consume</h3>
<p>Boolean. Does the current request match content type with what this actionrole can consume?</p> <h3>list_extra_info</h3>
<p>Add the accepted content type to the debug screen.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
