---
title: "Method::Autoload(3)"
name: "method-autoload"
section: "3"
letter: "m"
url: "/docs/linux/man/3-method-autoload/"
description: "Method::Autoload – Autoloads methods from a list of packages into the current package"
---

<p>Method::Autoload – Autoloads methods from a list of packages into the current package</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyPackage;
  use base qw{Method::Autoload}</code></pre><h2>DESCRIPTION</h2>
<p>The Method::Autoload base class package is used to autoload methods from a list of packages where you may not know what methods are available until run time. A good use of this package is programming support for user contributed packages or user contributed plugins.</p> <h2>USAGE</h2>
<pre>  use MyPackage;
  my $object=MyPackage-&gt;new(%hash);    #provides new and initialize methods
  $object-&gt;pushPackages(&quot;My::Bar&quot;);    #appends to &quot;packages&quot; array
  $object-&gt;unshiftPackages(&quot;My::Foo&quot;); #prepends to &quot;packages&quot; array
  use MyPackage;
  my $object=MyPackage-&gt;new(packages=&gt;[&quot;My::Foo&quot;, &quot;My::Bar&quot;]);
  $object-&gt;foo; #from My::Foo
  $object-&gt;bar; #from My::Bar
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $object=MyPackage-&gt;new(%hash);
  my $object=MyPackage-&gt;new(package=&gt;[&quot;My::Package1&quot;, &quot;My::Package2&quot;]);
</pre> <h3>initialize</h3> <h2>METHODS PUBLIC</h2> <h3>packages</h3>
<p>Returns the current list of packages in the &quot;packages&quot; array.</p>

<pre>  my @package=$object-&gt;packages; #()
  my $package=$object-&gt;packages; #[]
</pre> <h3>pushPackages</h3>
<p>Pushes packages on to the &quot;packages&quot; array.</p>

<pre>  $object-&gt;pushPackages(&quot;My::Bar&quot;);
  $object-&gt;pushPackages(@packages);
</pre> <h3>unshiftPackages</h3>
<p>Unshifts packages on to the &quot;packages&quot; array. Use this if you want to override a &quot;default&quot; package. Please use with care.</p>

<pre>  $object-&gt;unshiftPackages(&quot;My::Foo&quot;);
  $object-&gt;unshiftPackages(@packages);
</pre> <h3>autoloaded</h3>
<p>Returns a hash of autoloaded methods and the classes that they came from.</p>

<pre>  my %hash=$object-&gt;autoloaded; #()
  my $hash=$object-&gt;autoloaded; #{}
</pre> <h2>METHODS PRIVATE</h2> <h3>DESTROY (&quot;Global&quot; method)</h3>
<p>We define DESTROY in this package so that it does not call AUTOLOAD but you may overload this method in your package, if you need it.</p> <h3>AUTOLOAD (&quot;Global&quot; method)</h3>
<p>AUTOLOAD is a &quot;global&quot; method. Please review the limitations on inheriting this method.</p> <h3>autoload</h3>
<pre>  my $subref=$object-&gt;autoload($class, $method);
</pre> <h2>BUGS</h2>
<p>DavisNetworks.com provides support services for all Perl applications including this package.</p>  <h2>AUTHOR</h2>
<pre>  Michael R. Davis
  CPAN ID: MRDVT
  STOP, LLC
  domain=&gt;michaelrdavis,tld=&gt;com,account=&gt;perl
  http://www.stopllc.com/
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Class::Std AUTOMETHOD method,</p>
