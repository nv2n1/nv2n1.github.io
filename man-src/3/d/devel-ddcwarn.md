---
title: "Devel::DDCWarn(3)"
name: "devel-ddcwarn"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-ddcwarn/"
description: "Devel::DDCWarn – Easy printf-style debugging with Data::Dumper::Compact"
---

<p>Devel::DDCWarn – Easy printf-style debugging with Data::Dumper::Compact</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::DDCWarn;
  
  my $x = Dwarn some_sub_call(); # warns and returns value
  my @y = Derr other_sub_call(); # prints to STDERR and returns value
  
  my $x = DwarnT X =&gt; some_sub_call(); # warns with tag 'X' and returns value
  my @y = DerrT X =&gt; other_sub_call(); # similar</code></pre><h2>DESCRIPTION</h2>
<p>Devel::DDCWarn is a Devel::Dwarn equivalent for Data::Dumper::Compact.</p>
<p>The idea, basically, is that it's incredibly annoying to start off with code like this:</p>

<pre>  return some_sub_call();
</pre>
<p>and then realise you need the value, so you have to write:</p>

<pre>  my @ret = some_sub_call();
  warn Dumper [ THE_THING =&gt; @ret ];
  return @ret;
</pre>
<p>With Devel::DDCWarn, one can instead write:</p>

<pre>  return DwarnT THE_THING =&gt; some_sub_call();
</pre>
<p>and expect it to Just Work.</p>
<p>To integrate with your logging, you can do:</p>

<pre>  our $L = sub { $log-&gt;debug(&quot;DDC debugging: &quot;.$_[0] };
  ...
  return DtoT $L, THE_THING =&gt; some_sub_call();
</pre>
<p>When applying printf debugging style approaches, it's also very useful to be able to do:</p>

<pre>  perl -MDevel::DDCwarn ...
</pre>
<p>and then within the code being debugged, abusing the fact that a prefix of :: is short for main:: so we can add:</p>

<pre>  return ::DwarnT THE_THING =&gt; some_sub_call();
</pre>
<p>and if we forget to remove them, the lack of command-line Devel::DDCWarn exported into main:: will produce a compile time failure. This is exceedingly useful for noticing you forgot to remove a debug statement <i>before</i> you commit it along with the test and fix.</p> <h2>EXPORTS</h2>
<p>All of these subroutines are exported by default.</p>
<p>Data::Dumper::Compact is referred to herein as DDC.</p> <h3>Dwarn</h3>
<pre>  my $x = Dwarn make_x();
  my @y = Dwarn make_y_array();
</pre>
<p>&quot;warn()&quot;s the &quot;Df&quot; DDC dump of its input, then returns the first element in scalar context or all arguments in list context.</p> <h3>Derr</h3>
<pre>  my $x = Derr make_x();
  my @y = Derr make_y_array();
</pre>
<p>prints the &quot;Df&quot; DDC dump of its input to STDERR, then returns the first element in scalar context or all arguments in list context.</p> <h3>DwarnT</h3>
<pre>  my $x = Dwarn TAG =&gt; make_x();
  my @y = Dwarn TAG =&gt; make_y_array();
</pre>
<p>Like &quot;Dwarn&quot;, but passes its first argument, the tag, through to &quot;DfT&quot; but skips it for the return value.</p> <h3>DerrT</h3>
<pre>  my $x = Derr TAG =&gt; make_x();
  my @y = Derr TAG =&gt; make_y_array();
</pre>
<p>Like &quot;Derr&quot;, but accepts a tag argument that is included in the output but is skipped for the return value.</p> <h3>Dto</h3>
<pre>  Dto(sub { warn $_[0] }, @args);
</pre>
<p>Like &quot;Dwarn&quot;, but instead of warning, calls the subroutine passed as the first argument - this function is low level but still returns the @args.</p> <h3>DtoT</h3>
<pre>  DtoT(sub { err $_[0] }, $tag, @args);
</pre>
<p>The tagged version of Dto.</p> <h3>Df</h3>
<pre>  my $x = Df($thing);
  my $y = Df(@other_things);
</pre>
<p>A single value is returned formatted by DDC. Multiple values are transformed to a DDC list.</p> <h3>DfT</h3>
<pre>  my $x = Df($tag =&gt; $thing);
  my $y = Df($tag =&gt; @other_things);
</pre>
<p>A tag plus a single value is formatted as a two element list. A tag plus multiple values is formatted as a list containing the tag and a list of the values.</p>
<p>If the tag is an arrayref, is assumed to be:</p>

<pre>  my $x = Df([ $tag, $tweak ] =&gt; @things);
</pre>
<p>and what's dumped is &quot;&lt;$tweak-&quot;(@things)&gt;&gt; instead of @things. This means that e.g. one can write:</p>

<pre>  return Dwarn([ foo =&gt; sub { +{ @_ } } ], %things);
</pre>
<p>to output the things as a hashref while still returning a flattened hash.</p> <h2>CONFIGURATION</h2>
<pre>  use Devel::DDCWarn \%options, ...;
  perl -MDevel::DDCWarn=-optname,value,-other,value ...;
  $Devel::DDCWarn::ddc = Data::Dumper::Compact-&gt;new(\%options);
</pre>
<p>Options passed as a hashref on a &quot;use&quot; line or using - prefixing on the command line are used to initialise the Data::Dumper::Compact object.</p>
<p>Note that this primarily being a debugging and/or scripting oriented tool, if something initialises us again later, this will reset the (single) global $ddc used by this code and change all output through the process.</p>
<p>However, if you need a localised change of formatting style, $ddc is a full fledged global so you are absolutely allowed to &quot;local&quot; it:</p>

<pre>  my $ddc = Data::Dumper::Compact-&gt;new(\%my_local_options);
  local $Devel::DDCWarn::ddc = $ddc;
</pre>
<p>If you have a convincing reason for using this functionality in a way where the globality is a bug rather than a feature, please start a conversation with the authors so we can figure out what to do about it.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2019 the &quot;AUTHOR&quot; in Data::Dumper::Compact and &quot;CONTRIBUTORS&quot; in Data::Dumper::Compact as listed in Data::Dumper::Compact.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;https://dev.perl.org/licenses/&gt;.</p>
