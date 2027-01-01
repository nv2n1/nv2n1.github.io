---
title: "Params::Classify(3)"
name: "params-classify"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-classify/"
description: "Params::Classify – argument type classification"
---

<p>Params::Classify – argument type classification</p> <h2>SYNOPSIS</h2>
<pre><code>    use Params::Classify qw(
        scalar_class
        is_undef check_undef
        is_string check_string
        is_number check_number
        is_glob check_glob
        is_regexp check_regexp
        is_ref check_ref ref_type
        is_blessed check_blessed blessed_class
        is_strictly_blessed check_strictly_blessed
        is_able check_able);
    $c = scalar_class($arg);
    if(is_undef($arg)) {
    check_undef($arg);
    if(is_string($arg)) {
    check_string($arg);
    if(is_number($arg)) {
    check_number($arg);
    if(is_glob($arg)) {
    check_glob($arg);
    if(is_regexp($arg)) {
    check_regexp($arg);
    if(is_ref($arg)) {
    check_ref($arg);
    $t = ref_type($arg);
    if(is_ref($arg, "HASH")) {
    check_ref($arg, "HASH");
    if(is_blessed($arg)) {
    check_blessed($arg);
    if(is_blessed($arg, "IO::Handle")) {
    check_blessed($arg, "IO::Handle");
    $c = blessed_class($arg);
    if(is_strictly_blessed($arg, "IO::Pipe::End")) {
    check_strictly_blessed($arg, "IO::Pipe::End");
    if(is_able($arg, ["print", "flush"])) {
    check_able($arg, ["print", "flush"]);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides various type-testing functions. These are intended for functions that, unlike most Perl code, care what type of data they are operating on. For example, some functions wish to behave differently depending on the type of their arguments (like overloaded functions in C++).</p>
<p>There are two flavours of function in this module. Functions of the first flavour only provide type classification, to allow code to discriminate between argument types. Functions of the second flavour package up the most common type of type discrimination: checking that an argument is of an expected type. The functions come in matched pairs, of the two flavours, and so the type enforcement functions handle only the simplest requirements for arguments of the types handled by the classification functions. Enforcement of more complex types may, of course, be built using the classification functions, or it may be more convenient to use a module designed for the more complex job, such as Params::Validate.</p>
<p>This module is implemented in XS, with a pure Perl backup version for systems that can't handle XS.</p> <h2>TYPE CLASSIFICATION</h2>
<p>This module divides up scalar values into the following classes:</p>
<ul> <li>undef</li> <li>string (defined ordinary scalar)</li> <li>typeglob (yes, typeglobs fit into scalar variables)</li> <li>regexp (first-class regular expression objects in Perl 5.11 onwards)</li> <li>reference to unblessed object (further classified by physical data type of the referenced object)</li> <li>reference to blessed object (further classified by class blessed into)</li>
</ul>
<p>These classes are mutually exclusive and should be exhaustive. This classification has been chosen as the most useful when one wishes to discriminate between types of scalar. Other classifications are possible. (For example, the two reference classes are distinguished by a feature of the referenced object; Perl does not internally treat this as a feature of the reference.)</p> <h2>FUNCTIONS</h2>
<p>Each of these functions takes one scalar argument (<i>ARG</i>) to be tested, possibly with other arguments specifying details of the test. Any scalar value is acceptable for the argument to be tested. Each &quot;is_&quot; function returns a simple truth value result, which is true iff <i>ARG</i> is of the type being checked for. Each &quot;check_&quot; function will return normally if the argument is of the type being checked for, or will &quot;die&quot; if it is not.</p> <h3>Classification</h3>
<dl> 
<dt>scalar_class(ARG)</dt> 
<dd>Determines which of the five classes described above <i>ARG</i> falls into. Returns &quot;<b>UNDEF</b>&quot;, &quot;<b>STRING</b>&quot;, &quot;<b>GLOB</b>&quot;, &quot;<b>REGEXP</b>&quot;, &quot;<b>REF</b>&quot;, or &quot;<b>BLESSED</b>&quot; accordingly.</dd>
</dl> <h3>The Undefined Value</h3>
<dl> 
<dt>is_undef(ARG)</dt> 
 
<dt>check_undef(ARG)</dt> 
<dd>Check whether <i>ARG</i> is &quot;undef&quot;. is_undef(ARG) is precisely equivalent to &quot;!defined(ARG)&quot;, and is included for completeness.</dd>
</dl> <h3>Strings</h3>
<dl> 
<dt>is_string(ARG)</dt> 
 
<dt>check_string(ARG)</dt> 
<dd>Check whether <i>ARG</i> is defined and is an ordinary scalar value (not a reference, typeglob, or regexp). This is what one usually thinks of as a string in Perl. In fact, any scalar (including &quot;undef&quot; and references) can be coerced to a string, but if you're trying to classify a scalar then you don't want to do that.</dd> 
<dt>is_number(ARG)</dt> 
 
<dt>check_number(ARG)</dt> 
<dd>Check whether <i>ARG</i> is defined and an ordinary scalar (i.e., satisfies &quot;is_string&quot; above) and is an acceptable number to Perl. This is what one usually thinks of as a number. <p>Note that simple (&quot;is_string&quot;-satisfying) scalars may have independent numeric and string values, despite the usual pretence that they have only one value. Such a scalar is deemed to be a number if <i>either</i> it already has a numeric value (e.g., was generated by a numeric literal or an arithmetic computation) <i>or</i> its string value has acceptable syntax for a number (so it can be converted). Where a scalar has separate numeric and string values (see &quot;dualvar&quot; in Scalar::Util), it is possible for it to have an acceptable numeric value while its string value does <i>not</i> have acceptable numeric syntax. Be careful to use such a value only in a numeric context, if you are using it as a number. &quot;scalar_num_part&quot; in Scalar::Number extracts the numeric part of a scalar as an ordinary number. (&quot;0+ARG&quot; suffices for that unless you need to preserve floating point signed zeroes.)</p> <p>A number may be either a native integer or a native floating point value, and there are several subtypes of floating point value. For classification, and other handling of numbers in scalars, see Scalar::Number. For details of the two numeric data types, see Data::Integer and Data::Float.</p> <p>This function differs from &quot;looks_like_number&quot; (see &quot;looks_like_number&quot; in Scalar::Util; also &quot;looks_like_number&quot; in perlapi for a lower-level description) in excluding &quot;undef&quot;, typeglobs, and references. Why &quot;looks_like_number&quot; returns true for &quot;undef&quot; or typeglobs is anybody's guess. References, if treated as numbers, evaluate to the address in memory that they reference; this is useful for comparing references for equality, but it is not otherwise useful to treat references as numbers. Blessed references may have overloaded numeric operators, but if so then they don't necessarily behave like ordinary numbers. &quot;looks_like_number&quot; is also confused by dualvars: it looks at the string portion of the scalar.</p> </dd>
</dl> <h3>Typeglobs</h3>
<dl> 
<dt>is_glob(ARG)</dt> 
 
<dt>check_glob(ARG)</dt> 
<dd>Check whether <i>ARG</i> is a typeglob.</dd>
</dl> <h3>Regexps</h3>
<dl> 
<dt>is_regexp(ARG)</dt> 
 
<dt>check_regexp(ARG)</dt> 
<dd>Check whether <i>ARG</i> is a regexp object.</dd>
</dl> <h3>References to Unblessed Objects</h3>
<dl> 
<dt>is_ref(ARG)</dt> 
 
<dt>check_ref(ARG)</dt> 
<dd>Check whether <i>ARG</i> is a reference to an unblessed object. If it is, then the referenced data type can be determined using &quot;ref_type&quot; (see below), which will return a string such as &quot;HASH&quot; or &quot;SCALAR&quot;.</dd> 
<dt>ref_type(ARG)</dt> 
<dd>Returns &quot;undef&quot; if <i>ARG</i> is not a reference to an unblessed object. Otherwise, determines what type of object is referenced. Returns &quot;<b>SCALAR</b>&quot;, &quot;<b>ARRAY</b>&quot;, &quot;<b>HASH</b>&quot;, &quot;<b>CODE</b>&quot;, &quot;<b>FORMAT</b>&quot;, or &quot;<b>IO</b>&quot; accordingly. <p>Note that, unlike &quot;ref&quot;, this does not distinguish between different types of referenced scalar. A reference to a string and a reference to a reference will both return &quot;<b>SCALAR</b>&quot;. Consequently, what &quot;ref_type&quot; returns for a particular reference will not change due to changes in the value of the referent, except for the referent being blessed.</p> </dd> 
<dt>is_ref(ARG, TYPE)</dt> 
 
<dt>check_ref(ARG, TYPE)</dt> 
<dd>Check whether <i>ARG</i> is a reference to an unblessed object of type <i>TYPE</i>, as determined by &quot;ref_type&quot;. <i>TYPE</i> must be a string. Possible <i>TYPE</i>s are &quot;<b>SCALAR</b>&quot;, &quot;<b>ARRAY</b>&quot;, &quot;<b>HASH</b>&quot;, &quot;<b>CODE</b>&quot;, &quot;<b>FORMAT</b>&quot;, and &quot;<b>IO</b>&quot;.</dd>
</dl> <h3>References to Blessed Objects</h3>
<dl> 
<dt>is_blessed(ARG)</dt> 
 
<dt>check_blessed(ARG)</dt> 
<dd>Check whether <i>ARG</i> is a reference to a blessed object. If it is, then the class into which the object was blessed can be determined using &quot;blessed_class&quot;.</dd> 
<dt>is_blessed(ARG, CLASS)</dt> 
 
<dt>check_blessed(ARG, CLASS)</dt> 
<dd>Check whether <i>ARG</i> is a reference to a blessed object that claims to be an instance of <i>CLASS</i> (via its &quot;isa&quot; method; see &quot;isa&quot; in perlobj). <i>CLASS</i> must be a string, naming a Perl class.</dd> 
<dt>blessed_class(ARG)</dt> 
<dd>Returns &quot;undef&quot; if <i>ARG</i> is not a reference to a blessed object. Otherwise, returns the class into which the object is blessed. <p>&quot;ref&quot; (see &quot;ref&quot; in perlfunc) gives the same result on references to blessed objects, but different results on other types of value. &quot;blessed_class&quot; is actually identical to &quot;blessed&quot; in Scalar::Util.</p> </dd> 
<dt>is_strictly_blessed(ARG)</dt> 
 
<dt>check_strictly_blessed(ARG)</dt> 
<dd>Check whether <i>ARG</i> is a reference to a blessed object, identically to &quot;is_blessed&quot;. This exists only for symmetry; the useful form of &quot;is_strictly_blessed&quot; appears below.</dd> 
<dt>is_strictly_blessed(ARG, CLASS)</dt> 
 
<dt>check_strictly_blessed(ARG, CLASS)</dt> 
<dd>Check whether <i>ARG</i> is a reference to an object blessed into <i>CLASS</i> exactly. <i>CLASS</i> must be a string, naming a Perl class. Because this excludes subclasses, this is rarely what one wants, but there are some specialised occasions where it is useful.</dd> 
<dt>is_able(ARG)</dt> 
 
<dt>check_able(ARG)</dt> 
<dd>Check whether <i>ARG</i> is a reference to a blessed object, identically to &quot;is_blessed&quot;. This exists only for symmetry; the useful form of &quot;is_able&quot; appears below.</dd> 
<dt>is_able(ARG, METHODS)</dt> 
 
<dt>check_able(ARG, METHODS)</dt> 
<dd>Check whether <i>ARG</i> is a reference to a blessed object that claims to implement the methods specified by <i>METHODS</i> (via its &quot;can&quot; method; see &quot;can&quot; in perlobj). <i>METHODS</i> must be either a single method name or a reference to an array of method names. Each method name is a string. This interface check is often more appropriate than a direct ancestry check (such as &quot;is_blessed&quot; performs).</dd>
</dl> <h2>BUGS</h2>
<p>Probably ought to handle something like Params::Validate's scalar type specification system, which makes much the same distinctions.</p> <h2>SEE ALSO</h2>
<p>Data::Float, Data::Integer, Params::Validate, Scalar::Number, Scalar::Util</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004, 2006, 2007, 2009, 2010, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>Copyright (C) 2009, 2010 PhotoBox Ltd</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
