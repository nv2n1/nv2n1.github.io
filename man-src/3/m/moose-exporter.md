---
title: "Moose::Exporter(3)"
name: "moose-exporter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-exporter/"
description: "Moose::Exporter – make an import() and unimport() just like Moose.pm"
---

<p>Moose::Exporter – make an import() and unimport() just like Moose.pm</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Moose;
  use Moose ();
  use Moose::Exporter;
  use Some::Random ();
  Moose::Exporter-&gt;setup_import_methods(
      with_meta =&gt; [ 'has_rw', 'sugar2' ],
      as_is     =&gt; [ 'sugar3', \&amp;Some::Random::thing, 'Some::Random::other_thing' ],
      also      =&gt; 'Moose',
  );
  sub has_rw {
      my ( $meta, $name, %options ) = @_;
      $meta-&gt;add_attribute(
          $name,
          is =&gt; 'rw',
          %options,
      );
  }
  # then later ...
  package MyApp::User;
  use MyApp::Moose;
  has 'name' =&gt; ( is =&gt; 'ro' );
  has_rw 'size';
  thing;
  other_thing;
  no MyApp::Moose;</code></pre><h2>DESCRIPTION</h2>
<p>This module encapsulates the exporting of sugar functions in a &quot;Moose.pm&quot;-like manner. It does this by building custom &quot;import&quot; and &quot;unimport&quot; methods for your module, based on a spec you provide.</p>
<p>It also lets you &quot;stack&quot; Moose-alike modules so you can export Moose's sugar as well as your own, along with sugar from any random &quot;MooseX&quot; module, as long as they all use &quot;Moose::Exporter&quot;. This feature exists to let you bundle a set of MooseX modules into a policy module that developers can use directly instead of using Moose itself.</p>
<p>To simplify writing exporter modules, &quot;Moose::Exporter&quot; also imports &quot;strict&quot; and &quot;warnings&quot; into your exporter module, as well as into modules that use it.</p> <h2>METHODS</h2>
<p>This module provides two public methods:</p> <h3>Moose::Exporter-&gt;setup_import_methods(...)</h3>
<p>When you call this method, &quot;Moose::Exporter&quot; builds custom &quot;import&quot; and &quot;unimport&quot; methods for your module. The &quot;import&quot; method will export the functions you specify, and can also re-export functions exported by some other module (like &quot;Moose.pm&quot;). If you pass any parameters for Moose::Util::MetaRole, the &quot;import&quot; method will also call Moose::Util::MetaRole::apply_metaroles and Moose::Util::MetaRole::apply_base_class_roles as needed, after making sure the metaclass is initialized.</p>
<p>The &quot;unimport&quot; method cleans the caller's namespace of all the exported functions. This includes any functions you re-export from other packages. However, if the consumer of your package also imports those functions from the original package, they will <i>not</i> be cleaned.</p>
<p>Note that if any of these methods already exist, they will not be overridden, you will have to use &quot;build_import_methods&quot; to get the coderef that would be installed.</p>
<p>This method accepts the following parameters:</p>
<ul> <li>with_meta =&gt; [ ... ] <p>This list of function <i>names only</i> will be wrapped and then exported. The wrapper will pass the metaclass object for the caller as its first argument.</p> <p>Many sugar functions will need to use this metaclass object to do something to the calling package.</p> </li> <li>as_is =&gt; [ ... ] <p>This list of function names or sub references will be exported as-is. You can identify a subroutine by reference, which is handy to re-export some other module's functions directly by reference (&quot;\&amp;Some::Package::function&quot;).</p> <p>If you do export some other package's function, this function will never be removed by the &quot;unimport&quot; method. The reason for this is we cannot know if the caller <i>also</i> explicitly imported the sub themselves, and therefore wants to keep it.</p> </li> <li>trait_aliases =&gt; [ ... ] <p>This is a list of package names which should have shortened aliases exported, similar to the functionality of aliased. Each element in the list can be either a package name, in which case the export will be named as the last namespace component of the package, or an arrayref, whose first element is the package to alias to, and second element is the alias to export.</p> </li> <li>also =&gt; $name or \@names <p>This is a list of modules which contain functions that the caller wants to export. These modules must also use &quot;Moose::Exporter&quot;. The most common use case will be to export the functions from &quot;Moose.pm&quot;. Functions specified by &quot;with_meta&quot; or &quot;as_is&quot; take precedence over functions exported by modules specified by &quot;also&quot;, so that a module can selectively override functions exported by another module.</p> <p>&quot;Moose::Exporter&quot; also makes sure all these functions get removed when &quot;unimport&quot; is called.</p> </li> <li>meta_lookup =&gt; sub { ... } <p>This is a function which will be called to provide the metaclass to be operated upon by the exporter. This is an advanced feature intended for use by package generator modules in the vein of MooseX::Role::Parameterized in order to simplify reusing sugar from other modules that use &quot;Moose::Exporter&quot;. This function is used, for example, to select the metaclass to bind to functions that are exported using the &quot;with_meta&quot; option.</p> <p>This function will receive one parameter: the class name into which the sugar is being exported. The default implementation is:</p>  <pre>    sub { Class::MOP::class_of(shift) }
    </pre> <p>Accordingly, this function is expected to return a metaclass.</p> </li>
</ul>
<p>You can also provide parameters for Moose::Util::MetaRole::apply_metaroles and Moose::Util::MetaRole::apply_base_class_roles. Specifically, valid parameters are &quot;class_metaroles&quot;, &quot;role_metaroles&quot;, and &quot;base_class_roles&quot;.</p> <h3>Moose::Exporter-&gt;build_import_methods(...)</h3>
<p>Returns three code refs, one for &quot;import&quot;, one for &quot;unimport&quot; and one for &quot;init_meta&quot;.</p>
<p>Accepts the additional &quot;install&quot; option, which accepts an arrayref of method names to install into your exporting package. The valid options are &quot;import&quot; and &quot;unimport&quot;. Calling &quot;setup_import_methods&quot; is equivalent to calling &quot;build_import_methods&quot; with &quot;install =&gt; [qw(import unimport)]&quot; except that it doesn't also return the methods.</p>
<p>The &quot;import&quot; method is built using Sub::Exporter. This means that it can take a hashref of the form &quot;{ into =&gt; $package }&quot; to specify the package it operates on.</p>
<p>Used by &quot;setup_import_methods&quot;.</p> <h2>IMPORTING AND init_meta</h2>
<p>If you want to set an alternative base object class or metaclass class, see above for details on how this module can call Moose::Util::MetaRole for you.</p>
<p>If you want to do something that is not supported by this module, simply define an &quot;init_meta&quot; method in your class. The &quot;import&quot; method that &quot;Moose::Exporter&quot; generates for you will call this method (if it exists). It will always pass the caller to this method via the &quot;for_class&quot; parameter.</p>
<p>Most of the time, your &quot;init_meta&quot; method will probably just call &quot;Moose-&gt;init_meta&quot; to do the real work:</p>

<pre>  sub init_meta {
      shift; # our class name
      return Moose-&gt;init_meta( @_, metaclass =&gt; 'My::Metaclass' );
  }
</pre> <h2>METACLASS TRAITS</h2>
<p>The &quot;import&quot; method generated by &quot;Moose::Exporter&quot; will allow the user of your module to specify metaclass traits in a &quot;-traits&quot; parameter passed as part of the import:</p>

<pre>  use Moose -traits =&gt; 'My::Meta::Trait';
  use Moose -traits =&gt; [ 'My::Meta::Trait', 'My::Other::Trait' ];
</pre>
<p>These traits will be applied to the caller's metaclass instance. Providing traits for an exporting class that does not create a metaclass for the caller is an error.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
