---
title: "MooseX::Params::Validate(3)"
name: "moosex-params-validate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-params-validate/"
description: "MooseX::Params::Validate – an extension of Params::Validate using Moose's types"
---

<p>MooseX::Params::Validate – an extension of Params::Validate using Moose's types</p> <h2>VERSION</h2>
<p>version 0.21</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Moose;
  use MooseX::Params::Validate;
  sub foo {
      my ( $self, %params ) = validated_hash(
          \@_,
          bar =&gt; { isa =&gt; 'Str', default =&gt; 'Moose' },
      );
      return "Hooray for $params{bar}!";
  }
  sub bar {
      my $self = shift;
      my ( $foo, $baz, $gorch ) = validated_list(
          \@_,
          foo   =&gt; { isa =&gt; 'Foo' },
          baz   =&gt; { isa =&gt; 'ArrayRef | HashRef', optional =&gt; 1 },
          gorch =&gt; { isa =&gt; 'ArrayRef[Int]', optional =&gt; 1 }
      );
      [ $foo, $baz, $gorch ];
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module fills a gap in Moose by adding method parameter validation to Moose. This is just one of many developing options, it should not be considered the &quot;official&quot; one by any means though.</p>
<p>You might also want to explore &quot;MooseX::Method::Signatures&quot; and &quot;MooseX::Declare&quot;.</p> <h2>CAVEATS</h2>
<p>It is not possible to introspect the method parameter specs; they are created as needed when the method is called and cached for subsequent calls.</p> <h2>EXPORTS</h2>
<dl> 
<dt><b>validated_hash( \@_, </b><b>%parameter_spec</b><b> )</b></dt> 
<dd>This behaves similarly to the standard Params::Validate &quot;validate&quot; function and returns the captured values in a HASH. The one exception is where if it spots an instance in the @_, then it will handle it appropriately (unlike Params::Validate which forces you to shift you $self first). <p>The values in @_ can either be a set of name-value pairs or a single hash reference.</p> <p>The %parameter_spec accepts the following options:</p> </dd>
</dl> <dl> 
<dt><i>isa</i></dt> 
<dd>The &quot;isa&quot; option can be either; class name, Moose type constraint name or an anon Moose type constraint.</dd> 
<dt><i>does</i></dt> 
<dd>The &quot;does&quot; option can be either; role name or an anon Moose type constraint.</dd> 
<dt><i>default</i></dt> 
<dd>This is the default value to be used if the value is not supplied.</dd> 
<dt><i>optional</i></dt> 
<dd>As with Params::Validate, all options are considered required unless otherwise specified. This option is passed directly to Params::Validate.</dd> 
<dt><i>coerce</i></dt> 
<dd>If this is true and the parameter has a type constraint which has coercions, then the coercion will be called for this parameter. If the type does have coercions, then this parameter is ignored.</dd> 
<dt><i>depends</i></dt> 
<dd>Another parameter that this one depends on. See the Params::Validate documentation for more details.</dd>
</dl> <p>This function is also available under its old name, &quot;validate&quot;.</p> <dl> 
<dt><b>validated_list( \@_, </b><b>%parameter_spec</b><b> )</b></dt> 
<dd>The %parameter_spec accepts the same options as above, but returns the parameters as positional values instead of a HASH. This is best explained by example:  <pre>  sub foo {
      my ( $self, $foo, $bar ) = validated_list(
          \@_,
          foo =&gt; { isa =&gt; 'Foo' },
          bar =&gt; { isa =&gt; 'Bar' },
      );
      $foo-&gt;baz($bar);
  }
    </pre> <p>We capture the order in which you defined the parameters and then return them as a list in the same order. If a param is marked optional and not included, then it will be set to &quot;undef&quot;.</p> <p>The values in @_ can either be a set of name-value pairs or a single hash reference.</p> <p>Like &quot;validated_hash&quot;, if it spots an object instance as the first parameter of @_, it will handle it appropriately, returning it as the first argument.</p> <p>This function is also available under its old name, &quot;validatep&quot;.</p> </dd> 
<dt><b>pos_validated_list( \@_, </b><b>$spec</b><b>, </b><b>$spec</b><b>, ... )</b></dt> 
<dd>This function validates a list of positional parameters. Each $spec should validate one of the parameters in the list:  <pre>  sub foo {
      my $self = shift;
      my ( $foo, $bar ) = pos_validated_list(
          \@_,
          { isa =&gt; 'Foo' },
          { isa =&gt; 'Bar' },
      );
      ...
  }
    </pre> <p>Unlike the other functions, this function <i>cannot</i> find $self in the argument list. Make sure to shift it off yourself before doing validation.</p> <p>The values in @_ must be a list of values. You cannot pass the values as an array reference, because this cannot be distinguished from passing one value which is itself an array reference.</p> <p>If a parameter is marked as optional and is not present, it will simply not be returned.</p> <p>If you want to pass in any of the cache control parameters described below, simply pass them after the list of parameter validation specs:</p>  <pre>  sub foo {
      my $self = shift;
      my ( $foo, $bar ) = pos_validated_list(
          \@_,
          { isa =&gt; 'Foo' },
          { isa =&gt; 'Bar' },
          MX_PARAMS_VALIDATE_NO_CACHE =&gt; 1,
      );
      ...
  }
    </pre> </dd>
</dl> <h2>EXCEPTION FOR FAILED VALIDATION</h2>
<p>If a type constraint check for a parameter fails, then the error is thrown as a MooseX::Params::Validate::Exception::ValidationFailedForTypeConstraint object. When stringified, this object will use the error message generated by the type constraint that failed.</p>
<p>Other errors are simply percolated up from Params::Validate as-is, and are not turned into exception objects. This may change in the future (or more likely, Params::Validate may start throwing objects of its own).</p> <h2>ALLOWING EXTRA PARAMETERS</h2>
<p>By default, any parameters not mentioned in the parameter spec cause this module to throw an error. However, you can have this module simply ignore them by setting &quot;MX_PARAMS_VALIDATE_ALLOW_EXTRA&quot; to a true value when calling a validation subroutine.</p>
<p>When calling &quot;validated_hash&quot; or &quot;pos_validated_list&quot; the extra parameters are simply returned in the hash or list as appropriate. However, when you call &quot;validated_list&quot; the extra parameters will not be returned at all. You can get them by looking at the original value of @_.</p> <h2>EXPORTS</h2>
<p>By default, this module exports the &quot;validated_hash&quot;, &quot;validated_list&quot;, and &quot;pos_validated_list&quot;.</p>
<p>If you would prefer to import the now deprecated functions &quot;validate&quot; and &quot;validatep&quot; instead, you can use the &quot;:deprecated&quot; tag to import them.</p> <h2>IMPORTANT NOTE ON CACHING</h2>
<p>When a validation subroutine is called the first time, the parameter spec is prepared and cached to avoid unnecessary regeneration. It uses the fully qualified name of the subroutine (package + subname) as the cache key. In 99.999% of the use cases for this module, that will be the right thing to do.</p>
<p>However, I have (ab)used this module occasionally to handle dynamic sets of parameters. In this special use case you can do a couple things to better control the caching behavior.</p>
<ul> <li>Passing in the &quot;MX_PARAMS_VALIDATE_NO_CACHE&quot; flag in the parameter spec this will prevent the parameter spec from being cached.  <pre>  sub foo {
      my ( $self, %params ) = validated_hash(
          \@_,
          foo                         =&gt; { isa =&gt; 'Foo' },
          MX_PARAMS_VALIDATE_NO_CACHE =&gt; 1,
      );
  }
    </pre> </li> <li>Passing in &quot;MX_PARAMS_VALIDATE_CACHE_KEY&quot; with a value to be used as the cache key will bypass the normal cache key generation.  <pre>  sub foo {
      my ( $self, %params ) = validated_hash(
          \@_,
          foo                          =&gt; { isa =&gt; 'Foo' },
          MX_PARAMS_VALIDATE_CACHE_KEY =&gt; 'foo-42',
      );
  }
    </pre> </li>
</ul> <h2>MAINTAINER</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>BUGS</h2>
<p>Please submit bugs to the CPAN RT system at http://rt.cpan.org/NoAuth/ReportBug.html?Queue=moosex-params-validate or via email at bug-moosex-params-validate@rt.cpan.org.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Hans Staugaard &lt;h.staugaard@tweakker.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2015 by Stevan Little &lt;stevan@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
