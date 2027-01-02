---
title: "CGI::Tiny::Cookbook(3)"
name: "cgi-tiny-cookbook"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-tiny-cookbook/"
description: "CGI::Tiny::Cookbook – Recipes for advanced CGI::Tiny usage"
---

<p>CGI::Tiny::Cookbook – Recipes for advanced CGI::Tiny usage</p> <h2>DESCRIPTION</h2>
<p>CGI::Tiny is a minimal interface to the CGI protocol, but common tasks can be simplified with the use of other CPAN modules and techniques.</p> <h2>RECIPES</h2> <h3>Dependencies</h3>
<p>CGI scripts which have dependencies, including CGI::Tiny itself, must be run using the <i>perl</i> which those dependencies have been installed to, and with access to any nonstandard library installation locations (such as local::lib or Carton).</p>
<p>Since CGI scripts run in the CGI server's environment, which is usually different from your user's environment, this means that:</p>
<ul> <li>The CGI script shebang should be an absolute path to the appropriate <i>perl</i> executable.  <pre>  #!/usr/bin/perl
  #!/opt/perl/bin/perl
  #!/home/youruser/perl5/perlbrew/perls/perl-5.34.0/bin/perl
    </pre> </li> <li>Nonstandard library locations where dependencies are installed must either be added to the &quot;PERL5LIB&quot; environment variable in the CGI server's environment, or added within the CGI script such as with lib or lib::relative.  <pre>  # Apache
  SetEnv PERL5LIB /home/youruser/perl5/lib/perl5
  # Within CGI script
  use lib '/home/youruser/perl5/lib/perl5';
  # Relative to CGI script
  use lib::relative 'local/lib/perl5';
    </pre> </li>
</ul> <h3>Fatpacking</h3>
<p>App::FatPacker can be used to pack CGI::Tiny, as well as any other pure-perl dependencies, into a CGI script so that it can be deployed to other systems without having to install the dependencies there. As a bonus, this means the script doesn't have to load those modules separately from disk on every execution.</p>
<p>Just keep in mind that the script will have to be repacked to update those dependencies, and CGI scripts greatly benefit from efficient XS tools which cannot be packed this way.</p>

<pre>  $ fatpack pack script.source.cgi &gt; script.cgi
</pre>
<p>To pack in optional modules, such as JSON support for Perls older than 5.14:</p>

<pre>  $ fatpack trace --use=JSON::PP script.source.cgi
  $ fatpack packlists-for $(cat fatpacker.trace) &gt; packlists
  $ fatpack tree $(cat packlists)
  $ fatpack file script.source.cgi &gt; script.cgi
</pre> <h3>JSON</h3>
<p>CGI::Tiny has built in support for parsing and rendering JSON content with JSON::PP. CGI scripts that deal with JSON content will greatly benefit from installing Cpanel::JSON::XS version 4.09 or newer for efficient encoding and decoding, which will be used automatically if available.</p> <h3>Templating</h3>
<p>HTML and XML responses are most easily managed with templating. A number of CPAN modules provide this capability.</p>
<p>Text::Xslate is an efficient template engine designed for HTML/XML with built-in disk caching.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Text::Xslate;
  use Data::Section::Simple 'get_data_section';
  cgi {
    my $cgi = $_;
    # from templates/
    my $tx = Text::Xslate-&gt;new(path =&gt; ['templates']);
    # or from __DATA__
    my $tx = Text::Xslate-&gt;new(path =&gt; [get_data_section]);
    my $foo = $cgi-&gt;query_param('foo');
    $cgi-&gt;render(html =&gt; $tx-&gt;render('index.tx', {foo =&gt; $foo}));
  };
  __DATA__
  @@ index.tx
  &lt;html&gt;&lt;body&gt;&lt;h1&gt;&lt;: $foo :&gt;&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;
</pre>
<p>Mojo::Template is a lightweight HTML/XML template engine in the Mojo toolkit.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Mojo::Template;
  use Mojo::File 'curfile';
  use Mojo::Loader 'data_section';
  cgi {
    my $cgi = $_;
    my $mt = Mojo::Template-&gt;new(auto_escape =&gt; 1, vars =&gt; 1);
    my $foo = $cgi-&gt;query_param('foo');
    # from templates/
    my $template_path = curfile-&gt;sibling('templates', 'index.html.ep');
    my $output = $mt-&gt;render_file($template_path, {foo =&gt; $foo});
    # or from __DATA__
    my $template = data_section __PACKAGE__, 'index.html.ep';
    my $output = $mt-&gt;render($template, {foo =&gt; $foo});
    $cgi-&gt;render(html =&gt; $output);
  };
  __DATA__
  @@ index.html.ep
  &lt;html&gt;&lt;body&gt;&lt;h1&gt;&lt;%= $foo %&gt;&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;
</pre> <h3>Files</h3>
<p>Modules like Path::Tiny and MIME::Types can help with file responses. Be aware that Perl and some operating systems work with filenames in encoded bytes (usually UTF-8), but this module works with parameters in Unicode characters, so non-ASCII filenames make things trickier.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Path::Tiny;
  use MIME::Types;
  use Unicode::UTF8 qw(encode_utf8 decode_utf8);
  cgi {
    my $cgi = $_;
    my $filename = $cgi-&gt;query_param('filename');
    unless (length $filename) {
      $cgi-&gt;set_response_status(404)-&gt;render(text =&gt; 'Not Found');
      exit;
    }
    # get files from public/ next to cgi-bin/
    my $public_dir = path(__FILE__)-&gt;realpath-&gt;parent-&gt;sibling('public');
    my $encoded_filename = encode_utf8 $filename;
    my $filepath = $public_dir-&gt;child($encoded_filename);
    # ensure file exists, is readable, and is not a directory
    unless (-r $filepath and !-d _) {
      $cgi-&gt;set_response_status(404)-&gt;render(text =&gt; 'Not Found');
      exit;
    }
    # ensure file path doesn't escape the public/ directory
    unless ($public_dir-&gt;subsumes($filepath-&gt;realpath)) {
      $cgi-&gt;set_response_status(404)-&gt;render(text =&gt; 'Not Found');
      exit;
    }
    my $basename = decode_utf8 $filepath-&gt;basename;
    my $mime = MIME::Types-&gt;new-&gt;mimeTypeOf($basename);
    $cgi-&gt;set_response_type($mime-&gt;type) if defined $mime;
    $cgi-&gt;set_response_disposition(attachment =&gt; $basename)-&gt;render(file =&gt; $filepath);
  };
</pre> <h3>Cookies</h3>
<p>Cookie values should only consist of ASCII characters and may not contain any control characters, space characters, or the characters &quot;&quot;,;\&quot;. More complex strings can be encoded to UTF-8 and base64 for transport.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Unicode::UTF8 qw(decode_utf8 encode_utf8);
  use MIME::Base64 qw(decode_base64 encode_base64);
  cgi {
    my $cgi = $_;
    my $value = $cgi-&gt;param('cookie_value');
    unless (defined $value) {
      my $cookie = $cgi-&gt;cookie('unicode');
      $value = decode_utf8 decode_base64 $cookie if defined $cookie;
    }
    if (defined $value) {
      my $encoded_value = encode_base64 encode_utf8($value), '';
      $cgi-&gt;add_response_cookie(unicode =&gt; $encoded_value, Path =&gt; '/');
      $cgi-&gt;render(text =&gt; &quot;Set cookie value: $value&quot;);
    } else {
      $cgi-&gt;render(text =&gt; &quot;No cookie value set&quot;);
    }
  };
</pre>
<p>Data structures can be encoded to JSON and base64 for transport.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Cpanel::JSON::XS qw(decode_json encode_json);
  use MIME::Base64 qw(decode_base64 encode_base64);
  cgi {
    my $cgi = $_;
    my $key = $cgi-&gt;param('cookie_key');
    my $hashref;
    if (defined $key) {
      $hashref-&gt;{$key} = $cgi-&gt;param('cookie_value');
    } else {
      my $cookie = $cgi-&gt;cookie('hash');
      $hashref = decode_json decode_base64 $cookie if defined $cookie;
      $key = (keys %$hashref)[0] if defined $hashref;
    }
    if (defined $hashref) {
      my $encoded_value = encode_base64 encode_json($hashref), '';
      $cgi-&gt;add_response_cookie(hash =&gt; $encoded_value, Path =&gt; '/');
      $cgi-&gt;render(text =&gt; &quot;Set cookie hash key $key: $hashref-&gt;{$key}&quot;);
    } else {
      $cgi-&gt;render(text =&gt; &quot;No cookie value set&quot;);
    }
  };
</pre> <h3>Sessions</h3>
<p>Regardless of the session mechanism, login credentials should only be sent over HTTPS, and passwords should be stored on the server using a secure one-way hash, such as with Crypt::Passphrase.</p>
<p>Basic authentication &lt;https://en.wikipedia.org/wiki/Basic_access_authentication&gt; has historically been used to provide a simplistic login session mechanism which relies on the client to send the credentials with every subsequent request in that browser session. However, it does not have a reliable logout or session expiration mechanism.</p>
<p>Basic authentication can be handled by the CGI server itself (e.g. Apache &lt;https://httpd.apache.org/docs/2.4/howto/auth.html&gt;), which restricts access to a directory or location to authenticated users, and passes AUTH_TYPE and REMOTE_USER with the authenticated CGI requests.</p>
<p>If you want to instead handle Basic authentication directly in the CGI script, you may need to configure the CGI server to forward the &quot;Authorization&quot; header (e.g. Apache &lt;https://stackoverflow.com/q/17018586/5848200&gt;), as it is commonly stripped from the CGI request.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use MIME::Base64 'decode_base64';
  use Unicode::UTF8 'decode_utf8';
  sub verify_password { my ($user, $pass) = @_; ... }
  cgi {
    my $cgi = $_;
    my $authed_user;
    if (defined(my $auth = $cgi-&gt;header('Authorization'))) {
      if (my ($hash) = $auth =~ m/^Basic (\S+)/i) {
        my ($user, $pass) = split /:/, decode_utf8(decode_base64($hash)), 2;
        $authed_user = $user if verify_password($user, $pass);
      }
    }
    unless (defined $authed_user) {
      $cgi-&gt;add_response_header('WWW-Authenticate' =&gt; 'Basic realm=&quot;My Website&quot;, charset=&quot;UTF-8&quot;');
      $cgi-&gt;set_response_status(401)-&gt;render;
      exit;
    }
    $cgi-&gt;render(text =&gt; &quot;Welcome, $authed_user!&quot;);
  };
</pre>
<p>A more sophisticated and modern login session mechanism is to store a session cookie in the client, associated with a server-side session stored in a file or database. Login credentials only need to be validated once per session, and subsequently the session ID stored in the cookie will be sent by the client with each request. This type of session can be ended by expiring the session cookie and invalidating the session data on the server.</p>
<p>Some HTTP session management modules exist on CPAN, but the author has not yet discovered any that are suitable for use with CGI::Tiny. In lieu of a generalized mechanism, session data can be stored to and retrieved from your database of choice manually.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Text::Xslate;
  use Data::Section::Simple 'get_data_section';
  sub verify_password { my ($user, $pass) = @_; ... }
  sub store_new_session { my ($user) = @_; ... }
  sub get_session_user { my ($session_id) = @_; ... }
  sub invalidate_session { my ($session_id) = @_; ... }
  cgi {
    my $cgi = $_;
    my $tx = Text::Xslate-&gt;new(path =&gt; [get_data_section]);
    my ($authed_user, $session_id);
    if ($cgi-&gt;path eq '/login') {
      if ($cgi-&gt;method eq 'GET' or $cgi-&gt;method eq 'HEAD') {
        $cgi-&gt;render(html =&gt; $tx-&gt;render('login.tx', {login_failed =&gt; 0}));
        exit;
      } elsif ($cgi-&gt;method eq 'POST') {
        my $user = $cgi-&gt;body_param('login_user');
        my $pass = $cgi-&gt;body_param('login_pass');
        if (verify_password($user, $pass)) {
          $session_id = store_new_session($user);
          $authed_user = $user;
        } else {
          $cgi-&gt;render(html =&gt; $tx-&gt;render('login.tx', {login_failed =&gt; 1}));
          exit;
        }
      }
    } elsif (defined($session_id = $cgi-&gt;cookie('myapp_session'))) {
      if ($cgi-&gt;path eq '/logout') {
        invalidate_session($session_id);
        # expire session cookie
        $cgi-&gt;add_response_cookie(myapp_session =&gt; $session_id, 'Max-Age' =&gt; 0, Path =&gt; '/', HttpOnly =&gt; 1);
        $cgi-&gt;render(redirect =&gt; $cgi-&gt;script_name . '/login');
        exit;
      } else {
        $authed_user = get_session_user($session_id);
      }
    }
    unless (defined $authed_user) {
      $cgi-&gt;render(redirect =&gt; $cgi-&gt;script_name . '/login');
      exit;
    }
    # set/refresh session cookie
    $cgi-&gt;add_response_cookie(myapp_session =&gt; $session_id, 'Max-Age' =&gt; 3600, Path =&gt; '/', HttpOnly =&gt; 1);
    $cgi-&gt;render(text =&gt; &quot;Welcome, $authed_user!&quot;);
  };
  __DATA__
  @@ login.tx
  &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Login&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;form method=&quot;post&quot;&gt;
      &lt;input type=&quot;text&quot; name=&quot;login_user&quot; placeholder=&quot;Username&quot;&gt;
      &lt;input type=&quot;password&quot; name=&quot;login_pass&quot; placeholder=&quot;Password&quot;&gt;
      &lt;button type=&quot;submit&quot;&gt;Login&lt;/button&gt;
    &lt;/form&gt;
    : if $login_failed {
      &lt;p&gt;Login failed&lt;/p&gt;
    : }
  &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>Logging</h3>
<p>CGI scripts can usually log errors directly to STDERR with the &quot;warn&quot; function, and rely on the CGI server to log them to a file, but you will likely need to encode errors to UTF-8 if you expect them to contain non-ASCII text.</p>
<p>Minimal loggers like Log::Any can also be used to redirect errors and warnings to a file or other logging mechanism specific to the CGI script, encode them to bytes automatically, and also log debugging information when the log level is set to &quot;debug&quot;. Just make sure the CGI server has permission to create and write to the logging target.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Log::Any;
  use Log::Any::Adapter
    {category =&gt; 'cgi-script'}, # only log our category here
    File =&gt; '/path/to/log/file.log',
    binmode =&gt; ':encoding(UTF-8)',
    log_level =&gt; $ENV{MYCGI_LOG_LEVEL} || 'info';
  my $log = Log::Any-&gt;get_logger(category =&gt; 'cgi-script');
  local $SIG{__WARN__} = sub {
    my ($warning) = @_;
    chomp $warning;
    $log-&gt;warn($warning);
  };
  cgi {
    my $cgi = $_;
    $cgi-&gt;set_error_handler(sub {
      my ($cgi, $error, $rendered) = @_;
      chomp $error;
      $log-&gt;error($error);
    });
    # only logged if MYCGI_LOG_LEVEL=debug set in CGI server environment
    $log-&gt;debugf('Method: %s, Path: %s, Query: %s', $cgi-&gt;method, $cgi-&gt;path, $cgi-&gt;query);
    my $number = $cgi-&gt;param('number');
    die &quot;Excessive number\n&quot; if abs($number) &gt; 1000;
    my $doubled = $number * 2;
    $cgi-&gt;render(text =&gt; &quot;Doubled: $doubled&quot;);
  };
</pre> <h3>Routing</h3>
<p>Web applications use routing to serve multiple types of requests from one application. Routes::Tiny can be used to organize this with CGI::Tiny, using &quot;REQUEST_METHOD&quot; and &quot;PATH_INFO&quot; (which is the URL path after the CGI script name).</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use utf8;
  use CGI::Tiny;
  use Routes::Tiny;
  my %dispatch = (
    foos =&gt; sub {
      my ($cgi) = @_;
      my $method = $cgi-&gt;method;
      $cgi-&gt;render(text =&gt; &quot;$method foos&quot;);
    },
    get_foo =&gt; sub {
      my ($cgi, $captures) = @_;
      my $id = $captures-&gt;{id};
      $cgi-&gt;render(text =&gt; &quot;Retrieved foo $id&quot;);
    },
    put_foo =&gt; sub {
      my ($cgi, $captures) = @_;
      my $id = $captures-&gt;{id};
      $cgi-&gt;render(text =&gt; &quot;Stored foo $id&quot;);
    },
  );
  cgi {
    my $cgi = $_;
    my $routes = Routes::Tiny-&gt;new;
    # /script.cgi/foo
    $routes-&gt;add_route('/foo', name =&gt; 'foos');
    # /script.cgi/foo/42
    $routes-&gt;add_route('/foo/:id', method =&gt; 'GET', name =&gt; 'get_foo');
    $routes-&gt;add_route('/foo/:id', method =&gt; 'PUT', name =&gt; 'put_foo');
    if (defined(my $match = $routes-&gt;match($cgi-&gt;path, method =&gt; $cgi-&gt;method))) {
      $dispatch{$match-&gt;name}-&gt;($cgi, $match-&gt;captures);
    } else {
      $cgi-&gt;set_response_status(404)-&gt;render(text =&gt; 'Not Found');
    }
  };
</pre> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>CGI::Tiny</p>
