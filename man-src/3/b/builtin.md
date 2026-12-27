---
title: "builtin(3)"
name: "builtin"
section: "3"
letter: "b"
url: "/docs/linux/man/3-builtin/"
description: "builtin – Perl pragma to import built-in utility functions"
---

<p>builtin – Perl pragma to import built-in utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use builtin qw(
        true false is_bool
        inf nan
        weaken unweaken is_weak
        blessed refaddr reftype
        created_as_string created_as_number
        stringify
        ceil floor
        indexed
        trim
        is_tainted
        export_lexically
        load_module
    );
    use builtin ':5.40';  # most of the above</code></pre><h2>DESCRIPTION</h2>
<p>Perl provides several utility functions in the &quot;builtin&quot; package. These are plain functions, and look and behave just like regular user-defined functions do. They do not provide new syntax or require special parsing. These functions are always present in the interpreter and can be called at any time by their fully-qualified names. By default they are not available as short names, but can be requested for convenience.</p>
<p>Individual named functions can be imported by listing them as import parameters on the &quot;use&quot; statement for this pragma.</p>
<p>The builtin::compat module from CPAN provides versions of many of these functions that can be used on Perl versions where &quot;builtin&quot; or specific functions are not yet available.</p>
<p><b>Warning</b>: At present, many of the functions in the &quot;builtin&quot; namespace are experimental. Calling them will trigger warnings of the &quot;experimental::builtin&quot; category.</p> <h3>Lexical Import</h3>
<p>This pragma module creates <i>lexical</i> aliases in the currently-compiling scope to these builtin functions. This is similar to the lexical effect of other pragmas such as strict and feature.</p>

<pre>    sub classify
    {
        my $val = shift;
        use builtin 'is_bool';
        return is_bool($val) ? &quot;boolean&quot; : &quot;not a boolean&quot;;
    }
    # the is_bool() function is no longer visible here
    # but may still be called by builtin::is_bool()
</pre>
<p>Because these functions are imported lexically, rather than by package symbols, the user does not need to take any special measures to ensure they don't accidentally appear as object methods from a class.</p>

<pre>    package An::Object::Class {
        use builtin 'true', 'false';
        ...
    }
    # does not appear as a method
    An::Object::Class-&gt;true;
    # Can't locate object method &quot;true&quot; via package &quot;An::Object::Class&quot;
    #   at ...
</pre>
<p>Once imported, a lexical function is much like any other lexical symbol (such as a variable) in that it cannot be removed again. If you wish to limit the visiblity of an imported &quot;builtin&quot; function, put it inside its own scope:</p>

<pre>    {
      use builtin 'refaddr';
      ...
    }
</pre> <h3>Version Bundles</h3>
<p>The entire set of builtin functions that were considered non-experimental by a version of perl can be imported all at once, by requesting a version bundle. This is done by giving the perl release version (without its subversion suffix) after a colon character:</p>

<pre>    use builtin ':5.40';
</pre>
<p>The following bundles currently exist:</p>

<pre>    Version    Includes
    -------    --------
    :5.40      true false weaken unweaken is_weak blessed refaddr reftype
               ceil floor is_tainted trim indexed
</pre> <h3>Function Optimisations</h3>
<p>There are a number of optimisations that apply to functions in the builtin package. If you replace or override these functions (such as by assignment into glob references) the optimisations may not take effect. Do so with caution.</p> <h2>FUNCTIONS</h2> <h3>true</h3>
<pre>    $val = true;
</pre>
<p>Returns the boolean truth value. While any scalar value can be tested for truth and most defined, non-empty and non-zero values are considered &quot;true&quot; by perl, this one is special in that &quot;is_bool&quot; considers it to be a distinguished boolean value.</p>
<p>This gives an equivalent value to expressions like &quot;!!1&quot; or &quot;!0&quot;.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>false</h3>
<pre>    $val = false;
</pre>
<p>Returns the boolean false value. While any non-true scalar value is considered &quot;false&quot; by perl, this one is special in that &quot;is_bool&quot; considers it to be a distinguished boolean value.</p>
<p>This gives an equivalent value to expressions like &quot;!!0&quot; or &quot;!1&quot;.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>is_bool</h3>
<pre>    $bool = is_bool($val);
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Returns true when given a distinguished boolean value, or false if not. A distinguished boolean value is the result of any boolean-returning builtin function (such as &quot;true&quot; or &quot;is_bool&quot; itself), boolean-returning operator (such as the &quot;eq&quot; or &quot;==&quot; comparison tests or the &quot;!&quot; negation operator), or any variable containing one of these results.</p>
<p>This function used to be named &quot;isbool&quot;. A compatibility alias is provided currently but will be removed in a later version.</p>
<p>Available starting with Perl 5.36.</p> <h3>inf</h3>
<pre>    $num = inf;
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Returns the floating-point infinity value. If the underlying numeric C type does not support such a value, it throws a runtime error instead.</p>
<p>Available starting with Perl 5.40.</p> <h3>nan</h3>
<pre>    $num = nan;
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Returns the floating-point &quot;Not-a-Number&quot; value. If the underlying numeric C type does not support such a value, it throws a runtime error instead.</p>
<p>Available starting with Perl 5.40.</p> <h3>weaken</h3>
<pre>    weaken($ref);
</pre>
<p>Weakens a reference. A weakened reference does not contribute to the reference count of its referent. If only weakened references to a referent remain, it will be disposed of, and all remaining weak references to it will have their value set to &quot;undef&quot;.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>unweaken</h3>
<pre>    unweaken($ref);
</pre>
<p>Strengthens a reference, undoing the effects of a previous call to &quot;weaken&quot;.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>is_weak</h3>
<pre>    $bool = is_weak($ref);
</pre>
<p>Returns true when given a weakened reference, or false if not a reference or not weak.</p>
<p>This function used to be named &quot;isweak&quot;. A compatibility alias is provided currently but will be removed in a later version.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>blessed</h3>
<pre>    $str = blessed($ref);
</pre>
<p>Returns the package name for an object reference, or &quot;undef&quot; for a non-reference or reference that is not an object.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>refaddr</h3>
<pre>    $num = refaddr($ref);
</pre>
<p>Returns the memory address for a reference, or &quot;undef&quot; for a non-reference. This value is not likely to be very useful for pure Perl code, but is handy as a means to test for referential identity or uniqueness.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>reftype</h3>
<pre>    $str = reftype($ref);
</pre>
<p>Returns the basic container type of the referent of a reference, or &quot;undef&quot; for a non-reference. This is returned as a string in all-capitals, such as &quot;ARRAY&quot; for array references, or &quot;HASH&quot; for hash references.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>created_as_string</h3>
<pre>    $bool = created_as_string($val);
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Returns a boolean representing if the argument value was originally created as a string. It will return true for any scalar expression whose most recent assignment or modification was of a string-like nature - such as assignment from a string literal, or the result of a string operation such as concatenation or regexp. It will return false for references (including any object), numbers, booleans and undef.</p>
<p>It is unlikely that you will want to use this for regular data validation within Perl, as it will not return true for regular numbers that are still perfectly usable as strings, nor for any object reference - especially objects that overload the stringification operator in an attempt to behave more like strings. For example</p>

<pre>    my $val = URI-&gt;new( &quot;https://metacpan.org/&quot; );
    if( created_as_string $val ) { ... }    # this will not execute
</pre>
<p>Available starting with Perl 5.36.</p> <h3>created_as_number</h3>
<pre>    $bool = created_as_number($val);
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Returns a boolean representing if the argument value was originally created as a number. It will return true for any scalar expression whose most recent assignment or modification was of a numerical nature - such as assignment from a number literal, or the result of a numerical operation such as addition. It will return false for references (including any object), strings, booleans and undef.</p>
<p>It is unlikely that you will want to use this for regular data validation within Perl, as it will not return true for regular strings of decimal digits that are still perfectly usable as numbers, nor for any object reference - especially objects that overload the numification operator in an attempt to behave more like numbers. For example</p>

<pre>    my $val = Math::BigInt-&gt;new( 123 );
    if( created_as_number $val ) { ... }    # this will not execute
</pre>
<p>While most Perl code should operate on scalar values without needing to know their creation history, these two functions are intended to be used by data serialisation modules such as JSON encoders or similar situations, where language interoperability concerns require making a distinction between values that are fundamentally stringlike versus numberlike in nature.</p>
<p>Available starting with Perl 5.36.</p> <h3>stringify</h3>
<pre>    $str = stringify($val);
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Returns a new plain perl string that represents the given argument.</p>
<p>When given a value that is already a string, a copy of this value is returned unchanged. False booleans are treated like the empty string.</p>
<p>Numbers are turned into a decimal representation. True booleans are treated like the number 1.</p>
<p>References to objects in classes that have overload and define the &quot;&quot; overload entry will use the delegated method to provide a value here.</p>
<p>Non-object references, or references to objects in classes without a &quot;&quot; overload will return a string that names the underlying container type of the reference, its memory address, and possibly its class name if it is an object.</p>
<p>Available starting with Perl 5.40.</p> <h3>ceil</h3>
<pre>    $num = ceil($num);
</pre>
<p>Returns the smallest integer value greater than or equal to the given numerical argument.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>floor</h3>
<pre>    $num = floor($num);
</pre>
<p>Returns the largest integer value less than or equal to the given numerical argument.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>indexed</h3>
<pre>    @ivpairs = indexed(@items)
</pre>
<p>Returns an even-sized list of number/value pairs, where each pair is formed of a number giving an index in the original list followed by the value at that position in it. I.e. returns a list twice the size of the original, being equal to</p>

<pre>    (0, $items[0], 1, $items[1], 2, $items[2], ...)
</pre>
<p>Note that unlike the core &quot;values&quot; function, this function returns copies of its original arguments, not aliases to them. Any modifications of these copies are <i>not</i> reflected in modifications to the original.</p>

<pre>    my @x = ...;
    $_++ for indexed @x;  # The @x array remains unaffected
</pre>
<p>This function is primarily intended to be useful combined with multi-variable &quot;foreach&quot; loop syntax; as</p>

<pre>    foreach my ($index, $value) (indexed LIST) {
        ...
    }
</pre>
<p>In scalar context this function returns the size of the list that it would otherwise have returned, and provokes a warning in the &quot;scalar&quot; category.</p>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>trim</h3>
<pre>    $stripped = trim($string);
</pre>
<p>Returns the input string with whitespace stripped from the beginning and end. <b>trim()</b> will remove these characters:</p>
<p>&quot; &quot;, an ordinary space.</p>
<p>&quot;\t&quot;, a tab.</p>
<p>&quot;\n&quot;, a new line (line feed).</p>
<p>&quot;\r&quot;, a carriage return.</p>
<p>and all other Unicode characters that are flagged as whitespace. A complete list is in &quot;Whitespace&quot; in perlrecharclass.</p>

<pre>    $var = &quot;  Hello world   &quot;;            # &quot;Hello world&quot;
    $var = &quot;\t\t\tHello world&quot;;           # &quot;Hello world&quot;
    $var = &quot;Hello world\n&quot;;               # &quot;Hello world&quot;
    $var = &quot;\x{2028}Hello world\x{3000}&quot;; # &quot;Hello world&quot;
</pre>
<p>&quot;trim&quot; is equivalent to:</p>

<pre>    my $trimmed = $str =~ s/\A\s+//ur =~ s/\s+\z//ur;
</pre>
<p>Available starting with Perl 5.36. Since Perl 5.40, it is no longer experimental and it is included in the 5.40 and higher builtin version bundles.</p> <h3>is_tainted</h3>
<pre>    $bool = is_tainted($var);
</pre>
<p>Returns true when given a tainted variable.</p>
<p>Available starting with Perl 5.38.</p> <h3>export_lexically</h3>
<pre>    export_lexically($name1, $ref1, $name2, $ref2, ...)
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Exports new lexical names into the scope currently being compiled. Names given by the first of each pair of values will refer to the corresponding item whose reference is given by the second. Types of item that are permitted are subroutines, and scalar, array, and hash variables. If the item is a subroutine, the name may optionally be prefixed with the &quot;&amp;&quot; sigil, but for convenience it doesn't have to. For items that are variables the sigil is required, and must match the type of the variable.</p>

<pre>    export_lexically func    =&gt; \&amp;func,
                     '&amp;func' =&gt; \&amp;func;  # same as above
    export_lexically '$scalar' =&gt; \my $var;
</pre>

<pre>    # The following are not permitted
    export_lexically '$var' =&gt; \@arr;   # sigil does not match
    export_lexically name =&gt; \$scalar;  # implied '&amp;' sigil does not match
    export_lexically '*name' =&gt; \*globref;  # globrefs are not supported
</pre>
<p>This must be called at compile time; which typically means during a &quot;BEGIN&quot; block. Usually this would be used as part of an &quot;import&quot; method of a module, when invoked as part of a &quot;use ...&quot; statement.</p>
<p>Available starting with Perl 5.38.</p> <h3>load_module</h3>
<pre>    load_module($module_name);
</pre>
<p>This function is currently <b>experimental</b>.</p>
<p>Loads a named module from the inclusion paths (@INC). $module_name must be a string that provides a module name. It cannot be omitted, and providing an invalid module name will result in an exception. Not providing any argument results in a compilation error. Returns the loaded module's name on success.</p>
<p>The effect of &quot;load_module&quot;-ing a module is mostly the same as &quot;require&quot;-ing, down to the same error conditions when the module does not exist, does not compile, or does not evaluate to a true value. See also the &quot;module_true&quot; feature.</p>
<p>&quot;load_module&quot; can't be used to require a particular version of Perl, nor can it be given a bareword module name as an argument.</p>
<p>Available starting with Perl 5.40.</p> <h2>SEE ALSO</h2>
<p>perlop, perlfunc, Scalar::Util, builtin::compat</p>
