---
title: "Sub::Defer(3)"
name: "sub-defer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-defer/"
description: "Sub::Defer – Defer generation of subroutines until they are first called"
---

<p>Sub::Defer – Defer generation of subroutines until they are first called</p> <h2>SYNOPSIS</h2>
<pre><code> use Sub::Defer;
 my $deferred = defer_sub 'Logger::time_since_first_log' =&gt; sub {
    my $t = time;
    sub { time - $t };
 };
  Logger-&gt;time_since_first_log; # returns 0 and replaces itself
  Logger-&gt;time_since_first_log; # returns time - $t</code></pre><h2>DESCRIPTION</h2>
<p>These subroutines provide the user with a convenient way to defer creation of subroutines and methods until they are first called.</p> <h2>SUBROUTINES</h2> <h3>defer_sub</h3>
<pre> my $coderef = defer_sub $name =&gt; sub { ... }, \%options;
</pre>
<p>This subroutine returns a coderef that encapsulates the provided sub - when it is first called, the provided sub is called and is -itself- expected to return a subroutine which will be goto'ed to on subsequent calls.</p>
<p>If a name is provided, this also installs the sub as that name - and when the subroutine is undeferred will re-install the final version for speed.</p>
<p>Exported by default.</p>
<p><i>Options</i></p>
<p>A hashref of options can optionally be specified.</p>
<dl> 
<dt>package</dt> 
<dd>The package to generate the sub in. Will be overridden by a fully qualified $name option. If not specified, will default to the caller's package.</dd> 
<dt>attributes</dt> 
<dd>The &quot;Subroutine Attributes&quot; in perlsub to apply to the sub generated. Should be specified as an array reference.</dd>
</dl> <h3>undefer_sub</h3>
<pre> my $coderef = undefer_sub \&amp;Foo::name;
</pre>
<p>If the passed coderef has been deferred this will &quot;undefer&quot; it. If the passed coderef has not been deferred, this will just return it.</p>
<p>If this is confusing, take a look at the example in the &quot;SYNOPSIS&quot;.</p>
<p>Exported by default.</p> <h3>defer_info</h3>
<pre> my $data = defer_info $sub;
 my ($name, $generator, $options, $undeferred_sub) = @$data;
</pre>
<p>Returns original arguments to defer_sub, plus the undeferred version if this sub has already been undeferred.</p>
<p>Note that $sub can be either the original deferred version or the undeferred version for convenience.</p>
<p>Not exported by default.</p> <h3>undefer_all</h3>
<pre> undefer_all();
</pre>
<p>This will undefer all deferred subs in one go. This can be very useful in a forking environment where child processes would each have to undefer the same subs. By calling this just before you start forking children you can undefer all currently deferred subs in the parent so that the children do not have to do it. Note this may bake the behavior of some subs that were intended to calculate their behavior later, so it shouldn't be used midway through a module load or class definition.</p>
<p>Exported by default.</p> <h3>undefer_package</h3>
<pre>  undefer_package($package);
</pre>
<p>This undefers all deferred subs in a package.</p>
<p>Not exported by default.</p> <h2>SUPPORT</h2>
<p>See Sub::Quote for support and contact information.</p> <h2>AUTHORS</h2>
<p>See Sub::Quote for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See Sub::Quote for the copyright and license.</p>
