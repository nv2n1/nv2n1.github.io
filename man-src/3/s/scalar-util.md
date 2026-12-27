---
title: "Scalar::Util(3)"
name: "scalar-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scalar-util/"
description: "Scalar::Util – A selection of general-utility scalar subroutines"
---

<p>Scalar::Util – A selection of general-utility scalar subroutines</p> <h2>SYNOPSIS</h2>
<pre><code>    use Scalar::Util qw(blessed dualvar isdual readonly refaddr reftype
                        tainted weaken isweak isvstring looks_like_number
                        set_prototype);
                        # and other useful utils appearing below</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Scalar::Util&quot; contains a selection of subroutines that people have expressed would be nice to have in the perl core, but the usage would not really be high enough to warrant the use of a keyword, and the size would be so small that being individual extensions would be wasteful.</p>
<p>By default &quot;Scalar::Util&quot; does not export any subroutines.</p> <h3>Core Perl &quot;builtin&quot; Functions</h3>
<p>Many functions in this module have served as the inspiration for a new experimental facility in recent versions of Perl. From various development versions, starting at 5.35.7, equivalent functions to many of these utilities are available in the &quot;builtin::&quot; package.</p>

<pre>    use Scalar::Util qw(blessed);
    $class = blessed $obj;
    $class = builtin::blessed $obj;  # equivalent
</pre>
<p>For more information, see the documentation on builtin.</p> <h2>FUNCTIONS FOR REFERENCES</h2>
<p>The following functions all perform some useful activity on reference values.</p> <h3>blessed</h3>
<pre>    my $pkg = blessed( $ref );
</pre>
<p>If $ref is a blessed reference, the name of the package that it is blessed into is returned. Otherwise &quot;undef&quot; is returned.</p>

<pre>    $scalar = &quot;foo&quot;;
    $class  = blessed $scalar;           # undef
    $ref    = [];
    $class  = blessed $ref;              # undef
    $obj    = bless [], &quot;Foo&quot;;
    $class  = blessed $obj;              # &quot;Foo&quot;
</pre>
<p>Take care when using this function simply as a truth test (such as in &quot;if(blessed $ref)...&quot;) because the package name &quot;0&quot; is defined yet false.</p>
<p><i>Since Perl version 5.35.7</i> an equivalent function is available as &quot;builtin::blessed&quot;.</p> <h3>refaddr</h3>
<pre>    my $addr = refaddr( $ref );
</pre>
<p>If $ref is reference, the internal memory address of the referenced value is returned as a plain integer. Otherwise &quot;undef&quot; is returned.</p>

<pre>    $addr = refaddr &quot;string&quot;;           # undef
    $addr = refaddr \$var;              # eg 12345678
    $addr = refaddr [];                 # eg 23456784
    $obj  = bless {}, &quot;Foo&quot;;
    $addr = refaddr $obj;               # eg 88123488
</pre>
<p><i>Since Perl version 5.35.7</i> an equivalent function is available as &quot;builtin::refaddr&quot;.</p> <h3>reftype</h3>
<pre>    my $type = reftype( $ref );
</pre>
<p>If $ref is a reference, the basic Perl type of the variable referenced is returned as a plain string (such as &quot;ARRAY&quot; or &quot;HASH&quot;). Otherwise &quot;undef&quot; is returned.</p>

<pre>    $type = reftype &quot;string&quot;;           # undef
    $type = reftype \$var;              # SCALAR
    $type = reftype [];                 # ARRAY
    $obj  = bless {}, &quot;Foo&quot;;
    $type = reftype $obj;               # HASH
</pre>
<p>Note that for internal reasons, all precompiled regexps (&quot;qr/.../&quot;) are blessed references; thus ref() returns the package name string &quot;Regexp&quot; on these but reftype() will return the underlying C structure type of &quot;REGEXP&quot; in all capitals.</p>
<p><i>Since Perl version 5.35.7</i> an equivalent function is available as &quot;builtin::reftype&quot;.</p> <h3>weaken</h3>
<pre>    weaken( $ref );
</pre>
<p>The lvalue $ref will be turned into a weak reference. This means that it will not hold a reference count on the object it references. Also, when the reference count on that object reaches zero, the reference will be set to undef. This function mutates the lvalue passed as its argument and returns no value.</p>
<p>This is useful for keeping copies of references, but you don't want to prevent the object being DESTROY-ed at its usual time.</p>

<pre>    {
      my $var;
      $ref = \$var;
      weaken($ref);                     # Make $ref a weak reference
    }
    # $ref is now undef
</pre>
<p>Note that if you take a copy of a scalar with a weakened reference, the copy will be a strong reference.</p>

<pre>    my $var;
    my $foo = \$var;
    weaken($foo);                       # Make $foo a weak reference
    my $bar = $foo;                     # $bar is now a strong reference
</pre>
<p>This may be less obvious in other situations, such as grep(), for instance when grepping through a list of weakened references to objects that may have been destroyed already:</p>

<pre>    @object = grep { defined } @object;
</pre>
<p>This will indeed remove all references to destroyed objects, but the remaining references to objects will be strong, causing the remaining objects to never be destroyed because there is now always a strong reference to them in the @object array.</p>
<p><i>Since Perl version 5.35.7</i> an equivalent function is available as &quot;builtin::weaken&quot;.</p> <h3>unweaken</h3>
<pre>    unweaken( $ref );
</pre>
<p><i>Since version 1.36.</i></p>
<p>The lvalue &quot;REF&quot; will be turned from a weak reference back into a normal (strong) reference again. This function mutates the lvalue passed as its argument and returns no value. This undoes the action performed by &quot;weaken&quot;.</p>
<p>This function is slightly neater and more convenient than the otherwise-equivalent code</p>

<pre>    my $tmp = $REF;
    undef $REF;
    $REF = $tmp;
</pre>
<p>(because in particular, simply assigning a weak reference back to itself does not work to unweaken it; &quot;$REF = $REF&quot; does not work).</p>
<p><i>Since Perl version 5.35.7</i> an equivalent function is available as &quot;builtin::unweaken&quot;.</p> <h3>isweak</h3>
<pre>    my $weak = isweak( $ref );
</pre>
<p>Returns true if $ref is a weak reference.</p>

<pre>    $ref  = \$foo;
    $weak = isweak($ref);               # false
    weaken($ref);
    $weak = isweak($ref);               # true
</pre>
<p><b>NOTE</b>: Copying a weak reference creates a normal, strong, reference.</p>

<pre>    $copy = $ref;
    $weak = isweak($copy);              # false
</pre>
<p><i>Since Perl version 5.35.7</i> an equivalent function is available as &quot;builtin::is_weak&quot;.</p> <h2>OTHER FUNCTIONS</h2> <h3>dualvar</h3>
<pre>    my $var = dualvar( $num, $string );
</pre>
<p>Returns a scalar that has the value $num in a numeric context and the value $string in a string context.</p>

<pre>    $foo = dualvar 10, &quot;Hello&quot;;
    $num = $foo + 2;                    # 12
    $str = $foo . &quot; world&quot;;             # Hello world
</pre> <h3>isdual</h3>
<pre>    my $dual = isdual( $var );
</pre>
<p><i>Since version 1.26.</i></p>
<p>If $var is a scalar that has both numeric and string values, the result is true.</p>

<pre>    $foo = dualvar 86, &quot;Nix&quot;;
    $dual = isdual($foo);               # true
</pre>
<p>Note that a scalar can be made to have both string and numeric content through standard operations:</p>

<pre>    $foo = &quot;10&quot;;
    $dual = isdual($foo);               # false
    $bar = $foo + 0;
    $dual = isdual($foo);               # true
</pre>
<p>The $! variable is commonly dual-valued, though it is also magical in other ways:</p>

<pre>    $! = 1;
    $dual = isdual($!);                 # true
    print(&quot;$!\n&quot;);                      # &quot;Operation not permitted&quot;
</pre>
<p><b>CAUTION</b>: This function is not as useful as it may seem. Dualvars are not a distinct concept in Perl, but a standard internal construct of all scalar values. Almost any value could be considered as a dualvar by this function through the course of normal operations.</p> <h3>isvstring</h3>
<pre>    my $vstring = isvstring( $var );
</pre>
<p>If $var is a scalar which was coded as a vstring, the result is true.</p>

<pre>    $vs   = v49.46.48;
    $fmt  = isvstring($vs) ? &quot;%vd&quot; : &quot;%s&quot;; #true
    printf($fmt,$vs);
</pre> <h3>looks_like_number</h3>
<pre>    my $isnum = looks_like_number( $var );
</pre>
<p>Returns true if perl thinks $var is a number. See &quot;looks_like_number&quot; in perlapi.</p> <h3>openhandle</h3>
<pre>    my $fh = openhandle( $fh );
</pre>
<p>Returns $fh itself, if $fh may be used as a filehandle and is open, or if it is a tied handle. Otherwise &quot;undef&quot; is returned.</p>

<pre>    $fh = openhandle(*STDIN);           # \*STDIN
    $fh = openhandle(\*STDIN);          # \*STDIN
    $fh = openhandle(*NOTOPEN);         # undef
    $fh = openhandle(&quot;scalar&quot;);         # undef
</pre> <h3>readonly</h3>
<pre>    my $ro = readonly( $var );
</pre>
<p>Returns true if $var is readonly.</p>

<pre>    sub foo { readonly($_[0]) }
    $readonly = foo($bar);              # false
    $readonly = foo(0);                 # true
</pre> <h3>set_prototype</h3>
<pre>    my $code = set_prototype( $code, $prototype );
</pre>
<p>Sets the prototype of the function given by the $code reference, or deletes it if $prototype is &quot;undef&quot;. Returns the $code reference itself.</p>

<pre>    set_prototype \&amp;foo, '$$';
</pre> <h3>tainted</h3>
<pre>    my $t = tainted( $var );
</pre>
<p>Return true if $var is tainted.</p>

<pre>    $taint = tainted(&quot;constant&quot;);       # false
    $taint = tainted($ENV{PWD});        # true if running under -T
</pre> <h2>DIAGNOSTICS</h2>
<p>Module use may give one of the following errors during import.</p>
<dl> 
<dt>Vstrings are not implemented in this version of perl</dt> 
<dd>The version of perl that you are using does not implement Vstrings, to use &quot;isvstring&quot; you will need to use a newer release of perl.</dd>
</dl> <h2>KNOWN BUGS</h2>
<p>There is a bug in perl5.6.0 with UV's that are &gt;= 1&lt;&lt;31. This will show up as tests 8 and 9 of dualvar.t failing</p> <h2>SEE ALSO</h2>
<p>List::Util</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2007 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Additionally &quot;weaken&quot; and &quot;isweak&quot; which are</p>
<p>Copyright (c) 1999 Tuomas J. Lukka &lt;lukka@iki.fi&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
<p>Copyright (C) 2004, 2008 Matthijs van Duin. All rights reserved. Copyright (C) 2014 cPanel Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
