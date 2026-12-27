---
title: "Data::Dumper(3)"
name: "data-dumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dumper/"
description: "Data::Dumper – stringified perl data structures, suitable for both printing and \"eval\""
---

<p>Data::Dumper – stringified perl data structures, suitable for both printing and &quot;eval&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Dumper;
    # simple procedural interface
    print Dumper($foo, $bar);
    # extended usage with names
    print Data::Dumper-&gt;Dump([$foo, $bar], [qw(foo *ary)]);
    # configuration variables
    {
      local $Data::Dumper::Purity = 1;
      eval Data::Dumper-&gt;Dump([$foo, $bar], [qw(foo *ary)]);
    }
    # OO usage
    my $d = Data::Dumper-&gt;new([$foo, $bar], [qw(foo *ary)]);
       ...
    print $d-&gt;Dump;
       ...
    $d-&gt;Purity(1)-&gt;Terse(1)-&gt;Deepcopy(1);
    eval $d-&gt;Dump;</code></pre><h2>DESCRIPTION</h2>
<p>Given a list of scalars or reference variables, writes out their contents in perl syntax. The references can also be objects. The content of each variable is output in a single Perl statement. Handles self-referential structures correctly.</p>
<p>The return value can be &quot;eval&quot;ed to get back an identical copy of the original reference structure. (Please do consider the security implications of eval'ing code from untrusted sources!)</p>
<p>Any references that are the same as one of those passed in will be named $VAR<i>n</i> (where <i>n</i> is a numeric suffix), and other duplicate references to substructures within $VAR<i>n</i> will be appropriately labeled using arrow notation. You can specify names for individual values to be dumped if you use the Dump() method, or you can change the default $VAR prefix to something else. See $Data::Dumper::Varname and $Data::Dumper::Terse in &quot;Configuration Variables or Methods&quot; below.</p>
<p>The default output of self-referential structures can be &quot;eval&quot;ed, but the nested references to $VAR<i>n</i> will be undefined, since a recursive structure cannot be constructed using one Perl statement. You should set the &quot;Purity&quot; flag to 1 to get additional statements that will correctly fill in these references. Moreover, if &quot;eval&quot;ed when strictures are in effect, you need to ensure that any variables it accesses are previously declared.</p>
<p>In the extended usage form, the references to be dumped can be given user-specified names. If a name begins with a &quot;*&quot;, the output will describe the dereferenced type of the supplied reference for hashes and arrays, and coderefs. Output of names will be avoided where possible if the &quot;Terse&quot; flag is set.</p>
<p>In many cases, methods that are used to set the internal state of the object will return the object itself, so method calls can be conveniently chained together.</p>
<p>Several styles of output are possible, all controlled by setting the &quot;Indent&quot; flag. See &quot;Configuration Variables or Methods&quot; below for details.</p> <h3>Methods</h3>
<dl> 
<dt><i>PACKAGE</i>-&gt;new(<i>ARRAYREF [</i>, <i>ARRAYREF]</i>)</dt> 
<dd>Returns a newly created &quot;Data::Dumper&quot; object. The first argument is an anonymous array of values to be dumped. The optional second argument is an anonymous array of names for the values. The names need not have a leading &quot;$&quot; sign, and must be composed of alphanumeric characters. You can begin a name with a &quot;*&quot; to specify that the dereferenced type must be dumped instead of the reference itself, for ARRAY and HASH references. <p>The prefix specified by $Data::Dumper::Varname will be used with a numeric suffix if the name for a value is undefined.</p> <p>Data::Dumper will catalog all references encountered while dumping the values. Cross-references (in the form of names of substructures in perl syntax) will be inserted at all possible points, preserving any structural interdependencies in the original set of values. Structure traversal is depth-first, and proceeds in order from the first supplied value to the last.</p> </dd> 
<dt><i>$OBJ</i><i></i>-&gt;Dump <i>or</i> <i>PACKAGE</i>-&gt;Dump(<i>ARRAYREF [</i>, <i>ARRAYREF]</i>)</dt> 
<dd>Returns the stringified form of the values stored in the object (preserving the order in which they were supplied to &quot;new&quot;), subject to the configuration options below. In a list context, it returns a list of strings corresponding to the supplied values. <p>The second form, for convenience, simply calls the &quot;new&quot; method on its arguments before dumping the object immediately.</p> </dd> 
<dt><i>$OBJ</i><i></i>-&gt;Seen(<i>[HASHREF]</i>)</dt> 
<dd>Queries or adds to the internal table of already encountered references. You must use &quot;Reset&quot; to explicitly clear the table if needed. Such references are not dumped; instead, their names are inserted wherever they are encountered subsequently. This is useful especially for properly dumping subroutine references. <p>Expects an anonymous hash of name =&gt; value pairs. Same rules apply for names as in &quot;new&quot;. If no argument is supplied, will return the &quot;seen&quot; list of name =&gt; value pairs, in a list context. Otherwise, returns the object itself.</p> </dd> 
<dt><i>$OBJ</i><i></i>-&gt;Values(<i>[ARRAYREF]</i>)</dt> 
<dd>Queries or replaces the internal array of values that will be dumped. When called without arguments, returns the values as a list. When called with a reference to an array of replacement values, returns the object itself. When called with any other type of argument, dies.</dd> 
<dt><i>$OBJ</i><i></i>-&gt;Names(<i>[ARRAYREF]</i>)</dt> 
<dd>Queries or replaces the internal array of user supplied names for the values that will be dumped. When called without arguments, returns the names. When called with an array of replacement names, returns the object itself. If the number of replacement names exceeds the number of values to be named, the excess names will not be used. If the number of replacement names falls short of the number of values to be named, the list of replacement names will be exhausted and remaining values will not be renamed. When called with any other type of argument, dies.</dd> 
<dt><i>$OBJ</i><i></i>-&gt;Reset</dt> 
<dd>Clears the internal table of &quot;seen&quot; references and returns the object itself.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>Dumper(<i>LIST</i>)</dt> 
<dd>Returns the stringified form of the values in the list, subject to the configuration options below. The values will be named $VAR<i>n</i> in the output, where <i>n</i> is a numeric suffix. Will return a list of strings in a list context.</dd>
</dl> <h3>Configuration Variables or Methods</h3>
<p>Several configuration variables can be used to control the kind of output generated when using the procedural interface. These variables are usually &quot;local&quot;ized in a block so that other parts of the code are not affected by the change.</p>
<p>These variables determine the default state of the object created by calling the &quot;new&quot; method, but cannot be used to alter the state of the object thereafter. The equivalent method names should be used instead to query or set the internal state of the object.</p>
<p>The method forms return the object itself when called with arguments, so that they can be chained together nicely.</p>
<ul> <li>$Data::Dumper::Indent <i>or</i> <i>$OBJ</i><i></i>-&gt;Indent(<i>[NEWVAL]</i>) <p>Controls the style of indentation. It can be set to 0, 1, 2 or 3. Style 0 spews output without any newlines, indentation, or spaces between list items. It is the most compact format possible that can still be called valid perl. Style 1 outputs a readable form with newlines but no fancy indentation (each level in the structure is simply indented by a fixed amount of whitespace). Style 2 (the default) outputs a very readable form which lines up the hash keys. Style 3 is like style 2, but also annotates the elements of arrays with their index (but the comment is on its own line, so array output consumes twice the number of lines). Style 2 is the default.</p> </li> <li>$Data::Dumper::Trailingcomma <i>or</i> <i>$OBJ</i><i></i>-&gt;Trailingcomma(<i>[NEWVAL]</i>) <p>Controls whether a comma is added after the last element of an array or hash. Even when true, no comma is added between the last element of an array or hash and a closing bracket when they appear on the same line. The default is false.</p> </li> <li>$Data::Dumper::Purity <i>or</i> <i>$OBJ</i><i></i>-&gt;Purity(<i>[NEWVAL]</i>) <p>Controls the degree to which the output can be &quot;eval&quot;ed to recreate the supplied reference structures. Setting it to 1 will output additional perl statements that will correctly recreate nested references. The default is 0.</p> </li> <li>$Data::Dumper::Pad <i>or</i> <i>$OBJ</i><i></i>-&gt;Pad(<i>[NEWVAL]</i>) <p>Specifies the string that will be prefixed to every line of the output. Empty string by default.</p> </li> <li>$Data::Dumper::Varname <i>or</i> <i>$OBJ</i><i></i>-&gt;Varname(<i>[NEWVAL]</i>) <p>Contains the prefix to use for tagging variable names in the output. The default is &quot;VAR&quot;.</p> </li> <li>$Data::Dumper::Useqq <i>or</i> <i>$OBJ</i><i></i>-&gt;Useqq(<i>[NEWVAL]</i>) <p>When set, enables the use of double quotes for representing string values. Whitespace other than space will be represented as &quot;[\n\t\r]&quot;, &quot;unsafe&quot; characters will be backslashed, and unprintable characters will be output as quoted octal integers. The default is 0.</p> </li> <li>$Data::Dumper::Terse <i>or</i> <i>$OBJ</i><i></i>-&gt;Terse(<i>[NEWVAL]</i>) <p>When set, Data::Dumper will emit single, non-self-referential values as atoms/terms rather than statements. This means that the $VAR<i>n</i> names will be avoided where possible, but be advised that such output may not always be parseable by &quot;eval&quot;.</p> </li> <li>$Data::Dumper::Freezer <i>or</i> $<i>OBJ</i>-&gt;Freezer(<i>[NEWVAL]</i>) <p>Can be set to a method name, or to an empty string to disable the feature. Data::Dumper will invoke that method via the object before attempting to stringify it. This method can alter the contents of the object (if, for instance, it contains data allocated from C), and even rebless it in a different package. The client is responsible for making sure the specified method can be called via the object, and that the object ends up containing only perl data types after the method has been called. Defaults to an empty string.</p> <p>If an object does not support the method specified (determined using <b>UNIVERSAL::can()</b>) then the call will be skipped. If the method dies a warning will be generated.</p> </li> <li>$Data::Dumper::Toaster <i>or</i> $<i>OBJ</i>-&gt;Toaster(<i>[NEWVAL]</i>) <p>Can be set to a method name, or to an empty string to disable the feature. Data::Dumper will emit a method call for any objects that are to be dumped using the syntax &quot;bless(DATA, CLASS)-&gt;METHOD()&quot;. Note that this means that the method specified will have to perform any modifications required on the object (like creating new state within it, and/or reblessing it in a different package) and then return it. The client is responsible for making sure the method can be called via the object, and that it returns a valid object. Defaults to an empty string.</p> </li> <li>$Data::Dumper::Deepcopy <i>or</i> $<i>OBJ</i>-&gt;Deepcopy(<i>[NEWVAL]</i>) <p>Can be set to a boolean value to enable deep copies of structures. Cross-referencing will then only be done when absolutely essential (i.e., to break reference cycles). Default is 0.</p> </li> <li>$Data::Dumper::Quotekeys <i>or</i> $<i>OBJ</i>-&gt;Quotekeys(<i>[NEWVAL]</i>) <p>Can be set to a boolean value to control whether hash keys are quoted. A defined false value will avoid quoting hash keys when it looks like a simple string. Default is 1, which will always enclose hash keys in quotes.</p> </li> <li>$Data::Dumper::Bless <i>or</i> $<i>OBJ</i>-&gt;Bless(<i>[NEWVAL]</i>) <p>Can be set to a string that specifies an alternative to the &quot;bless&quot; builtin operator used to create objects. A function with the specified name should exist, and should accept the same arguments as the builtin. Default is &quot;bless&quot;.</p> </li> <li>$Data::Dumper::Pair <i>or</i> $<i>OBJ</i>-&gt;Pair(<i>[NEWVAL]</i>) <p>Can be set to a string that specifies the separator between hash keys and values. To dump nested hash, array and scalar values to JavaScript, use: &quot;$Data::Dumper::Pair = ' : ';&quot;. Implementing &quot;bless&quot; in JavaScript is left as an exercise for the reader. A function with the specified name exists, and accepts the same arguments as the builtin.</p> <p>Default is: &quot; =&gt; &quot;.</p> </li> <li>$Data::Dumper::Maxdepth <i>or</i> $<i>OBJ</i>-&gt;Maxdepth(<i>[NEWVAL]</i>) <p>Can be set to a positive integer that specifies the depth beyond which we don't venture into a structure. Has no effect when &quot;Data::Dumper::Purity&quot; is set. (Useful in debugger when we often don't want to see more than enough). Default is 0, which means there is no maximum depth.</p> </li> <li>$Data::Dumper::Maxrecurse <i>or</i> $<i>OBJ</i>-&gt;Maxrecurse(<i>[NEWVAL]</i>) <p>Can be set to a positive integer that specifies the depth beyond which recursion into a structure will throw an exception. This is intended as a security measure to prevent perl running out of stack space when dumping an excessively deep structure. Can be set to 0 to remove the limit. Default is 1000.</p> </li> <li>$Data::Dumper::Useperl <i>or</i> $<i>OBJ</i>-&gt;Useperl(<i>[NEWVAL]</i>) <p>Can be set to a boolean value which controls whether the pure Perl implementation of &quot;Data::Dumper&quot; is used. The &quot;Data::Dumper&quot; module is a dual implementation, with almost all functionality written in both pure Perl and also in XS ('C'). Since the XS version is much faster, it will always be used if possible. This option lets you override the default behavior, usually for testing purposes only. Default is 0, which means the XS implementation will be used if possible.</p> </li> <li>$Data::Dumper::Sortkeys <i>or</i> $<i>OBJ</i>-&gt;Sortkeys(<i>[NEWVAL]</i>) <p>Can be set to a boolean value to control whether hash keys are dumped in sorted order. A true value will cause the keys of all hashes to be dumped in Perl's default sort order. Can also be set to a subroutine reference which will be called for each hash that is dumped. In this case &quot;Data::Dumper&quot; will call the subroutine once for each hash, passing it the reference of the hash. The purpose of the subroutine is to return a reference to an array of the keys that will be dumped, in the order that they should be dumped. Using this feature, you can control both the order of the keys, and which keys are actually used. In other words, this subroutine acts as a filter by which you can exclude certain keys from being dumped. Default is 0, which means that hash keys are not sorted.</p> </li> <li>$Data::Dumper::Deparse <i>or</i> $<i>OBJ</i>-&gt;Deparse(<i>[NEWVAL]</i>) <p>Can be set to a boolean value to control whether code references are turned into perl source code. If set to a true value, &quot;B::Deparse&quot; will be used to get the source of the code reference. In older versions, using this option imposed a significant performance penalty when dumping parts of a data structure other than code references, but that is no longer the case.</p> <p>Caution : use this option only if you know that your coderefs will be properly reconstructed by &quot;B::Deparse&quot;.</p> </li> <li>$Data::Dumper::Sparseseen <i>or</i> $<i>OBJ</i>-&gt;Sparseseen(<i>[NEWVAL]</i>) <p>By default, Data::Dumper builds up the &quot;seen&quot; hash of scalars that it has encountered during serialization. This is very expensive. This seen hash is necessary to support and even just detect circular references. It is exposed to the user via the Seen() call both for writing and reading.</p> <p>If you, as a user, do not need explicit access to the &quot;seen&quot; hash, then you can set the &quot;Sparseseen&quot; option to allow Data::Dumper to eschew building the &quot;seen&quot; hash for scalars that are known not to possess more than one reference. This speeds up serialization considerably if you use the XS implementation.</p> <p>Note: If you turn on &quot;Sparseseen&quot;, then you must not rely on the content of the seen hash since its contents will be an implementation detail!</p> </li>
</ul> <h3>Exports</h3>
<dl> 
<dt>Dumper</dt> 

</dl> <h2>EXAMPLES</h2>
<p>Run these code snippets to get a quick feel for the behavior of this module. When you are through with these examples, you may want to add or change the various configuration variables described above, to see their behavior. (See the testsuite in the Data::Dumper distribution for more examples.)</p>

<pre>    use Data::Dumper;
    package Foo;
    sub new {bless {'a' =&gt; 1, 'b' =&gt; sub { return &quot;foo&quot; }}, $_[0]};
    package Fuz;                       # a weird REF-REF-SCALAR object
    sub new {bless \($_ = \ 'fu\'z'), $_[0]};
    package main;
    $foo = Foo-&gt;new;
    $fuz = Fuz-&gt;new;
    $boo = [ 1, [], &quot;abcd&quot;, \*foo,
             {1 =&gt; 'a', 023 =&gt; 'b', 0x45 =&gt; 'c'},
             \\&quot;p\q\'r&quot;, $foo, $fuz];
    ########
    # simple usage
    ########
    $bar = eval(Dumper($boo));
    print($@) if $@;
    print Dumper($boo), Dumper($bar);  # pretty print (no array indices)
    $Data::Dumper::Terse = 1;        # don't output names where feasible
    $Data::Dumper::Indent = 0;       # turn off all pretty print
    print Dumper($boo), &quot;\n&quot;;
    $Data::Dumper::Indent = 1;       # mild pretty print
    print Dumper($boo);
    $Data::Dumper::Indent = 3;       # pretty print with array indices
    print Dumper($boo);
    $Data::Dumper::Useqq = 1;        # print strings in double quotes
    print Dumper($boo);
    $Data::Dumper::Pair = &quot; : &quot;;     # specify hash key/value separator
    print Dumper($boo);
    ########
    # recursive structures
    ########
    @c = ('c');
    $c = \@c;
    $b = {};
    $a = [1, $b, $c];
    $b-&gt;{a} = $a;
    $b-&gt;{b} = $a-&gt;[1];
    $b-&gt;{c} = $a-&gt;[2];
    print Data::Dumper-&gt;Dump([$a,$b,$c], [qw(a b c)]);
    $Data::Dumper::Purity = 1;         # fill in the holes for eval
    print Data::Dumper-&gt;Dump([$a, $b], [qw(*a b)]); # print as @a
    print Data::Dumper-&gt;Dump([$b, $a], [qw(*b a)]); # print as %b
    $Data::Dumper::Deepcopy = 1;       # avoid cross-refs
    print Data::Dumper-&gt;Dump([$b, $a], [qw(*b a)]);
    $Data::Dumper::Purity = 0;         # avoid cross-refs
    print Data::Dumper-&gt;Dump([$b, $a], [qw(*b a)]);
    ########
    # deep structures
    ########
    $a = &quot;pearl&quot;;
    $b = [ $a ];
    $c = { 'b' =&gt; $b };
    $d = [ $c ];
    $e = { 'd' =&gt; $d };
    $f = { 'e' =&gt; $e };
    print Data::Dumper-&gt;Dump([$f], [qw(f)]);
    $Data::Dumper::Maxdepth = 3;       # no deeper than 3 refs down
    print Data::Dumper-&gt;Dump([$f], [qw(f)]);
    ########
    # object-oriented usage
    ########
    $d = Data::Dumper-&gt;new([$a,$b], [qw(a b)]);
    $d-&gt;Seen({'*c' =&gt; $c});            # stash a ref without printing it
    $d-&gt;Indent(3);
    print $d-&gt;Dump;
    $d-&gt;Reset-&gt;Purity(0);              # empty the seen cache
    print join &quot;----\n&quot;, $d-&gt;Dump;
    ########
    # persistence
    ########
    package Foo;
    sub new { bless { state =&gt; 'awake' }, shift }
    sub Freeze {
        my $s = shift;
        print STDERR &quot;preparing to sleep\n&quot;;
        $s-&gt;{state} = 'asleep';
        return bless $s, 'Foo::ZZZ';
    }
    package Foo::ZZZ;
    sub Thaw {
        my $s = shift;
        print STDERR &quot;waking up\n&quot;;
        $s-&gt;{state} = 'awake';
        return bless $s, 'Foo';
    }
    package main;
    use Data::Dumper;
    $a = Foo-&gt;new;
    $b = Data::Dumper-&gt;new([$a], ['c']);
    $b-&gt;Freezer('Freeze');
    $b-&gt;Toaster('Thaw');
    $c = $b-&gt;Dump;
    print $c;
    $d = eval $c;
    print Data::Dumper-&gt;Dump([$d], ['d']);
    ########
    # symbol substitution (useful for recreating CODE refs)
    ########
    sub foo { print &quot;foo speaking\n&quot; }
    *other = \&amp;foo;
    $bar = [ \&amp;other ];
    $d = Data::Dumper-&gt;new([\&amp;other,$bar],['*other','bar']);
    $d-&gt;Seen({ '*foo' =&gt; \&amp;foo });
    print $d-&gt;Dump;
    ########
    # sorting and filtering hash keys
    ########
    $Data::Dumper::Sortkeys = \&amp;my_filter;
    my $foo = { map { (ord, &quot;$_$_$_&quot;) } 'I'..'Q' };
    my $bar = { %$foo };
    my $baz = { reverse %$foo };
    print Dumper [ $foo, $bar, $baz ];
    sub my_filter {
        my ($hash) = @_;
        # return an array ref containing the hash keys to dump
        # in the order that you want them to be dumped
        return [
          # Sort the keys of %$foo in reverse numeric order
            $hash eq $foo ? (sort {$b &lt;=&gt; $a} keys %$hash) :
          # Only dump the odd number keys of %$bar
            $hash eq $bar ? (grep {$_ % 2} keys %$hash) :
          # Sort keys in default order for all other hashes
            (sort keys %$hash)
        ];
    }
</pre> <h2>BUGS</h2>
<p>Due to limitations of Perl subroutine call semantics, you cannot pass an array or hash. Prepend it with a &quot;\&quot; to pass its reference instead. This will be remedied in time, now that Perl has subroutine prototypes. For now, you need to use the extended usage form, and prepend the name with a &quot;*&quot; to output it as a hash or array.</p>
<p>&quot;Data::Dumper&quot; cheats with CODE references. If a code reference is encountered in the structure being processed (and if you haven't set the &quot;Deparse&quot; flag), an anonymous subroutine that contains the string '&quot;DUMMY&quot;' will be inserted in its place, and a warning will be printed if &quot;Purity&quot; is set. You can &quot;eval&quot; the result, but bear in mind that the anonymous sub that gets created is just a placeholder. Even using the &quot;Deparse&quot; flag will in some cases produce results that behave differently after being passed to &quot;eval&quot;; see the documentation for B::Deparse.</p>
<p>SCALAR objects have the weirdest looking &quot;bless&quot; workaround.</p> <h3>NOTE</h3>
<p>Different runs of Perl will have different ordering of hash keys. The change was done for greater security, see &quot;Algorithmic Complexity Attacks&quot; in perlsec. This means that different runs of Perl will have different Data::Dumper outputs if the data contains hashes. If you need to have identical Data::Dumper outputs from different runs of Perl, use the environment variable PERL_HASH_SEED, see &quot;PERL_HASH_SEED&quot; in perlrun. Using this restores the old (platform-specific) ordering: an even prettier solution might be to use the &quot;Sortkeys&quot; filter of Data::Dumper.</p> <h2>AUTHOR</h2>
<p>Gurusamy Sarathy gsar@activestate.com</p>
<p>Copyright (c) 1996-2019 Gurusamy Sarathy. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>VERSION</h2>
<p>Version 2.191</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
