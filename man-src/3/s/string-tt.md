---
title: "String::TT(3)"
name: "string-tt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-tt/"
description: "String::TT – use TT to interpolate lexical variables"
---

<p>String::TT – use TT to interpolate lexical variables</p> <h2>SYNOPSIS</h2>
<pre><code>  use String::TT qw/tt strip/;
  sub foo {
     my $self = shift;
     return tt 'my name is [% self.name %]!';
  }
  sub bar {
     my @args = @_;
     return strip tt q{
        Args: [% args_a.join(",") %]
     }
  }</code></pre><h2>DESCRIPTION</h2>
<p>String::TT exports a &quot;tt&quot; function, which takes a TT (Template Toolkit) template as its argument. It uses the current lexical scope to resolve variable references. So if you say:</p>

<pre>  my $foo = 42;
  my $bar = 24;
  tt '[% foo %] &lt;-&gt; [% bar %]';
</pre>
<p>the result will be &quot;42 &lt;-&gt; 24&quot;.</p>
<p>TT provides a slightly less rich namespace for variables than perl, so we have to do some mapping. Arrays are always translated from @array to &quot;array_a&quot; and hashes are always translated from %hash to &quot;hash_h&quot;. Scalars are special and retain their original name, but they also get a &quot;scalar_s&quot; alias. Here's an example:</p>

<pre>  my $scalar = 'scalar';
  my @array  = qw/array goes here/;
  my %hash   = ( hashes =&gt; 'are fun' );
  tt '[% scalar %] [% scalar_s %] [% array_a %] [% hash_h %]';
</pre>
<p>There is one special case, and that's when you have a scalar that is named like an existing array or hash's alias:</p>

<pre>  my $foo_a = 'foo_a';
  my @foo   = qw/foo array/;
  tt '[% foo_a %] [% foo_a_s %]'; # foo_a is the array, foo_a_s is the scalar
</pre>
<p>In this case, the &quot;foo_a&quot; accessor for the &quot;foo_a&quot; scalar will not be generated. You will have to access it via &quot;foo_a_s&quot;. If you delete the array, though, then &quot;foo_a&quot; will refer to the scalar.</p>
<p>This is a very cornery case that you should never encounter unless you are weird. 99% of the time you will just use the variable name.</p> <h2>EXPORT</h2>
<p>None by default, but &quot;strip&quot; and &quot;tt&quot; are available.</p> <h2>FUNCTIONS</h2> <h3>tt $template</h3>
<p>Treats $template as a Template Toolkit template, populated with variables from the current lexical scope.</p> <h3>strip $text</h3>
<p>Removes a leading empty line and common leading spaces on each line. For example,</p>

<pre>  strip q{
    This is a test.
     This is indented.
  };
</pre>
<p>Will yield the string &quot;This is a test\n This is indented.\n&quot;.</p>
<p>This feature is designed to be used like:</p>

<pre>  my $data = strip tt q{
      This is a [% template %].
      It is easy to read.
  };
</pre>
<p>Instead of the ugly heredoc equivalent:</p>

<pre>  my $data = tt &lt;&lt;'EOTT';
This is a [% template %].
It looks like crap.
EOTT
</pre> <h2>HACKING</h2>
<p>If you want to pass args to the TT engine, override the &quot;_build_tt_engine&quot; function:</p>

<pre>  local *String::TT::_build_tt_engine = sub { return Template-&gt;new( ... ) }
  tt 'this uses my engine';
</pre> <h2>VERSION CONTROL</h2>
<p>This module is hosted in the &quot;jrock.us&quot; git repository. You can view the history in your web browser at:</p>
<p>&lt;http://git.jrock.us/?p=String-TT.git;a=summary&gt;</p>
<p>and you can clone the repository by running:</p>

<pre>  git clone git://git.jrock.us/String-TT
</pre>
<p>Patches welcome.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &quot;jrockway@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2008 Infinity Interactive. You may redistribute it under the same terms as Perl itself.</p>
