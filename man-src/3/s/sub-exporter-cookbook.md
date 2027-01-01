---
title: "Sub::Exporter::Cookbook(3)"
name: "sub-exporter-cookbook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-exporter-cookbook/"
description: "Sub::Exporter::Cookbook – useful, demonstrative, or stupid Sub::Exporter tricks"
---

<p>Sub::Exporter::Cookbook – useful, demonstrative, or stupid Sub::Exporter tricks</p> <h2>VERSION</h2>
<p>version 0.990</p> <h2>OVERVIEW</h2>
<p>Sub::Exporter is a fairly simple tool, and can be used to achieve some very simple goals. Its basic behaviors and their basic application (that is, &quot;traditional&quot; exporting of routines) are described in Sub::Exporter::Tutorial and Sub::Exporter. This document presents applications that may not be immediately obvious, or that can demonstrate how certain features can be put to use (for good or evil).</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>THE RECIPES</h2> <h3>Exporting Methods as Routines</h3>
<p>With Exporter.pm, exporting methods is a non-starter. Sub::Exporter makes it simple. By using the &quot;curry_method&quot; utility provided in Sub::Exporter::Util, a method can be exported with the invocant built in.</p>

<pre>  package Object::Strenuous;
  use Sub::Exporter::Util 'curry_method';
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ objection =&gt; curry_method('new') ],
  };
</pre>
<p>With this configuration, the importing code may contain:</p>

<pre>  my $obj = objection(&quot;irrelevant&quot;);
</pre>
<p>...and this will be equivalent to:</p>

<pre>  my $obj = Object::Strenuous-&gt;new(&quot;irrelevant&quot;);
</pre>
<p>The built-in invocant is determined by the invocant for the &quot;import&quot; method. That means that if we were to subclass Object::Strenuous as follows:</p>

<pre>  package Object::Strenuous::Repeated;
  @ISA = 'Object::Strenuous';
</pre>
<p>...then importing &quot;objection&quot; from the subclass would build-in that subclass.</p>
<p>Finally, since the invocant can be an object, you can write something like this:</p>

<pre>  package Cypher;
  use Sub::Exporter::Util 'curry_method';
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ encypher =&gt; curry_method ],
  };
</pre>
<p>with the expectation that &quot;import&quot; will be called on an instantiated Cypher object:</p>

<pre>  BEGIN {
    my $cypher = Cypher-&gt;new( ... );
    $cypher-&gt;import('encypher');
  }
</pre>
<p>Now there is a globally-available &quot;encypher&quot; routine which calls the encypher method on an otherwise unavailable Cypher object.</p> <h3>Exporting Methods as Methods</h3>
<p>While exporting modules usually export subroutines to be called as subroutines, it's easy to use Sub::Exporter to export subroutines meant to be called as methods on the importing package or its objects.</p>
<p>Here's a trivial (and naive) example:</p>

<pre>  package Mixin::DumpObj;
  use Data::Dumper;
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ qw(dump) ]
  };
  sub dump {
    my ($self) = @_;
    return Dumper($self);
  }
</pre>
<p>When writing your own object class, you can then import &quot;dump&quot; to be used as a method, called like so:</p>

<pre>  $object-&gt;dump;
</pre>
<p>By assuming that the importing class will provide a certain interface, a method-exporting module can be used as a simple plugin:</p>

<pre>  package Number::Plugin::Upto;
  use Sub::Exporter -setup =&gt; {
    into    =&gt; 'Number',
    exports =&gt; [ qw(upto) ],
    groups  =&gt; [ default =&gt; [ qw(upto) ] ],
  };
  sub upto {
    my ($self) = @_;
    return 1 .. abs($self-&gt;as_integer);
  }
</pre>
<p>The &quot;into&quot; line in the configuration says that this plugin will export, by default, into the Number package, not into the &quot;use&quot;-ing package. It can be exported anyway, though, and will work as long as the destination provides an &quot;as_integer&quot; method like the one it expects. To import it to a different destination, one can just write:</p>

<pre>  use Number::Plugin::Upto { into =&gt; 'Quantity' };
</pre> <h3>Mixing-in Complex External Behavior</h3>
<p>When exporting methods to be used as methods (see above), one very powerful option is to export methods that are generated routines that maintain an enclosed reference to the exporting module. This allows a user to import a single method which is implemented in terms of a complete, well-structured package.</p>
<p>Here is a very small example:</p>

<pre>  package Data::Analyzer;
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ analyze =&gt; \'_generate_analyzer' ],
  };
  sub _generate_analyzer {
    my ($mixin, $name, $arg, $col) = @_;
    return sub {
      my ($self) = @_;
      my $values = [ $self-&gt;values ];
      my $analyzer = $mixin-&gt;new($values);
      $analyzer-&gt;perform_analysis;
      $analyzer-&gt;aggregate_results;
      return $analyzer-&gt;summary;
    };
  }
</pre>
<p>If imported by any package providing a &quot;values&quot; method, this plugin will provide a single &quot;analyze&quot; method that acts as a simple interface to a more complex set of behaviors.</p>
<p>Even more importantly, because the $mixin value will be the invocant on which the &quot;import&quot; was actually called, one can subclass &quot;Data::Analyzer&quot; and replace only individual pieces of the complex behavior, making it easy to write complex, subclassable toolkits with simple single points of entry for external interfaces.</p> <h3>Exporting Constants</h3>
<p>While Sub::Exporter isn't in the constant-exporting business, it's easy to export constants by using one of its sister modules, Package::Generator.</p>

<pre>  package Important::Constants;
 
  use Sub::Exporter -setup =&gt; {
    collectors =&gt; [ constants =&gt; \'_set_constants' ],
  };
 
  sub _set_constants {
    my ($class, $value, $data) = @_;
 
    Package::Generator-&gt;assign_symbols(
      $data-&gt;{into},
      [
        MEANING_OF_LIFE =&gt; \42,
        ONE_TRUE_BASE   =&gt; \13,
        FACTORS         =&gt; [ 6, 9 ],
      ],
    );
    return 1;
  }
</pre>
<p>Then, someone can write:</p>

<pre>  use Important::Constants 'constants';
  
  print &quot;The factors @FACTORS produce $MEANING_OF_LIFE in $ONE_TRUE_BASE.&quot;;
</pre>
<p>(The constants must be exported via a collector, because they are effectively altering the importing class in a way other than installing subroutines.)</p> <h3>Altering the Importer's @ISA</h3>
<p>It's trivial to make a collector that changes the inheritance of an importing package:</p>

<pre>  use Sub::Exporter -setup =&gt; {
    collectors =&gt; { -base =&gt; \'_make_base' },
  };
  sub _make_base {
    my ($class, $value, $data) = @_;
    my $target = $data-&gt;{into};
    push @{&quot;$target\::ISA&quot;}, $class;
  }
</pre>
<p>Then, the user of your class can write:</p>

<pre>  use Some::Class -base;
</pre>
<p>and become a subclass. This can be quite useful in building, for example, a module that helps build plugins. We may want a few utilities imported, but we also want to inherit behavior from some base plugin class;</p>

<pre>  package Framework::Util;
  use Sub::Exporter -setup =&gt; {
    exports    =&gt; [ qw(log global_config) ],
    groups     =&gt; [ _plugin =&gt; [ qw(log global_config) ]
    collectors =&gt; { '-plugin' =&gt; \'_become_plugin' },
  };
  sub _become_plugin {
    my ($class, $value, $data) = @_;
    my $target = $data-&gt;{into};
    push @{&quot;$target\::ISA&quot;}, $class-&gt;plugin_base_class;
    push @{ $data-&gt;{import_args} }, '-_plugin';
  }
</pre>
<p>Now, you can write a plugin like this:</p>

<pre>  package Framework::Plugin::AirFreshener;
  use Framework::Util -plugin;
</pre> <h3>Eating Exporter.pm's Brain</h3>
<p>You probably shouldn't actually do this in production. It's offered more as a demonstration than a suggestion.</p>

<pre> sub exporter_upgrade {
   my ($pkg) = @_;
   my $new_pkg = &quot;$pkg\::UsingSubExporter&quot;;
   return $new_pkg if $new_pkg-&gt;isa($pkg);
   Sub::Exporter::setup_exporter({
     as      =&gt; 'import',
     into    =&gt; $new_pkg,
     exports =&gt; [ @{&quot;$pkg\::EXPORT_OK&quot;} ],
     groups  =&gt; {
       %{&quot;$pkg\::EXPORT_TAG&quot;},
       default =&gt; [ @{&quot;$pkg\::EXPORTS&quot;} ],
     },
   });
   @{&quot;$new_pkg\::ISA&quot;} = $pkg;
   return $new_pkg;
 }
</pre>
<p>This routine, given the name of an existing package configured to use Exporter.pm, returns the name of a new package with a Sub::Exporter-powered &quot;import&quot; routine. This lets you import &quot;Toolkit::exported_sub&quot; into the current package with the name &quot;foo&quot; by writing:</p>

<pre>  BEGIN {
    require Toolkit;
    exporter_upgrade('Toolkit')-&gt;import(exported_sub =&gt; { -as =&gt; 'foo' })
  }
</pre>
<p>If you're feeling particularly naughty, this routine could have been declared in the UNIVERSAL package, meaning you could write:</p>

<pre>  BEGIN {
    require Toolkit;
    Toolkit-&gt;exporter_upgrade-&gt;import(exported_sub =&gt; { -as =&gt; 'foo' })
  }
</pre>
<p>The new package will have all the same exporter configuration as the original, but will support export and group renaming, including exporting into scalar references. Further, since Sub::Exporter uses &quot;can&quot; to find the routine being exported, the new package may be subclassed and some of its exports replaced.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
