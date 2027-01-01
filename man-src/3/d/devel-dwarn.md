---
title: "Devel::Dwarn(3)"
name: "devel-dwarn"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-dwarn/"
description: "Devel::Dwarn – Combine warns and Data::Dumper::Concise"
---

<p>Devel::Dwarn – Combine warns and Data::Dumper::Concise</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::Dwarn;
  return Dwarn some_call(...)</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  if (wantarray) {
     my @return = some_call(...);
     warn Dumper(@return);
     return @return;
  } else {
     my $return = some_call(...);
     warn Dumper($return);
     return $return;
  }</code></pre><p>but shorter. If you need to force scalar context on the value,</p><pre><code>  use Devel::Dwarn;
  return DwarnS some_call(...)</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  my $return = some_call(...);
  warn Dumper($return);
  return $return;</code></pre><p>If you need to force list context on the value,</p><pre><code>  use Devel::Dwarn;
  return DwarnL some_call(...)</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  my @return = some_call(...);
  warn Dumper(@return);
  return @return;</code></pre><p>If you want to label your output, try DwarnN</p><pre><code>  use Devel::Dwarn;
  return DwarnN $foo</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper::Concise;
  my @return = some_call(...);
  warn '$foo =&gt; ' . Dumper(@return);
  return @return;</code></pre><p>If you want to output a reference returned by a method easily, try $Dwarn</p><pre><code> $foo-&gt;bar-&gt;{baz}-&gt;$Dwarn</code></pre><p>is equivalent to:</p><pre><code>  my $return = $foo-&gt;bar-&gt;{baz};
  warn Dumper($return);
  return $return;</code></pre><p>If you want to immediately die after outputting the data structure, every Dwarn subroutine has a paired Ddie version, so just replace the warn with die. For example:</p><pre><code> DdieL 'foo', { bar =&gt; 'baz' };</code></pre><h2>TIPS AND TRICKS</h2> <h3>global usage</h3>
<p>Instead of always just doing:</p>

<pre>  use Devel::Dwarn;
  Dwarn ...
</pre>
<p>We tend to do:</p>

<pre>  perl -MDevel::Dwarn foo.pl
</pre>
<p>(and then in the perl code:)</p>

<pre>  ::Dwarn ...
</pre>
<p>That way, if you leave them in and run without the &quot;use Devel::Dwarn&quot; the program will fail to compile and you are less likely to check it in by accident. Furthmore it allows that much less friction to add debug messages.</p> <h3>method chaining</h3>
<p>One trick which is useful when doing method chaining is the following:</p>

<pre>  my $foo = Bar-&gt;new;
  $foo-&gt;bar-&gt;baz-&gt;Devel::Dwarn::DwarnS-&gt;biff;
</pre>
<p>which is the same as:</p>

<pre>  my $foo = Bar-&gt;new;
  (DwarnS $foo-&gt;bar-&gt;baz)-&gt;biff;
</pre> <h2>SEE ALSO</h2>
<p>This module is really just a shortcut for Data::Dumper::Concise::Sugar, check it out for more complete documentation.</p>
