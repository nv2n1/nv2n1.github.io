---
title: "Inline::C(3)"
name: "inline-c"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-c/"
description: "Inline::C – C Language Support for Inline"
---

<p>Inline::C – C Language Support for Inline</p> <h2>VERSION</h2>
<p>This document describes Inline::C version <b>0.82</b>.</p> <h2>DESCRIPTION</h2>
<p>&quot;Inline::C&quot; is a module that allows you to write Perl subroutines in C. Since version 0.30 the Inline module supports multiple programming languages and each language has its own support module. This document describes how to use Inline with the C programming language. It also goes a bit into Perl C internals.</p>
<p>If you want to start working with programming examples right away, check out Inline::C::Cookbook. For more information on Inline in general, see Inline.</p> <h2>USAGE</h2>
<p>You never actually use &quot;Inline::C&quot; directly. It is just a support module for using &quot;Inline.pm&quot; with C. So the usage is always:</p>

<pre>    use Inline C =&gt; ...;
</pre>
<p>or</p>

<pre>    bind Inline C =&gt; ...;
</pre> <h2>FUNCTION DEFINITIONS</h2>
<p>The Inline grammar for C recognizes certain function definitions (or signatures) in your C code. If a signature is recognized by Inline, then it will be available in Perl-space. That is, Inline will generate the &quot;glue&quot; necessary to call that function as if it were a Perl subroutine. If the signature is not recognized, Inline will simply ignore it, with no complaints. It will not be available from Perl-space, although it <i>will</i> be available from C-space.</p>
<p>Inline looks for ANSI/prototype style function definitions. They must be of the form:</p>

<pre>    return-type function-name ( type-name-pairs ) { ... }
</pre>
<p>The most common types are: &quot;int&quot;, &quot;long&quot;, &quot;double&quot;, &quot;char*&quot;, and &quot;SV*&quot;. But you can use any type for which Inline can find a typemap. Inline uses the &quot;typemap&quot; file distributed with Perl as the default. You can specify more typemaps with the &quot;typemaps&quot; configuration option.</p>
<p>A return type of &quot;void&quot; may also be used. The following are examples of valid function definitions.</p>

<pre>    int Foo(double num, char* str) {
    void Foo(double num, char* str) {
    void Foo(SV*, ...) {
    long Foo(int i, int j, ...) {
    SV* Foo(void) { # 'void' arg invalid with the ParseRecDescent parser.
                    # Works only with the ParseRegExp parser.
                    # See the section on `using` (below).
    SV* Foo() {  # Alternative to specifying 'void' arg. Is valid with
                 # both the ParseRecDescent and ParseRegExp parsers.
</pre>
<p>The following definitions would not be recognized:</p>

<pre>    Foo(int i) {               # no return type
    int Foo(float f) {         # no (default) typemap for float
    int Foo(num, str) double num; char* str; {
</pre>
<p>Notice that Inline only looks for function <i>definitions</i>, not function <i>prototypes</i>. Definitions are the syntax directly preceding a function body. Also Inline does not scan external files, like headers. Only the code passed to Inline is used to create bindings; although other libraries can linked in, and called from C-space.</p> <h2>C CONFIGURATION OPTIONS</h2>
<p>For information on how to specify Inline configuration options, see Inline. This section describes each of the configuration options available for C. Most of the options correspond either to MakeMaker or XS options of the same name. See ExtUtils::MakeMaker and perlxs.</p>
<dl> 
<dt>&quot;auto_include&quot;</dt> 
<dd>Specifies extra statements to automatically included. They will be added onto the defaults. A newline char will be automatically added.  <pre>    use Inline C =&gt; config =&gt; auto_include =&gt; '#include &quot;yourheader.h&quot;';
    </pre> </dd> 
<dt>&quot;autowrap&quot;</dt> 
<dd>If you &quot;enable =&gt; autowrap&quot;, Inline::C will parse function declarations (prototype statements) in your C code. For each declaration it can bind to, it will create a dummy wrapper that will call the real function which may be in an external library. This is a nice convenience for functions that would otherwise just require an empty wrapper function. <p>This is similar to the base functionality you get from &quot;h2xs&quot;. It can be very useful for binding to external libraries.</p> </dd> 
<dt>&quot;boot&quot;</dt> 
<dd>Specifies C code to be executed in the XS &quot;BOOT&quot; section. Corresponds to the XS parameter.</dd> 
<dt>&quot;cc&quot;</dt> 
<dd>Specify which compiler to use.</dd> 
<dt>&quot;ccflags&quot;</dt> 
<dd>Specify compiler flags - same as ExtUtils::MakeMaker's &quot;CCFLAGS&quot; option. Whatever gets specified here replaces the default $Config{ccflags}. Often, you'll want to add an extra flag or two without clobbering the default flags in which case you could instead use &quot;ccflagsex&quot; (see below) or, if Config.pm has already been loaded:  <pre>    use Inline C =&gt; Config =&gt; ccflags =&gt; $Config{ccflags} . &quot; -DXTRA -DTOO&quot;;
    </pre> </dd> 
<dt>&quot;ccflagsex&quot;</dt> 
<dd>Extend compiler flags. Sets &quot;CCFLAGS&quot; to $Config{ccflags} followed by a space, followed by the specified value:  <pre>    use Inline C =&gt; config =&gt; ccflagsex =&gt; &quot;-DXTRA -DTOO&quot;;
    </pre> </dd> 
<dt>&quot;cppflags&quot;</dt> 

</dl>
<p>Specify preprocessor flags. Passed to &quot;cpp&quot; C preprocessor by Preprocess() in Inline::Filters.</p>

<pre>    use Inline C =&gt; &lt;&lt;'END',
        CPPFLAGS =&gt; ' -DPREPROCESSOR_DEFINE',
        FILTERS =&gt; 'Preprocess';
    use Inline C =&gt; &lt;&lt;'END',
        CPPFLAGS =&gt; ' -DPREPROCESSOR_DEFINE=4321',
        FILTERS =&gt; 'Preprocess';
</pre>
<dl> 
<dt>&quot;filters&quot;</dt> 
<dd>Allows you to specify a list of source code filters. If more than one is requested, be sure to group them with an array ref. The filters can either be subroutine references or names of filters provided by the supplementary Inline::Filters module. <p>Your source code will be filtered just before it is parsed by Inline. The MD5 fingerprint is generated before filtering. Source code filters can be used to do things like stripping out POD documentation, pre-expanding &quot;#include&quot; statements or whatever else you please. For example:</p>  <pre>    use Inline C =&gt; DATA =&gt;
               filters =&gt; [Strip_POD =&gt; \&amp;MyFilter =&gt; Preprocess ];
    </pre> <p>Filters are invoked in the order specified. See Inline::Filters for more information.</p> <p>If a filter is an array reference, it is assumed to be a usage of a filter plug- in named by the first element of that array reference. The rest of the elements of the array reference are used as arguments to the filter. For example, consider a &quot;filters&quot; parameter like this:</p>  <pre>    use Inline C =&gt; DATA =&gt; filters =&gt; [ [ Ragel =&gt; '-G2' ] ];
    </pre> <p>In order for Inline::C to process this filter, it will attempt to require the module Inline::Filters::Ragel and will then call the &quot;filter&quot; function in that package with the argument '-G2'. This function will return the actual filtering function.</p> </dd> 
<dt>&quot;inc&quot;</dt> 
<dd>Specifies an include path to use. Corresponds to the MakeMaker parameter. Expects a fully qualified path.  <pre>    use Inline C =&gt; config =&gt; inc =&gt; '-I/inc/path';
    </pre> </dd> 
<dt>&quot;ld&quot;</dt> 
<dd>Specify which linker to use.</dd> 
<dt>&quot;lddlflags&quot;</dt> 
<dd>Specify which linker flags to use. <p>NOTE: These flags will completely override the existing flags, instead of <br/> just adding to them. So if you need to use those too, you must <br/> respecify them here.</p> </dd> 
<dt>&quot;libs&quot;</dt> 
<dd>Specifies external libraries that should be linked into your code. Corresponds to the MakeMaker parameter. Provide a fully qualified path with the &quot;-L&quot; switch if the library is in a location where it won't be found automatically.  <pre>    use Inline C =&gt; config =&gt; libs =&gt; '-lyourlib';
    </pre> <p>or</p>  <pre>    use Inline C =&gt; config =&gt; libs =&gt; '-L/your/path -lyourlib';
    </pre> </dd> 
<dt>&quot;make&quot;</dt> 
<dd>Specify the name of the 'make' utility to use.</dd> 
<dt>&quot;myextlib&quot;</dt> 
<dd>Specifies a user compiled object that should be linked in. Corresponds to the MakeMaker parameter. Expects a fully qualified path.  <pre>    use Inline C =&gt; config =&gt; myextlib =&gt; '/your/path/yourmodule.so';
    </pre> </dd> 
<dt>&quot;optimize&quot;</dt> 
<dd>This controls the MakeMaker &quot;OPTIMIZE&quot; setting. By setting this value to '-g', you can turn on debugging support for your Inline extensions. This will allow you to be able to set breakpoints in your C code using a debugger like gdb.</dd> 
<dt>&quot;prefix&quot;</dt> 
<dd>Specifies a prefix that will be automatically stripped from C functions when they are bound to Perl. Useful for creating wrappers for shared library API-s, and binding to the original names in Perl. Also useful when names conflict with Perl internals. Corresponds to the XS parameter.  <pre>    use Inline C =&gt; config =&gt; prefix =&gt; 'ZLIB_';
    </pre> </dd> 
<dt>&quot;pre_head&quot;</dt> 
<dd>Specifies code that will precede the inclusion of all files specified in &quot;auto_include&quot; (ie &quot;EXTERN.h&quot;, &quot;perl.h&quot;, &quot;XSUB.h&quot;, &quot;INLINE.h&quot; and anything else that might have been added to &quot;auto_include&quot; by the user). If the specified value identifies a file, the contents of that file will be inserted, otherwise the specified value is inserted.  <pre>    use Inline C =&gt; config =&gt; pre_head =&gt; $code_or_filename;
    </pre> </dd> 
<dt>&quot;prototype&quot;</dt> 
<dd>Corresponds to the XS keyword 'PROTOTYPE'. See the perlxs documentation for both 'PROTOTYPES' and 'PROTOTYPE'. As an example, the following will set the PROTOTYPE of the 'foo' function to '$', and disable prototyping for the 'bar' function.  <pre>    use Inline C =&gt; config =&gt; prototype =&gt; {foo =&gt; '$', bar =&gt; 'DISABLE'}
    </pre> </dd> 
<dt>&quot;prototypes&quot;</dt> 
<dd>Corresponds to the XS keyword 'PROTOTYPES'. Can take only values of 'ENABLE' or 'DISABLE'. (Contrary to XS, default value is 'DISABLE'). See the perlxs documentation for both 'PROTOTYPES' and 'PROTOTYPE'.  <pre>    use Inline C =&gt; config =&gt; prototypes =&gt; 'ENABLE';
    </pre> </dd> 
<dt>&quot;typemaps&quot;</dt> 
<dd>Specifies extra typemap files to use. These types will modify the behaviour of the C parsing. Corresponds to the MakeMaker parameter. Specify either a fully qualified path or a path relative to the cwd (ie relative to what the cwd is at the time the script is loaded).  <pre>    use Inline C =&gt; config =&gt; typemaps =&gt; '/your/path/typemap';
    </pre> </dd> 
<dt>&quot;using&quot;</dt> 
<dd>Specifies which parser to use. The default is Inline::C::Parser::RecDescent, which uses the Parse::RecDescent module. <p>The other options are &quot;::Parser::Pegex&quot; and &quot;::Parser::RegExp&quot;, which uses the Inline::C::Parser::Pegex and Inline::C::Parser::RegExp modules that ship with Inline::C.</p>  <pre>    use Inline C =&gt; config =&gt; using =&gt; '::Parser::Pegex';
    </pre> <p>Note that the following old options are deprecated, but still work at this time:</p> </dd>
</dl> <ul> <li>&quot;ParseRecDescent&quot;</li> <li>&quot;ParseRegExp&quot;</li> <li>&quot;ParsePegex&quot;</li>
</ul>  <h2>C-PERL BINDINGS</h2>
<p>This section describes how the &quot;Perl&quot; variables get mapped to &quot;C&quot; variables and back again.</p>
<p>First, you need to know how &quot;Perl&quot; passes arguments back and forth to subroutines. Basically it uses a stack (also known as the <b>Stack</b>). When a sub is called, all of the parenthesized arguments get expanded into a list of scalars and pushed onto the <b>Stack</b>. The subroutine then pops all of its parameters off of the <b>Stack</b>. When the sub is done, it pushes all of its return values back onto the <b>Stack</b>.</p>
<p>The <b>Stack</b> is an array of scalars known internally as &quot;SV&quot;'s. The <b>Stack</b> is actually an array of <b>pointers to SV</b> or &quot;SV*&quot;; therefore every element of the <b>Stack</b> is natively a &quot;SV*&quot;. For <i>FMTYEWTK</i> about this, read &quot;perldoc perlguts&quot;.</p>
<p>So back to variable mapping. XS uses a thing known as &quot;typemaps&quot; to turn each &quot;SV*&quot; into a &quot;C&quot; type and back again. This is done through various XS macro calls, casts and the Perl API. See &quot;perldoc perlapi&quot;. XS allows you to define your own typemaps as well for fancier non-standard types such as &quot;typedef&quot;- ed structs.</p>
<p>Inline uses the default Perl typemap file for its default types. This file is called &quot;/usr/local/lib/perl5/5.6.1/ExtUtils/typemap&quot;, or something similar, depending on your Perl installation. It has definitions for over 40 types, which are automatically used by Inline. (You should probably browse this file at least once, just to get an idea of the possibilities.)</p>
<p>Inline parses your code for these types and generates the XS code to map them. The most commonly used types are:</p>
<ul> <li>&quot;int&quot;</li> <li>&quot;long&quot;</li> <li>&quot;double&quot;</li> <li>&quot;char*&quot;</li> <li>&quot;void&quot;</li> <li>&quot;SV*&quot;</li>
</ul>
<p>If you need to deal with a type that is not in the defaults, just use the generic &quot;SV*&quot; type in the function definition. Then inside your code, do the mapping yourself. Alternatively, you can create your own typemap files and specify them using the &quot;typemaps&quot; configuration option.</p>
<p>A return type of &quot;void&quot; has a special meaning to Inline. It means that you plan to push the values back onto the <b>Stack</b> yourself. This is what you need to do to return a list of values. If you really don't want to return anything (the traditional meaning of &quot;void&quot;) then simply don't push anything back.</p>
<p>If ellipsis or &quot;...&quot; is used at the end of an argument list, it means that any number of &quot;SV*&quot;s may follow. Again you will need to pop the values off of the &quot;Stack&quot; yourself.</p>
<p>See &quot;EXAMPLES&quot; below.</p> <h2>THE INLINE STACK MACROS</h2>
<p>When you write Inline C, the following lines are automatically prepended to your code (by default):</p>

<pre>    #include &quot;EXTERN.h&quot;
    #include &quot;perl.h&quot;
    #include &quot;XSUB.h&quot;
    #include &quot;INLINE.h&quot;
</pre>
<p>The file &quot;INLINE.h&quot; defines a set of macros that are useful for handling the Perl Stack from your C functions.</p>
<dl> 
<dt>&quot;Inline_Stack_Vars&quot;</dt> 
<dd>You'll need to use this one, if you want to use the others. It sets up a few local variables: &quot;sp&quot;, &quot;items&quot;, &quot;ax&quot; and &quot;mark&quot;, for use by the other macros. It's not important to know what they do, but I mention them to avoid possible name conflicts. <p>NOTE: Since this macro declares variables, you'll need to put it with your <br/> other variable declarations at the top of your function. It must <br/> come before any executable statements and before any other <br/> &quot;Inline_Stack&quot; macros.</p> </dd> 
<dt>&quot;Inline_Stack_Items&quot;</dt> 
<dd>Returns the number of arguments passed in on the Stack.</dd> 
<dt>Inline_Stack_Item(i)</dt> 
<dd>Refers to a particular &quot;SV*&quot; in the Stack, where &quot;i&quot; is an index number starting from zero. Can be used to get or set the value.</dd> 
<dt>&quot;Inline_Stack_Reset&quot;</dt> 
<dd>Use this before pushing anything back onto the Stack. It resets the internal Stack pointer to the beginning of the Stack.</dd> 
<dt>Inline_Stack_Push(sv)</dt> 
<dd>Push a return value back onto the Stack. The value must be of type &quot;SV*&quot;.</dd> 
<dt>&quot;Inline_Stack_Done&quot;</dt> 
<dd>After you have pushed all of your return values, you must call this macro.</dd> 
<dt>Inline_Stack_Return(n)</dt> 
<dd>Return &quot;n&quot; items on the Stack.</dd> 
<dt>&quot;Inline_Stack_Void&quot;</dt> 
<dd>A special macro to indicate that you really don't want to return anything. Same as:  <pre>    Inline_Stack_Return(0);
    </pre> <p>Please note that this macro actually <b>returns</b> from your function.</p> </dd>
</dl>
<p>Each of these macros is available in 3 different styles to suit your coding tastes. The following macros are equivalent.</p>

<pre>    Inline_Stack_Vars
    inline_stack_vars
    INLINE_STACK_VARS
</pre>
<p>All of this functionality is available through XS macro calls as well. So why duplicate the functionality? There are a few reasons why I decided to offer this set of macros. First, as a convenient way to access the Stack. Second, for consistent, self documenting, non-cryptic coding. Third, for future compatibility. It occurred to me that if a lot of people started using XS macros for their C code, the interface might break under Perl6. By using this set, hopefully I will be able to insure future compatibility of argument handling.</p>
<p>Of course, if you use the rest of the Perl API, your code will most likely break under Perl6. So this is not a 100% guarantee. But since argument handling is the most common interface you're likely to use, it seemed like a wise thing to do.</p> <h2>WRITING C SUBROUTINES</h2>
<p>The definitions of your C functions will fall into one of the following four categories. For each category there are special considerations.</p>
<dl> 
<dt>&quot;int Foo(int arg1, char* arg2, SV* arg3) {&quot;</dt> 
<dd>This is the simplest case. You have a non &quot;void&quot; return type and a fixed length argument list. You don't need to worry about much. All the conversions will happen automatically.</dd> 
<dt>&quot;void Foo(int arg1, char* arg2, SV* arg3) {&quot;</dt> 
<dd>In this category you have a &quot;void&quot; return type. This means that either you want to return nothing, or that you want to return a list. In the latter case you'll need to push values onto the <b>Stack</b> yourself. There are a few Inline macros that make this easy. Code something like this:  <pre>    int i, max; SV* my_sv[10];
    Inline_Stack_Vars;
    Inline_Stack_Reset;
    for (i = 0; i &lt; max; i++)
      Inline_Stack_Push(my_sv[i]);
    Inline_Stack_Done;
    </pre> <p>After resetting the Stack pointer, this code pushes a series of return values. At the end it uses &quot;Inline_Stack_Done&quot; to mark the end of the return stack.</p> <p>If you really want to return nothing, then don't use the &quot;Inline_Stack_&quot; macros. If you must use them, then set use &quot;Inline_Stack_Void&quot; at the end of your function.</p> </dd> 
<dt>&quot;char* Foo(SV* arg1, ...) {&quot;</dt> 
<dd>In this category you have an unfixed number of arguments. This means that you'll have to pop values off the <b>Stack</b> yourself. Do it like this:  <pre>    int i;
    Inline_Stack_Vars;
    for (i = 0; i &lt; Inline_Stack_Items; i++)
      handle_sv(Inline_Stack_Item(i));
    </pre> <p>The return type of Inline_Stack_Item(i) is &quot;SV*&quot;.</p> </dd> 
<dt>&quot;void* Foo(SV* arg1, ...) {&quot;</dt> 
<dd>In this category you have both a &quot;void&quot; return type and an unfixed number of arguments. Just combine the techniques from Categories 3 and 4.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are a few examples. Each one is a complete program that you can try running yourself. For many more examples see Inline::C::Cookbook.</p> <h3>Example #1 - Greetings</h3>
<p>This example will take one string argument (a name) and print a greeting. The function is called with a string and with a number. In the second case the number is forced to a string.</p>
<p>Notice that you do not need to &quot;#include &lt;stdio.h&quot;&gt;. The &quot;perl.h&quot; header file which gets included by default, automatically loads the standard C header files for you.</p>

<pre>    use Inline 'C';
    greet('Ingy');
    greet(42);
    __END__
    __C__
    void greet(char* name) {
      printf(&quot;Hello %s!\n&quot;, name);
    }
</pre> <h3>Example #2 - and Salutations</h3>
<p>This is similar to the last example except that the name is passed in as a &quot;SV*&quot; (pointer to Scalar Value) rather than a string (&quot;char*&quot;). That means we need to convert the &quot;SV&quot; to a string ourselves. This is accomplished using the &quot;SvPVX&quot; function which is part of the &quot;Perl&quot; internal API. See &quot;perldocperlapi&quot; for more info.</p>
<p>One problem is that &quot;SvPVX&quot; doesn't automatically convert strings to numbers, so we get a little surprise when we try to greet 42. The program segfaults, a common occurrence when delving into the guts of Perl.</p>

<pre>    use Inline 'C';
    greet('Ingy');
    greet(42);
    __END__
    __C__
    void greet(SV* sv_name) {
      printf(&quot;Hello %s!\n&quot;, SvPVX(sv_name));
    }
</pre> <h3>Example #3 - Fixing the problem</h3>
<p>We can fix the problem in Example #2 by using the &quot;SvPV&quot; function instead. This function will stringify the &quot;SV&quot; if it does not contain a string. &quot;SvPV&quot; returns the length of the string as it's second parameter. Since we don't care about the length, we can just put &quot;PL_na&quot; there, which is a special variable designed for that purpose.</p>

<pre>    use Inline 'C';
    greet('Ingy');
    greet(42);
    __END__
    __C__
    void greet(SV* sv_name) {
      printf(&quot;Hello %s!\n&quot;, SvPV(sv_name, PL_na));
    }
</pre> <h2>SEE ALSO</h2>
<p>For general information about Inline see Inline.</p>
<p>For sample programs using Inline with C see Inline::C::Cookbook.</p>
<p>For information on supported languages and platforms see Inline-Support.</p>
<p>For information on writing your own Inline Language Support Module, see Inline-API.</p>
<p>Inline's mailing list is inline@perl.org</p>
<p>To subscribe, send email to inline-subscribe@perl.org</p> <h2>BUGS AND DEFICIENCIES</h2>
<p>If you use C function names that happen to be used internally by Perl, you will get a load error at run time. There is currently no functionality to prevent this or to warn you. For now, a list of Perl's internal symbols is packaged in the Inline module distribution under the filename 'symbols.perl'. Avoid using these in your code.</p> <h2>AUTHORS</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p>
<p>Sisyphus &lt;sisyphus@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2000-2022. Ingy döt Net.</p>
<p>Copyright 2008, 2010-2014. Sisyphus.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
