---
title: "CGI::Untaint::object(3)"
name: "cgi-untaint-object"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-untaint-object/"
description: "CGI::Untaint::object – base class for Input Handlers"
---

<p>CGI::Untaint::object – base class for Input Handlers</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyUntaint::foo;
  use base 'CGI::Untaint::object';
  sub _untaint_re {
    return qr/$your_regex/;
  }
  sub is_valid {
    my $self = shift;
    return is_ok($self-&gt;value);
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class that all Untaint objects should inherit from.</p> <h2>METHODS TO SUBCLASS</h2> <h3>is_valid / _untaint_re</h3>
<p>Your subclass should either provide a regular expression in _untaint_re (and yes, I should really make this public), or an entire is_valid method.</p> <h2>METHODS TO CALL</h2> <h3>value</h3>
<p>This should really have been two methods, but too many other modules now rely on the fact that this does double duty. As an accessor, this is the 'raw' value. As a mutator it's the extracted one.</p> <h3>re_all / re_none</h3>
<p>Regular expressions to match anything, or nothing, untained. These should only be used if you have already validated your entry in some way that means you completely trust the data.</p> <h3>untainted</h3>
<p>Are we clean yet?</p>
