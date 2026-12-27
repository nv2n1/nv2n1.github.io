---
title: "parent(3)"
name: "parent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parent/"
description: "parent – Establish an ISA relationship with base classes at compile time"
---

<p>parent – Establish an ISA relationship with base classes at compile time</p> <h2>SYNOPSIS</h2>
<pre><code>    package Baz;
    use parent qw(Foo Bar);</code></pre><h2>DESCRIPTION</h2>
<p>Allows you to both load one or more modules, while setting up inheritance from those modules at the same time. Mostly similar in effect to</p>

<pre>    package Baz;
    BEGIN {
        require Foo;
        require Bar;
        push @ISA, qw(Foo Bar);
    }
</pre>
<p>By default, every base class needs to live in a file of its own. If you want to have a subclass and its parent class in the same file, you can tell &quot;parent&quot; not to load any modules by using the &quot;-norequire&quot; switch:</p>

<pre>  package Foo;
  sub exclaim { &quot;I CAN HAS PERL&quot; }
  package DoesNotLoadFooBar;
  use parent -norequire, 'Foo', 'Bar';
  # will not go looking for Foo.pm or Bar.pm
</pre>
<p>This is equivalent to the following code:</p>

<pre>  package Foo;
  sub exclaim { &quot;I CAN HAS PERL&quot; }
  package DoesNotLoadFooBar;
  push @DoesNotLoadFooBar::ISA, 'Foo', 'Bar';
</pre>
<p>This is also helpful for the case where a package lives within a differently named file:</p>

<pre>  package MyHash;
  use Tie::Hash;
  use parent -norequire, 'Tie::StdHash';
</pre>
<p>This is equivalent to the following code:</p>

<pre>  package MyHash;
  require Tie::Hash;
  push @ISA, 'Tie::StdHash';
</pre>
<p>If you want to load a subclass from a file that &quot;require&quot; would not consider an eligible filename (that is, it does not end in either &quot;.pm&quot; or &quot;.pmc&quot;), use the following code:</p>

<pre>  package MySecondPlugin;
  require './plugins/custom.plugin'; # contains Plugin::Custom
  use parent -norequire, 'Plugin::Custom';
</pre> <h2>HISTORY</h2>
<p>This module was forked from base to remove the cruft that had accumulated in it.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>base</dt> 
 
<dt>parent::versioned</dt> 
<dd>A fork of parent that provides version checking in parent class modules.</dd>
</dl> <h2>AUTHORS AND CONTRIBUTORS</h2>
<p>Rafaël Garcia-Suarez, Bart Lateur, Max Maischein, Anno Siegel, Michael Schwern</p> <h2>MAINTAINER</h2>
<p>Max Maischein &quot; corion@cpan.org &quot;</p>
<p>Copyright (c) 2007-2017 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot; Based on the idea of &quot;base.pm&quot;, which was introduced with Perl 5.004_04.</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
