---
title: "Scalar::Type(3)"
name: "scalar-type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scalar-type/"
description: "Scalar::Type – figure out what type a scalar is"
---

<p>Scalar::Type – figure out what type a scalar is</p> <h2>SYNOPSIS</h2>
<pre><code>  use Scalar::Type qw(is_number);
  if(is_number(2)) {
      # yep, 2 is a number
      # it is_integer too
  }
  if(is_number("2")) {
      # no, "2" is a string
  }</code></pre><h2>OVERVIEW</h2>
<p>Perl scalars can be either strings or numbers, and normally you don't really care which is which as it will do all the necessary type conversions automagically. This means that you can perform numeric operations on strings and provided that they <b>look like</b> a number you'll get a sensible result:</p>

<pre>    my $string = &quot;4&quot;;
    my $number = 1;
    my $result = $string + $number; # 5
</pre>
<p>But in some rare cases, generally when you are serialising data, the difference matters. This package provides some useful functions to help you figure out what's what. The following functions are available. None of them are exported by default. If you want all that are available, export ':all':</p>

<pre>    use Scalar::Type qw(:all);
</pre>
<p>and if you just want the 'is_*' functions you can get them all in one go:</p>

<pre>    use Scalar::Type qw(is_*);
</pre>
<p>For Reasons, &quot;:is_*&quot; is equivalent.</p> <h2>FUNCTIONS</h2>
<p>All of these functions require an argument. It is a fatal error to call them without.</p> <h3>type</h3>
<p>Returns the type of its argument.</p>
<p>If the argument is a reference then it returns either blessed($argument) (if it's an object), or &quot;'REF_TO_'.ref($argument)&quot;.</p>
<p>If the argument is &quot;undef&quot; then it returns 'UNDEF'.</p>
<p>If you are using perl 5.35.7 or later and the argument is the result of a comparison then it returns 'BOOL'.</p>
<p>Otherwise it looks for the IOK or NOK flags on the underlying SV (see &quot;GORY DETAILS&quot; for the exact mechanics) and returns &quot;INTEGER&quot; or &quot;NUMBER&quot; as appropriate. Finally, if neither of those are set it returns &quot;SCALAR&quot;.</p> <h3>bool_supported</h3>
<p>Returns true if the 'BOOL' type is supported on this perl (ie if your perl version is 5.35.7 or later) and false otherwise.</p> <h3>sizeof</h3>
<p>Returns the size, in bytes, of the underlying storage for numeric types, and <b>die()</b>s for any other type.</p> <h3>is_integer</h3>
<p>Returns true if its argument is an integer. Note that &quot;1&quot; is not an integer, it is a string. 1 is an integer. 1.1 is obviously not an integer. 1.0 is also not an integer, as it makes a different statement about precision - 1 is *exactly* one, but 1.0 is only one to two significant figures.</p>
<p>All integers are of course also numbers.</p> <h3>is_number</h3>
<p>Returns true if its argument is a number. &quot;1&quot; is not a number, it is a string. 1 is a number. 1.0 and 1.1 are numbers too.</p> <h3>is_bool</h3>
<p>This is not available on perl versions earlier than 5.35.7. It is a fatal error to call this or try to import it on older perls.</p>
<p>Returns true if its argument is a Boolean - ie, the result of a comparison.</p> <h2>GORY DETAILS</h2> <h3>PERL VARIABLE INTERNALS</h3>
<p>As far as Perl code is concerned scalars will present themselves as integers, floats or strings on demand. Internally scalars are stored in a C structure, called an SV (scalar value), which contains several slots. The important ones for our purposes are:</p>
<dl> 
<dt>IV</dt> 
<dd>an integer value</dd> 
<dt>UV</dt> 
<dd>an unsigned integer value, only used for ints &gt; MAXINT / 2.</dd> 
<dt>NV</dt> 
<dd>a numeric value (ie a float)</dd> 
<dt>PV</dt> 
<dd>a pointer value (ie a string)</dd>
</dl>
<p>When a value is created one of those slots will be filled. As various operations are done on a value the slot's contents may change, and other slots may be filled.</p>
<p>For example:</p>

<pre>    my $foo = &quot;4&quot;;        # fill $foo's PV slot, as &quot;4&quot; is a string
    my $bar = $foo + 1;   # fill $bar's IV slot, as 4 + 1 is an int,
                          # and fill $foo's IV slot, as we had to figure
                          # out the numeric value of the string
    $foo = &quot;lemon&quot;;       # fill $foo's PV slot, as &quot;lemon&quot; is a string
</pre>
<p>That last operation immediately shows a problem. $foo's IV slot was filled with the integer value 4, but the assignment of the string &quot;lemon&quot; only filled the PV slot. So what's in the IV slot? There's a handy tool for that, Devel::Peek, which is distributed with perl. Here's part of Devel::Peek's output:</p>

<pre>    $ perl -MDevel::Peek -E 'my $foo = 4; $foo = &quot;lemon&quot;; Dump($foo);'
      IV = 4
      PV = 0x7fe6e6c04c90 &quot;lemon&quot;\0
</pre>
<p>So how, then, does perl know that even thought there's a value in the IV slot it shouldn't be used? Because once you've assigned &quot;lemon&quot; to the variable you can't get that 4 to show itself ever again, at least not from pure perl code.</p>
<p>The SV also has a flags field, which I missed out above. (I've also missed out some of the flags here, I'm only showing you the relevant ones):</p>

<pre>    $ perl -MDevel::Peek -E 'my $foo = 4; $foo = &quot;lemon&quot;; Dump($foo);'
      FLAGS = (POK)
      IV = 4
      PV = 0x7fe6e6c04c90 &quot;lemon&quot;\0
</pre>
<p>The &quot;POK&quot; flag means, as you might have guessed, that the &quot;PV&quot; slot has valid contents - in case you're wondering, the &quot;PV&quot; slot there contains a pointer to the memory address 0x7fe6e6c04c90, at which can be found the word &quot;lemon&quot;.</p>
<p>It's possible to have multiple flags set. That's the case in the second line of code in the example. In that example a variable contains the string &quot;4&quot;, so the &quot;PV&quot; slot is filled and the &quot;POK&quot; flag is set. We then take the value of that variable, add 1, and assign the result to another variable. Obviously adding 1 to a string is meaningless, so the string has to first be converted to a number. That fills the &quot;IV&quot; slot:</p>

<pre>    $ perl -MDevel::Peek -E 'my $foo = &quot;4&quot;; my $bar = $foo + 1; Dump($foo);'
      FLAGS = (IOK,POK)
      IV = 4
      PV = 0x7fd6e7d05210 &quot;4&quot;\0
</pre>
<p>Notice that there are now two flags. &quot;IOK&quot; means that the &quot;IV&quot; slot's contents are valid, and &quot;POK&quot; that the &quot;PV&quot; slot's contents are valid. Why do we need both slots in this case? Because a non-numeric string such as &quot;lemon&quot; is treated as the integer 0 if you perform numeric operations on it.</p>
<p>All that I have said above about &quot;IV&quot;s also applies to &quot;NV&quot;s, and you will sometimes come across a variable with both the &quot;IV&quot; and &quot;NV&quot; slots filled, or even all three:</p>

<pre>    $ perl -MDevel::Peek -E 'my $foo = 1e2; my $bar = $foo + 0; $bar = $foo . &quot;&quot;; Dump($foo)'
      FLAGS = (IOK,NOK,POK)
      IV = 100
      NV = 100
      PV = 0x7f9ee9d12790 &quot;100&quot;\0
</pre>
<p>Finally, it's possible to have multiple flags set even though the slots contain what looks (to a human) like different values:</p>

<pre>    $ perl -MDevel::Peek -E 'my $foo = &quot;007&quot;; $foo + 0; Dump($foo)'
      FLAGS = (IOK,POK)
      IV = 7
      PV = 0x7fcf425046c0 &quot;007&quot;\0
</pre>
<p>That code initialises the variable to the string &quot;007&quot;, then uses it in a numeric operation. That causes the string to be numified, the &quot;IV&quot; slot to be filled, and the &quot;IOK&quot; flag set. It should, of course, be clear to any fan of classic literature that &quot;007&quot; and 7 are very different things. &quot;007&quot; is not an integer.</p>
<p><i>Booleans</i></p>
<p>In perl 5.35.7 and later, Boolean values - ie the results of comparisons - have some extra magic. As well as their value, which is either 1 (true, an integer) or '' (false, an empty string), they have a flag to indicate their Booleanness. This is exposed via the &quot;builtin::is_bool&quot; perl function so we don't need to do XS voodoo to interrogate it.</p> <h3>WHAT Scalar::Type DOES (at least in version 1.0.0)</h3>
<p>NB that this section documents an internal function that is not intended for public use. The interface of &quot;_scalar_type&quot; should be considered to be unstable, not fit for human consumption, and subject to change without notice. This documentation is correct as of version 1.0.0 but may not be updated for future versions - its purpose is pedagogical only.</p>
<p>The &quot;is_*&quot; functions are just wrappers around the &quot;type&quot; function. That in turn delegates most of the work to a few lines of C code which grovel around looking at the contents of the individual slots and flags. That function isn't exported, but if you really want to call it directly it's called &quot;_scalar_type&quot; and will return one of three strings, &quot;INTEGER&quot;, &quot;NUMBER&quot;, or &quot;SCALAR&quot;. It will return &quot;SCALAR&quot; even for a reference or undef, which is why I said that the &quot;type&quot; function only *mostly* wraps around it :-)</p>
<p>The first thing that &quot;_scalar_type&quot; does is look at the &quot;IOK&quot; flag. If it's set, and the &quot;POK&quot; flag is not set, then it returns &quot;INTEGER&quot;. If &quot;IOK&quot; and &quot;POK&quot; are set it stringifies the contents of the &quot;IV&quot; slot, compares to the contents of the &quot;PV&quot; slot, and returns &quot;INTEGER&quot; if they are the same, or &quot;SCALAR&quot; otherwise.</p>
<p>The reason for jumping through those hoops is so that we can correctly divine the type of &quot;007&quot; in the last example above.</p>
<p>If &quot;IOK&quot; isn't set we then look at &quot;NOK&quot;. That follows exactly the same logic, looking also at &quot;POK&quot;, and returning either &quot;NUMBER&quot; or &quot;SCALAR&quot;, being careful about strings like &quot;007.5&quot;.</p>
<p>If neither &quot;IOK&quot; nor &quot;NOK&quot; is set then we return &quot;SCALAR&quot;.</p>
<p>And what about &quot;UV&quot;s? They are treated exactly the same as &quot;IV&quot;s, and a variable with a valid &quot;UV&quot; slot will have the <b>&quot;IOK&quot;</b><b></b> flag set. It will also have the &quot;IsUV&quot; flag set, which we use to determine how to stringify the number.</p> <h2>SEE ALSO</h2>
<p>Test2::Tools::Type, which is bundled with this module.</p>
<p>Scalar::Util in particular its &quot;blessed&quot; function.</p>
<p>builtin if you have perl 5.35.7 or later.</p> <h2>BUGS</h2>
<p>If you find any bugs please report them on Github, preferably with a test case.</p>
<p>Integers that are specifed using exponential notation, such as if you say 1e2 instead of 100, are *not* internally treated as integers. The perl parser is lazy and only bothers to convert them into an integer after you perform int-ish operations on them, such as adding 0. Likewise if you add 0 to the thoroughly non-numeric &quot;100&quot; perl will convert it to an integer. These edge cases are partly why you almost certainly don't care about what this module does. If they irk you, complain to p5p.</p> <h2>FEEDBACK</h2>
<p>I welcome feedback about my code, especially constructive criticism.</p> <h2>AUTHOR, COPYRIGHT and LICENCE</h2>
<p>Copyright 2024 David Cantrell &lt;<i>david@cantrell.org.uk</i>&gt;</p>
<p>This software is free-as-in-speech software, and may be used, distributed, and modified under the terms of either the GNU General Public Licence version 2 or the Artistic Licence. It's up to you which one you use. The full text of the licences can be found in the files GPL2.txt and ARTISTIC.txt, respectively.</p> <h2>CONSPIRACY</h2>
<p>This module is also free-as-in-mason software.</p>
