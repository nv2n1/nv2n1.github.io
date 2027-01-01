---
title: "Data::Dumper::Concise::Sugar(3)"
name: "data-dumper-concise-sugar"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dumper-concise-sugar/"
description: "Data::Dumper::Concise::Sugar – return Dwarn @return_value"
---

<p>Data::Dumper::Concise::Sugar – return Dwarn @return_value</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Dumper::Concise::Sugar;
  return Dwarn some_call(...)</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  if (wantarray) {
     my @return = some_call(...);
     warn Dumper(@return);
     return @return;
  } else {
     my $return = some_call(...);
     warn Dumper($return);
     return $return;
  }</code></pre><p>but shorter. If you need to force scalar context on the value,</p><pre><code>  use Data::Dumper::Concise::Sugar;
  return DwarnS some_call(...)</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  my $return = some_call(...);
  warn Dumper($return);
  return $return;</code></pre><p>If you need to force list context on the value,</p><pre><code>  use Data::Dumper::Concise::Sugar;
  return DwarnL some_call(...)</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  my @return = some_call(...);
  warn Dumper(@return);
  return @return;</code></pre><p>If you want to label your output, try DwarnN</p><pre><code>  use Data::Dumper::Concise::Sugar;
  return DwarnN $foo</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  my @return = some_call(...);
  warn '$foo =&gt; ' . Dumper(@return);
  return @return;</code></pre><p>If you want to output a reference returned by a method easily, try $Dwarn</p><pre><code> $foo-&gt;bar-&gt;{baz}-&gt;$Dwarn</code></pre><p>is equivalent to:</p><pre><code>  my $return = $foo-&gt;bar-&gt;{baz};
  warn Dumper($return);
  return $return;</code></pre><p>If you want to format the output of your data structures, try DwarnF</p><pre><code> my ($a, $c) = DwarnF { "awesome: $_[0] not awesome: $_[1]" } $awesome, $cheesy;</code></pre><p>is equivalent to:</p><pre><code>  my @return = ($awesome, $cheesy);
  warn DumperF { "awesome: $_[0] not awesome: $_[1]" } $awesome, $cheesy;
  return @return;</code></pre><p>If you want to immediately die after outputting the data structure, every Dwarn subroutine has a paired Ddie version, so just replace the warn with die. For example:</p><pre><code> DdieL 'foo', { bar =&gt; 'baz' };</code></pre><h2>DESCRIPTION</h2>
<pre>  use Data::Dumper::Concise::Sugar;
</pre>
<p>will import Dwarn, $Dwarn, DwarnL, DwarnN, and DwarnS into your namespace. Using Exporter, so see its docs for ways to make it do something else.</p> <h3>Dwarn</h3>
<pre>  sub Dwarn { return DwarnL(@_) if wantarray; DwarnS($_[0]) }
</pre> <h3>$Dwarn</h3>
<pre>  $Dwarn = \&amp;Dwarn
</pre> <h3>$DwarnN</h3>
<pre>  $DwarnN = \&amp;DwarnN
</pre> <h3>DwarnL</h3>
<pre>  sub Dwarn { warn Data::Dumper::Concise::Dumper @_; @_ }
</pre> <h3>DwarnS</h3>
<pre>  sub DwarnS ($) { warn Data::Dumper::Concise::Dumper $_[0]; $_[0] }
</pre> <h3>DwarnN</h3>
<pre>  sub DwarnN { warn '$argname =&gt; ' . Data::Dumper::Concise::Dumper $_[0]; $_[0] }
</pre>
<p><b>Note</b>: this requires Devel::ArgNames to be installed.</p> <h3>DwarnF</h3>
<pre>  sub DwarnF (&amp;@) { my $c = shift; warn &amp;Data::Dumper::Concise::DumperF($c, @_); @_ }
</pre> <h2>TIPS AND TRICKS</h2> <h3>global usage</h3>
<p>Instead of always just doing:</p>

<pre>  use Data::Dumper::Concise::Sugar;
  Dwarn ...
</pre>
<p>We tend to do:</p>

<pre>  perl -MData::Dumper::Concise::Sugar foo.pl
</pre>
<p>(and then in the perl code:)</p>

<pre>  ::Dwarn ...
</pre>
<p>That way, if you leave them in and run without the &quot;use Data::Dumper::Concise::Sugar&quot; the program will fail to compile and you are less likely to check it in by accident. Furthmore it allows that much less friction to add debug messages.</p> <h3>method chaining</h3>
<p>One trick which is useful when doing method chaining is the following:</p>

<pre>  my $foo = Bar-&gt;new;
  $foo-&gt;bar-&gt;baz-&gt;Data::Dumper::Concise::Sugar::DwarnS-&gt;biff;
</pre>
<p>which is the same as:</p>

<pre>  my $foo = Bar-&gt;new;
  (DwarnS $foo-&gt;bar-&gt;baz)-&gt;biff;
</pre> <h2>SEE ALSO</h2>
<p>You probably want Devel::Dwarn, it's the shorter name for this module.</p>
