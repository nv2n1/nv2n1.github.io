---
title: "Plack::Util(3)"
name: "plack-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-util/"
description: "Plack::Util – Utility subroutines for Plack server and framework developers"
---

<p>Plack::Util – Utility subroutines for Plack server and framework developers</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>TRUE, FALSE</dt> 
<dd> <pre>  my $true  = Plack::Util::TRUE;
  my $false = Plack::Util::FALSE;
    </pre> <p>Utility constants to include when you specify boolean variables in $env hash (e.g. &quot;psgi.multithread&quot;).</p> </dd> 
<dt>load_class</dt> 
<dd> <pre>  my $class = Plack::Util::load_class($class [, $prefix ]);
    </pre> <p>Constructs a class name and &quot;require&quot; the class. Throws an exception if the .pm file for the class is not found, just with the built-in &quot;require&quot;.</p> <p>If $prefix is set, the class name is prepended to the $class unless $class begins with &quot;+&quot; sign, which means the class name is already fully qualified.</p>  <pre>  my $class = Plack::Util::load_class(&quot;Foo&quot;);                   # Foo
  my $class = Plack::Util::load_class(&quot;Baz&quot;, &quot;Foo::Bar&quot;);       # Foo::Bar::Baz
  my $class = Plack::Util::load_class(&quot;+XYZ::ZZZ&quot;, &quot;Foo::Bar&quot;); # XYZ::ZZZ
    </pre> <p>Note that this function doesn't validate (or &quot;sanitize&quot;) the passed string, hence if you pass a user input to this function (which is an insecure thing to do in the first place) it might lead to unexpected behavior of loading files outside your @INC path. If you want a generic module loading function, you should check out CPAN modules such as Module::Runtime.</p> </dd> 
<dt>is_real_fh</dt> 
<dd> <pre>  if ( Plack::Util::is_real_fh($fh) ) { }
    </pre> <p>returns true if a given $fh is a real file handle that has a file descriptor. It returns false if $fh is PerlIO handle that is not really related to the underlying file etc.</p> </dd> 
<dt>content_length</dt> 
<dd> <pre>  my $cl = Plack::Util::content_length($body);
    </pre> <p>Returns the length of content from body if it can be calculated. If $body is an array ref it's a sum of length of each chunk, if $body is a real filehandle it's a remaining size of the filehandle, otherwise returns undef.</p> </dd> 
<dt>set_io_path</dt> 
<dd> <pre>  Plack::Util::set_io_path($fh, &quot;/path/to/foobar.txt&quot;);
    </pre> <p>Sets the (absolute) file path to $fh filehandle object, so you can call &quot;$fh-&gt;path&quot; on it. As a side effect $fh is blessed to an internal package but it can still be treated as a normal file handle.</p> <p>This module doesn't normalize or absolutize the given path, and is intended to be used from Server or Middleware implementations. See also IO::File::WithPath.</p> </dd> 
<dt>foreach</dt> 
<dd> <pre>  Plack::Util::foreach($body, $cb);
    </pre> <p>Iterate through <i>$body</i><i></i> which is an array reference or IO::Handle-like object and pass each line (which is NOT really guaranteed to be a <i>line</i>) to the callback function.</p> <p>It internally sets the buffer length $/ to 65536 in case it reads the binary file, unless otherwise set in the caller's code.</p> </dd> 
<dt>load_psgi</dt> 
<dd> <pre>  my $app = Plack::Util::load_psgi $psgi_file_or_class;
    </pre> <p>Load &quot;app.psgi&quot; file or a class name (like &quot;MyApp::PSGI&quot;) and require the file to get PSGI application handler. If the file can't be loaded (e.g. file doesn't exist or has a perl syntax error), it will throw an exception.</p> <p>Since version 1.0006, this function would not load PSGI files from include paths (@INC) unless it looks like a class name that only consists of &quot;[A-Za-z0-9_:]&quot;. For example:</p>  <pre>  Plack::Util::load_psgi(&quot;app.psgi&quot;);          # ./app.psgi
  Plack::Util::load_psgi(&quot;/path/to/app.psgi&quot;); # /path/to/app.psgi
  Plack::Util::load_psgi(&quot;MyApp::PSGI&quot;);       # MyApp/PSGI.pm from @INC
    </pre> <p><b>Security</b>: If you give this function a class name or module name that is loadable from your system, it will load the module. This could lead to a security hole:</p>  <pre>  my $psgi = ...; # user-input: consider &quot;Moose&quot;
  $app = Plack::Util::load_psgi($psgi); # this would lead to 'require &quot;Moose.pm&quot;'!
    </pre> <p>Generally speaking, passing an external input to this function is considered very insecure. If you really want to do that, validate that a given file name contains dots (like &quot;foo.psgi&quot;) and also turn it into a full path in your caller's code.</p> </dd> 
<dt>run_app</dt> 
<dd> <pre>  my $res = Plack::Util::run_app $app, $env;
    </pre> <p>Runs the <i>$app</i><i></i> by wrapping errors with <i>eval</i> and if an error is found, logs it to &quot;$env-&gt;{'psgi.errors'}&quot; and returns the template 500 Error response.</p> </dd> 
<dt>header_get, header_exists, header_set, header_push, header_remove</dt> 
<dd> <pre>  my $hdrs = [ 'Content-Type' =&gt; 'text/plain' ];
  my $v = Plack::Util::header_get($hdrs, $key); # First found only
  my @v = Plack::Util::header_get($hdrs, $key);
  my $bool = Plack::Util::header_exists($hdrs, $key);
  Plack::Util::header_set($hdrs, $key, $val);   # overwrites existent header
  Plack::Util::header_push($hdrs, $key, $val);
  Plack::Util::header_remove($hdrs, $key);
    </pre> <p>Utility functions to manipulate PSGI response headers array reference. The methods that read existent header value handles header name as case insensitive.</p>  <pre>  my $hdrs = [ 'Content-Type' =&gt; 'text/plain' ];
  my $v = Plack::Util::header_get($hdrs, 'content-type'); # 'text/plain'
    </pre> </dd> 
<dt>headers</dt> 
<dd> <pre>  my $headers = [ 'Content-Type' =&gt; 'text/plain' ];
  my $h = Plack::Util::headers($headers);
  $h-&gt;get($key);
  if ($h-&gt;exists($key)) { ... }
  $h-&gt;set($key =&gt; $val);
  $h-&gt;push($key =&gt; $val);
  $h-&gt;remove($key);
  $h-&gt;headers; # same reference as $headers
    </pre> <p>Given a header array reference, returns a convenient object that has an instance methods to access &quot;header_*&quot; functions with an OO interface. The object holds a reference to the original given $headers argument and updates the reference accordingly when called write methods like &quot;set&quot;, &quot;push&quot; or &quot;remove&quot;. It also has &quot;headers&quot; method that would return the same reference.</p> </dd> 
<dt>status_with_no_entity_body</dt> 
<dd> <pre>  if (status_with_no_entity_body($res-&gt;[0])) { }
    </pre> <p>Returns true if the given status code doesn't have any Entity body in HTTP response, i.e. it's 100, 101, 204 or 304.</p> </dd> 
<dt>inline_object</dt> 
<dd> <pre>  my $o = Plack::Util::inline_object(
      write =&gt; sub { $h-&gt;push_write(@_) },
      close =&gt; sub { $h-&gt;push_shutdown },
  );
  $o-&gt;write(@stuff);
  $o-&gt;close;
    </pre> <p>Creates an instant object that can react to methods passed in the constructor. Handy to create when you need to create an IO stream object for input or errors.</p> </dd> 
<dt>encode_html</dt> 
<dd> <pre>  my $encoded_string = Plack::Util::encode_html( $string );
    </pre> <p>Entity encodes &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&amp;&quot;, &quot;&quot;&quot; and &quot;'&quot; in the input string and returns it.</p> </dd> 
<dt>response_cb</dt> 
<dd>See &quot;RESPONSE CALLBACK&quot; in Plack::Middleware for details.</dd>
</dl>
