---
title: "Data::Checks(3)"
name: "data-checks"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-checks/"
description: "\"Data::Checks\" – Value constraint checking"
---

<p>&quot;Data::Checks&quot; – Value constraint checking</p> <h2>SYNOPSIS</h2>
<p>With Signature::Attribute::Checked:</p><pre><code>   use v5.26;
   use Sublike::Extended 0.29 'sub';
   use Signature::Attribute::Checked;
   use Data::Checks qw( Str );
   sub greet ( $message :Checked(Str) ) {
      say "Hello, $message";
   }
   greet( "world" );  # is fine
   greet( undef );    # throws an exception</code></pre><p>With Object::Pad::FieldAttr::Checked:</p><pre><code>   use v5.22;
   use Object::Pad;
   use Object::Pad::FieldAttr::Checked;
   use Data::Checks qw( Str );
   class Datum {
      field $name :param :reader :Checked(Str);
   }
   my $x = Datum-&gt;new( name =&gt; "something" );  # is fine
   my $y = Datum-&gt;new( name =&gt; undef );        # throws an exception</code></pre><p>With Syntax::Operator::Is on Perl v5.38 or later:</p><pre><code>   use v5.38;
   use Syntax::Operator::Is;
   use Data::Checks qw( Num Object );
   my $x = ...;
   if($x is Num) {
      say "x can be used as a number";
   }
   elsif($x is Object) {
      say "x can be used as an object";
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that implement various value constraint checking behaviours. These are the parts made visible by the &quot;use Data::Checks ...&quot; import line, in Perl code.</p>
<p>It also provides the underlying common framework XS functions to assist in writing modules that actually implement such constraint checking. These parts are not visible in Perl code, but instead made visible at the XS level by the &quot;#include &quot;DataChecks.h&quot;&quot; directive.</p>
<p>See the &quot;SYNOPSIS&quot; section above for several examples of other CPAN modules that make direct use of these constraint checks.</p> <h2>CONSTRAINTS</h2>
<p>The following constraint checks are inspired by the same-named ones in Types::Standard. They may be called fully-qualified, or imported <i>lexically</i> into the calling scope.</p>
<p><b>Note</b> to users familiar with &quot;Types::Standard&quot;: some of these functions behave slightly differently. In particular, these constraints are generally happy to accept an object reference to a class that provides a conversion overload, whereas the ones in &quot;Types::Standard&quot; often are not. Additionally functions that are parametric take their parameters in normal Perl function argument lists, not wrapped in additional array references.</p> <h3>Defined</h3>
<pre>   Defined()
</pre>
<p>Accepts any defined value, rejects only &quot;undef&quot;.</p> <h3>Object</h3>
<pre>   Object()
</pre>
<p>Accepts any blessed object reference, rejects non-references or references to unblessed data.</p> <h3>Str</h3>
<pre>   Str()
</pre>
<p>Accepts any defined non-reference value, or a reference to an object in a class that overloads stringification. Rejects undefined, unblessed references, or references to objects in classes that do not overload stringification.</p> <h3>StrEq</h3>
<pre>   StrEq($s)
   StrEq($s1, $s2, ...)
</pre>
<p><i>Since version 0.05.</i></p>
<p>Accepts any value that passes the &quot;Str&quot; check, and additionally is exactly equal to <i>any of</i> the given strings.</p> <h3>StrMatch</h3>
<pre>   StrMatch(qr/pattern/)
</pre>
<p><i>Since version 0.08.</i></p>
<p>Accepts any value that passes the &quot;Str&quot; check, and additionally matches the given regexp pattern.</p>
<p>Remember that the pattern must be supplied as a &quot;qr/.../&quot; expression, not simply &quot;m/.../&quot; or &quot;/.../&quot;.</p> <h3>Num</h3>
<pre>   Num()
</pre>
<p>Accepts any defined non-reference value that is either a plain number, or a string that could be used as one without warning, or a reference to an object in a class that overloads numification.</p>
<p>Rejects undefined, not-a-number, strings that would raise a warning if converted to a number, unblessed references, or references to objects in classes that do not overload numification.</p> <h3>NumGT</h3> <h3>NumGE</h3> <h3>NumLE</h3> <h3>NumLT</h3>
<pre>   NumGT($bound)
   NumGE($bound)
   NumLE($bound)
   NumLT($bound)
</pre>
<p><i>Since version 0.05.</i></p>
<p>Accepts any value that passes the &quot;Num&quot; check, and additionally is within the bound given. &quot;NumGT&quot; and &quot;NumLT&quot; exclude the bound value itself, &quot;NumGE&quot; and &quot;NumLE&quot; include it.</p> <h3>NumRange</h3>
<pre>   NumRange($boundge, $boundlt)
</pre>
<p><i>Since version 0.05.</i></p>
<p>Accepts any value that passes the &quot;Num&quot; check, and additionally is between the two bounds given. The lower bound is inclusive, and the upper bound is exclusive.</p>
<p>This choice is made so that a set of &quot;NumRange&quot; constraints can easily be created that cover distinct sets of numbers:</p>

<pre>   NumRange(0, 10), NumRange(10, 20), NumRange(20, 30), ...
</pre>
<p>To implement checks with both lower and upper bounds but other kinds of inclusivity, use two &quot;Num...&quot; checks combined with an All(). For example, to test between 0 and 100 inclusive at both ends:</p>

<pre>   All(NumGE(0), NumLE(100))
</pre>
<p>Combinations like this are internally implemented as efficiently as a single NumRange() constraint.</p> <h3>NumEq</h3>
<pre>   NumEq($n)
   NumEq($n1, $n2, ...)
</pre>
<p><i>Since version 0.05.</i></p>
<p>Accepts any value that passes the &quot;Num&quot; check, and additionally is exactly equal to <i>any of</i> the given numbers.</p> <h3>Isa</h3>
<pre>   Isa($classname)
</pre>
<p><i>Since version 0.04.</i></p>
<p>Accepts any blessed object reference to an instance of the given class name, or a subclass derived from it (i.e. anything accepted by the &quot;isa&quot; operator).</p> <h3>Can</h3>
<pre>   Can($methodname)
   Can($methodname1, $methodname2, ...)
</pre>
<p><i>Since version 0.11.</i></p>
<p>Accepts any blessed object reference to an instance in a class, or a class name directly, that has the all of the given method names (i.e. anything that passes a &quot;-&gt;can&quot; test on every name).</p>
<p>To accept only object references and not package names, combine this check with &quot;Object&quot; by using the &quot;All&quot; combination:</p>

<pre>   All(Object, Can($methodname, ...))
</pre> <h3>ArrayRef</h3>
<pre>   ArrayRef()
</pre>
<p><i>Since version 0.07.</i></p>
<p>Accepts any plain reference to an array, or any object reference to an instance of a class that provides an array dereference overload.</p> <h3>HashRef</h3>
<pre>   HashRef()
</pre>
<p><i>Since version 0.07.</i></p>
<p>Accepts any plain reference to a hash, or any object reference to an instance of a class that provides a hash dereference overload.</p> <h3>Callable</h3>
<pre>   Callable()
</pre>
<p><i>Since version 0.06.</i></p>
<p>Accepts any plain reference to a subroutine, or any object reference to an instance of a class that provides a subroutine dereference overload.</p> <h3>Maybe</h3>
<pre>   Maybe($C)
</pre>
<p><i>Since version 0.04.</i></p>
<p>Accepts &quot;undef&quot; in addition to anything else accepted by the given constraint.</p> <h3>Any</h3>
<pre>   Any($C1, $C2, ...)
</pre>
<p><i>Since version 0.07.</i></p>
<p>Accepts a value that is accepted by at least one of the given constraints. Rejects if none of them accept it.</p>
<p>At least one constraint is required; it is an error to try to call Any() with no arguments. If you need a constraint that accepts any value at all, see &quot;All&quot;.</p>

<pre>   $C1 | $C2 | ...
</pre>
<p><i>Since version 0.08.</i></p>
<p>This function is used to implement &quot;|&quot; operator overloading, so constraint checks can be written using this more convenient syntax.</p> <h3>All</h3>
<pre>   All($C1, $C2, ...)
   All()
</pre>
<p><i>Since version 0.07.</i></p>
<p>Accepts a value that is accepted by every one of the given constraints. Rejects if at least one of them rejects it.</p>
<p>Note that if no constraints are given, this accepts all possible values. This may be useful as an &quot;accept-all&quot; fallback case for generated code, or other situations where it is required to provide a constraint check but you do not wish to constraint allowed values.</p> <h2>CONSTRAINT METHODS</h2>
<p>While not intended to be called from regular Perl code, these constraints still act like objects with the following methods.</p> <h3>check</h3>
<pre>   $ok = $constraint-&gt;check( $value );
</pre>
<p><i>Since version 0.09.</i></p>
<p>Returns a boolean value indicating whether the constraint accepts the given value.</p> <h2>XS FUNCTIONS</h2>
<p>The following functions are provided by the <i>DataChecks.h</i> header file for use in XS modules that implement value constraint checking.</p> <h3>boot_data_checks</h3>
<pre>   void boot_data_checks(double ver);
</pre>
<p>Call this function from your &quot;BOOT&quot; section in order to initialise the module and load the rest of the support functions.</p>
<p><i>ver</i> should either be 0 or a decimal number for the module version requirement; e.g.</p>

<pre>   boot_data_checks(0.01);
</pre> <h3>make_checkdata</h3>
<pre>   struct DataChecks_Checker *make_checkdata(SV *checkspec);
</pre>
<p>Creates a &quot;struct DataChecks_Checker&quot; structure, which wraps the intent of the value constraint check. The returned value is used as the <i>checker</i> argument for the remaining functions.</p>
<p>The constraint check itself is specified by the &quot;SV&quot; given by <i>checkspec</i>, which should come directly from the user code. The constraint check may be specified in any of three ways:</p>
<ul> <li>An <b>object</b> reference in a class which has a &quot;check&quot; method. Value checks will be invoked as  <pre>   $ok = $checkerobj-&gt;check( $value );
    </pre> </li> <li>A <b>package</b> name as a plain string of a package which has a &quot;check&quot; method. Value checks will be invoked as  <pre>   $ok = $checkerpkg-&gt;check( $value );
    </pre> </li> <li>A <b>code reference</b>. Value checks will be invoked with a single argument, as  <pre>   $ok = $checkersub-&gt;( $value );
    </pre> <p><i>Since version 0.09</i> this form is now deprecated, because it does not easily support a way to query the constraint for its name or stringified form, which is useful when generating error messages.</p> </li> <li>Additionally, the constraint check functions provided by this module may be implemented using any of the above mechanisms, or may use an unspecified fourth different mechanism. Outside code should not rely on what that mechanism may be.</li>
</ul>
<p>Once constructed into a checker structure, the choice of which implementation is used is fixed, and if a method lookup is involved its result is stored directly as a CV pointer for efficiency of later invocations. In either of the first two cases, the reference count on the <i>checkspec</i> SV is increased to account for the argument value used on each invocation. In the third case, the reference SV is not retained, but the underlying CV it refers to has its reference count increased.</p> <h3>free_checkdata</h3>
<pre>   void free_checkdata(struct DataChecks_Checker *checker);
</pre>
<p>Releases any stored SVs in the checker structure, and the structure itself.</p> <h3>gen_assertmess</h3>
<pre>   void gen_assertmess(struct DataChecks_Checker *checker, SV *name, SV *constraint);
</pre>
<p>Generates and stores a message string for the assert message to be used by &quot;make_assertop&quot; and &quot;assert_value&quot;. The message will take the form</p>

<pre>   NAME requires a value satisfying CONSTRAINT
</pre>
<p>Both <i>name</i> and <i>constraint</i> SVs used as temporary strings to generate the stored message string. Neither SV is retained by the checker directly.</p> <h3>make_assertop</h3>
<pre>   OP *make_assertop(struct DataChecks_Checker *checker, OP *argop);
</pre>
<p>Shortcut to calling &quot;make_assertop_flags&quot; with <i>flags</i> set to zero.</p> <h3>make_assertop_flags</h3>
<pre>   OP *make_assertop_flags(struct DataChecks_Checker *checker, U32 flags, OP *argop);
</pre>
<p>Creates an optree fragment for a value check assertion operation.</p>
<p>Given an optree fragment in scalar context that generates an argument value (<i>argop</i>), constructs a larger optree fragment that consumes it and checks that the value is accepted by the constraint check given by <i>checker</i>. The behaviours of the returned optree fragment will depend on the <i>flags</i>.</p>
<p>If <i>flags</i> is &quot;OPf_WANT_VOID&quot; the returned optree will yield nothing.</p>
<p>If <i>flags</i> is zero, the return behaviour is not otherwise specified.</p> <h3>check_value</h3>
<pre>   bool check_value(struct DataChecks_Checker *checker, SV *value);
</pre>
<p>Checks whether a given SV is accepted by the given constraint check, returning true if so, or false if not.</p> <h3>assert_value</h3>
<pre>   void assert_value(struct DataChecks_Checker *checker, SV *value);
</pre>
<p>Checks whether a given SV is accepted by the given constraint check, throwing its assertion message if it does not.</p> <h2>TODO</h2>
<ul> <li>Unit constraints - maybe &quot;Int&quot;, some plain-only variants of &quot;Str&quot; and &quot;Num&quot;, some reference types, etc...</li> <li>Structural constraints - &quot;HashOf&quot;, &quot;ArrayOf&quot;, etc...</li> <li>Think about a convenient name for inclusive-bounded numerical constraints.</li> <li>Look into making const-folding work with the &quot;MIN .. MAX&quot; flip-flop operator</li> <li>Performance enhancements for lists of many values in &quot;StrEq&quot;, &quot;NumEq&quot;, etc</li> <li>Performance enhancement of &quot;Can&quot; by caching per package name</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
