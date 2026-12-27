---
title: "CPAN::Meta::Requirements(3)"
name: "cpan-meta-requirements"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-requirements/"
description: "CPAN::Meta::Requirements – a set of version requirements for a CPAN dist"
---

<p>CPAN::Meta::Requirements – a set of version requirements for a CPAN dist</p> <h2>VERSION</h2>
<p>version 2.143</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Meta::Requirements;
  my $build_requires = CPAN::Meta::Requirements-&gt;new;
  $build_requires-&gt;add_minimum('Library::Foo' =&gt; 1.208);
  $build_requires-&gt;add_minimum('Library::Foo' =&gt; 2.602);
  $build_requires-&gt;add_minimum('Module::Bar'  =&gt; 'v1.2.3');
  $METAyml-&gt;{build_requires} = $build_requires-&gt;as_string_hash;</code></pre><h2>DESCRIPTION</h2>
<p>A CPAN::Meta::Requirements object models a set of version constraints like those specified in the <i>META.yml</i> or <i>META.json</i> files in CPAN distributions, and as defined by CPAN::Meta::Spec. It can be built up by adding more and more constraints, and it will reduce them to the simplest representation.</p>
<p>Logically impossible constraints will be identified immediately by thrown exceptions.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $req = CPAN::Meta::Requirements-&gt;new;
</pre>
<p>This returns a new CPAN::Meta::Requirements object. It takes an optional hash reference argument. Currently, only one key is supported:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;bad_version_hook&quot; -- if provided, when a version cannot be parsed into a version object, this code reference will be called with the invalid version string as first argument, and the module name as second argument. It must return a valid version object.</dd>
</dl>
<p>All other keys are ignored.</p> <h3>add_minimum</h3>
<pre>  $req-&gt;add_minimum( $module =&gt; $version );
</pre>
<p>This adds a new minimum version requirement. If the new requirement is redundant to the existing specification, this has no effect.</p>
<p>Minimum requirements are inclusive. $version is required, along with any greater version number.</p>
<p>This method returns the requirements object.</p> <h3>add_maximum</h3>
<pre>  $req-&gt;add_maximum( $module =&gt; $version );
</pre>
<p>This adds a new maximum version requirement. If the new requirement is redundant to the existing specification, this has no effect.</p>
<p>Maximum requirements are inclusive. No version strictly greater than the given version is allowed.</p>
<p>This method returns the requirements object.</p> <h3>add_exclusion</h3>
<pre>  $req-&gt;add_exclusion( $module =&gt; $version );
</pre>
<p>This adds a new excluded version. For example, you might use these three method calls:</p>

<pre>  $req-&gt;add_minimum( $module =&gt; '1.00' );
  $req-&gt;add_maximum( $module =&gt; '1.82' );
  $req-&gt;add_exclusion( $module =&gt; '1.75' );
</pre>
<p>Any version between 1.00 and 1.82 inclusive would be acceptable, except for 1.75.</p>
<p>This method returns the requirements object.</p> <h3>exact_version</h3>
<pre>  $req-&gt;exact_version( $module =&gt; $version );
</pre>
<p>This sets the version required for the given module to <i>exactly</i> the given version. No other version would be considered acceptable.</p>
<p>This method returns the requirements object.</p> <h3>version_range_for_module</h3>
<pre>  $req-&gt;version_range_for_module( $another_req_object );
</pre> <h3>add_requirements</h3>
<pre>  $req-&gt;add_requirements( $another_req_object );
</pre>
<p>This method adds all the requirements in the given CPAN::Meta::Requirements object to the requirements object on which it was called. If there are any conflicts, an exception is thrown.</p>
<p>This method returns the requirements object.</p> <h3>accepts_module</h3>
<pre>  my $bool = $req-&gt;accepts_module($module =&gt; $version);
</pre>
<p>Given an module and version, this method returns true if the version specification for the module accepts the provided version. In other words, given:</p>

<pre>  Module =&gt; '&gt;= 1.00, &lt; 2.00'
</pre>
<p>We will accept 1.00 and 1.75 but not 0.50 or 2.00.</p>
<p>For modules that do not appear in the requirements, this method will return true.</p> <h3>clear_requirement</h3>
<pre>  $req-&gt;clear_requirement( $module );
</pre>
<p>This removes the requirement for a given module from the object.</p>
<p>This method returns the requirements object.</p> <h3>requirements_for_module</h3>
<pre>  $req-&gt;requirements_for_module( $module );
</pre>
<p>This returns a string containing the version requirements for a given module in the format described in CPAN::Meta::Spec or undef if the given module has no requirements. This should only be used for informational purposes such as error messages and should not be interpreted or used for comparison (see &quot;accepts_module&quot; instead).</p> <h3>structured_requirements_for_module</h3>
<pre>  $req-&gt;structured_requirements_for_module( $module );
</pre>
<p>This returns a data structure containing the version requirements for a given module or undef if the given module has no requirements. This should not be used for version checks (see &quot;accepts_module&quot; instead).</p>
<p>Added in version 2.134.</p> <h3>required_modules</h3>
<p>This method returns a list of all the modules for which requirements have been specified.</p> <h3>clone</h3>
<pre>  $req-&gt;clone;
</pre>
<p>This method returns a clone of the invocant. The clone and the original object can then be changed independent of one another.</p> <h3>is_simple</h3>
<p>This method returns true if and only if all requirements are inclusive minimums -- that is, if their string expression is just the version number.</p> <h3>is_finalized</h3>
<p>This method returns true if the requirements have been finalized by having the &quot;finalize&quot; method called on them.</p> <h3>finalize</h3>
<p>This method marks the requirements finalized. Subsequent attempts to change the requirements will be fatal, <i>if</i> they would result in a change. If they would not alter the requirements, they have no effect.</p>
<p>If a finalized set of requirements is cloned, the cloned requirements are not also finalized.</p> <h3>as_string_hash</h3>
<p>This returns a reference to a hash describing the requirements using the strings in the CPAN::Meta::Spec specification.</p>
<p>For example after the following program:</p>

<pre>  my $req = CPAN::Meta::Requirements-&gt;new;
  $req-&gt;add_minimum('CPAN::Meta::Requirements' =&gt; 0.102);
  $req-&gt;add_minimum('Library::Foo' =&gt; 1.208);
  $req-&gt;add_maximum('Library::Foo' =&gt; 2.602);
  $req-&gt;add_minimum('Module::Bar'  =&gt; 'v1.2.3');
  $req-&gt;add_exclusion('Module::Bar'  =&gt; 'v1.2.8');
  $req-&gt;exact_version('Xyzzy'  =&gt; '6.01');
  my $hashref = $req-&gt;as_string_hash;
</pre>
<p>$hashref would contain:</p>

<pre>  {
    'CPAN::Meta::Requirements' =&gt; '0.102',
    'Library::Foo' =&gt; '&gt;= 1.208, &lt;= 2.206',
    'Module::Bar'  =&gt; '&gt;= v1.2.3, != v1.2.8',
    'Xyzzy'        =&gt; '== 6.01',
  }
</pre> <h3>add_string_requirement</h3>
<pre>  $req-&gt;add_string_requirement('Library::Foo' =&gt; '&gt;= 1.208, &lt;= 2.206');
  $req-&gt;add_string_requirement('Library::Foo' =&gt; v1.208);
</pre>
<p>This method parses the passed in string and adds the appropriate requirement for the given module. A version can be a Perl &quot;v-string&quot;. It understands version ranges as described in the &quot;Version Ranges&quot; in CPAN::Meta::Spec. For example:</p>
<dl> 
<dt>1.3</dt> 
 
<dt>&gt;= 1.3</dt> 
 
<dt>&lt;= 1.3</dt> 
 
<dt>== 1.3</dt> 
 
<dt>!= 1.3</dt> 
 
<dt>&gt; 1.3</dt> 
 
<dt>&lt; 1.3</dt> 
 
<dt>&gt;= 1.3, != 1.5, &lt;= 2.0</dt> 
<dd>A version number without an operator is equivalent to specifying a minimum (&quot;&gt;=&quot;). Extra whitespace is allowed.</dd>
</dl> <h3>from_string_hash</h3>
<pre>  my $req = CPAN::Meta::Requirements-&gt;from_string_hash( \%hash );
  my $req = CPAN::Meta::Requirements-&gt;from_string_hash( \%hash, \%opts );
</pre>
<p>This is an alternate constructor for a CPAN::Meta::Requirements object. It takes a hash of module names and version requirement strings and returns a new CPAN::Meta::Requirements object. As with add_string_requirement, a version can be a Perl &quot;v-string&quot;. Optionally, you can supply a hash-reference of options, exactly as with the &quot;new&quot; method.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/Perl-Toolchain-Gang/CPAN-Meta-Requirements/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/Perl-Toolchain-Gang/CPAN-Meta-Requirements&gt;</p>

<pre>  git clone https://github.com/Perl-Toolchain-Gang/CPAN-Meta-Requirements.git
</pre> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Ed J &lt;mohawk2@users.noreply.github.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li> <li>Paul Howarth &lt;paul@city-fan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>robario &lt;webmaster@robario.com&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden and Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
