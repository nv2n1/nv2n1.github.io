---
title: "Catalyst::ActionRole::HTTPMethods(3)"
name: "catalyst-actionrole-httpmethods"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actionrole-httpmethods/"
description: "Catalyst::ActionRole::HTTPMethods – Match on HTTP Methods"
---

<p>Catalyst::ActionRole::HTTPMethods – Match on HTTP Methods</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Web::Controller::MyController;
    use Moose;
    use MooseX::MethodAttributes;
    extends 'Catalyst::Controller';
    sub user_base : Chained('/') CaptureArg(0) { ... }
      sub get_user     : Chained('user_base') Args(1) GET { ... }
      sub post_user    : Chained('user_base') Args(1) POST { ... }
      sub put_user     : Chained('user_base') Args(1) PUT { ... }
      sub delete_user  : Chained('user_base') Args(1) DELETE { ... }
      sub head_user    : Chained('user_base') Args(1) HEAD { ... }
      sub options_user : Chained('user_base') Args(1) OPTIONS { ... }
      sub patch_user   : Chained('user_base') Args(1) PATCH { ... }
      sub post_and_put : Chained('user_base') POST PUT Args(1) { ... }
      sub method_attr  : Chained('user_base') Method('DELETE') Args(0) { ... }
    __PACKAGE__-&gt;meta-&gt;make_immutable;</code></pre><h2>DESCRIPTION</h2>
<p>This is an action role that lets your Catalyst::Action match on standard HTTP methods, such as GET, POST, etc.</p>
<p>Since most web browsers have limited support for rich HTTP Method vocabularies we use Plack::Middleware::MethodOverride which allows you to 'tunnel' your request method over POST This works in two ways. You can set an extension HTTP header &quot;X-HTTP-Method-Override&quot; which will contain the value of the desired request method, or you may set a search query parameter &quot;x-tunneled-method&quot;. Remember, these only work over HTTP Request type POST. See Plack::Middleware::MethodOverride for more.</p> <h2>REQUIRES</h2>
<p>This role requires the following methods in the consuming class.</p> <h3>match</h3> <h3>match_captures</h3>
<p>Returns 1 if the action matches the existing request and zero if not.</p> <h2>METHODS</h2>
<p>This role defines the following methods</p> <h3>match</h3> <h3>match_captures</h3>
<p>Around method modifier that return 1 if the request method matches one of the allowed methods (see &quot;http_methods&quot;) and zero otherwise.</p> <h3>allowed_http_methods</h3>
<p>An array of strings that are the allowed http methods for matching this action normalized as noted above (using X-Method* overrides).</p> <h3>list_extra_info</h3>
<p>Adds a key =&gt; [@values] &quot;HTTP_METHODS&quot; whose value is an ArrayRef of sorted allowed methods to the -&gt;list_extra_info HashRef. This is used primarily for debugging output.</p> <h3>_has_expected_http_method ($expected)</h3>
<p>Private method which returns 1 if $expected matches one of the allowed in &quot;http_methods&quot; and zero otherwise.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
