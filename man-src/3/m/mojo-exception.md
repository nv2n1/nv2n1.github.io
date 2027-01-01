---
title: "Mojo::Exception(3)"
name: "mojo-exception"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-exception/"
description: "Mojo::Exception – Exception base class"
---

<p>Mojo::Exception – Exception base class</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create exception classes
  package MyApp::X::Foo {
    use Mojo::Base 'Mojo::Exception';
  }
  package MyApp::X::Bar {
    use Mojo::Base 'Mojo::Exception';
  }
  # Throw exceptions and handle them gracefully
  use Mojo::Exception qw(check);
  eval {
    MyApp::X::Foo-&gt;throw('Something went wrong!');
  };
  check $@ =&gt; [
    'MyApp::X::Foo' =&gt; sub { say "Foo: $_" },
    'MyApp::X::Bar' =&gt; sub { say "Bar: $_" }
  ];
  # Generate exception classes on demand
  use Mojo::Exception qw(check raise);
  eval {
    raise 'MyApp::X::Name', 'The name Minion is already taken';
  };
  check $@ =&gt; [
    'MyApp::X::Name' =&gt; sub { say "Name error: $_" },
    default          =&gt; sub { say "Error: $_" }
  ];</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Exception is a container for exceptions with context information.</p> <h2>FUNCTIONS</h2>
<p>Mojo::Exception implements the following functions, which can be imported individually.</p> <h3>check</h3>
<pre>  my $bool = check $err =&gt; ['MyApp::X::Foo' =&gt; sub {...}];
</pre>
<p>Process exceptions by dispatching them to handlers with one or more matching conditions. Exceptions that could not be handled will be rethrown automatically.</p>

<pre>  # Handle various types of exceptions
  eval {
    dangerous_code();
  };
  check $@ =&gt; [
    'MyApp::X::Foo'     =&gt; sub { say &quot;Foo: $_&quot; },
    qr/^Could not open/ =&gt; sub { say &quot;Open error: $_&quot; },
    default             =&gt; sub { say &quot;Something went wrong: $_&quot; }
  ];
</pre>
<p>Matching conditions can be class names for ISA checks on exception objects, or regular expressions to match string exceptions and stringified exception objects. The matching exception will be the first argument passed to the callback, and is also available as $_.</p>

<pre>  # Catch MyApp::X::Foo object or a specific string exception
  eval {
    dangerous_code();
  };
  check $@ =&gt; [
    'MyApp::X::Foo'     =&gt; sub { say &quot;Foo: $_&quot; },
    qr/^Could not open/ =&gt; sub { say &quot;Open error: $_&quot; }
  ];
</pre>
<p>An array reference can be used to share the same handler with multiple conditions, of which only one needs to match. And since exception handlers are just callbacks, they can also throw their own exceptions.</p>

<pre>  # Handle MyApp::X::Foo and MyApp::X::Bar the same
  eval {
    dangerous_code();
  };
  check $@ =&gt; [
    ['MyApp::X::Foo', 'MyApp::X::Bar'] =&gt; sub { die &quot;Foo/Bar: $_&quot; }
  ];
</pre>
<p>There is currently only one keywords you can use to set special handlers. The &quot;default&quot; handler is used when no other handler matched.</p>

<pre>  # Use &quot;default&quot; to catch everything
  eval {
    dangerous_code();
  };
  check $@ =&gt; [
    default =&gt; sub { say &quot;Error: $_&quot; }
  ];
</pre> <h3>raise</h3>
<pre>  raise 'Something went wrong!';
  raise 'MyApp::X::Foo', 'Something went wrong!';
</pre>
<p>Raise a Mojo::Exception, if the class does not exist yet (classes are checked for a &quot;new&quot; method), one is created as a Mojo::Exception subclass on demand.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Exception implements the following attributes.</p> <h3>frames</h3>
<pre>  my $frames = $e-&gt;frames;
  $e         = $e-&gt;frames([$frame1, $frame2]);
</pre>
<p>Stack trace if available.</p>

<pre>  # Extract information from the last frame
  my ($package, $filename, $line, $subroutine, $hasargs, $wantarray, $evaltext,
      $is_require, $hints, $bitmask, $hinthash) = @{$e-&gt;frames-&gt;[-1]};
</pre> <h3>line</h3>
<pre>  my $line = $e-&gt;line;
  $e       = $e-&gt;line([3, 'die;']);
</pre>
<p>The line where the exception occurred if available.</p> <h3>lines_after</h3>
<pre>  my $lines = $e-&gt;lines_after;
  $e        = $e-&gt;lines_after([[4, 'say $foo;'], [5, 'say $bar;']]);
</pre>
<p>Lines after the line where the exception occurred if available.</p> <h3>lines_before</h3>
<pre>  my $lines = $e-&gt;lines_before;
  $e        = $e-&gt;lines_before([[1, 'my $foo = 23;'], [2, 'my $bar = 24;']]);
</pre>
<p>Lines before the line where the exception occurred if available.</p> <h3>message</h3>
<pre>  my $msg = $e-&gt;message;
  $e      = $e-&gt;message('Died at test.pl line 3.');
</pre>
<p>Exception message, defaults to &quot;Exception!&quot;.</p> <h3>verbose</h3>
<pre>  my $bool = $e-&gt;verbose;
  $e       = $e-&gt;verbose($bool);
</pre>
<p>Show more information with &quot;to_string&quot;, such as &quot;frames&quot;, defaults to the value of the &quot;MOJO_EXCEPTION_VERBOSE&quot; environment variable.</p> <h2>METHODS</h2>
<p>Mojo::Exception inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>inspect</h3>
<pre>  $e = $e-&gt;inspect;
  $e = $e-&gt;inspect($source1, $source2);
</pre>
<p>Inspect &quot;message&quot;, &quot;frames&quot; and optional additional sources to fill &quot;lines_before&quot;, &quot;line&quot; and &quot;lines_after&quot; with context information.</p> <h3>new</h3>
<pre>  my $e = Mojo::Exception-&gt;new;
  my $e = Mojo::Exception-&gt;new('Died at test.pl line 3.');
</pre>
<p>Construct a new Mojo::Exception object and assign &quot;message&quot; if necessary.</p> <h3>to_string</h3>
<pre>  my $str = $e-&gt;to_string;
</pre>
<p>Render exception. Note that the output format may change as more features are added, only the error message at the beginning is guaranteed not to be modified to allow regex matching.</p> <h3>throw</h3>
<pre>  Mojo::Exception-&gt;throw('Something went wrong!');
</pre>
<p>Throw exception from the current execution context.</p>

<pre>  # Longer version
  die Mojo::Exception-&gt;new('Something went wrong!')-&gt;trace;
</pre> <h3>trace</h3>
<pre>  $e = $e-&gt;trace;
  $e = $e-&gt;trace($skip);
</pre>
<p>Generate stack trace and store all &quot;frames&quot;, defaults to skipping 1 call frame.</p>

<pre>  # Skip 3 call frames
  $e-&gt;trace(3);
  # Skip no call frames
  $e-&gt;trace(0);
</pre> <h2>OPERATORS</h2>
<p>Mojo::Exception overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$e;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$e&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
