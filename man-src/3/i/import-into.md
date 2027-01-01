---
title: "Import::Into(3)"
name: "import-into"
section: "3"
letter: "i"
url: "/docs/linux/man/3-import-into/"
description: "Import::Into – Import packages into other packages"
---

<p>Import::Into – Import packages into other packages</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::MultiExporter;
  use Import::Into;
  # simple
  sub import {
    Thing1-&gt;import::into(scalar caller);
  }
  # multiple
  sub import {
    my $target = caller;
    Thing1-&gt;import::into($target);
    Thing2-&gt;import::into($target, qw(import arguments));
  }
  # by level
  sub import {
    Thing1-&gt;import::into(1);
  }
  # with exporter
  use base qw(Exporter);
  sub import {
    shift-&gt;export_to_level(1);
    Thing1-&gt;import::into(1);
  }
  # no My::MultiExporter == no Thing1
  sub unimport {
    Thing1-&gt;unimport::out_of(scalar caller);
  }</code></pre><p>People wanting to re-export your module should also be using Import::Into. Any exporter or pragma will work seamlessly.</p><p>Note: You do not need to make any changes to Thing1 to be able to call "import::into" on it. This is a global method, and is callable on any package (and in fact on any object as well, although it's rarer that you'd want to do that).</p><h2>DESCRIPTION</h2>
<p>Writing exporters is a pain. Some use Exporter, some use Sub::Exporter, some use Moose::Exporter, some use Exporter::Declare ... and some things are pragmas.</p>
<p>Exporting on someone else's behalf is harder. The exporters don't provide a consistent API for this, and pragmas need to have their import method called directly, since they effect the current unit of compilation.</p>
<p>&quot;Import::Into&quot; provides global methods to make this painless.</p> <h2>METHODS</h2> <h3>$package-&gt;import::into( $target, @arguments );</h3>
<p>A global method, callable on any package. Loads and imports the given package into $target. @arguments are passed along to the package's import method.</p>
<p>$target can be an package name to export to, an integer for the caller level to export to, or a hashref with the following options:</p>
<dl> 
<dt>package</dt> 
<dd>The target package to export to.</dd> 
<dt>filename</dt> 
<dd>The apparent filename to export to. Some exporting modules, such as autodie or strictures, care about the filename they are being imported to.</dd> 
<dt>line</dt> 
<dd>The apparent line number to export to. To be combined with the &quot;filename&quot; option.</dd> 
<dt>level</dt> 
<dd>The caller level to export to. This will automatically populate the &quot;package&quot;, &quot;filename&quot;, and &quot;line&quot; options, making it the easiest most constent option.</dd> 
<dt>version</dt> 
<dd>A version number to check for the module. The equivalent of specifying the version number on a &quot;use&quot; line.</dd>
</dl> <h3>$package-&gt;unimport::out_of( $target, @arguments );</h3>
<p>Equivalent to &quot;import::into&quot;, but dispatches to $package's &quot;unimport&quot; method instead of &quot;import&quot;.</p> <h2>WHY USE THIS MODULE</h2>
<p>The APIs for exporting modules aren't consistent. Exporter subclasses provide export_to_level, but if they overrode their import method all bets are off. Sub::Exporter provides an into parameter but figuring out something used it isn't trivial. Pragmas need to have their &quot;import&quot; method called directly since they affect the current unit of compilation.</p>
<p>It's ... annoying.</p>
<p>However, there is an approach that actually works for all of these types.</p>

<pre>  eval &quot;package $target; use $thing;&quot;
</pre>
<p>will work for anything checking caller, which is everything except pragmas. But it doesn't work for pragmas - pragmas need:</p>

<pre>  $thing-&gt;import;
</pre>
<p>because they're designed to affect the code currently being compiled - so within an eval, that's the scope of the eval itself, not the module that just &quot;use&quot;d you - so</p>

<pre>  sub import {
    eval &quot;use strict;&quot;
  }
</pre>
<p>doesn't do what you wanted, but</p>

<pre>  sub import {
    strict-&gt;import;
  }
</pre>
<p>will apply strict to the calling file correctly.</p>
<p>Of course, now you have two new problems - first, that you still need to know if something's a pragma, and second that you can't use either of these approaches alone on something like Moose or Moo that's both an exporter and a pragma.</p>
<p>So, a solution for that is:</p>

<pre>  use Module::Runtime;
  my $sub = eval &quot;package $target; sub { use_module(shift)-&gt;import(\@_) }&quot;;
  $sub-&gt;($thing, @import_args);
</pre>
<p>which means that import is called from the right place for pragmas to take effect, and from the right package for caller checking to work - and so behaves correctly for all types of exporter, for pragmas, and for hybrids.</p>
<p>Additionally, some import routines check the filename they are being imported to. This can be dealt with by generating a #line directive in the eval, which will change what &quot;caller&quot; reports for the filename when called in the importer. The filename and line number to use in the directive then need to be fetched using &quot;caller&quot;:</p>

<pre>  my ($target, $file, $line) = caller(1);
  my $sub = eval qq{
    package $target;
  #line $line &quot;$file&quot;
    sub { use_module(shift)-&gt;import(\@_) }
  };
  $sub-&gt;($thing, @import_args);
</pre>
<p>And you need to switch between these implementations depending on if you are targeting a specific package, or something in your call stack.</p>
<p>Remembering all this, however, is excessively irritating. So I wrote a module so I didn't have to anymore. Loading Import::Into creates a global method &quot;import::into&quot; which you can call on any package to import it into another package. So now you can simply write:</p>

<pre>  use Import::Into;
  $thing-&gt;import::into($target, @import_args);
</pre>
<p>This works because of how perl resolves method calls - a call to a simple method name is resolved against the package of the class or object, so</p>

<pre>  $thing-&gt;method_name(@args);
</pre>
<p>is roughly equivalent to:</p>

<pre>  my $code_ref = $thing-&gt;can('method_name');
  $code_ref-&gt;($thing, @args);
</pre>
<p>while if a &quot;::&quot; is found, the lookup is made relative to the package name (i.e. everything before the last &quot;::&quot;) so</p>

<pre>  $thing-&gt;Package::Name::method_name(@args);
</pre>
<p>is roughly equivalent to:</p>

<pre>  my $code_ref = Package::Name-&gt;can('method_name');
  $code_ref-&gt;($thing, @args);
</pre>
<p>So since Import::Into defines a method &quot;into&quot; in package &quot;import&quot; the syntax reliably calls that.</p>
<p>For more craziness of this order, have a look at the article I wrote at &lt;http://shadow.cat/blog/matt-s-trout/madness-with-methods&gt; which covers coderef abuse and the &quot;${\...}&quot; syntax.</p>
<p>And that's it.</p> <h2>SEE ALSO</h2>
<p>I gave a lightning talk on this module (and curry and Safe::Isa) at YAPC::NA 2013 &lt;https://www.youtube.com/watch?v=wFXWV2yY7gE&amp;t=46m05s&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Getty for asking &quot;how can I get &quot;use strict; use warnings;&quot; turned on for all consumers of my code?&quot; and then &quot;why is this not a module?!&quot;.</p> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p>
<p>Mithaldu - Christian Walde (cpan:MITHALDU) &lt;walde.christian@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012 the Import::Into &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
