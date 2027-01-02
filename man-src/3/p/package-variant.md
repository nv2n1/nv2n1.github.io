---
title: "Package::Variant(3)"
name: "package-variant"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-variant/"
description: "Package::Variant – Parameterizable packages"
---

<p>Package::Variant – Parameterizable packages</p> <h2>SYNOPSIS</h2>
<p>Creation of anonymous variants:</p><pre><code>  # declaring a variable Moo role
  package My::VariableRole::ObjectAttr;
  use strictures 2;
  use Package::Variant
    # what modules to 'use'
    importing =&gt; ['Moo::Role'],
    # proxied subroutines
    subs =&gt; [ qw(has around before after with) ];
  sub make_variant {
    my ($class, $target_package, %arguments) = @_;
    # access arguments
    my $name = $arguments{name};
    # use proxied 'has' to add an attribute
    has $name =&gt; (is =&gt; 'lazy');
    # install a builder method
    install "_build_${name}" =&gt; sub {
      return $arguments{class}-&gt;new;
    };
  }
  # using the role
  package My::Class::WithObjectAttr;
  use strictures 2;
  use Moo;
  use My::VariableRole::ObjectAttr;
  with ObjectAttr(name =&gt; 'some_obj', class =&gt; 'Some::Class');
  # using our class
  my $obj = My::Class::WithObjectAttr-&gt;new;
  $obj-&gt;some_obj; # returns a Some::Class instance</code></pre><p>And the same thing, only with named variants:</p><pre><code>  # declaring a variable Moo role that can be named
  package My::VariableRole::ObjectAttrNamed;
  use strictures 2;
  use Package::Variant importing =&gt; ['Moo::Role'],
    subs =&gt; [ qw(has around before after with) ];
  use Module::Runtime 'module_notional_filename'; # only if you need protection
  # this method is run at variant creation time to determine its custom
  # package name. it can use the arguments or do something entirely else.
  sub make_variant_package_name {
    my ($class, $package, %arguments) = @_;
    $package = "Private::$package"; # you can munge the input here if you like
    # only if you *need* protection
    die "Won't clobber $package" if $INC{module_notional_filename $package};
    return $package;
  }
  # same as in the example above, except for the argument list. in this example
  # $package is the user input, and
  # $target_package is the actual package in which the variant gets installed
  sub make_variant {
    my ($class, $target_package, $package, %arguments) = @_;
    my $name = $arguments{name};
    has $name =&gt; (is =&gt; 'lazy');
    install "_build_${name}" =&gt; sub {return $arguments{class}-&gt;new};
  }
  # using the role
  package My::Class::WithObjectAttr;
  use strictures 2;
  use Moo;
  use My::VariableRole::ObjectAttrNamed;
  # create the role under a specific name
  ObjectAttrNamed "My::Role" =&gt; (name =&gt; 'some_obj', class =&gt; 'Some::Class');
  # and use it
  with "Private::My::Role";
  # using our class
  my $obj = My::Class::WithObjectAttr-&gt;new;
  $obj-&gt;some_obj; # returns a Some::Class instance</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to build a variable package that contains a package template and can use it to build variant packages at runtime.</p>
<p>Your variable package will export a subroutine which will build a variant package, combining its arguments with the template, and return the name of the new variant package.</p>
<p>The implementation does not care about what kind of packages it builds, be they simple function exporters, classes, singletons or something entirely different.</p> <h3>Declaring a variable package</h3>
<p>There are two important parts to creating a variable package. You first have to give &quot;Package::Variant&quot; some basic information about what kind of variant packages you want to provide, and how. The second part is implementing a method which builds the components of the variant packages that use the user's arguments or cannot be provided with a static import.</p>
<p><i>Setting up the environment for building variants</i></p>
<p>When you &quot;use Package::Variant&quot;, you pass along some arguments that describe how you intend to build your variants.</p>

<pre>  use Package::Variant
    importing =&gt; { $package =&gt; \@import_arguments, ... },
    subs      =&gt; [ @proxied_subroutine_names ];
</pre>
<p>The &quot;importing&quot; option needs to be a hash or array reference with package names to be &quot;use&quot;d as keys, and array references containing the import arguments as values. These packages will be imported into every new variant package, to provide static functionality of the variant packages and to set up every declarative subroutine you require to build variants package components. The next option will allow you to use these functions. See &quot;importing&quot; for more options. You can omit empty import argument lists when passing an array reference.</p>
<p>The &quot;subs&quot; option is an array reference of subroutine names that are exported by the packages specified with &quot;importing&quot;. These subroutines will be proxied from your variable package to the variant to be generated.</p>
<p>With &quot;importing&quot; initializing your package and &quot;subs&quot; declaring what subroutines you want to use to build a variant, you can now write a &quot;make_variant&quot; method building your variants.</p>
<p><i>Declaring a method to produce variants</i></p>
<p>Every time a user requests a new variant, a method named &quot;make_variant&quot; will be called with the name of the target package and the arguments from the user.</p>
<p>It can then use the proxied subroutines declared with &quot;subs&quot; to customize the variant package. An &quot;install&quot; subroutine is exported as well allowing you to dynamically install methods into the variant package. If these options aren't flexible enough, you can use the passed name of the variant package to do any other kind of customizations.</p>

<pre>  sub make_variant {
    my ($class, $target, @arguments) = @_;
    # ...
    # customization goes here
    # ...
  }
</pre>
<p>When the method is finished, the user will receive the name of the new variant package you just set up.</p> <h3>Using variable packages</h3>
<p>After your variable package is created your users can get a variant generator subroutine by simply importing your package.</p>

<pre>  use My::Variant;
  my $new_variant_package = Variant(@variant_arguments);
  # the variant package is now fully initialized and used
</pre>
<p>You can import the subroutine under a different name by specifying an &quot;as&quot; argument.</p> <h3>Dynamic creation of variant packages</h3>
<p>For regular uses, the normal import provides more than enough flexibility. However, if you want to create variants of dynamically determined packages, you can use the &quot;build_variant_of&quot; method.</p>
<p>You can use this to create variants of other packages and pass arguments on to them to allow more modular and extensible variants.</p> <h2>OPTIONS</h2>
<p>These are the options that can be passed when importing &quot;Package::Variant&quot;. They describe the environment in which the variants are created.</p>

<pre>  use Package::Variant
    importing =&gt; { $package =&gt; \@import_arguments, ... },
    subs      =&gt; [ @proxied_subroutines ];
</pre> <h3>importing</h3>
<p>This option is a hash reference mapping package names to array references containing import arguments. The packages will be imported with the given arguments by every variant before the &quot;make_variant&quot; method is asked to create the package (this is done using Import::Into).</p>
<p>If import order is important to you, you can also pass the &quot;importing&quot; arguments as a flat array reference:</p>

<pre>  use Package::Variant
    importing =&gt; [ 'PackageA', 'PackageB' ];
  # same as
  use Package::Variant
    importing =&gt; [ 'PackageA' =&gt; [], 'PackageB' =&gt; [] ];
  # or
  use Package::Variant
    importing =&gt; { 'PackageA' =&gt; [], 'PackageB' =&gt; [] };
</pre>
<p>The import method will be called even if the list of import arguments is empty or not specified,</p>
<p>If you just want to import a single package's default exports, you can also pass a string instead:</p>

<pre>  use Package::Variant importing =&gt; 'Package';
</pre> <h3>subs</h3>
<p>An array reference of strings listing the names of subroutines that should be proxied. These subroutines are expected to be installed into the new variant package by the modules imported with &quot;importing&quot;. Subroutines with the same name will be available in your variable package, and will proxy through to the newly created package when used within &quot;make_variant&quot;.</p> <h2>VARIABLE PACKAGE METHODS</h2>
<p>These are methods on the variable package you declare when you import &quot;Package::Variant&quot;.</p> <h3>make_variant</h3>
<pre>  Some::Variant::Package-&gt;make_variant( $target, @arguments );
</pre>
<p><b>You need to provide this method.</b> This method will be called for every new variant of your package. This method should use the subroutines declared in &quot;subs&quot; to customize the new variant package.</p>
<p>This is a class method receiving the $target package and the @arguments defining the requested variant.</p> <h3>make_variant_package_name</h3>
<pre>  Some::Variant::Package-&gt;make_variant_package_name( @arguments );
</pre>
<p><b>You may optionally provide this method.</b> If present, this method will be used to determine the package name for a particular variant being constructed.</p>
<p>If you do not implement it, a unique package name something like</p>

<pre>  Some::Variant::Package::_Variant_A003
</pre>
<p>will be created for you.</p> <h3>import</h3>
<pre>  use Some::Variant::Package;
  my $variant_package = Package( @arguments );
</pre>
<p>This method is provided for you. It will allow a user to &quot;use&quot; your package and receive a subroutine taking @arguments defining the variant and returning the name of the newly created variant package.</p>
<p>The following options can be specified when importing:</p>
<dl> 
<dt>•</dt> 
<dd><b>as</b>  <pre>  use Some::Variant::Package as =&gt; 'Foo';
  my $variant_package = Foo(@arguments);
    </pre> <p>Exports the generator subroutine under a different name than the default.</p> </dd>
</dl> <h3>build_variant</h3>
<pre>  use Some::Variant::Package ();
  my $variant_package = Some::Variant::Package-&gt;build_variant( @arguments );
</pre>
<p>This method is provided for you. It will generate a variant package and return its name, just like the generator sub provided by &quot;import&quot;. This allows you to avoid importing anything into the consuming package.</p> <h2>&quot;Package::Variant&quot; METHODS</h2>
<p>These methods are available on &quot;Package::Variant&quot; itself.</p> <h3>build_variant_of</h3>
<pre>  my $variant_package = Package::Variant
    -&gt;build_variant_of($variable_package, @arguments);
</pre>
<p>This is the dynamic method of creating new variants. It takes the $variable_package, which is a pre-declared variable package, and a set of @arguments passed to the package to generate a new $variant_package, which will be returned.</p> <h3>import</h3>
<pre>  use Package::Variant @options;
</pre>
<p>Sets up the environment in which you declare the variants of your packages. See &quot;OPTIONS&quot; for details on the available options and &quot;EXPORTS&quot; for a list of exported subroutines.</p> <h2>EXPORTS</h2>
<p>Additionally to the proxies for subroutines provided in &quot;subs&quot;, the following exports will be available in your variable package:</p> <h3>install</h3>
<pre>  install($method_name, $code_reference);
</pre>
<p>Installs a method with the given $method_name into the newly created variant package. The $code_reference will be used as the body for the method, and if Sub::Name is available the coderef will be named. If you want to name it something else, then use:</p>

<pre>  install($method_name, $name_to_use, $code_reference);
</pre> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>phaylon - Robert Sedlacek (cpan:PHAYLON) &lt;r.sedlacek@shadowcat.co.uk&gt;</p>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2012 the &quot;Package::Variant&quot; &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
