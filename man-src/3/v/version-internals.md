---
title: "version::Internals(3)"
name: "version-internals"
section: "3"
letter: "v"
url: "/docs/linux/man/3-version-internals/"
description: "version::Internals – Perl extension for Version Objects"
---

<p>version::Internals – Perl extension for Version Objects</p> <h2>DESCRIPTION</h2>
<p>Overloaded version objects for all modern versions of Perl. This documents the internal data representation and underlying code for version.pm. See <i>version.pod</i> for daily usage. This document is only useful for users interested in the gory details.</p> <h2>WHAT IS A VERSION?</h2>
<p>For the purposes of this module, a version &quot;number&quot; is a sequence of positive integer values separated by one or more decimal points and optionally a single underscore. This corresponds to what Perl itself uses for a version, as well as extending the &quot;version as number&quot; that is discussed in the various editions of the Camel book.</p>
<p>There are actually two distinct kinds of version objects:</p>
<dl> 
<dt>Decimal versions</dt> 
<dd>Any version which &quot;looks like a number&quot;, see &quot;Decimal Versions&quot;. This also includes versions with a single decimal point and a single embedded underscore, see &quot;Alpha Versions&quot;, even though these must be quoted to preserve the underscore formatting.</dd> 
<dt>Dotted-Decimal versions</dt> 
<dd>Also referred to as &quot;Dotted-Integer&quot;, these contains more than one decimal point and may have an optional embedded underscore, see Dotted-Decimal Versions. This is what is commonly used in most open source software as the &quot;external&quot; version (the one used as part of the tag or tarfile name). A leading 'v' character is now required and will warn if it missing.</dd>
</dl>
<p>Both of these methods will produce similar version objects, in that the default stringification will yield the version &quot;Normal Form&quot; only if required:</p>

<pre>  $v  = version-&gt;new(1.002);     # 1.002, but compares like 1.2.0
  $v  = version-&gt;new(1.002003);  # 1.002003
  $v2 = version-&gt;new(&quot;v1.2.3&quot;);  # v1.2.3
</pre>
<p>In specific, version numbers initialized as &quot;Decimal Versions&quot; will stringify as they were originally created (i.e. the same string that was passed to new(). Version numbers initialized as &quot;Dotted-Decimal Versions&quot; will be stringified as &quot;Normal Form&quot;.</p> <h3>Decimal Versions</h3>
<p>These correspond to historical versions of Perl itself prior to 5.6.0, as well as all other modules which follow the Camel rules for the $VERSION scalar. A Decimal version is initialized with what looks like a floating point number. Leading zeros <b>are</b> significant and trailing zeros are implied so that a minimum of three places is maintained between subversions. What this means is that any subversion (digits to the right of the decimal place) that contains less than three digits will have trailing zeros added to make up the difference, but only for purposes of comparison with other version objects. For example:</p>

<pre>                                   # Prints     Equivalent to
  $v = version-&gt;new(      1.2);    # 1.2        v1.200.0
  $v = version-&gt;new(     1.02);    # 1.02       v1.20.0
  $v = version-&gt;new(    1.002);    # 1.002      v1.2.0
  $v = version-&gt;new(   1.0023);    # 1.0023     v1.2.300
  $v = version-&gt;new(  1.00203);    # 1.00203    v1.2.30
  $v = version-&gt;new( 1.002003);    # 1.002003   v1.2.3
</pre>
<p>All of the preceding examples are true whether or not the input value is quoted. The important feature is that the input value contains only a single decimal. See also &quot;Alpha Versions&quot;.</p>
<p>IMPORTANT NOTE: As shown above, if your Decimal version contains more than 3 significant digits after the decimal place, it will be split on each multiple of 3, so 1.0003 is equivalent to v1.0.300, due to the need to remain compatible with Perl's own 5.005_03 == 5.5.30 interpretation. Any trailing zeros are ignored for mathematical comparison purposes.</p> <h3>Dotted-Decimal Versions</h3>
<p>These are the newest form of versions, and correspond to Perl's own version style beginning with 5.6.0. Starting with Perl 5.10.0, and most likely Perl 6, this is likely to be the preferred form. This method normally requires that the input parameter be quoted, although Perl's after 5.8.1 can use v-strings as a special form of quoting, but this is highly discouraged.</p>
<p>Unlike &quot;Decimal Versions&quot;, Dotted-Decimal Versions have more than a single decimal point, e.g.:</p>

<pre>                                   # Prints
  $v = version-&gt;new( &quot;v1.200&quot;);    # v1.200.0
  $v = version-&gt;new(&quot;v1.20.0&quot;);    # v1.20.0
  $v = qv(&quot;v1.2.3&quot;);               # v1.2.3
  $v = qv(&quot;1.2.3&quot;);                # v1.2.3
  $v = qv(&quot;1.20&quot;);                 # v1.20.0
</pre>
<p>In general, Dotted-Decimal Versions permit the greatest amount of freedom to specify a version, whereas Decimal Versions enforce a certain uniformity.</p>
<p>Just like &quot;Decimal Versions&quot;, Dotted-Decimal Versions can be used as &quot;Alpha Versions&quot;.</p> <h3>Alpha Versions</h3>
<p>For module authors using CPAN, the convention has been to note unstable releases with an underscore in the version string. (See CPAN.) version.pm follows this convention and alpha releases will test as being newer than the more recent stable release, and less than the next stable release. Only the last element may be separated by an underscore:</p>

<pre>  # Declaring
  use version 0.77; our $VERSION = version-&gt;declare(&quot;v1.2_3&quot;);
  # Parsing
  $v1 = version-&gt;parse(&quot;v1.2_3&quot;);
  $v1 = version-&gt;parse(&quot;1.002_003&quot;);
</pre>
<p>Note that you <b>must</b> quote the version when writing an alpha Decimal version. The stringified form of Decimal versions will always be the same string that was used to initialize the version object.</p> <h3>Regular Expressions for Version Parsing</h3>
<p>A formalized definition of the legal forms for version strings is included in the &quot;version::regex&quot; class. Primitives are included for common elements, although they are scoped to the file so they are useful for reference purposes only. There are two publicly accessible scalars that can be used in other code (not exported):</p>
<dl> 
<dt>$version::LAX</dt> 
<dd>This regexp covers all of the legal forms allowed under the current version string parser. This is not to say that all of these forms are recommended, and some of them can only be used when quoted. <p>For dotted decimals:</p>  <pre>    v1.2
    1.2345.6
    v1.23_4
    </pre> <p>The leading 'v' is optional if two or more decimals appear. If only a single decimal is included, then the leading 'v' is required to trigger the dotted-decimal parsing. A leading zero is permitted, though not recommended except when quoted, because of the risk that Perl will treat the number as octal. A trailing underscore plus one or more digits denotes an alpha or development release (and must be quoted to be parsed properly).</p> <p>For decimal versions:</p>  <pre>    1
    1.2345
    1.2345_01
    </pre> <p>an integer portion, an optional decimal point, and optionally one or more digits to the right of the decimal are all required. A trailing underscore is permitted and a leading zero is permitted. Just like the lax dotted-decimal version, quoting the values is required for alpha/development forms to be parsed correctly.</p> </dd> 
<dt>$version::STRICT</dt> 
<dd>This regexp covers a much more limited set of formats and constitutes the best practices for initializing version objects. Whether you choose to employ decimal or dotted-decimal for is a personal preference however.</dd>
</dl> <dl> 
<dt>v1.234.5</dt> 
<dd>For dotted-decimal versions, a leading 'v' is required, with three or more sub-versions of no more than three digits. A leading 0 (zero) before the first sub-version (in the above example, '1') is also prohibited.</dd> 
<dt>2.3456</dt> 
<dd>For decimal versions, an integer portion (no leading 0), a decimal point, and one or more digits to the right of the decimal are all required.</dd>
</dl> 
<p>Both of the provided scalars are already compiled as regular expressions and do not contain either anchors or implicit groupings, so they can be included in your own regular expressions freely. For example, consider the following code:</p>

<pre>        ($pkg, $ver) =~ /
                ^[ \t]*
                use [ \t]+($PKGNAME)
                (?:[ \t]+($version::STRICT))?
                [ \t]*;
        /x;
</pre>
<p>This would match a line of the form:</p>

<pre>        use Foo::Bar::Baz v1.2.3;       # legal only in Perl 5.8.1+
</pre>
<p>where $PKGNAME is another regular expression that defines the legal forms for package names.</p> <h2>IMPLEMENTATION DETAILS</h2> <h3>Equivalence between Decimal and Dotted-Decimal Versions</h3>
<p>When Perl 5.6.0 was released, the decision was made to provide a transformation between the old-style decimal versions and new-style dotted-decimal versions:</p>

<pre>  5.6.0    == 5.006000
  5.005_04 == 5.5.40
</pre>
<p>The floating point number is taken and split first on the single decimal place, then each group of three digits to the right of the decimal makes up the next digit, and so on until the number of significant digits is exhausted, <b>plus</b> enough trailing zeros to reach the next multiple of three.</p>
<p>This was the method that version.pm adopted as well. Some examples may be helpful:</p>

<pre>                            equivalent
  decimal    zero-padded    dotted-decimal
  -------    -----------    --------------
  1.2        1.200          v1.200.0
  1.02       1.020          v1.20.0
  1.002      1.002          v1.2.0
  1.0023     1.002300       v1.2.300
  1.00203    1.002030       v1.2.30
  1.002003   1.002003       v1.2.3
</pre> <h3>Quoting Rules</h3>
<p>Because of the nature of the Perl parsing and tokenizing routines, certain initialization values <b>must</b> be quoted in order to correctly parse as the intended version, especially when using the &quot;declare&quot; or &quot;<b>qv()</b>&quot; methods. While you do not have to quote decimal numbers when creating version objects, it is always safe to quote <b>all</b> initial values when using version.pm methods, as this will ensure that what you type is what is used.</p>
<p>Additionally, if you quote your initializer, then the quoted value that goes <b>in</b> will be exactly what comes <b>out</b> when your $VERSION is printed (stringified). If you do not quote your value, Perl's normal numeric handling comes into play and you may not get back what you were expecting.</p>
<p>If you use a mathematic formula that resolves to a floating point number, you are dependent on Perl's conversion routines to yield the version you expect. You are pretty safe by dividing by a power of 10, for example, but other operations are not likely to be what you intend. For example:</p>

<pre>  $VERSION = version-&gt;new((qw$Revision: 1.4)[1]/10);
  print $VERSION;          # yields 0.14
  $V2 = version-&gt;new(100/9); # Integer overflow in decimal number
  print $V2;               # yields something like 11.111.111.100
</pre>
<p>Perl 5.8.1 and beyond are able to automatically quote v-strings but that is not possible in earlier versions of Perl. In other words:</p>

<pre>  $version = version-&gt;new(&quot;v2.5.4&quot;);  # legal in all versions of Perl
  $newvers = version-&gt;new(v2.5.4);    # legal only in Perl &gt;= 5.8.1
</pre> <h3>What about v-strings?</h3>
<p>There are two ways to enter v-strings: a bare number with two or more decimal points, or a bare number with one or more decimal points and a leading 'v' character (also bare). For example:</p>

<pre>  $vs1 = 1.2.3; # encoded as \1\2\3
  $vs2 = v1.2;  # encoded as \1\2
</pre>
<p>However, the use of bare v-strings to initialize version objects is <b>strongly</b> discouraged in all circumstances. Also, bare v-strings are not completely supported in any version of Perl prior to 5.8.1.</p>
<p>If you insist on using bare v-strings with Perl &gt; 5.6.0, be aware of the following limitations:</p>
<p>1) For Perl releases 5.6.0 through 5.8.0, the v-string code merely guesses, based on some characteristics of v-strings. You <b>must</b> use a three part version, e.g. 1.2.3 or v1.2.3 in order for this heuristic to be successful.</p>
<p>2) For Perl releases 5.8.1 and later, v-strings have changed in the Perl core to be magical, which means that the version.pm code can automatically determine whether the v-string encoding was used.</p>
<p>3) In all cases, a version created using v-strings will have a stringified form that has a leading 'v' character, for the simple reason that sometimes it is impossible to tell whether one was present initially.</p> <h3>Replacement UNIVERSAL::VERSION</h3>
<p>In addition to the version objects, this modules also replaces the core UNIVERSAL::VERSION function with one that uses version objects for its comparisons. The return from this operator is always the stringified form as a simple scalar (i.e. not an object), but the warning message generated includes either the stringified form or the normal form, depending on how it was called.</p>
<p>For example:</p>

<pre>  package Foo;
  $VERSION = 1.2;
  package Bar;
  $VERSION = &quot;v1.3.5&quot;; # works with all Perl's (since it is quoted)
  package main;
  use version;
  print $Foo::VERSION; # prints 1.2
  print $Bar::VERSION; # prints 1.003005
  eval &quot;use foo 10&quot;;
  print $@; # prints &quot;foo version 10 required...&quot;
  eval &quot;use foo 1.3.5; # work in Perl 5.6.1 or better
  print $@; # prints &quot;foo version 1.3.5 required...&quot;
  eval &quot;use bar 1.3.6&quot;;
  print $@; # prints &quot;bar version 1.3.6 required...&quot;
  eval &quot;use bar 1.004&quot;; # note Decimal version
  print $@; # prints &quot;bar version 1.004 required...&quot;
</pre>
<p>IMPORTANT NOTE: This may mean that code which searches for a specific string (to determine whether a given module is available) may need to be changed. It is always better to use the built-in comparison implicit in &quot;use&quot; or &quot;require&quot;, rather than manually poking at &quot;class-&gt;VERSION&quot; and then doing a comparison yourself.</p>
<p>The replacement UNIVERSAL::VERSION, when used as a function, like this:</p>

<pre>  print $module-&gt;VERSION;
</pre>
<p>will also exclusively return the stringified form. See &quot;Stringification&quot; for more details.</p> <h2>USAGE DETAILS</h2> <h3>Using modules that use version.pm</h3>
<p>As much as possible, the version.pm module remains compatible with all current code. However, if your module is using a module that has defined $VERSION using the version class, there are a couple of things to be aware of. For purposes of discussion, we will assume that we have the following module installed:</p>

<pre>  package Example;
  use version;  $VERSION = qv('1.2.2');
  ...module code here...
  1;
</pre>
<dl> 
<dt>Decimal versions always work</dt> 
<dd>Code of the form:  <pre>  use Example 1.002003;
    </pre> <p>will always work correctly. The &quot;use&quot; will perform an automatic $VERSION comparison using the floating point number given as the first term after the module name (e.g. above 1.002.003). In this case, the installed module is too old for the requested line, so you would see an error like:</p>  <pre>  Example version 1.002003 (v1.2.3) required--this is only version 1.002002 (v1.2.2)...
    </pre> </dd> 
<dt>Dotted-Decimal version work sometimes</dt> 
<dd>With Perl &gt;= 5.6.2, you can also use a line like this:  <pre>  use Example 1.2.3;
    </pre> <p>and it will again work (i.e. give the error message as above), even with releases of Perl which do not normally support v-strings (see &quot;What about v-strings?&quot; above). This has to do with that fact that &quot;use&quot; only checks to see if the second term <i>looks like a number</i> and passes that to the replacement UNIVERSAL::VERSION. This is not true in Perl 5.005_04, however, so you are <b>strongly encouraged</b> to always use a Decimal version in your code, even for those versions of Perl which support the Dotted-Decimal version.</p> </dd>
</dl> <h3>Object Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Like many OO interfaces, the <b>new()</b> method is used to initialize version objects. If two arguments are passed to new(), the <b>second</b> one will be used as if it were prefixed with &quot;v&quot;. This is to support historical use of the &quot;qw&quot; operator with the CVS variable $Revision, which is automatically incremented by CVS every time the file is committed to the repository. <p>In order to facilitate this feature, the following code can be employed:</p>  <pre>  $VERSION = version-&gt;new(qw$Revision: 2.7 $);
    </pre> <p>and the version object will be created as if the following code were used:</p>  <pre>  $VERSION = version-&gt;new(&quot;v2.7&quot;);
    </pre> <p>In other words, the version will be automatically parsed out of the string, and it will be quoted to preserve the meaning CVS normally carries for versions. The CVS $Revision$ increments differently from Decimal versions (i.e. 1.10 follows 1.9), so it must be handled as if it were a Dotted-Decimal Version.</p> <p>A new version object can be created as a copy of an existing version object, either as a class method:</p>  <pre>  $v1 = version-&gt;new(12.3);
  $v2 = version-&gt;new($v1);
    </pre> <p>or as an object method:</p>  <pre>  $v1 = version-&gt;new(12.3);
  $v2 = $v1-&gt;new(12.3);
    </pre> <p>and in each case, $v1 and $v2 will be identical. NOTE: if you create a new object using an existing object like this:</p>  <pre>  $v2 = $v1-&gt;new();
    </pre> <p>the new object <b>will not</b> be a clone of the existing object. In the example case, $v2 will be an empty object of the same type as $v1.</p> </dd> 
<dt><b>qv()</b></dt> 
<dd>An alternate way to create a new version object is through the exported <b>qv()</b> sub. This is not strictly like other q? operators (like qq, qw), in that the only delimiters supported are parentheses (or spaces). It is the best way to initialize a short version without triggering the floating point interpretation. For example:  <pre>  $v1 = qv(1.2);         # v1.2.0
  $v2 = qv(&quot;1.2&quot;);       # also v1.2.0
    </pre> <p>As you can see, either a bare number or a quoted string can usually be used interchangeably, except in the case of a trailing zero, which must be quoted to be converted properly. For this reason, it is strongly recommended that all initializers to <b>qv()</b> be quoted strings instead of bare numbers.</p> <p>To prevent the qv() function from being exported to the caller's namespace, either use version with a null parameter:</p>  <pre>  use version ();
    </pre> <p>or just require version, like this:</p>  <pre>  require version;
    </pre> <p>Both methods will prevent the <b>import()</b> method from firing and exporting the qv() sub.</p> </dd>
</dl>
<p>For the subsequent examples, the following three objects will be used:</p>

<pre>  $ver   = version-&gt;new(&quot;1.2.3.4&quot;); # see &quot;Quoting Rules&quot;
  $alpha = version-&gt;new(&quot;1.2.3_4&quot;); # see &quot;Alpha Versions&quot;
  $nver  = version-&gt;new(1.002);     # see &quot;Decimal Versions&quot;
</pre>
<dl> 
<dt>Normal Form</dt> 
<dd>For any version object which is initialized with multiple decimal places (either quoted or if possible v-string), or initialized using the <b>qv()</b> operator, the stringified representation is returned in a normalized or reduced form (no extraneous zeros), and with a leading 'v':  <pre>  print $ver-&gt;normal;         # prints as v1.2.3.4
  print $ver-&gt;stringify;      # ditto
  print $ver;                 # ditto
  print $nver-&gt;normal;        # prints as v1.2.0
  print $nver-&gt;stringify;     # prints as 1.002,
                              # see &quot;Stringification&quot;
    </pre> <p>In order to preserve the meaning of the processed version, the normalized representation will always contain at least three sub terms. In other words, the following is guaranteed to always be true:</p>  <pre>  my $newver = version-&gt;new($ver-&gt;stringify);
  if ($newver eq $ver ) # always true
    {...}
    </pre> </dd> 
<dt>Numification</dt> 
<dd>Although all mathematical operations on version objects are forbidden by default, it is possible to retrieve a number which corresponds to the version object through the use of the $obj-&gt;numify method. For formatting purposes, when displaying a number which corresponds a version object, all sub versions are assumed to have three decimal places. So for example:  <pre>  print $ver-&gt;numify;         # prints 1.002003004
  print $nver-&gt;numify;        # prints 1.002
    </pre> <p>Unlike the stringification operator, there is never any need to append trailing zeros to preserve the correct version value.</p> </dd> 
<dt>Stringification</dt> 
<dd>The default stringification for version objects returns exactly the same string as was used to create it, whether you used new() or qv(), with one exception. The sole exception is if the object was created using qv() and the initializer did not have two decimal places or a leading 'v' (both optional), then the stringified form will have a leading 'v' prepended, in order to support round-trip processing. <p>For example:</p>  <pre>  Initialized as          Stringifies to
  ==============          ==============
  version-&gt;new(&quot;1.2&quot;)       1.2
  version-&gt;new(&quot;v1.2&quot;)     v1.2
  qv(&quot;1.2.3&quot;)               1.2.3
  qv(&quot;v1.3.5&quot;)             v1.3.5
  qv(&quot;1.2&quot;)                v1.2   ### exceptional case
    </pre> <p>See also UNIVERSAL::VERSION, as this also returns the stringified form when used as a class method.</p> <p>IMPORTANT NOTE: There is one exceptional cases shown in the above table where the &quot;initializer&quot; is not stringwise equivalent to the stringified representation. If you use the &quot;qv&quot;() operator on a version without a leading 'v' <b>and</b> with only a single decimal place, the stringified output will have a leading 'v', to preserve the sense. See the &quot;<b>qv()</b>&quot; operator for more details.</p> <p>IMPORTANT NOTE 2: Attempting to bypass the normal stringification rules by manually applying <b>numify()</b> and <b>normal()</b> will sometimes yield surprising results:</p>  <pre>  print version-&gt;new(version-&gt;new(&quot;v1.0&quot;)-&gt;numify)-&gt;normal; # v1.0.0
    </pre> <p>The reason for this is that the <b>numify()</b> operator will turn &quot;v1.0&quot; into the equivalent string &quot;1.000000&quot;. Forcing the outer version object to <b>normal()</b> form will display the mathematically equivalent &quot;v1.0.0&quot;.</p> <p>As the example in &quot;<b>new()</b>&quot; shows, you can always create a copy of an existing version object with the same value by the very compact:</p>  <pre>  $v2 = $v1-&gt;new($v1);
    </pre> <p>and be assured that both $v1 and $v2 will be completely equivalent, down to the same internal representation as well as stringification.</p> </dd> 
<dt>Comparison operators</dt> 
<dd>Both &quot;cmp&quot; and &quot;&lt;=&gt;&quot; operators perform the same comparison between terms (upgrading to a version object automatically). Perl automatically generates all of the other comparison operators based on those two. In addition to the obvious equalities listed below, appending a single trailing 0 term does not change the value of a version for comparison purposes. In other words &quot;v1.2&quot; and &quot;1.2.0&quot; will compare as identical. <p>For example, the following relations hold:</p>  <pre>  As Number        As String           Truth Value
  -------------    ----------------    -----------
  $ver &gt;  1.0      $ver gt &quot;1.0&quot;       true
  $ver &lt;  2.5      $ver lt             true
  $ver != 1.3      $ver ne &quot;1.3&quot;       true
  $ver == 1.2      $ver eq &quot;1.2&quot;       false
  $ver == 1.2.3.4  $ver eq &quot;1.2.3.4&quot;   see discussion below
    </pre> <p>It is probably best to chose either the Decimal notation or the string notation and stick with it, to reduce confusion. Perl6 version objects <b>may</b> only support Decimal comparisons. See also &quot;Quoting Rules&quot;.</p> <p>WARNING: Comparing version with unequal numbers of decimal points (whether explicitly or implicitly initialized), may yield unexpected results at first glance. For example, the following inequalities hold:</p>  <pre>  version-&gt;new(0.96)     &gt; version-&gt;new(0.95); # 0.960.0 &gt; 0.950.0
  version-&gt;new(&quot;0.96.1&quot;) &lt; version-&gt;new(0.95); # 0.096.1 &lt; 0.950.0
    </pre> <p>For this reason, it is best to use either exclusively &quot;Decimal Versions&quot; or &quot;Dotted-Decimal Versions&quot; with multiple decimal points.</p> </dd> 
<dt>Logical Operators</dt> 
<dd>If you need to test whether a version object has been initialized, you can simply test it directly:  <pre>  $vobj = version-&gt;new($something);
  if ( $vobj )   # true only if $something was non-blank
    </pre> <p>You can also test whether a version object is an alpha version, for example to prevent the use of some feature not present in the main release:</p>  <pre>  $vobj = version-&gt;new(&quot;1.2_3&quot;); # MUST QUOTE
  ...later...
  if ( $vobj-&gt;is_alpha )       # True
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>John Peacock &lt;jpeacock@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>perl.</p>
