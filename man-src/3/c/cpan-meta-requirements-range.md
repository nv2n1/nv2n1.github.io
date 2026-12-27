---
title: "CPAN::Meta::Requirements::Range(3)"
name: "cpan-meta-requirements-range"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-requirements-range/"
description: "CPAN::Meta::Requirements::Range – a set of version requirements for a CPAN dist"
---

<p>CPAN::Meta::Requirements::Range – a set of version requirements for a CPAN dist</p> <h2>VERSION</h2>
<p>version 2.143</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Meta::Requirements::Range;
  my $range = CPAN::Meta::Requirements::Range-&gt;with_minimum(1);
  $range = $range-&gt;with_maximum('v2.2');
  my $stringified = $range-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>A CPAN::Meta::Requirements::Range object models a set of version constraints like those specified in the <i>META.yml</i> or <i>META.json</i> files in CPAN distributions, and as defined by CPAN::Meta::Spec; It can be built up by adding more and more constraints, and it will reduce them to the simplest representation.</p>
<p>Logically impossible constraints will be identified immediately by thrown exceptions.</p> <h2>METHODS</h2> <h3>with_string_requirement</h3>
<pre>  $req-&gt;with_string_requirement('&gt;= 1.208, &lt;= 2.206');
  $req-&gt;with_string_requirement(v1.208);
</pre>
<p>This method parses the passed in string and adds the appropriate requirement. A version can be a Perl &quot;v-string&quot;. It understands version ranges as described in the &quot;Version Ranges&quot; in CPAN::Meta::Spec. For example:</p>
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
</dl> <h3>with_range</h3>
<pre> $range-&gt;with_range($other_range)
</pre>
<p>This creates a new range object that is a merge two others.</p> <h3>with_exact_version</h3>
<pre>  $range-&gt;with_exact_version( $version );
</pre>
<p>This sets the version required to <i>exactly</i> the given version. No other version would be considered acceptable.</p>
<p>This method returns the version range object.</p> <h3>with_minimum</h3>
<pre>  $range-&gt;with_minimum( $version );
</pre>
<p>This adds a new minimum version requirement. If the new requirement is redundant to the existing specification, this has no effect.</p>
<p>Minimum requirements are inclusive. $version is required, along with any greater version number.</p>
<p>This method returns the version range object.</p> <h3>with_maximum</h3>
<pre>  $range-&gt;with_maximum( $version );
</pre>
<p>This adds a new maximum version requirement. If the new requirement is redundant to the existing specification, this has no effect.</p>
<p>Maximum requirements are inclusive. No version strictly greater than the given version is allowed.</p>
<p>This method returns the version range object.</p> <h3>with_exclusion</h3>
<pre>  $range-&gt;with_exclusion( $version );
</pre>
<p>This adds a new excluded version. For example, you might use these three method calls:</p>

<pre>  $range-&gt;with_minimum( '1.00' );
  $range-&gt;with_maximum( '1.82' );
  $range-&gt;with_exclusion( '1.75' );
</pre>
<p>Any version between 1.00 and 1.82 inclusive would be acceptable, except for 1.75.</p>
<p>This method returns the requirements object.</p> <h3>as_struct</h3>
<pre>  $range-&gt;as_struct( $module );
</pre>
<p>This returns a data structure containing the version requirements. This should not be used for version checks (see &quot;accepts_module&quot; instead).</p> <h3>as_string</h3>
<pre>  $range-&gt;as_string;
</pre>
<p>This returns a string containing the version requirements in the format described in CPAN::Meta::Spec. This should only be used for informational purposes such as error messages and should not be interpreted or used for comparison (see &quot;accepts&quot; instead).</p> <h3>accepts</h3>
<pre>  my $bool = $range-&gt;accepts($version);
</pre>
<p>Given a version, this method returns true if the version specification accepts the provided version. In other words, given:</p>

<pre>  '&gt;= 1.00, &lt; 2.00'
</pre>
<p>We will accept 1.00 and 1.75 but not 0.50 or 2.00.</p> <h3>is_simple</h3>
<p>This method returns true if and only if the range is an inclusive minimum -- that is, if their string expression is just the version number.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden and Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
