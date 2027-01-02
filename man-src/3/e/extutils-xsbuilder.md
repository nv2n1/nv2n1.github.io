---
title: "ExtUtils::XSBuilder(3)"
name: "extutils-xsbuilder"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xsbuilder/"
description: "ExtUtils::XSBuilder – Automatic Perl XS glue code generation"
---

<p>ExtUtils::XSBuilder – Automatic Perl XS glue code generation</p> <h2>DESCRIPTION</h2>
<p>ExtUtils::XSBuilder is a set modules to parse C header files and create XS glue code and documentation out of it. Idealy this allows to &quot;write&quot; an interface to a C library without coding a line. Since no C API is ideal, some adjuments are necessary most of the time. So to use this module you must still be familiar with C and XS programming, but it removes a lot of stupid work and copy &amp; paste from you. Also when the C API changes, most of the time you only have to rerun XSBuilder to get your new Perl API.</p>
<p>The creation process takes place in the following steps:</p> <h3>Derive a class from ExtUtils::XSBuilder::ParseSource</h3>
<p>This class must override some methods to tell XSBuilder which C header files to parse and some other necessary parameters. You need at least to override the &quot;package&quot; method to give the name of the package you want to create and either the &quot;find_includes&quot; method which returns all C header files to parse, or the &quot;include_dirs&quot; method to return a list of all directories which should be scanned for C header files.</p>
<p>Of course there are more methods you can overide. See ExtUtils::XSBuilder::ParseSource for a full list of overrideable methods.</p> <h3>Scan the source files</h3>
<p>If your derived class is called MyClass::ParseSource you simply start the source scan with</p>

<pre>    perl -MMyClass::ParseSource -e 'MyClass::ParseSource-&gt;run'
</pre>
<p>You may also put this into a small script to ease usage, set the Perl libpath, etc.</p>
<p>During the source scan, XSBuilder creates a set of tables which contain the results of parsing. If you haven't changed the default locations in your subclass, these tables are created under &quot;xs/tables&quot;, followed by the name of the module returned by the &quot;package&quot; method you created. There you will find four generated modules: &quot;FunctionTable.pm&quot;, which holds the function declarations; &quot;StructureTable.pm&quot;, which holds the structures; &quot;ConstantTable.pm&quot;, which contains constants found in the header files; and &quot;CallbackTable.pm&quot;, which contains definitions for callback types.</p>
<p>Since source scanning may take some time, we create intermediate tables and transform them into XS code later, rather than creating XS code directly. Since we save the result, we can avoid rescanning the source files as long as they don't change.</p> <h3>Derive a class from ExtUtils::XSBuilder::WrapXS</h3>
<p>The WrapXS class is responsible for taking the information generated both from the source files and from the map files (see below) to create the XS code. As with the ParseSource class, you must override this method with your own implementaion, to tell WrapXS what to do.</p>
<p>See ExtUtils::XSBuilder::WrapXS for a list of overrideable methods.</p> <h3>Create map files</h3>
<p>XSBuilder will not automatically create XS functions for all C functions and structures. You must provide hints in order for the XS files to be created properly. The map files are the mechanism to provide these hints. By default, the map files are found under &quot;xs/maps&quot;. There are four map types, &quot;types&quot;, &quot;functions&quot;, &quot;structures&quot;, and &quot;callbacks&quot;. Each map file is named with a user selectable prefix (e.g. &quot;foo&quot;,) followed by an underscore, the map type name, and the map extension &quot;.map&quot;. For example, hints for functions relating to error processing in your source may be contained in a map file named &quot;error_functions.map&quot;.</p>
<dl> 
<dt>foo_types.map</dt> 
<dd>Contains the mapping from C types to Perl classes.</dd> 
<dt>foo_functions.map</dt> 
<dd>Contains the mapping from C functions to Perl functions. Can be used to reorder arguments, tell XSBuilder which arguments are actualy return values and in which Perl package the function will be created.</dd> 
<dt>foo_structures.map</dt> 
<dd>Contains the mapping from C structures to Perl classes and defines for which classes the access methods should be created. You can also specify if you want a &quot;new&quot; method for the class.</dd> 
<dt>foo_callbacks.map</dt> 
<dd>Contains the mapping form C callback functions to Perl callback functions. Can be used to reorder arguments, tell XSBuilder which arguments are return values, and in which Perl package the functions will be created.</dd>
</dl>
<p>For a detailed description of the map file formats see below.</p>
<p>To have a starting point, XSBuilder is able to create default map files which simply include all types, functions and structures. You can recreate the map files anytime and XSBuilder will append all items which are not already in the map files.</p>
<p>First copy the _types.map file from the xsbuilder directory to your maps directory. This file contains the standard mapping for some basic types.</p>
<p>If, for example, your derived class is called MyClass::WrapXS, you simply start the creation/update of the map files with</p>

<pre>    perl -MMyClass::WrapXS -e 'MyClass::WrapXS-&gt;checkmaps(&quot; &quot;)'
</pre>
<p>The argument to checkmaps supplies a character to be prepended to the first column of the new map entries. If you do not pass an argument to checkmaps, no map files are written, and checkmaps will only compare what is missing. (You need to print the result somehow e.g. by using Data::Dumper). You may also put this into a small script to ease usage, set the Perl libpath, etc.</p>
<p>After you have created your default maps, you must edit the &quot;xs/maps/new_type.map&quot; file, which contains all types that were found in the source. Append a pipe (&quot;|&quot;) followed by the class or type name, e.g.</p>

<pre>    int                 | IV
    struct request_rec  | Apache::RequestRec
</pre>
<p>.</p> <h3>Create the XS files</h3>
<p>Now we can create the code. By running</p>

<pre>    perl -MMyClass::WrapXS -e 'MyClass::WrapXS-&gt;run'
</pre>
<p>XSBuilder will create the XS, pm and Makefile.PL files for every module that is mentioned in the maps. The result is placed as a directory hierarchy under WrapXS. To control the content of the &quot;Makefile.PL&quot; and the &quot;pm&quot; file, you can override the &quot;makefilepl_text&quot; and &quot;pm_text&quot; methods. You can include additional code in the XS files by writing an include file which is included at the top of the XS file. This file can contain helper functions that can't be automatically generated. The files must be placed under the &quot;xs&quot; directory, with the correct path and name. For example, to have a header file included for the module Apache::DAV, create a file named &quot;xs/Apache/DAV/Apache__DAV.h&quot;. The same can be done for inclusion in the pm file. Following the example above, the file name would be &quot;xs/Apache/DAV/DAV_pm&quot;.</p> <h2>Format of the map files</h2>
<p>For all map files blank lines are ignored and lines starting with a &quot;#&quot; are treated as comments and are also ignored.</p> <h3>Types map file</h3>
<p>Contains the mapping from C type to Perl classes.</p>
<p>Format is the name of the C type followed by the name of the Perl class or the XS type specifier, separated by a &quot;|&quot;. Example:</p>

<pre>    int                 | IV
    struct request_rec  | Apache::RequestRec
</pre>
<p>If you have a Perl class with a single-level namespace (e.g. Apache) you need to postfix it with two colons (e.g. &quot;Apache::&quot;). When both a typedef and a structure share the same name, structures must be written as with a &quot;struct &quot; prefix (e.g. &quot;struct foo&quot;.) Addionally, you can give the id for the typemap if you need a special conversion and one or more other names for the struct:</p>

<pre>    struct request_rec  | Apache::RequestRec | T_APACHEOBJ | r
</pre>
<p>An optional fifth parameter specifies that the data needs to be copied when assigned to a struct member and selects the way how memory is allocated:</p>

<pre>    char *   | PV | | | strdup
</pre>
<p>The actual code for memory allocation is provided inside the structure map, for example:</p>

<pre>    MALLOC=strdup:$dest = ($type)ap_pstrdup(obj -&gt; pool, $src)
    MALLOC=malloc:ap_palloc(obj -&gt; pool, $src, sizeof($type)) ; memcpy($dest,$src,sizeof($type))
</pre>
<p>This gives two ways to allocate memory and copy the data into it. The fifth parameter in the type map selects which of these two should be used. $src, $dest and $type are replaced by the source, the destination and the type. &quot;obj&quot; is a pointer to the C-structure.</p>
<p><i>Special Types</i></p>
<dl> 
<dt>String, PV and PVnull</dt> 
<dd>A string is represented in C as a pointer to an null terminated range of characters. In Perl the it is called &quot;PV&quot; (pointer value). When converting a Perl &quot;undef&quot; to a C string Perl by default converts it to an empty string. While this is save, this is not always what is required, because many C interfaces treat NULL as a special case. For this reason the &quot;PVnull&quot; type is introduced, which converts &quot;undef&quot; to &quot;NULL&quot; and &quot;NULL&quot; to &quot;undef&quot;. <p>To make it work you need the following line in your type map file:</p>  <pre>        PVnull          | PVnull | | | strdup
    </pre> <p>Now you can defines any type, structure memeber or function argument as type &quot;PVnull&quot;.</p> </dd>
</dl> <h3>Functions map file</h3>
<p>Contains the mapping from C functions to Perl functions. This can be used to reorder arguments, tell XSBuilder which arguments are return values, and in which Perl package the function will be created.</p>
<p>There are some directives which affect the function mappings that follow it. Each directive may appear in the file more than once.</p>
<dl> 
<dt>MODULE</dt> 
<dd>the module name (file name) where the function should be defined, e.g.  <pre>    MODULE=Apache::Connection
    </pre> <p>will define the functions that follow in files named Apache/Connection.{pm,xs}</p> </dd> 
<dt>PACKAGE</dt> 
<dd>The name of the package that functions are defined in. If undefined, PACKAGE defaults to the value of MODULE. A value of 'guess' indicates that package name should be guessed based on first argument found that maps to a Perl class. Falls back on the prefix (ap_ -&gt; Apache, apr_ -&gt; APR).</dd> 
<dt>PREFIX</dt> 
<dd>The prefix to be stripped from C functions when creating the XS stubs. Defaults to the value of PACKAGE, converted to C naming convention. For example,  <pre>    PREFIX=APR::Base64
    </pre> <p>will strip &quot;apr_base64_&quot; from the C functions. If the prefix does not match, it defaults to &quot;ap_&quot; or &quot;apr_&quot;.</p> </dd>
</dl>
<p><b>NOTE:</b> You must have at least one &quot;MODULE&quot; definition otherwise all functions will be ignored.</p>
<p>The format of entries is:</p>

<pre>    C function name | dispatch function name (dispatch argspec) | argspec | Perl alias
</pre>
<p>The &quot;dispatch function name&quot; (the C function that is actually called) defaults to C function name. If the dispatch function name is just a prefix (mpxs_, MPXS_), the &quot;C function name&quot; is appended to it. The return type may be specified before the &quot;C function name&quot;, and defaults to the &quot;return_type&quot; in the &quot;{foo}::FunctionTable&quot; module generated by the &quot;ParseSource&quot; module.</p>
<p>The &quot;dispatch argspec&quot; is optional. If supplied, it can be used to pass different parameters to the dispatch function then to the XS function. If the function name begins with &quot;DEFINE_&quot;, a new function is defined (for defining functions that are not parsed from the source). &quot;argspec&quot; must be supplied. &quot;DEFINE_&quot; is not included in the generated function name.</p>
<p>The &quot;argspec&quot; defaults to arguments in &quot;{foo}::FunctionTable&quot;, as generated by the &quot;ParseSource&quot; module. Argument types can be specified to override those in the &quot;{foo}::FunctionTable&quot;. Default values can also be specified, e.g. arg=default_value</p>
<p>For example: <br/> ap_get_client_block | mpxs_ | r, SV *:buffer, bufsiz <br/> ap_setup_client_block | | r, read_policy=REQUEST_CHUNKED_ERROR <br/> ap_make_array | ap_make_array(r-&gt;pool, nelts, elt_size) | request_rec *:r, nelts, elt_size</p>
<p>argspec of '...' indicates passthru, calling the function with</p>

<pre>    (aTHX_ I32 items, SP **sp, SV **MARK)
</pre>
<p>To mark an argument as return only you can prefix it with &lt; e.g.</p>

<pre>    dav_open_lockdb | | r, ro, &lt;lockdb
</pre>
<p>will be called as ($error get the return value of the C function)</p>

<pre>    ($error, $lockdb) = $r -&gt; open_lockdb (0) ;
</pre>
<p>The return argument (e.g. lockdb) will always be passed by address to the function.</p>
<p>The function alias, if defined, will be created in the current &quot;PACKAGE&quot;.</p>
<p>Function names on lines that do not begin with a word character or a single space are skipped. Function names can be prefixed with the following symbols:</p>

<pre>    '!' =&gt; 'disabled or not yet implemented',
    '~' =&gt; 'implemented but not auto-generated',
    '-' =&gt; 'likely never be available to Perl',
    '&gt;' =&gt; '&quot;private&quot; to your C library',
    '?' =&gt; 'unclassified',
</pre> <h3>Structures map file</h3>
<p>Contains the mapping from C structures to Perl classes and defines the members for which access methods should be created. A &quot;new&quot; method may be specified, if desired. The format looks like the following:</p>

<pre>    &lt;struct_name&gt;
      member1
      member2
      new
    &lt;/struct_name&gt;
</pre>
<p>An optional module name can be given, to specify in which module the code should be placed. To place the structure in My::Module, for example, specify:</p>

<pre>    &lt;struct_name MODULE=My::Module&gt;
</pre>
<p>For all members that are listed here, XSBuilder will generate an access method to read and write it's content. If you want to name the perl access method differently than the C member, you can write</p>

<pre>   cMemberValue | member_value | type
</pre>
<p>this will map the &quot;cMemberValue&quot; structure member to the access function &quot;member_value&quot;. The default is to use the same name in Perl as in C. As third argument you can give a typename. This defaults to the type of the variable. It can be used to specify a different type, for special conversion needs. (e.g. PV versus PVnull) If you give the &quot;new&quot; member, XSBuilder will create a new method for that class, which can be used to create a new instance and initialize it with data.</p> <h3>Callbacks map file</h3>
<p>The format of entries is:</p>

<pre>    C function name | argspec
</pre>
<p>The content is the same as function map, it but contains the callbacks.</p> <h2>Additional generated methods</h2>
<p>For structures, XSBuilder will generate two additional methods: &quot;new&quot;, and &quot;init_callbacks&quot;.</p> <h3>new ($initialvalue)</h3>
<p>With &quot;new&quot; you can create a new Perl object for an C structure. Optionally, you can pass either a hashref with initial data, or another object, who's data will be copied into the new object.</p> <h3>init_callbacks</h3>
<p>&quot;init_callbacks&quot; should be called during object initialization. It will fill in all callback members of a structure with pointers that cause a method call into the object, when the callback is called from C.</p>
<p>You can call it either with</p>

<pre>    $obj -&gt; init_callbacks
</pre>
<p>or</p>

<pre>    MyModule -&gt; init_callbacks ($obj) ;
</pre> <h2>Callbacks</h2>
<p>A callback which is part of a structure will cause a call to the method with the same name as the structure member, prefixed with &quot;cb_&quot;. For example, if you have a structure member named &quot;open&quot;, then the Perl method &quot;cb_open&quot; will be called whenever the C code calls the callback.</p>
<p>If you want to call the callback on your own you need to call the method which is called like the structure member, e.g. &quot;open&quot;.</p>
<p>NOTE: You need to call &quot;init_callbacks&quot; during your method initialzation to be able to call callbacks.</p>
