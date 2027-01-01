---
title: "Params::Util(3)"
name: "params-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-util/"
description: "Params::Util – Simple, compact and correct param-checking functions"
---

<p>Params::Util – Simple, compact and correct param-checking functions</p> <h2>SYNOPSIS</h2>
<pre><code>  # Import some functions
  use Params::Util qw{_SCALAR _HASH _INSTANCE};
  
  # If you are lazy, or need a lot of them...
  use Params::Util ':ALL';
  
  sub foo {
      my $object  = _INSTANCE(shift, 'Foo') or return undef;
      my $image   = _SCALAR(shift)          or return undef;
      my $options = _HASH(shift)            or return undef;
      # etc...
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Params::Util&quot; provides a basic set of importable functions that makes checking parameters a hell of a lot easier</p>
<p>While they can be (and are) used in other contexts, the main point behind this module is that the functions <b>both</b> Do What You Mean, and Do The Right Thing, so they are most useful when you are getting params passed into your code from someone and/or somewhere else and you can't really trust the quality.</p>
<p>Thus, &quot;Params::Util&quot; is of most use at the edges of your API, where params and data are coming in from outside your code.</p>
<p>The functions provided by &quot;Params::Util&quot; check in the most strictly correct manner known, are documented as thoroughly as possible so their exact behaviour is clear, and heavily tested so make sure they are not fooled by weird data and Really Bad Things.</p>
<p>To use, simply load the module providing the functions you want to use as arguments (as shown in the SYNOPSIS).</p>
<p>To aid in maintainability, &quot;Params::Util&quot; will <b>never</b> export by default.</p>
<p>You must explicitly name the functions you want to export, or use the &quot;:ALL&quot; param to just have it export everything (although this is not recommended if you have any _FOO functions yourself with which future additions to &quot;Params::Util&quot; may clash)</p> <h2>FUNCTIONS</h2> <h3>_STRING $string</h3>
<p>The &quot;_STRING&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a normal non-false string of non-zero length.</p>
<p>Note that this will NOT do anything magic to deal with the special '0' false negative case, but will return it.</p>

<pre>  # '0' not considered valid data
  my $name = _STRING(shift) or die &quot;Bad name&quot;;
  
  # '0' is considered valid data
  my $string = _STRING($_[0]) ? shift : die &quot;Bad string&quot;;
</pre>
<p>Please also note that this function expects a normal string. It does not support overloading or other magic techniques to get a string.</p>
<p>Returns the string as a convenience if it is a valid string, or &quot;undef&quot; if not.</p> <h3>_IDENTIFIER $string</h3>
<p>The &quot;_IDENTIFIER&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a string that is a valid Perl identifier.</p>
<p>Returns the string as a convenience if it is a valid identifier, or &quot;undef&quot; if not.</p> <h3>_CLASS $string</h3>
<p>The &quot;_CLASS&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a string that is a valid Perl class.</p>
<p>This function only checks that the format is valid, not that the class is actually loaded. It also assumes &quot;normalized&quot; form, and does not accept class names such as &quot;::Foo&quot; or &quot;D'Oh&quot;.</p>
<p>Returns the string as a convenience if it is a valid class name, or &quot;undef&quot; if not.</p> <h3>_CLASSISA $string, $class</h3>
<p>The &quot;_CLASSISA&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a string that is a particularly class, or a subclass of it.</p>
<p>This function checks that the format is valid and calls the -&gt;isa method on the class name. It does not check that the class is actually loaded.</p>
<p>It also assumes &quot;normalized&quot; form, and does not accept class names such as &quot;::Foo&quot; or &quot;D'Oh&quot;.</p>
<p>Returns the string as a convenience if it is a valid class name, or &quot;undef&quot; if not.</p> <h3>_CLASSDOES $string, $role</h3>
<p>This routine behaves exactly like &quot;_CLASSISA&quot;, but checks with &quot;-&gt;DOES&quot; rather than &quot;-&gt;isa&quot;. This is probably only a good idea to use on Perl 5.10 or later, when UNIVERSAL::DOES has been implemented.</p> <h3>_SUBCLASS $string, $class</h3>
<p>The &quot;_SUBCLASS&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a string that is a subclass of a specified class.</p>
<p>This function checks that the format is valid and calls the -&gt;isa method on the class name. It does not check that the class is actually loaded.</p>
<p>It also assumes &quot;normalized&quot; form, and does not accept class names such as &quot;::Foo&quot; or &quot;D'Oh&quot;.</p>
<p>Returns the string as a convenience if it is a valid class name, or &quot;undef&quot; if not.</p> <h3>_NUMBER $scalar</h3>
<p>The &quot;_NUMBER&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a number. That is, it is defined and perl thinks it's a number.</p>
<p>This function is basically a Params::Util-style wrapper around the Scalar::Util &quot;looks_like_number&quot; function.</p>
<p>Returns the value as a convenience, or &quot;undef&quot; if the value is not a number.</p> <h3>_POSINT $integer</h3>
<p>The &quot;_POSINT&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a positive integer (of any length).</p>
<p>Returns the value as a convenience, or &quot;undef&quot; if the value is not a positive integer.</p>
<p>The name itself is derived from the XML schema constraint of the same name.</p> <h3>_NONNEGINT $integer</h3>
<p>The &quot;_NONNEGINT&quot; function is intended to be imported into your package, and provides a convenient way to test to see if a value is a non-negative integer (of any length). That is, a positive integer, or zero.</p>
<p>Returns the value as a convenience, or &quot;undef&quot; if the value is not a non-negative integer.</p>
<p>As with other tests that may return false values, care should be taken to test via &quot;defined&quot; in boolean validly contexts.</p>

<pre>  unless ( defined _NONNEGINT($value) ) {
     die &quot;Invalid value&quot;;
  }
</pre>
<p>The name itself is derived from the XML schema constraint of the same name.</p> <h3>_SCALAR \$scalar</h3>
<p>The &quot;_SCALAR&quot; function is intended to be imported into your package, and provides a convenient way to test for a raw and unblessed &quot;SCALAR&quot; reference, with content of non-zero length.</p>
<p>For a version that allows zero length &quot;SCALAR&quot; references, see the &quot;_SCALAR0&quot; function.</p>
<p>Returns the &quot;SCALAR&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not a &quot;SCALAR&quot; reference.</p> <h3>_SCALAR0 \$scalar</h3>
<p>The &quot;_SCALAR0&quot; function is intended to be imported into your package, and provides a convenient way to test for a raw and unblessed &quot;SCALAR0&quot; reference, allowing content of zero-length.</p>
<p>For a simpler &quot;give me some content&quot; version that requires non-zero length, &quot;_SCALAR&quot; function.</p>
<p>Returns the &quot;SCALAR&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not a &quot;SCALAR&quot; reference.</p> <h3>_ARRAY $value</h3>
<p>The &quot;_ARRAY&quot; function is intended to be imported into your package, and provides a convenient way to test for a raw and unblessed &quot;ARRAY&quot; reference containing <b>at least</b> one element of any kind.</p>
<p>For a more basic form that allows zero length ARRAY references, see the &quot;_ARRAY0&quot; function.</p>
<p>Returns the &quot;ARRAY&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not an &quot;ARRAY&quot; reference.</p> <h3>_ARRAY0 $value</h3>
<p>The &quot;_ARRAY0&quot; function is intended to be imported into your package, and provides a convenient way to test for a raw and unblessed &quot;ARRAY&quot; reference, allowing &quot;ARRAY&quot; references that contain no elements.</p>
<p>For a more basic &quot;An array of something&quot; form that also requires at least one element, see the &quot;_ARRAY&quot; function.</p>
<p>Returns the &quot;ARRAY&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not an &quot;ARRAY&quot; reference.</p> <h3>_ARRAYLIKE $value</h3>
<p>The &quot;_ARRAYLIKE&quot; function tests whether a given scalar value can respond to array dereferencing. If it can, the value is returned. If it cannot, &quot;_ARRAYLIKE&quot; returns &quot;undef&quot;.</p> <h3>_HASH $value</h3>
<p>The &quot;_HASH&quot; function is intended to be imported into your package, and provides a convenient way to test for a raw and unblessed &quot;HASH&quot; reference with at least one entry.</p>
<p>For a version of this function that allows the &quot;HASH&quot; to be empty, see the &quot;_HASH0&quot; function.</p>
<p>Returns the &quot;HASH&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not an &quot;HASH&quot; reference.</p> <h3>_HASH0 $value</h3>
<p>The &quot;_HASH0&quot; function is intended to be imported into your package, and provides a convenient way to test for a raw and unblessed &quot;HASH&quot; reference, regardless of the &quot;HASH&quot; content.</p>
<p>For a simpler &quot;A hash of something&quot; version that requires at least one element, see the &quot;_HASH&quot; function.</p>
<p>Returns the &quot;HASH&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not an &quot;HASH&quot; reference.</p> <h3>_HASHLIKE $value</h3>
<p>The &quot;_HASHLIKE&quot; function tests whether a given scalar value can respond to hash dereferencing. If it can, the value is returned. If it cannot, &quot;_HASHLIKE&quot; returns &quot;undef&quot;.</p> <h3>_CODE $value</h3>
<p>The &quot;_CODE&quot; function is intended to be imported into your package, and provides a convenient way to test for a raw and unblessed &quot;CODE&quot; reference.</p>
<p>Returns the &quot;CODE&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not an &quot;CODE&quot; reference.</p> <h3>_CODELIKE $value</h3>
<p>The &quot;_CODELIKE&quot; is the more generic version of &quot;_CODE&quot;. Unlike &quot;_CODE&quot;, which checks for an explicit &quot;CODE&quot; reference, the &quot;_CODELIKE&quot; function also includes things that act like them, such as blessed objects that overload '&amp;{}'.</p>
<p>Please note that in the case of objects overloaded with '&amp;{}', you will almost always end up also testing it in 'bool' context at some stage.</p>
<p>For example:</p>

<pre>  sub foo {
      my $code1 = _CODELIKE(shift) or die &quot;No code param provided&quot;;
      my $code2 = _CODELIKE(shift);
      if ( $code2 ) {
           print &quot;Got optional second code param&quot;;
      }
  }
</pre>
<p>As such, you will most likely always want to make sure your class has at least the following to allow it to evaluate to true in boolean context.</p>

<pre>  # Always evaluate to true in boolean context
  use overload 'bool' =&gt; sub () { 1 };
</pre>
<p>Returns the callable value as a convenience, or &quot;undef&quot; if the value provided is not callable.</p>
<p>Note - This function was formerly known as _CALLABLE but has been renamed for greater symmetry with the other _XXXXLIKE functions.</p>
<p>The use of _CALLABLE has been deprecated. It will continue to work, but with a warning, until end-2006, then will be removed.</p>
<p>I apologize for any inconvenience caused.</p> <h3>_INVOCANT $value</h3>
<p>This routine tests whether the given value is a valid method invocant. This can be either an instance of an object, or a class name.</p>
<p>If so, the value itself is returned. Otherwise, &quot;_INVOCANT&quot; returns &quot;undef&quot;.</p> <h3>_INSTANCE $object, $class</h3>
<p>The &quot;_INSTANCE&quot; function is intended to be imported into your package, and provides a convenient way to test for an object of a particular class in a strictly correct manner.</p>
<p>Returns the object itself as a convenience, or &quot;undef&quot; if the value provided is not an object of that type.</p> <h3>_INSTANCEDOES $object, $role</h3>
<p>This routine behaves exactly like &quot;_INSTANCE&quot;, but checks with &quot;-&gt;DOES&quot; rather than &quot;-&gt;isa&quot;. This is probably only a good idea to use on Perl 5.10 or later, when UNIVERSAL::DOES has been implemented.</p> <h3>_REGEX $value</h3>
<p>The &quot;_REGEX&quot; function is intended to be imported into your package, and provides a convenient way to test for a regular expression.</p>
<p>Returns the value itself as a convenience, or &quot;undef&quot; if the value provided is not a regular expression.</p> <h3>_SET \@array, $class</h3>
<p>The &quot;_SET&quot; function is intended to be imported into your package, and provides a convenient way to test for set of at least one object of a particular class in a strictly correct manner.</p>
<p>The set is provided as a reference to an &quot;ARRAY&quot; of objects of the class provided.</p>
<p>For an alternative function that allows zero-length sets, see the &quot;_SET0&quot; function.</p>
<p>Returns the &quot;ARRAY&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not a set of that class.</p> <h3>_SET0 \@array, $class</h3>
<p>The &quot;_SET0&quot; function is intended to be imported into your package, and provides a convenient way to test for a set of objects of a particular class in a strictly correct manner, allowing for zero objects.</p>
<p>The set is provided as a reference to an &quot;ARRAY&quot; of objects of the class provided.</p>
<p>For an alternative function that requires at least one object, see the &quot;_SET&quot; function.</p>
<p>Returns the &quot;ARRAY&quot; reference itself as a convenience, or &quot;undef&quot; if the value provided is not a set of that class.</p> <h3>_HANDLE</h3>
<p>The &quot;_HANDLE&quot; function is intended to be imported into your package, and provides a convenient way to test whether or not a single scalar value is a file handle.</p>
<p>Unfortunately, in Perl the definition of a file handle can be a little bit fuzzy, so this function is likely to be somewhat imperfect (at first anyway).</p>
<p>That said, it is implement as well or better than the other file handle detectors in existence (and we stole from the best of them).</p> <h3>_DRIVER $string</h3>
<pre>  sub foo {
    my $class = _DRIVER(shift, 'My::Driver::Base') or die &quot;Bad driver&quot;;
    ...
  }
</pre>
<p>The &quot;_DRIVER&quot; function is intended to be imported into your package, and provides a convenient way to load and validate a driver class.</p>
<p>The most common pattern when taking a driver class as a parameter is to check that the name is a class (i.e. check against _CLASS) and then to load the class (if it exists) and then ensure that the class returns true for the isa method on some base driver name.</p>
<p>Return the value as a convenience, or &quot;undef&quot; if the value is not a class name, the module does not exist, the module does not load, or the class fails the isa test.</p> <h2>TO DO</h2>
<p>- Add _CAN to help resolve the UNIVERSAL::can debacle</p>
<p>- Implement an assertion-like version of this module, that dies on error.</p>
<p>- Implement a Test:: version of this module, for use in testing</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Params-Util&gt;</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk AT cpan.org&gt;</p>
<p>Jens Rehsack &lt;rehsack AT cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Params::Validate</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2012 Adam Kennedy.</p>
<p>Copyright 2020 - 2020 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
