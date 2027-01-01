---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitMagicNumbers(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitmagicnumbers"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitmagicnumbers/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitMagicNumbers – Don't use values that don't explain themselves."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitMagicNumbers – Don't use values that don't explain themselves.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>What is a &quot;magic number&quot;? A magic number is a number that appears in code without any explanation; e.g. &quot;$bank_account_balance *= 57.492;&quot;. You look at that number and have to wonder where that number came from. Since you don't understand the significance of the number, you don't understand the code.</p>
<p>In general, numeric literals other than 0 or 1 in should not be used. Use the constant pragma or the Readonly or Const::Fast modules to give a descriptive name to the number.</p>
<p>There are, of course, exceptions to when this rule should be applied. One good example is positioning of objects in some container like shapes on a blueprint or widgets in a user interface. In these cases, the significance of a number can readily be determined by context.</p>
<p>The maximum number of violations per document for this policy defaults to 10.</p> <h3>Ways in which this module applies this rule.</h3>
<p>By default, this rule is relaxed in that 2 is permitted to allow for common things like alternation, the STDERR file handle, etc.</p>
<p>Numeric literals are allowed in &quot;use&quot; and &quot;require&quot; statements to allow for things like Perl version restrictions and Test::More plans. Declarations of $VERSION package variables are permitted. Use of &quot;Readonly&quot;, &quot;Readonly::Scalar&quot;, &quot;Readonly::Array&quot;, and &quot;Readonly::Hash&quot; from the Readonly module are obviously valid, but use of &quot;Readonly::Scalar1&quot;, &quot;Readonly::Array1&quot;, and &quot;Readonly::Hash1&quot; are specifically not supported.</p>
<p>Use of binary, exponential, hexadecimal, octal, and version numbers, even for 0 and 1, outside of &quot;use&quot;/&quot;require&quot;/&quot;Readonly&quot; statements aren't permitted (but you can change this).</p>
<p>There is a special exemption for accessing the last element of an array, i.e. $x[-1].</p>

<pre>    $x = 0;                                   # ok
    $x = 0.0;                                 # ok
    $x = 1;                                   # ok
    $x = 1.0;                                 # ok
    $x = 1.5;                                 # not ok
    $x = 0b0                                  # not ok
    $x = 0b1                                  # not ok
    $x = 0x00                                 # not ok
    $x = 0x01                                 # not ok
    $x = 000                                  # not ok
    $x = 001                                  # not ok
    $x = 0e1                                  # not ok
    $x = 1e1                                  # not ok
    $frobnication_factor = 42;                # not ok
    use constant FROBNICATION_FACTOR =&gt; 42;   # ok
    use 5.6.1;                                # ok
    use Test::More plan =&gt; 57;                # ok
    plan tests =&gt; 39;                         # ok
    our $VERSION = 0.22;                      # ok
    $x = $y[-1]                               # ok
    $x = $y[-2]                               # not ok
    foreach my $solid (1..5) {                # not ok
        ...
    }
    use Readonly;
    Readonly my $REGULAR_GEOMETRIC_SOLIDS =&gt; 5;
    foreach my $solid (1..$REGULAR_GEOMETRIC_SOLIDS) {  #ok
        ...
    }
</pre> <h2>CONFIGURATION</h2>
<p>This policy has four options: &quot;allowed_values&quot;, &quot;allowed_types&quot;, &quot;allow_to_the_right_of_a_fat_comma&quot;, and &quot;constant_creator_subroutines&quot;.</p> <h3>&quot;allowed_values&quot;</h3>
<p>The &quot;allowed_values&quot; parameter is a whitespace delimited set of permitted number <i>values</i>; this does not affect the permitted formats for numbers. The defaults are equivalent to having the following in your <i>.perlcriticrc</i>:</p>

<pre>    [ValuesAndExpressions::ProhibitMagicNumbers]
    allowed_values = 0 1 2
</pre>
<p>Note that this policy forces the values 0 and 1 into the permitted values. Thus, specifying no values,</p>

<pre>    allowed_values =
</pre>
<p>is the same as simply listing 0 and 1:</p>

<pre>    allowed_values = 0 1
</pre>
<p>The special &quot;all_integers&quot; value, not surprisingly, allows all integral values to pass, subject to the restrictions on number types.</p>
<p>Ranges can be specified as two (possibly fractional) numbers separated by two periods, optionally suffixed with an increment using the Perl 6 :by() syntax. E.g.</p>

<pre>    allowed_values = 7..10
</pre>
<p>will allow 0, 1, 7, 8, 9, and 10 as literal values. Using fractional values like so</p>

<pre>    allowed_values = -3.5..-0.5:by(0.5)
</pre>
<p>will permit -3.5, -3, -2.5, -2, -2.5, -1, -0.5, 0, and 1. Unsurprisingly, the increment defaults to 1, which means that</p>

<pre>    allowed_values = -3.5..-0.5
</pre>
<p>will make -3.5, -2.5, -2.5, -0.5, 0, and 1 valid.</p>
<p>Ranges are not lazy, i.e. you'd better have a lot of memory available if you use a range of &quot;1..1000:by(0.01)&quot;. Also remember that all of this is done using floating-point math, which means that &quot;1..10:by(0.3333)&quot; is probably not going to be very useful.</p>
<p>Specifying an upper limit that is less than the lower limit will result in no values being produced by that range. Negative increments are not permitted.</p>
<p>Multiple ranges are permitted.</p>
<p>To put this all together, the following is a valid, though not likely to be used, <i>.perlcriticrc</i> entry:</p>

<pre>    [ValuesAndExpressions::ProhibitMagicNumbers]
    allowed_values = 3.1415269 82..103 -507.4..57.8:by(0.2) all_integers
</pre> <h3>&quot;allowed_types&quot;</h3>
<p>The &quot;allowed_types&quot; parameter is a whitespace delimited set of subclasses of PPI::Token::Number.</p>
<p>Decimal integers are always allowed. By default, floating-point numbers are also allowed.</p>
<p>For example, to allow hexadecimal literals, you could configure this policy like</p>

<pre>    [ValuesAndExpressions::ProhibitMagicNumbers]
    allowed_types = Hex
</pre>
<p>but without specifying anything for &quot;allowed_values&quot;, the allowed hexadecimal literals will be 0x00, 0x01, and 0x02. Note, also, as soon as you specify a value for this parameter, you must include &quot;Float&quot; in the list to continue to be able to use floating point literals. This effect can be used to restrict literals to only decimal integers:</p>

<pre>    [ValuesAndExpressions::ProhibitMagicNumbers]
    allowed_types =
</pre>
<p>If you permit exponential notation, you automatically also allow floating point values because an exponential is a subclass of floating-point in PPI.</p> <h3>&quot;allow_to_the_right_of_a_fat_comma&quot;</h3>
<p>If this is set, you can put any number to the right of a fat comma.</p>

<pre>    my %hash =     ( a =&gt; 4512, b =&gt; 293 );         # ok
    my $hash_ref = { a =&gt; 4512, b =&gt; 293 };         # ok
    some_subroutine( a =&gt; 4512, b =&gt; 293 );         # ok
</pre>
<p>Currently, this only means <i>directly</i> to the right of the fat comma. By default, this value is <i>true</i>.</p> <h3>&quot;constant_creator_subroutines&quot;</h3>
<p>This parameter allows you to specify the names of subroutines that create constants, in addition to &quot;Readonly&quot;, &quot;Const::Fast&quot;, and friends. For example, if you use a custom &quot;Const::Fast&quot;-like module that supports a &quot;create_constant&quot; subroutine to create constants, you could add something like the following to your <i>.perlcriticrc</i>:</p>

<pre>    [ValuesAndExpressions::ProhibitMagicNumbers]
    constant_creator_subroutines = create_constant
</pre>
<p>If you have more than one name to add, separate them by whitespace.</p>
<p>The subroutine name should appear exactly as it is in your code. For example, if your code does not import the creating subroutine subroutine, you would need to configure this policy as something like</p>

<pre>    [ValuesAndExpressions::ProhibitMagicNumbers]
    constant_creator_subroutines = create_constant Constant::Create::create_constant
</pre> <h2>BUGS</h2>
<p>There is currently no way to permit version numbers in regular code, even if you include them in the &quot;allowed_types&quot;. Some may actually consider this a feature.</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
