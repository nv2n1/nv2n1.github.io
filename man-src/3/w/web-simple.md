---
title: "Web::Simple(3)"
name: "web-simple"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-simple/"
description: "Web::Simple – A quick and easy way to build simple web applications"
---

<p>Web::Simple – A quick and easy way to build simple web applications</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/env perl
  package HelloWorld;
  use Web::Simple;
  sub dispatch_request {
    GET =&gt; sub {
      [ 200, [ 'Content-type', 'text/plain' ], [ 'Hello world!' ] ]
    },
    '' =&gt; sub {
      [ 405, [ 'Content-type', 'text/plain' ], [ 'Method not allowed' ] ]
    }
  }
  HelloWorld-&gt;run_if_script;</code></pre><p>If you save this file into your cgi-bin as "hello-world.cgi" and then visit:</p><pre><code>  http://my.server.name/cgi-bin/hello-world.cgi/</code></pre><p>you'll get the "Hello world!" string output to your browser. At the same time this file will also act as a class module, so you can save it as HelloWorld.pm and use it as-is in test scripts or other deployment mechanisms.</p><p>Note that you should retain the -&gt;run_if_script even if your app is a module, since this additionally makes it valid as a .psgi file, which can be extremely useful during development.</p><p>For more complex examples and non-CGI deployment, see Web::Simple::Deployment. To get help with Web::Simple, please connect to the irc.perl.org IRC network and join #web-simple.</p><h2>DESCRIPTION</h2>
<p>The philosophy of Web::Simple is to keep to an absolute bare minimum for everything. It is not designed to be used for large scale applications; the Catalyst web framework already works very nicely for that and is a far more mature, well supported piece of software.</p>
<p>However, if you have an application that only does a couple of things, and want to not have to think about complexities of deployment, then Web::Simple might be just the thing for you.</p>
<p>The only public interface the Web::Simple module itself provides is an &quot;import&quot; based one:</p>

<pre>  use Web::Simple 'NameOfApplication';
</pre>
<p>This sets up your package (in this case &quot;NameOfApplication&quot; is your package) so that it inherits from Web::Simple::Application and imports strictures, as well as installs a &quot;PSGI_ENV&quot; constant for convenience, as well as some other subroutines.</p>
<p>Importing strictures will automatically make your code use the &quot;strict&quot; and &quot;warnings&quot; pragma, so you can skip the usual:</p>

<pre>  use strict;
  use warnings FATAL =&gt; 'all';
</pre>
<p>provided you 'use Web::Simple' at the top of the file. Note that we turn on *fatal* warnings so if you have any warnings at any point from the file that you did 'use Web::Simple' in, then your application will die. This is, so far, considered a feature.</p>
<p>When we inherit from Web::Simple::Application we also use Moo, which is the the equivalent of:</p>

<pre>  {
    package NameOfApplication;
    use Moo;
    extends 'Web::Simple::Application';
  }
</pre>
<p>So you can use Moo features in your application, such as creating attributes using the &quot;has&quot; subroutine, etc. Please see the documentation for Moo for more information.</p>
<p>It also exports the following subroutines for use in dispatchers:</p>

<pre>  response_filter { ... };
  redispatch_to '/somewhere';
</pre>
<p>Finally, import sets</p>

<pre>  $INC{&quot;NameOfApplication.pm&quot;} = 'Set by &quot;use Web::Simple;&quot; invocation';
</pre>
<p>so that perl will not attempt to load the application again even if</p>

<pre>  require NameOfApplication;
</pre>
<p>is encountered in other code.</p>
<p>One important thing to remember when using</p>

<pre>  NameOfApplication-&gt;run_if_script;
</pre>
<p>At the end of your app is that this call will create an instance of your app for you automatically, regardless of context. An easier way to think of this would be if the method were more verbosely named</p>

<pre> NameOfApplication-&gt;run_request_if_script_else_turn_coderef_for_psgi;
</pre> <h2>DISPATCH STRATEGY</h2>
<p>Web::Simple despite being straightforward to use, has a powerful system for matching all sorts of incoming URLs to one or more subroutines. These subroutines can be simple actions to take for a given URL, or something more complicated, including entire Plack applications, Plack::Middleware and nested subdispatchers.</p> <h3>Examples</h3>
<pre> sub dispatch_request {
   (
     # matches: GET /user/1.htm?show_details=1
     #          GET /user/1.htm
     'GET + /user/* + ?show_details~ + .htm|.html|.xhtml' =&gt; sub {
       my ($self, $user_id, $show_details) = @_;
       ...
     },
     # matches: POST /user?username=frew
     #          POST /user?username=mst&amp;first_name=matt&amp;last_name=trout
     'POST + /user + ?username=&amp;*' =&gt; sub {
        my ($self, $username, $misc_params) = @_;
       ...
     },
     # matches: DELETE /user/1/friend/2
     'DELETE + /user/*/friend/*' =&gt; sub {
       my ($self, $user_id, $friend_id) = @_;
       ...
     },
     # matches: PUT /user/1?first_name=Matt&amp;last_name=Trout
     'PUT + /user/* + ?first_name~&amp;last_name~' =&gt; sub {
       my ($self, $user_id, $first_name, $last_name) = @_;
       ...
     },
     '/user/*/...' =&gt; sub {
       my $user_id = $_[1];
       (
         # matches: PUT /user/1/role/1
         'PUT + /role/*' =&gt; sub {
           my $role_id = $_[1];
           ...
         },
         # matches: DELETE /user/1/role/1
         'DELETE + /role/*' =&gt; sub {
           my $role_id = $_[1];
           ...
         },
       );
     },
   );
 }
</pre> <h3>The dispatch cycle</h3>
<p>At the beginning of a request, your app's dispatch_request method is called with the PSGI $env as an argument. You can handle the request entirely in here and return a PSGI response arrayref if you want:</p>

<pre>  sub dispatch_request {
    my ($self, $env) = @_;
    [ 404, [ 'Content-type' =&gt; 'text/plain' ], [ 'Amnesia == fail' ] ]
  }
</pre>
<p>However, generally, instead of that, you return a set of route/target pairs:</p>

<pre>  sub dispatch_request {
    my $self = shift;
    (
      '/' =&gt; sub { redispatch_to '/index.html' },
      '/user/*' =&gt; sub { $self-&gt;show_user($_[1]) },
      'POST + %*' =&gt; 'handle_post',
      ...
    );
  }
</pre>
<p>Well, a sub is a valid PSGI response too (for ultimate streaming and async cleverness). If you want to return a PSGI sub you have to wrap it into an array ref.</p>

<pre>  sub dispatch_request {
    [ sub {
        my $respond = shift;
        # This is pure PSGI here, so read perldoc PSGI
    } ]
  }
</pre>
<p>If you return a string followed by a subroutine or method name, the string is treated as a match specification - and if the test is passed, the subroutine is called as a method and passed any matched arguments (see below for more details).</p>
<p>You can also return a plain subroutine which will be called with just $env - remember that in this case if you need $self you <b>must</b> close over it.</p>
<p>If you return a normal object, Web::Simple will simply return it upwards on the assumption that a response_filter (or some arbitrary Plack::Middleware) somewhere will convert it to something useful. This allows:</p>

<pre>  sub dispatch_request {
    my $self = shift;
    (
      '.html' =&gt; sub { response_filter { $self-&gt;render_zoom($_[0]) } },
      '/user/*' =&gt; sub { $self-&gt;users-&gt;get($_[1]) },
    );
  }
</pre>
<p>An alternative to using string + suborutine to declare a route is to use the sub prototype -</p>

<pre>  sub dispatch_request {
    my $self = shift;
    (
      sub (.html) { response_filter { $self-&gt;render_zoom($_[0]) } },
      sub (/user/) { $self-&gt;users-&gt;get($_[1]) },
      $self-&gt;can('handle_post'), # if declared as 'sub handle_post (...) {'
    )
  }
</pre>
<p>This can be useful sugar, especially if you want to keep method-based dispatchers' route specifications on the methods.</p>
<p>to render a user object to HTML, if there is an incoming URL such as:</p>

<pre>  http://myweb.org/user/111.html
</pre>
<p>This works because as we descend down the dispachers, we first match &quot;sub (.html)&quot;, which adds a &quot;response_filter&quot; (basically a specialized routine that follows the Plack::Middleware specification), and then later we also match &quot;sub (/user/*)&quot; which gets a user and returns that as the response. This user object 'bubbles up' through all the wrapping middleware until it hits the &quot;response_filter&quot; we defined, after which the return is converted to a true html response.</p>
<p>However, two types of objects are treated specially - a &quot;Plack::Component&quot; object will have its &quot;to_app&quot; method called and be used as a dispatcher:</p>

<pre>  sub dispatch_request {
    my $self = shift;
    (
      '/static/...' =&gt; sub { Plack::App::File-&gt;new(...) },
      ...
    );
  }
</pre>
<p>A Plack::Middleware object will be used as a filter for the rest of the dispatch being returned into:</p>

<pre>  ## responds to /admin/track_usage AND /admin/delete_accounts
  sub dispatch_request {
    my $self = shift;
    (
      '/admin/**' =&gt; sub {
        Plack::Middleware::Session-&gt;new(%opts);
      },
      '/admin/track_usage' =&gt; sub {
        ## something that needs a session
      },
      '/admin/delete_accounts' =&gt; sub {
        ## something else that needs a session
      },
    );
  }
</pre>
<p>Note that this is for the dispatch being <b>returned</b> to, so if you want to provide it inline you need to do:</p>

<pre>  ## ALSO responds to /admin/track_usage AND /admin/delete_accounts
  sub dispatch_request {
    my $self = shift;
    (
      '/admin/...' =&gt; sub {
        (
          sub {
            Plack::Middleware::Session-&gt;new(%opts);
          },
          '/track_usage' =&gt; sub {
            ## something that needs a session
          },
          '/delete_accounts' =&gt; sub {
            ## something else that needs a session
          },
        );
      }
    );
  }
</pre>
<p>And that's it - but remember that all this happens recursively - it's dispatchers all the way down. A URL incoming pattern will run all matching dispatchers and then hit all added filters or Plack::Middleware.</p> <h3>Web::Simple match specifications</h3>
<p><i>Method matches</i></p>

<pre>  'GET' =&gt; sub {
</pre>
<p>A match specification beginning with a capital letter matches HTTP requests with that request method.</p>
<p><i>Path matches</i></p>

<pre>  '/login' =&gt; sub {
</pre>
<p>A match specification beginning with a / is a path match. In the simplest case it matches a specific path. To match a path with a wildcard part, you can do:</p>

<pre>  '/user/*' =&gt; sub {
    $self-&gt;handle_user($_[1])
</pre>
<p>This will match /user/&lt;anything&gt; where &lt;anything&gt; does not include a literal / character. The matched part becomes part of the match arguments. You can also match more than one part:</p>

<pre>  '/user/*/*' =&gt; sub {
    my ($self, $user_1, $user_2) = @_;
  '/domain/*/user/*' =&gt; sub {
    my ($self, $domain, $user) = @_;
</pre>
<p>and so on. To match an arbitrary number of parts, use &quot;**&quot;:</p>

<pre>  '/page/**' =&gt; sub {
    my ($self, $match) = @_;
</pre>
<p>This will result in a single element for the entire match. Note that you can do</p>

<pre>  '/page/**/edit' =&gt; sub {
</pre>
<p>to match an arbitrary number of parts up to but not including some final part.</p>
<p>Note: Since Web::Simple handles a concept of file extensions, &quot;*&quot; and &quot;**&quot; matchers will not by default match things after a final dot, and this can be modified by using &quot;*.*&quot; and &quot;**.*&quot; in the final position, e.g.:</p>

<pre>  /one/*       matches /one/two.three    and captures &quot;two&quot;
  /one/*.*     matches /one/two.three    and captures &quot;two.three&quot;
  /**          matches /one/two.three    and captures &quot;one/two&quot;
  /**.*        matches /one/two.three    and captures &quot;one/two.three&quot;
</pre>
<p>Finally,</p>

<pre>  '/foo/...' =&gt; sub {
</pre>
<p>Will match &quot;/foo/&quot; on the beginning of the path <b>and</b> strip it. This is designed to be used to construct nested dispatch structures, but can also prove useful for having e.g. an optional language specification at the start of a path.</p>
<p>Note that the '...' is a &quot;maybe something here, maybe not&quot; so the above specification will match like this:</p>

<pre>  /foo         # no match
  /foo/        # match and strip path to '/'
  /foo/bar/baz # match and strip path to '/bar/baz'
</pre>
<p>Almost the same,</p>

<pre>  '/foo...' =&gt; sub {
</pre>
<p>Will match on &quot;/foo/bar/baz&quot;, but also include &quot;/foo&quot;. Otherwise it operates the same way as &quot;/foo/...&quot;.</p>

<pre>  /foo         # match and strip path to ''
  /foo/        # match and strip path to '/'
  /foo/bar/baz # match and strip path to '/bar/baz'
</pre>
<p>Please note the difference between &quot;sub(/foo/...)&quot; and &quot;sub(/foo...)&quot;. In the first case, this is expecting to find something after &quot;/foo&quot; (and fails to match if nothing is found), while in the second case we can match both &quot;/foo&quot; and &quot;/foo/more/to/come&quot;. The following are roughly the same:</p>

<pre>  '/foo'     =&gt; sub { 'I match /foo' },
  '/foo/...' =&gt; sub {
    (
      '/bar' =&gt; sub { 'I match /foo/bar' },
      '/*'   =&gt; sub { 'I match /foo/{id}' },
    );
  }
</pre>
<p>Versus</p>

<pre>  '/foo...' =&gt; sub {
    (
      '~'    =&gt; sub { 'I match /foo' },
      '/bar' =&gt; sub { 'I match /foo/bar' },
      '/*'   =&gt; sub { 'I match /foo/{id}' },
    );
  }
</pre>
<p>You may prefer the latter example should you wish to take advantage of subdispatchers to scope common activities. For example:</p>

<pre>  '/user...' =&gt; sub {
    my $user_rs = $schema-&gt;resultset('User');
    (
      '~' =&gt; sub { $user_rs },
      '/*' =&gt; sub { $user_rs-&gt;find($_[1]) },
    );
  }
</pre>
<p>You should note the special case path match &quot;sub (~)&quot; which is only meaningful when it is contained in this type of path match. It matches to an empty path.</p>
<p>Naming your patch matches</p>
<p>Any &quot;*&quot;, &quot;**&quot;, &quot;*.*&quot;, or &quot;**.*&quot; match can be followed with &quot;:name&quot; to make it into a named match, so:</p>

<pre>  '/*:one/*:two/*:three/*:four' =&gt; sub {
    &quot;I match /1/2/3/4 capturing { one =&gt; 1, two =&gt;  2, three =&gt; 3, four =&gt; 4 }&quot;
  }
  
  '/**.*:allofit' =&gt; sub {
    &quot;I match anything capturing { allofit =&gt; \$whole_path }&quot;
  }
</pre>
<p>In the specific case of a simple single-* match, the * may be omitted, to allow you to write:</p>

<pre>  '/:one/:two/:three/:four' =&gt; sub {
    &quot;I match /1/2/3/4 capturing { one =&gt; 1, two =&gt;  2, three =&gt; 3, four =&gt; 4 }&quot;
  }
</pre>
<p>&quot;/foo&quot; and &quot;/foo/&quot; are different specs</p>
<p>As you may have noticed with the difference between '/foo/...' and '/foo...', trailing slashes in path specs are significant. This is intentional and necessary to retain the ability to use relative links on websites. Let's demonstrate on this link:</p>

<pre>  &lt;a href=&quot;bar&quot;&gt;bar&lt;/a&gt;
</pre>
<p>If the user loads the url &quot;/foo/&quot; and clicks on this link, they will be sent to &quot;/foo/bar&quot;. However when they are on the url &quot;/foo&quot; and click this link, then they will be sent to &quot;/bar&quot;.</p>
<p>This makes it necessary to be explicit about the trailing slash.</p>
<p><i>Extension matches</i></p>

<pre>  '.html' =&gt; sub {
</pre>
<p>will match .html from the path (assuming the subroutine itself returns something, of course). This is normally used for rendering - e.g.:</p>

<pre>  '.html' =&gt; sub {
    response_filter { $self-&gt;render_html($_[1]) }
  }
</pre>
<p>Additionally,</p>

<pre>  '.*' =&gt; sub {
</pre>
<p>will match any extension and supplies the extension as a match argument.</p>
<p><i>Query and body parameter matches</i></p>
<p>Query and body parameters can be match via</p>

<pre>  '?&lt;param spec&gt;' =&gt; sub { # match URI query
  '%&lt;param spec&gt;' =&gt; sub { # match body params
</pre>
<p>The body spec will match if the request content is either application/x-www-form-urlencoded or multipart/form-data - the latter of which is required for uploads - see below.</p>
<p>The param spec is elements of one of the following forms:</p>

<pre>  param~        # optional parameter
  param=        # required parameter
  @param~       # optional multiple parameter
  @param=       # required multiple parameter
  :param~       # optional parameter in hashref
  :param=       # required parameter in hashref
  :@param~      # optional multiple in hashref
  :@param=      # required multiple in hashref
  *             # include all other parameters in hashref
  @*            # include all other parameters as multiple in hashref
</pre>
<p>separated by the &quot;&amp;&quot; character. The arguments added to the request are one per non-&quot;:&quot;/&quot;*&quot; parameter (scalar for normal, arrayref for multiple), plus if any &quot;:&quot;/&quot;*&quot; specs exist a hashref containing those values. If a parameter has no value, i.e. appears as '?foo&amp;', a value of 1 will be captured.</p>
<p>Please note that if you specify a multiple type parameter match, you are ensured of getting an arrayref for the value, EVEN if the current incoming request has only one value. However if a parameter is specified as single and multiple values are found, the last one will be used.</p>
<p>For example to match a &quot;page&quot; parameter with an optional &quot;order_by&quot; parameter one would write:</p>

<pre>  '?page=&amp;order_by~' =&gt; sub {
    my ($self, $page, $order_by) = @_;
    return unless $page =~ /^\d+$/;
    $order_by ||= 'id';
    response_filter {
      $_[1]-&gt;search_rs({}, { page =&gt; $page, order_by =&gt; $order_by });
    }
  }
</pre>
<p>to implement paging and ordering against a DBIx::Class::ResultSet object.</p>
<p>Another Example: To get all parameters as a hashref of arrayrefs, write:</p>

<pre>  '?@*' =&gt; sub {
    my ($self, $params) = @_;
    ...
</pre>
<p>To get two parameters as a hashref, write:</p>

<pre>  '?:user~&amp;:domain~' =&gt; sub {
    my ($self, $params) = @_; # params contains only 'user' and 'domain' keys
</pre>
<p>You can also mix these, so:</p>

<pre>  '?foo=&amp;@bar~&amp;:coffee=&amp;@*' =&gt; sub {
     my ($self, $foo, $bar, $params) = @_;
</pre>
<p>where $bar is an arrayref (possibly an empty one), and $params contains arrayref values for all parameters <b>not</b> mentioned and a scalar value for the 'coffee' parameter.</p>
<p>Note, in the case where you combine arrayref, single parameter and named hashref style, the arrayref and single parameters will appear in @_ in the order you defined them in the prototype, but all hashrefs will merge into a single $params, as in the example above.</p>
<p><i>Upload matches</i></p>

<pre>  '*foo=' =&gt; sub { # param specifier can be anything valid for query or body
</pre>
<p>The upload match system functions exactly like a query/body match, except that the values returned (if any) are &quot;Web::Dispatch::Upload&quot; objects.</p>
<p>Note that this match type will succeed in two circumstances where you might not expect it to - first, when the field exists but is not an upload field and second, when the field exists but the form is not an upload form (i.e. content type &quot;application/x-www-form-urlencoded&quot; rather than &quot;multipart/form-data&quot;). In either of these cases, what you'll get back is a &quot;Web::Dispatch::NotAnUpload&quot; object, which will &quot;die&quot; with an error pointing out the problem if you try and use it. To be sure you have a real upload object, call</p>

<pre>  $upload-&gt;is_upload # returns 1 on a valid upload, 0 on a non-upload field
</pre>
<p>and to get the reason why such an object is not an upload, call</p>

<pre>  $upload-&gt;reason # returns a reason or '' on a valid upload.
</pre>
<p>Other than these two methods, the upload object provides the same interface as Plack::Request::Upload with the addition of a stringify to the temporary filename to make copying it somewhere else easier to handle.</p>
<p><i>Combining matches</i></p>
<p>Matches may be combined with the + character - e.g.</p>

<pre>  'GET + /user/*' =&gt; sub {
</pre>
<p>to create an AND match. They may also be combined with the | character - e.g.</p>

<pre>  'GET|POST' =&gt; sub {
</pre>
<p>to create an OR match. Matches can be nested with () - e.g.</p>

<pre>  '(GET|POST + /user/*)' =&gt; sub {
</pre>
<p>and negated with ! - e.g.</p>

<pre>  '!/user/foo + /user/*' =&gt; sub {
</pre>
<p>! binds to the immediate rightmost match specification, so if you want to negate a combination you will need to use</p>

<pre>  '!(POST|PUT|DELETE)' =&gt; sub {
</pre>
<p>and | binds tighter than +, so</p>

<pre>  '(GET|POST) + /user/*' =&gt; sub {
</pre>
<p>and</p>

<pre>  'GET|POST + /user/*' =&gt; sub {
</pre>
<p>are equivalent, but</p>

<pre>  '(GET + /admin/...) | (POST + /admin/...)' =&gt; sub {
</pre>
<p>and</p>

<pre>  'GET + /admin/... | POST + /admin/...' =&gt; sub {
</pre>
<p>are not - the latter is equivalent to</p>

<pre>  'GET + (/admin/...|POST) + /admin/...' =&gt; sub {
</pre>
<p>which will never match!</p>
<p><i>Whitespace</i></p>
<p>Note that for legibility you are permitted to use whitespace:</p>

<pre>  'GET + /user/*' =&gt; sub {
</pre>
<p>but it will be ignored. This is because the perl parser strips whitespace from subroutine prototypes, so this is equivalent to</p>

<pre>  'GET+/user/*' =&gt; sub {
</pre>
<p><i>Accessing parameters via </i><i>%_</i><i></i></p>
<p>If your dispatch specification causes your dispatch subroutine to receive a hash reference as its first argument, the contained named parameters will be accessible via %_.</p>
<p>This can be used to access your path matches, if they are named:</p>

<pre>  'GET + /foo/:path_part' =&gt; sub {
    [ 200,
      ['Content-type' =&gt; 'text/plain'],
      [&quot;We are in $_{path_part}&quot;],
    ];
  }
</pre>
<p>Or, if your first argument would be a hash reference containing named query parameters:</p>

<pre>  'GET + /foo + ?:some_param=' =&gt; sub {
    [ 200,
      ['Content-type' =&gt; 'text/plain'],
      [&quot;We received $_{some_param} as parameter&quot;],
    ];
  }
</pre>
<p>Of course this also works when all you are doing is slurping the whole set of parameters by their name:</p>

<pre>  'GET + /foo + ?*' =&gt; sub {
    [ 200,
      ['Content-type' =&gt; 'text/plain'],
      [exists($_{foo}) ? &quot;Received a foo: $_{foo}&quot; : &quot;No foo!&quot;],
    ],
  }
</pre>
<p>Note that only the first hash reference will be available via %_. If you receive additional hash references, you will need to access them as usual.</p>
<p><i>Accessing the PSGI env hash</i></p>
<p>In some cases you may wish to get the raw PSGI env hash - to do this, you can either use a plain sub:</p>

<pre>  sub {
    my ($env) = @_;
    ...
  }
</pre>
<p>or use the &quot;PSGI_ENV&quot; constant exported to retrieve it from @_:</p>

<pre>  'GET + /foo + ?some_param=' =&gt; sub {
    my $param = $_[1];
    my $env = $_[PSGI_ENV];
  }
</pre>
<p>but note that if you're trying to add a middleware, you should simply use Web::Simple's direct support for doing so.</p> <h2>EXPORTED SUBROUTINES</h2> <h3>response_filter</h3>
<pre>  response_filter {
    # Hide errors from the user because we hates them, preciousss
    if (ref($_[0]) eq 'ARRAY' &amp;&amp; $_[0]-&gt;[0] == 500) {
      $_[0] = [ 200, @{$_[0]}[1..$#{$_[0]}] ];
    }
    return $_[0];
  };
</pre>
<p>The response_filter subroutine is designed for use inside dispatch subroutines.</p>
<p>It creates and returns a special dispatcher that always matches, and calls the block passed to it as a filter on the result of running the rest of the current dispatch chain.</p>
<p>Thus the filter above runs further dispatch as normal, but if the result of dispatch is a 500 (Internal Server Error) response, changes this to a 200 (OK) response without altering the headers or body.</p> <h3>redispatch_to</h3>
<pre>  redispatch_to '/other/url';
</pre>
<p>The redispatch_to subroutine is designed for use inside dispatch subroutines.</p>
<p>It creates and returns a special dispatcher that always matches, and instead of continuing dispatch re-delegates it to the start of the dispatch process, but with the path of the request altered to the supplied URL.</p>
<p>Thus if you receive a POST to &quot;/some/url&quot; and return a redispatch to &quot;/other/url&quot;, the dispatch behaviour will be exactly as if the same POST request had been made to &quot;/other/url&quot; instead.</p>
<p>Note, this is not the same as returning an HTTP 3xx redirect as a response; rather it is a much more efficient internal process.</p> <h2>CHANGES BETWEEN RELEASES</h2> <h3>Changes between 0.004 and 0.005</h3>
<ul> <li>dispatch {} replaced by declaring a dispatch_request method <p>dispatch {} has gone away - instead, you write:</p>  <pre>  sub dispatch_request {
    my $self = shift;
    (
      'GET /foo/' =&gt; sub { ... },
      ...
    );
  }
    </pre> <p>Note that this method is still <b>returning</b> the dispatch code - just like &quot;dispatch&quot; did.</p> <p>Also note that you need the &quot;my $self = shift&quot; since the magic $self variable went away.</p> </li> <li>the magic $self variable went away. <p>Just add &quot;my $self = shift;&quot; while writing your &quot;sub dispatch_request {&quot; like a normal perl method.</p> </li> <li>subdispatch deleted - all dispatchers can now subdispatch <p>In earlier releases you needed to write:</p>  <pre>  subdispatch sub (/foo/...) {
    ...
    [
      sub (GET /bar/) { ... },
      ...
    ]
  }
    </pre> <p>As of 0.005, you can instead write simply:</p>  <pre>  sub (/foo/...) {
    ...
    (
      sub (GET /bar/) { ... },
      ...
    )
  }
    </pre> </li>
</ul> <h3>Changes since Antiquated Perl</h3>
<ul> <li>filter_response renamed to response_filter <p>This is a pure rename; a global search and replace should fix it.</p> </li> <li>dispatch [] changed to dispatch {} <p>Simply changing</p>  <pre>  dispatch [ sub(...) { ... }, ... ];
    </pre> <p>to</p>  <pre>  dispatch { sub(...) { ... }, ... };
    </pre> <p>should work fine.</p> </li>
</ul> <h2>DEVELOPMENT HISTORY</h2>
<p>Web::Simple was originally written to form part of my Antiquated Perl talk for Italian Perl Workshop 2009, but in writing the bloggery example I realised that having a bare minimum system for writing web applications that doesn't drive me insane was rather nice and decided to spend my attempt at nanowrimo for 2009 improving and documenting it to the point where others could use it.</p>
<p>The Antiquated Perl talk can be found at &lt;http://www.shadowcat.co.uk/archive/conference-video/&gt; and the slides are reproduced in this distribution under Web::Simple::AntiquatedPerl.</p> <h2>COMMUNITY AND SUPPORT</h2> <h3>IRC channel</h3>
<p>irc.perl.org #web-simple</p> <h3>No mailing list yet</h3>
<p>Because mst's non-work email is a bombsite so he'd never read it anyway.</p> <h3>Git repository</h3>
<p>Gitweb is on http://git.shadowcat.co.uk/ and the clone URL is:</p>

<pre>  git clone git://git.shadowcat.co.uk/catagits/Web-Simple.git
</pre> <h2>AUTHOR</h2>
<p>Matt S. Trout (mst) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Devin Austin (dhoss) &lt;dhoss@cpan.org&gt;</p>
<p>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</p>
<p>gregor herrmann (gregoa) &lt;gregoa@debian.org&gt;</p>
<p>John Napiorkowski (jnap) &lt;jjn1056@yahoo.com&gt;</p>
<p>Josh McMichael &lt;jmcmicha@linus222.gsc.wustl.edu&gt;</p>
<p>Justin Hunter (arcanez) &lt;justin.d.hunter@gmail.com&gt;</p>
<p>Kjetil Kjernsmo &lt;kjetil@kjernsmo.net&gt;</p>
<p>markie &lt;markie@nulletch64.dreamhost.com&gt;</p>
<p>Christian Walde (Mithaldu) &lt;walde.christian@googlemail.com&gt;</p>
<p>nperez &lt;nperez@cpan.org&gt;</p>
<p>Robin Edwards &lt;robin.ge@gmail.com&gt;</p>
<p>Andrew Rodland (hobbs) &lt;andrew@cleverdomain.org&gt;</p>
<p>Robert Sedlacek (phaylon) &lt;r.sedlacek@shadowcat.co.uk&gt;</p>
<p>Hakim Cassimally (osfameron) &lt;osfameron@cpan.org&gt;</p>
<p>Karen Etheridge (ether) &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 the Web::Simple &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
