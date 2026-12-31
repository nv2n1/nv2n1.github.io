---

title: "xsdcxx(1)"
name: "xsdcxx"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsdcxx/"
description: "xsdcxx – W3C XML Schema to C++ Compiler"
---

<p>xsdcxx – W3C XML Schema to C++ Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>xsdcxx command [ options ] file [ file ...]
xsdcxx help [ command ]
xsdcxx version</code></pre><h2>DESCRIPTION</h2>
<p><b>xsdcxx</b> generates vocabulary-specific, statically-typed C++ mapping from W3C XML Schema definitions. Particular mapping to produce is selected by a <i>command</i>. Each mapping has a number of mapping-specific <i>options</i> that should appear, if any, after the <i>command</i>. Input files should be W3C XML Schema definitions. The exact set of the generated files depends on the selected mapping and options.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>cxx-tree</b></dt> 
<dd>Generate the C++/Tree mapping. For each input file in the form <b>name.xsd</b> the following C++ files are generated: <b>name.hxx</b> (header file), <b>name.ixx</b> (inline file, generated only if the <b>--generate-inline</b> option is specified), <b>name.cxx</b> (source file), and <b>name-fwd.hxx</b> (forward declaration file, generated only if the <b>--generate-forward</b> option is specified).  </dd> 
<dt><b>cxx-parser</b></dt> 
<dd>Generate the C++/Parser mapping. For each input file in the form <b>name.xsd</b> the following C++ files are generated: <b>name-pskel.hxx</b> (parser skeleton header file), <b>name-pskel.ixx</b> (parser skeleton inline file, generated only if the <b>--generate-inline</b> option is specified), and <b>name-pskel.cxx</b> (parser skeleton source file). If the <b>--generate-noop-impl</b> or <b>--generate-print-impl</b> option is specified, the following additional sample implementation files are generated: <b>name-pimpl.hxx</b> (parser implementation header file) and <b>name-pimpl.cxx</b> (parser implementation source file). If the <b>--generate-test-driver</b> option is specified, the additional <b>name-driver.cxx</b> test driver file is generated.  </dd> 
<dt><b>help</b></dt> 
<dd>Print usage information and exit. Use</dd>
</dl>
 <p><b>xsdcxx help</b> <i>command</i></p>
<p>for command-specific help.</p> <dl> 
<dt><b>version</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>OPTIONS</h2>
<p>Command-specific <i>options</i>, if any, should appear after the corresponding <i>command</i>.</p>
 <h3>common options</h3>
<dl> 
<dt><b>--std</b> <i>version</i></dt> 
<dd>Specify the C++ standard that the generated code should conform to. Valid values are <b>c++98</b> (default) and <b>c++11</b>. <p>The C++ standard affects various aspects of the generated code that are discussed in more detail in various mapping-specific documentation. Overall, when C++11 is selected, the generated code relies on the move semantics and uses <b>std::unique_ptr</b> instead of deprecated <b>std::auto_ptr</b>.</p> <p>When the C++11 mode is selected, you normally don't need to perform any extra steps other than enable C++11 in your C++ compiler, if required. The XSDCXX compiler will automatically add the necessary macro defines to the generated header files that will switch the header-only XSDCXX runtime library (<b>libxsd</b>) to the C++11 mode. However, if you include any of the XSDCXX runtime headers directly in your application (normally you just include the generated headers), then you will need to define the <b>XSD_CXX11</b> macro for your entire project.</p>  </dd> 
<dt><b>--char-type</b> <i>type</i></dt> 
<dd>Generate code using the provided character <i>type</i> instead of the default <b>char</b>. Valid values are <b>char</b> and <b>wchar_t</b>.  </dd> 
<dt><b>--char-encoding</b> <i>enc</i></dt> 
<dd>Specify the character encoding that should be used in the generated code. Valid values for the <b>char</b> character type are <b>utf8</b> (default), <b>iso8859-1</b>, <b>lcp</b> (Xerces-C++ local code page), and <b>custom</b>. If you pass <b>custom</b> as the value then you will need to include the transcoder implementation header for your encoding at the beginning of the generated header files (see the <b>--hxx-prologue</b> option). <p>For the <b>wchar_t</b> character type the only valid value is <b>auto</b> and the encoding is automatically selected between UTF-16 and UTF-32/UCS-4, depending on the <b>wchar_t</b> type size.</p>  </dd> 
<dt><b>--output-dir</b> <i>dir</i></dt> 
<dd>Write generated files to <i>dir</i> instead of the current directory.  </dd> 
<dt><b>--generate-inline</b></dt> 
<dd>Generate simple functions inline. This option triggers creation of the inline file.  </dd> 
<dt><b>--generate-xml-schema</b></dt> 
<dd>Generate a C++ header file as if the schema being compiled defines the XML Schema namespace. For the C++/Tree mapping, the resulting file will contain definitions for all XML Schema built-in types. For the C++/Parser mapping, the resulting file will contain definitions for all the parser skeletons and implementations corresponding to the XML Schema built-in types. <p>The schema file provided to the compiler need not exist and is only used to derive the name of the resulting header file. Use the <b>--extern-xml-schema</b> option to include this file in the generated files for other schemas.</p>  </dd> 
<dt><b>--extern-xml-schema</b> <i>file</i></dt> 
<dd>Include a header file derived from <i>file</i> instead of generating the XML Schema namespace mapping inline. The provided file need not exist and is only used to derive the name of the included header file. Use the <b>--generate-xml-schema</b> option to generate this header file.  </dd> 
<dt><b>--namespace-map</b> <i>xns</i>=<i>cns</i></dt> 
<dd>Map XML Schema namespace <i>xns</i> to C++ namespace <i>cns</i>. Repeat this option to specify mapping for more than one XML Schema namespace. For example, the following option: <p><b>--namespace-map http://example.com/foo/bar=foo::bar</b></p> <p>Will map the <b>http://example.com/foo/bar</b> XML Schema namespace to the <b>foo::bar</b> C++ namespace.</p>  </dd> 
<dt><b>--namespace-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema namespace names to C++ namespace names. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. Any character can be used as a delimiter instead of <b>/</b>. Escaping of the delimiter character in <i>pattern</i> or <i>replacement</i> is not supported. <p>All the regular expressions are pushed into a stack with the last specified expression considered first. The first match that succeeds is used. Regular expressions are applied to a string in the form</p> <p><i>filename</i> <i>namespace</i></p> <p>For example, if you have file <b>hello.xsd</b> with namespace <b>http://example.com/hello</b> and you run <b>xsd</b> on this file, then the string in question will be:</p> <p><b>hello.xsd. http://example.com/hello</b></p> <p>For the built-in XML Schema namespace the string is:</p> <p><b>XMLSchema.xsd http://www.w3.org/2001/XMLSchema</b></p> <p>The following three steps are performed for each regular expression until the match is found:</p> <p>1. The expression is applied and if the result is empty the next expression is considered.</p> <p>2. All <b>/</b> are replaced with <b>::</b>.</p> <p>3. The result is verified to be a valid C++ scope name (e.g., <b>foo::bar</b>). If this test succeeds, the result is used as a C++ namespace name.</p> <p>As an example, the following expression maps XML Schema namespaces in the form <b>http://example.com/foo/bar</b> to C++ namespaces in the form <b>foo::bar</b>:</p> <p><b>%.* http://example.com/(.+)%$1%</b></p> <p>See also the REGEX AND SHELL QUOTING section below.</p>  </dd> 
<dt><b>--namespace-regex-trace</b></dt> 
<dd>Trace the process of applying regular expressions specified with the <b>--namespace-regex</b> option. Use this option to find out why your regular expressions don't do what you expected them to do.  </dd> 
<dt><b>--reserved-name</b> <i>n</i>[=<i>r</i>]</dt> 
<dd>Add name <i>n</i> to the list of names that should not be used as identifiers. The name can optionally be followed by <b>=</b> and the replacement name <i>r</i> that should be used instead. All the C++ keywords are already in this list.  </dd> 
<dt><b>--include-with-brackets</b></dt> 
<dd>Use angle brackets (&lt;&gt;) instead of quotes (&quot;&quot;) in generated <b>#include</b> directives.  </dd> 
<dt><b>--include-prefix</b> <i>prefix</i></dt> 
<dd>Add <i>prefix</i> to generated <b>#include</b> directive paths. <p>For example, if you had the following import element in your schema</p> <p><b>&lt;import namespace=&quot;...&quot; schemaLocation=&quot;base.xsd&quot;/&gt;</b></p> <p>and compiled this fragment with <b>--include-prefix schemas/</b>, then the include directive in the generated code would be:</p> <p><b>#include &quot;schemas/base.hxx&quot;</b></p>  </dd> 
<dt><b>--include-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to transform <b>#include</b> directive paths. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. Any character can be used as a delimiter instead of <b>/</b>. Escaping of the delimiter character in <i>pattern</i> or <i>replacement</i> is not supported. <p>All the regular expressions are pushed into a stack with the last specified expression considered first. The first match that succeeds is used.</p> <p>As an example, the following expression transforms paths in the form <b>schemas/foo/bar</b> to paths in the form <b>generated/foo/bar</b>:</p> <p><b>%schemas/(.+)%generated/$1%</b></p> <p>See also the REGEX AND SHELL QUOTING section below.</p>  </dd> 
<dt><b>--include-regex-trace</b></dt> 
<dd>Trace the process of applying regular expressions specified with the <b>--include-regex</b> option. Use this option to find out why your regular expressions don't do what you expected them to do.  </dd> 
<dt><b>--guard-prefix</b> <i>prefix</i></dt> 
<dd>Add <i>prefix</i> to generated header inclusion guards. The prefix is transformed to upper case and characters that are illegal in a preprocessor macro name are replaced with underscores. If this option is not specified then the directory part of the input schema file is used as a prefix.  </dd> 
<dt><b>--hxx-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>.hxx</b> to construct the name of the header file. Note that this suffix is also used to construct names of header files corresponding to included/imported schemas.  </dd> 
<dt><b>--ixx-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>.ixx</b> to construct the name of the inline file.  </dd> 
<dt><b>--cxx-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>.cxx</b> to construct the name of the source file.  </dd> 
<dt><b>--fwd-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>-fwd.hxx</b> to construct the name of the forward declaration file.  </dd> 
<dt><b>--hxx-regex</b> <i>regex</i></dt> 
<dd>Use the provided expression to construct the name of the header file. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. Note that this expression is also used to construct names of header files corresponding to included/imported schemas. See also the REGEX AND SHELL QUOTING section below.  </dd> 
<dt><b>--ixx-regex</b> <i>regex</i></dt> 
<dd>Use the provided expression to construct the name of the inline file. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. See also the REGEX AND SHELL QUOTING section below.  </dd> 
<dt><b>--cxx-regex</b> <i>regex</i></dt> 
<dd>Use the provided expression to construct the name of the source file. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. See also the REGEX AND SHELL QUOTING section below.  </dd> 
<dt><b>--fwd-regex</b> <i>regex</i></dt> 
<dd>Use the provided expression to construct the name of the forward declaration file. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. See also the REGEX AND SHELL QUOTING section below.  </dd> 
<dt><b>--hxx-prologue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the beginning of the header file.  </dd> 
<dt><b>--ixx-prologue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the beginning of the inline file.  </dd> 
<dt><b>--cxx-prologue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the beginning of the source file.  </dd> 
<dt><b>--fwd-prologue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the beginning of the forward declaration file.  </dd> 
<dt><b>--prologue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the beginning of each generated file for which there is no file-specific prologue.  </dd> 
<dt><b>--hxx-epilogue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the end of the header file.  </dd> 
<dt><b>--ixx-epilogue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the end of the inline file.  </dd> 
<dt><b>--cxx-epilogue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the end of the source file.  </dd> 
<dt><b>--fwd-epilogue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the end of the forward declaration file.  </dd> 
<dt><b>--epilogue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the end of each generated file for which there is no file-specific epilogue.  </dd> 
<dt><b>--hxx-prologue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the beginning of the header file.  </dd> 
<dt><b>--ixx-prologue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the beginning of the inline file.  </dd> 
<dt><b>--cxx-prologue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the beginning of the source file.  </dd> 
<dt><b>--fwd-prologue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the beginning of the forward declaration file.  </dd> 
<dt><b>--prologue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the beginning of each generated file for which there is no file-specific prologue file.  </dd> 
<dt><b>--hxx-epilogue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the end of the header file.  </dd> 
<dt><b>--ixx-epilogue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the end of the inline file.  </dd> 
<dt><b>--cxx-epilogue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the end of the source file.  </dd> 
<dt><b>--fwd-epilogue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the end of the forward declaration file.  </dd> 
<dt><b>--epilogue-file</b> <i>file</i></dt> 
<dd>Insert the content of the <i>file</i> at the end of each generated file for which there is no file-specific epilogue file.  </dd> 
<dt><b>--export-symbol</b> <i>symbol</i></dt> 
<dd>Insert <i>symbol</i> in places where DLL export/import control statements (<b>__declspec(dllexport/dllimport)</b>) are necessary.  </dd> 
<dt><b>--export-xml-schema</b></dt> 
<dd>Export/import types in the XML Schema namespace using the export symbol provided with the <b>--export-symbol</b> option. The <b>XSD_NO_EXPORT</b> macro can be used to omit this code during C++ compilation, which may be useful if you would like to use the same generated code across multiple platforms.  </dd> 
<dt><b>--export-maps</b></dt> 
<dd>Export polymorphism support maps from a Win32 DLL into which this generated code is placed. This is necessary when your type hierarchy is split across several DLLs since otherwise each DLL will have its own set of maps. In this situation the generated code for the DLL which contains base types and/or substitution group heads should be compiled with this option and the generated code for all other DLLs should be compiled with <b>--import-maps</b>. This option is only valid together with <b>--generate-polymorphic</b>. The <b>XSD_NO_EXPORT</b> macro can be used to omit this code during C++ compilation, which may be useful if you would like to use the same generated code across multiple platforms.  </dd> 
<dt><b>--import-maps</b></dt> 
<dd>Import polymorphism support maps to a Win32 DLL or executable into which this generated code is linked. See the <b>--export-maps</b> option documentation for details. This options is only valid together with <b>--generate-polymorphic</b>. The <b>XSD_NO_EXPORT</b> macro can be used to omit this code during C++ compilation, which may be useful if you would like to use the same generated code across multiple platforms.  </dd> 
<dt><b>--generate-dep</b></dt> 
<dd>Generate <b>make</b> dependency information. This option triggers the creation of the <b>.d</b> file containing the dependencies of the generated files on the main schema file as well as all the schema files that it includes/imports, transitively. This dependency file is then normally included into the main <b>makefile</b> to implement automatic dependency tracking. <p>Note also that automatic dependency generation is not supported in the file-per-type mode (<b>--file-per-type</b>). In this case, all the generated files are produced with a single compiler invocation and depend on all the schemas. As a result, it is easier to establish such a dependency manually, perhaps with the help of the <b>--file-list*</b> options.</p>  </dd> 
<dt><b>--generate-dep-only</b></dt> 
<dd>Generate <b>make</b> dependency information only.  </dd> 
<dt><b>--dep-phony</b></dt> 
<dd>Generate phony targets for included/imported schema files, causing each to depend on nothing. Such dummy rules work around <b>make</b> errors caused by the removal of schema files without also updating the dependency file to match.  </dd> 
<dt><b>--dep-target</b> <i>target</i></dt> 
<dd>Change the target of the dependency rule. By default it contains all the generated C++ files as well as the dependency file itself, without any directory prefixes. If you require multiple targets, then you can specify them as a single, space-separated argument or you can repeat this option multiple times.  </dd> 
<dt><b>--dep-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>.d</b> to construct the name of the dependency file.  </dd> 
<dt><b>--dep-regex</b> <i>regex</i></dt> 
<dd>Use the provided expression to construct the name of the dependency file. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. See also the REGEX AND SHELL QUOTING section below.  </dd> 
<dt><b>--disable-warning</b> <i>warn</i></dt> 
<dd>Disable printing warning with id <i>warn</i>. If <b>all</b> is specified for the warning id then all warnings are disabled.  </dd> 
<dt><b>--options-file</b> <i>file</i></dt> 
<dd>Read additional options from <i>file</i>. Each option should appearing on a separate line optionally followed by space and an option value. Empty lines and lines starting with <b>#</b> are ignored. Option values can be enclosed in double (<b>&quot;</b>) or single (<b>'</b>) quotes to preserve leading and trailing whitespaces as well as to specify empty values. If the value itself contains trailing or leading quotes, enclose it with an extra pair of quotes, for example <b>'&quot;x&quot;'</b>. Non-leading and non-trailing quotes are interpreted as being part of the option value. <p>The semantics of providing options in a file is equivalent to providing the same set of options in the same order on the command line at the point where the <b>--options-file</b> option is specified except that the shell escaping and quoting is not required. You can repeat this option to specify more than one options file.</p>  </dd> 
<dt><b>--show-sloc</b></dt> 
<dd>Show the number of generated physical source lines of code (SLOC).  </dd> 
<dt><b>--sloc-limit</b> <i>num</i></dt> 
<dd>Check that the number of generated physical source lines of code (SLOC) does not exceed <i>num</i>.  </dd> 
<dt><b>--proprietary-license</b></dt> 
<dd>Indicate that the generated code is licensed under a proprietary license instead of the GPL.  </dd> 
<dt><b>--custom-literals</b> <i>file</i></dt> 
<dd>Load custom XML string to C++ literal mappings from <i>file</i>. This mechanism can be useful if you are using a custom character encoding and some of the strings in your schemas, for example element/attribute names or enumeration values, contain non-ASCII characters. In this case you will need to provide a custom mapping to C++ literals for such strings. The format of this file is specified in the <b>custom-literals.xsd</b> XML Schema file that can be found in the documentation directory.  </dd> 
<dt><b>--preserve-anonymous</b></dt> 
<dd>Preserve anonymous types. By default anonymous types are automatically named with names derived from the enclosing elements/attributes. Because mappings implemented by this compiler require all types to be named, this option is only useful if you want to make sure your schemas don't have anonymous types.  </dd> 
<dt><b>--show-anonymous</b></dt> 
<dd>Show elements and attributes that are of anonymous types. This option only makes sense together with the <b>--preserve-anonymous</b> option.  </dd> 
<dt><b>--anonymous-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to derive names for anonymous types from the enclosing attributes/elements. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. Any character can be used as a delimiter instead of <b>/</b>. Escaping of the delimiter character in <i>pattern</i> or <i>replacement</i> is not supported. <p>All the regular expressions are pushed into a stack with the last specified expression considered first. The first match that succeeds is used. Regular expressions are applied to a string in the form</p> <p><i>filename</i> <i>namespace</i> <i>xpath</i></p> <p>For instance:</p> <p><b>hello.xsd http://example.com/hello element</b></p> <p><b>hello.xsd http://example.com/hello type/element</b></p> <p>As an example, the following expression makes all the derived names start with capital letters. This could be useful when your naming convention requires type names to start with capital letters:</p> <p><b>%.* .* (.+/)*(.+)%\u$2%</b></p> <p>See also the REGEX AND SHELL QUOTING section below.</p>  </dd> 
<dt><b>--anonymous-regex-trace</b></dt> 
<dd>Trace the process of applying regular expressions specified with the <b>--anonymous-regex</b> option. Use this option to find out why your regular expressions don't do what you expected them to do.  </dd> 
<dt><b>--location-map</b> <i>ol</i>=<i>nl</i></dt> 
<dd>Map the original schema location <i>ol</i> that is specified in the XML Schema include or import elements to new schema location <i>nl</i>. Repeat this option to map more than one schema location. For example, the following option maps the <b>http://example.com/foo.xsd</b> URL to the <b>foo.xsd</b> local file. <p><b>--location-map http://example.com/foo.xsd=foo.xsd</b></p>  </dd> 
<dt><b>--location-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to map schema locations that are specified in the XML Schema include or import elements. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. Any character can be used as a delimiter instead of <b>/</b>. Escaping of the delimiter character in <i>pattern</i> or <i>replacement</i> is not supported. All the regular expressions are pushed into a stack with the last specified expression considered first. The first match that succeeds is used. <p>For example, the following expression maps URL locations in the form <b>http://example.com/foo/bar.xsd</b> to local files in the form <b>bar.xsd</b>:</p> <p><b>%http://.+/(.+)%$1%</b></p> <p>See also the REGEX AND SHELL QUOTING section below.</p>  </dd> 
<dt><b>--location-regex-trace</b></dt> 
<dd>Trace the process of applying regular expressions specified with the <b>--location-regex</b> option. Use this option to find out why your regular expressions don't do what you expected them to do.  </dd> 
<dt><b>--file-per-type</b></dt> 
<dd>Generate a separate set of C++ files for each type defined in XML Schema. Note that in this mode you only need to compile the root schema(s) and the code will be generated for all included and imported schemas. This compilation mode is primarily useful when some of your schemas cannot be compiled separately or have cyclic dependencies which involve type inheritance. Other options related to this mode are: <b>--type-file-regex</b>, <b>--schema-file-regex</b>, <b>--fat-type-file</b>, and <b>--file-list</b>.  </dd> 
<dt><b>--type-file-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate type names to file names when the <b>--file-per-type</b> option is specified. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. Any character can be used as a delimiter instead of <b>/</b>. Escaping of the delimiter character in <i>pattern</i> or <i>replacement</i> is not supported. All the regular expressions are pushed into a stack with the last specified expression considered first. The first match that succeeds is used. Regular expressions are applied to a string in the form <p><i>namespace</i> <i>type-name</i></p> <p>For example, the following expression maps type <b>foo</b> that is defined in the <b>http://example.com/bar</b> namespace to file name <b>bar-foo</b>:</p> <p><b>%http://example.com/(.+) (.+)%$1-$2%</b></p> <p>See also the REGEX AND SHELL QUOTING section below.</p>  </dd> 
<dt><b>--type-file-regex-trace</b></dt> 
<dd>Trace the process of applying regular expressions specified with the <b>--type-file-regex</b> option. Use this option to find out why your regular expressions don't do what you expected them to do.  </dd> 
<dt><b>--schema-file-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate schema file names when the <b>--file-per-type</b> option is specified. <i>regex</i> is a Perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/</b>. Any character can be used as a delimiter instead of <b>/</b>. Escaping of the delimiter character in <i>pattern</i> or <i>replacement</i> is not supported. All the regular expressions are pushed into a stack with the last specified expression considered first. The first match that succeeds is used. Regular Expressions are applied to the absolute filesystem path of a schema file and the result, including the directory part, if any, is used to derive the <b>#include</b> directive paths as well as the generated C++ file paths. This option, along with <b>--type-file-regex</b> are primarily useful to place the generated files into subdirectories or to resolve file name conflicts. <p>For example, the following expression maps schema files in the <b>foo/1.0.0/</b> subdirectory to the files in the <b>foo/</b> subdirectory. As a result, the <b>#include</b> directive paths for such schemas will be in the <b>foo/schema.hxx</b> form and the generated C++ files will be placed into the <b>foo/</b> subdirectory:</p> <p><b>%.*/foo/1.0.0/(.+)%foo/$1%</b></p> <p>See also the REGEX AND SHELL QUOTING section below.</p>  </dd> 
<dt><b>--schema-file-regex-trace</b></dt> 
<dd>Trace the process of applying regular expressions specified with the <b>--schema-file-regex</b> option. Use this option to find out why your regular expressions don't do what you expected them to do.  </dd> 
<dt><b>--fat-type-file</b></dt> 
<dd>Generate code corresponding to global elements into type files instead of schema files when the <b>--type-file-regex</b> option is specified. This option is primarily useful when trying to minimize the amount of object code that is linked to an executable by packaging compiled generated code into a static (archive) library.  </dd> 
<dt><b>--file-list</b> <i>file</i></dt> 
<dd>Write a list of generated C++ files to <i>file</i>. This option is primarily useful in the file-per-type compilation mode (<b>--file-per-type</b>) to create a list of generated C++ files, for example, as a makefile fragment.  </dd> 
<dt><b>--file-list-prologue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the beginning of the file list. As a convenience, all occurrences of the <b>\n</b> character sequence in <i>text</i> are replaced with new lines. This option can, for example, be used to assign the generated file list to a makefile variable.  </dd> 
<dt><b>--file-list-epilogue</b> <i>text</i></dt> 
<dd>Insert <i>text</i> at the end of the file list. As a convenience, all occurrences of the <b>\n</b> character sequence in <i>text</i> are replaced with new lines.  </dd> 
<dt><b>--file-list-delim</b> <i>text</i></dt> 
<dd>Delimit file names written to the file list with <i>text</i> instead of new lines. As a convenience, all occurrences of the <b>\n</b> character sequence in <i>text</i> are replaced with new lines.  </dd>
</dl> <h3>cxx-tree command options</h3>
<dl> 
<dt><b>--generate-polymorphic</b></dt> 
<dd>Generate polymorphism-aware code. Specify this option if you use substitution groups or <b>xsi:type</b>. Use the <b>--polymorphic-type</b> or <b>--polymorphic-type-all</b> option to specify which type hierarchies are polymorphic.  </dd> 
<dt><b>--polymorphic-type</b> <i>type</i></dt> 
<dd>Indicate that <i>type</i> is a root of a polymorphic type hierarchy. The compiler can often automatically determine which types are polymorphic based on the substitution group declarations. However, you may need to use this option if you are not using substitution groups or if substitution groups are defined in another schema. You need to specify this option when compiling every schema file that references <i>type</i>. The <i>type</i> argument is an XML Schema type name that can be optionally qualified with a namespace in the <i>namespace</i><b>#</b><i>name</i> form.  </dd> 
<dt><b>--polymorphic-type-all</b></dt> 
<dd>Indicate that all types should be treated as polymorphic.  </dd> 
<dt><b>--polymorphic-plate</b> <i>num</i></dt> 
<dd>Specify the polymorphic map plate the generated code should register on. This functionality is primarily useful to segregate multiple schemas that define the same polymorphic types.  </dd> 
<dt><b>--ordered-type</b> <i>type</i></dt> 
<dd>Indicate that element order in <i>type</i> is significant. An example would be a complex type with unbounded choice as a content model where the element order in XML has application-specific semantics. For ordered types the compiler generates a special container data member and a corresponding set of accessors and modifiers that are used to capture the order of elements and, for mixed content, of text. <p>The <i>type</i> argument is an XML Schema type name that can be optionally qualified with a namespace in the <i>namespace</i><b>#</b><i>name</i> form. Note also that you will need to specify this option when compiling every schema file that has other ordered types derived from this type.</p>  </dd> 
<dt><b>--ordered-type-derived</b></dt> 
<dd>Automatically treat types derived from ordered bases as also ordered. This is primarily useful if you would like to be able to iterate over the complete content using the content order container.  </dd> 
<dt><b>--ordered-type-mixed</b></dt> 
<dd>Automatically treat complex types with mixed content as ordered.  </dd> 
<dt><b>--ordered-type-all</b></dt> 
<dd>Indicate that element order in all types is significant.  </dd> 
<dt><b>--order-container</b> <i>type</i></dt> 
<dd>Specify a custom class template that should be used as a container for the content order in ordered types instead of the default <b>std::vector</b>. See <b>--ordered-type</b> for more information on ordered type. This option is primarily useful if you need to perform more complex lookups in the content order container, for example by element id. In this case, a container like Boost multi-index may be more convenient. Note that if using a custom container, you will also most likely need to include the relevant headers using the <b>--hxx-prologue*</b> options.  </dd> 
<dt><b>--generate-serialization</b></dt> 
<dd>Generate serialization functions. Serialization functions convert the object model back to XML.  </dd> 
<dt><b>--generate-ostream</b></dt> 
<dd>Generate ostream insertion operators (<b>operator&lt;&lt;</b>) for generated types. This allows one to easily print a fragment or the whole object model for debugging or logging.  </dd> 
<dt><b>--generate-doxygen</b></dt> 
<dd>Generate documentation comments suitable for extraction by the Doxygen documentation system. Documentation from annotations is added to the comments if present in the schema.  </dd> 
<dt><b>--generate-comparison</b></dt> 
<dd>Generate comparison operators (<b>operator==</b> and <b>operator!=</b>) for complex types. Comparison is performed member-wise.  </dd> 
<dt><b>--generate-default-ctor</b></dt> 
<dd>Generate default constructors even for types that have required members. Required members of an instance constructed using such a constructor are not initialized and accessing them results in undefined behavior.  </dd> 
<dt><b>--generate-from-base-ctor</b></dt> 
<dd>Generate constructors that expect an instance of a base type followed by all required members.  </dd> 
<dt><b>--suppress-assignment</b></dt> 
<dd>Suppress the generation of copy assignment operators for complex types. If this option is specified, the copy assignment operators for such types are declared private and left unimplemented.  </dd> 
<dt><b>--generate-detach</b></dt> 
<dd>Generate detach functions for required elements and attributes. Detach functions for optional and sequence cardinalities are provided by the respective containers. These functions, for example, allow you to move sub-trees in the object model either within the same tree or between different trees.  </dd> 
<dt><b>--generate-wildcard</b></dt> 
<dd>Generate accessors and modifiers as well as parsing and serialization code for XML Schema wildcards (<b>any</b> and <b>anyAttribute</b>). XML content matched by wildcards is presented as DOM fragments. Note that you need to initialize the Xerces-C++ runtime if you are using this option.  </dd> 
<dt><b>--generate-any-type</b></dt> 
<dd>Extract and store content of the XML Schema <b>anyType</b> type as a DOM fragment. Note that you need to initialize the Xerces-C++ runtime if you are using this option.  </dd> 
<dt><b>--generate-insertion</b> <i>os</i></dt> 
<dd>Generate data representation stream insertion operators for the <i>os</i> output stream type. Repeat this option to specify more than one stream type. The ACE CDR stream (<b>ACE_OutputCDR</b>) and RPC XDR are recognized by the compiler and the necessary <b>#include</b> directives are automatically generated. For custom stream types use the <b>--hxx-prologue*</b> options to provide the necessary declarations.  </dd> 
<dt><b>--generate-extraction</b> <i>is</i></dt> 
<dd>Generate data representation stream extraction constructors for the <i>is</i> input stream type. Repeat this option to specify more than one stream type. The ACE CDR stream (<b>ACE_InputCDR</b>) and RPC XDR are recognized by the compiler and the necessary <b>#include</b> directives are automatically generated. For custom stream types use the <b>--hxx-prologue*</b> options to provide the necessary declarations.  </dd> 
<dt><b>--generate-forward</b></dt> 
<dd>Generate a separate header file with forward declarations for the types being generated.  </dd> 
<dt><b>--suppress-parsing</b></dt> 
<dd>Suppress the generation of the parsing functions and constructors. Use this option to reduce the generated code size when parsing from XML is not needed.  </dd> 
<dt><b>--generate-element-type</b></dt> 
<dd>Generate types instead of parsing and serialization functions for root elements. This is primarily useful to distinguish object models with the same root type but with different root elements.  </dd> 
<dt><b>--generate-element-map</b></dt> 
<dd>Generate a root element map that allows uniform parsing and serialization of multiple root elements. This option is only valid together with <b>--generate-element-type</b>.  </dd> 
<dt><b>--generate-intellisense</b></dt> 
<dd>Generate workarounds for IntelliSense bugs in Visual Studio 2005 (8.0). When this option is used, the resulting code is slightly more verbose. IntelliSense in Visual Studio 2008 (9.0) and later does not require these workarounds. Support for IntelliSense in Visual Studio 2003 (7.1) is improved with this option but is still incomplete.  </dd> 
<dt><b>--omit-default-attributes</b></dt> 
<dd>Omit attributes with default and fixed values from serialized XML documents.  </dd> 
<dt><b>--type-naming</b> <i>style</i></dt> 
<dd>Specify the type naming convention that should be used in the generated code. Valid styles are <b>knr</b> (default), <b>ucc</b>, and <b>java</b>. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--function-naming</b> <i>style</i></dt> 
<dd>Specify the function naming convention that should be used in the generated code. Valid styles are <b>knr</b> (default), <b>lcc</b>, and <b>java</b>. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--type-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema type names to C++ type names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--accessor-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes to C++ accessor function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--one-accessor-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes with cardinality one to C++ accessor function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--opt-accessor-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes with cardinality optional to C++ accessor function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--seq-accessor-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes with cardinality sequence to C++ accessor function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--modifier-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes to C++ modifier function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--one-modifier-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes with cardinality one to C++ modifier function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--opt-modifier-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes with cardinality optional to C++ modifier function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--seq-modifier-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema names of elements/attributes with cardinality sequence to C++ modifier function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--parser-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema element names to C++ parsing function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--serializer-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema element names to C++ serialization function names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--const-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema-derived names to C++ constant names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--enumerator-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema enumeration values to C++ enumerator names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--element-type-regex</b> <i>regex</i></dt> 
<dd>Add <i>regex</i> to the list of regular expressions used to translate XML Schema element names to C++ element type names. See the NAMING CONVENTION section below for more information.  </dd> 
<dt><b>--name-regex-trace</b></dt> 
<dd>Trace the process of applying regular expressions specified with the name transformation options. Use this option to find out why your regular expressions don't do what you expected them to do.  </dd> 
<dt><b>--root-element-first</b></dt> 
<dd>Treat only the first global element as a document root. By default all global elements are considered document roots.  </dd> 
<dt><b>--root-element-last</b></dt> 
<dd>Treat only the last global element as a document root. By default all global elements are considered document roots.  </dd> 
<dt><b>--root-element-all</b></dt> 
<dd>Treat all global elements as document roots. This is the default behavior. By explicitly specifying this option you can suppress the warning that is issued if more than one global element is defined.  </dd> 
<dt><b>--root-element-none</b></dt> 
<dd>Do not treat any global elements as document roots. By default all global elements are considered document roots.  </dd> 
<dt><b>--root-element</b> <i>element</i></dt> 
<dd>Treat only <i>element</i> as a document root. Repeat this option to specify more than one root element.  </dd> 
<dt><b>--custom-type</b> <i>map</i></dt> 
<dd>Use a custom C++ type instead of the generated class. The <i>map</i> argument is in the form <i>name</i>[<b>=</b><i>type</i>[<b>/</b><i>base</i>]], where <i>name</i> is a type name as defined in XML Schema and <i>type</i> is a C++ type name that should be used instead. If <i>type</i> is not present or empty then the custom type is assumed to have the same name and be defined in the same namespace as the generated class would have. If <i>base</i> is specified then the generated class is still generated but with that name.  </dd> 
<dt><b>--custom-type-regex</b> <i>regex</i></dt> 
<dd>Use custom C++ types instead of the generated classes. The <i>regex</i> argument is in the form <b>/</b><i>name-pat</i><b>/</b>[<i>type-sub</i><b>/</b>[<i>base-sub</i><b>/</b>]], where <i>name-pat</i> is a regex pattern that will be matched against type names as defined in XML Schema and <i>type-sub</i> is a C++ type name substitution that should be used instead. If <i>type-sub</i> is not present or its substitution results in an empty string then the custom type is assumed to have the same name and be defined in the same namespace as the generated class would have. If <i>base-sub</i> is present and its substitution results in a non-empty string then the generated class is still generated but with the result of this substitution as its name. The pattern and substitutions are in the Perl regular expression format. See also the REGEX AND SHELL QUOTING section below.  </dd> 
<dt><b>--parts</b> <i>num</i></dt> 
<dd>Split generated source code into <i>num</i> parts. This is useful when translating large, monolithic schemas and a C++ compiler is not able to compile the resulting source code at once (usually due to insufficient memory).  </dd> 
<dt><b>--parts-suffix</b> <i>suffix</i></dt> 
<dd>Use <i>suffix</i> instead of the default '<b>-</b>' to separate the file name from the part number.     </dd>
</dl> <h3>cxx-parser command options</h3>
<dl> 
<dt><b>--type-map</b> <i>mapfile</i></dt> 
<dd>Read XML Schema to C++ type mapping information from <i>mapfile</i>. Repeat this option to specify several type maps. Type maps are considered in order of appearance and the first match is used. By default all user-defined types are mapped to <b>void</b>. See the TYPE MAP section below for more information.  </dd> 
<dt><b>--xml-parser</b> <i>parser</i></dt> 
<dd>Use <i>parser</i> as the underlying XML parser. Valid values are <b>xerces</b> for Xerces-C++ (default) and <b>expat</b> for Expat.  </dd> 
<dt><b>--generate-validation</b></dt> 
<dd>Generate validation code. The validation code (&quot;perfect parser&quot;) ensures that instance documents conform to the schema. Validation code is generated by default when the selected underlying XML parser is non-validating (<b>expat</b>).  </dd> 
<dt><b>--suppress-validation</b></dt> 
<dd>Suppress the generation of validation code. Validation is suppressed by default when the selected underlying XML parser is validating (<b>xerces</b>).  </dd> 
<dt><b>--generate-polymorphic</b></dt> 
<dd>Generate polymorphism-aware code. Specify this option if you use substitution groups or <b>xsi:type</b>.  </dd> 
<dt><b>--generate-noop-impl</b></dt> 
<dd>Generate a sample parser implementation that does nothing (no operation). The sample implementation can then be filled with the application-specific code. For an input file in the form <b>name.xsd</b> this option triggers the generation of two additional C++ files in the form: <b>name-pimpl.hxx</b> (parser implementation header file) and <b>name-pimpl.cxx</b> (parser implementation source file).  </dd> 
<dt><b>--generate-print-impl</b></dt> 
<dd>Generate a sample parser implementation that prints the XML data to STDOUT. For an input file in the form <b>name.xsd</b> this option triggers the generation of two additional C++ files in the form: <b>name-pimpl.hxx</b> (parser implementation header file) and <b>name-pimpl.cxx</b> (parser implementation source file).  </dd> 
<dt><b>--generate-test-driver</b></dt> 
<dd>Generate a test driver for the sample parser implementation. For an input file in the form <b>name.xsd</b> this option triggers the generation of an additional C++ file in the form <b>name-driver.cxx</b>.  </dd> 
<dt><b>--force-overwrite</b></dt> 
<dd>Force overwriting of the existing implementation and test driver files. Use this option only if you do not mind loosing the changes you have made in the sample implementation or test driver files.  </dd> 
<dt><b>--root-element-first</b></dt> 
<dd>Indicate that the first global element is the document root. This information is used to generate the test driver for the sample implementation.  </dd> 
<dt><b>--root-element-last</b></dt> 
<dd>Indicate that the last global element is the document root. This information is used to generate the test driver for the sample implementation.  </dd> 
<dt><b>--root-element</b> <i>element</i></dt> 
<dd>Indicate that <i>element</i> is the document root. This information is used to generate the test driver for the sample implementation.  </dd> 
<dt><b>--skel-type-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>_pskel</b> to construct the names of the generated parser skeletons.  </dd> 
<dt><b>--skel-file-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>-pskel</b> to construct the names of the generated parser skeleton files.  </dd> 
<dt><b>--impl-type-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>_pimpl</b> to construct the names of the parser implementations for the built-in XML Schema types as well as sample parser implementations.  </dd> 
<dt><b>--impl-file-suffix</b> <i>suffix</i></dt> 
<dd>Use the provided <i>suffix</i> instead of the default <b>-pimpl</b> to construct the names of the generated sample parser implementation files.      </dd>
</dl> <h2>NAMING CONVENTION</h2>
<p>The compiler can be instructed to use a particular naming convention in the generated code. A number of widely-used conventions can be selected using the <b>--type-naming</b> and <b>--function-naming</b> options. A custom naming convention can be achieved using the <b>--type-regex</b>, <b>--accessor-regex</b>, <b>--one-accessor-regex</b>, <b>--opt-accessor-regex</b>, <b>--seq-accessor-regex</b>, <b>--modifier-regex</b>, <b>--one-modifier-regex</b>, <b>--opt-modifier-regex</b>, <b>--seq-modifier-regex</b>, <b>--parser-regex</b>, <b>--serializer-regex</b>, <b>--const-regex</b>, <b>--enumerator-regex</b>, and <b>--element-type-regex</b> options.</p>
<p>The <b>--type-naming</b> option specifies the convention that should be used for naming C++ types. Possible values for this option are <b>knr</b> (default), <b>ucc</b>, and <b>java</b>. The <b>knr</b> value (stands for K&amp;R) signifies the standard, lower-case naming convention with the underscore used as a word delimiter, for example: foo, foo_bar. The <b>ucc</b> (stands for upper-camel-case) and <b>java</b> values a synonyms for the same naming convention where the first letter of each word in the name is capitalized, for example: Foo, FooBar.</p>
<p>Similarly, the <b>--function-naming</b> option specifies the convention that should be used for naming C++ functions. Possible values for this option are <b>knr</b> (default), <b>lcc</b>, and <b>java</b>. The <b>knr</b> value (stands for K&amp;R) signifies the standard, lower-case naming convention with the underscore used as a word delimiter, for example: foo(), foo_bar(). The <b>lcc</b> value (stands for lower-camel-case) signifies a naming convention where the first letter of each word except the first is capitalized, for example: foo(), fooBar(). The <b>java</b> naming convention is similar to the lower-camel-case one except that accessor functions are prefixed with get, modifier functions are prefixed with set, parsing functions are prefixed with parse, and serialization functions are prefixed with serialize, for example: getFoo(), setFooBar(), parseRoot(), serializeRoot().</p>
<p>Note that the naming conventions specified with the <b>--type-naming</b> and <b>--function-naming</b> options perform only limited transformations on the names that come from the schema in the form of type, attribute, and element names. In other words, to get consistent results, your schemas should follow a similar naming convention as the one you would like to have in the generated code. Alternatively, you can use the <b>--*-regex</b> options (discussed below) to perform further transformations on the names that come from the schema.</p>
<p>The <b>--type-regex</b>, <b>--accessor-regex</b>, <b>--one-accessor-regex</b>, <b>--opt-accessor-regex</b>, <b>--seq-accessor-regex</b>, <b>--modifier-regex</b>, <b>--one-modifier-regex</b>, <b>--opt-modifier-regex</b>, <b>--seq-modifier-regex</b>, <b>--parser-regex</b>, <b>--serializer-regex</b>, <b>--const-regex</b>, <b>--enumerator-regex</b>, and <b>--element-type-regex</b> options allow you to specify extra regular expressions for each name category in addition to the predefined set that is added depending on the <b>--type-naming</b> and <b>--function-naming</b> options. Expressions that are provided with the <b>--*-regex</b> options are evaluated prior to any predefined expressions. This allows you to selectively override some or all of the predefined transformations. When debugging your own expressions, it is often useful to see which expressions match which names. The <b>--name-regex-trace</b> option allows you to trace the process of applying regular expressions to names.</p>
<p>The value for the <b>--*-regex</b> options should be a perl-like regular expression in the form <b>/</b><i>pattern</i><b>/</b><i>replacement</i><b>/.</b> Any character can be used as a delimiter instead of <b>/</b>. Escaping of the delimiter character in <i>pattern</i> or <i>replacement</i> is not supported. All the regular expressions for each category are pushed into a category-specific stack with the last specified expression considered first. The first match that succeeds is used. For the <b>--one-accessor-regex</b> (accessors with cardinality one), <b>--opt-accessor-regex</b> (accessors with cardinality optional), and <b>--seq-accessor-regex</b> (accessors with cardinality sequence) categories the <b>--accessor-regex</b> expressions are used as a fallback. For the <b>--one-modifier-regex</b>, <b>--opt-modifier-regex</b>, and <b>--seq-modifier-regex</b> categories the <b>--modifier-regex</b> expressions are used as a fallback. For the <b>--element-type-regex</b> category the <b>--type-regex</b> expressions are used as a fallback.</p>
<p>The type name expressions (<b>--type-regex</b>) are evaluated on the name string that has the following format:</p>
<p>[<i>namespace </i>]<i>name</i>[<b>,</b><i>name</i>][<b>,</b><i>name</i>][<b>,</b><i>name</i>]</p>
<p>The element type name expressions (<b>--element-type-regex</b>), effective only when the <b>--generate-element-type</b> option is specified, are evaluated on the name string that has the following format:</p>
<p><i>namespace name</i></p>
<p>In the type name format the <i>namespace</i> part followed by a space is only present for global type names. For global types and elements defined in schemas without a target namespace, the <i>namespace</i> part is empty but the space is still present. In the type name format after the initial <i>name</i> component, up to three additional <i>name</i> components can be present, separated by commas. For example:</p>
<p><b>http://example.com/hello type</b></p>
<p><b>foo</b></p>
<p><b>foo,iterator</b></p>
<p><b>foo,const,iterator</b></p>
<p>The following set of predefined regular expressions is used to transform type names when the upper-camel-case naming convention is selected:</p>
<p><b>/(?:[^ ]* )?([^,]+)/\u$1/</b></p>
<p><b>/(?:[^ ]* )?([^,]+),([^,]+)/\u$1\u$2/</b></p>
<p><b>/(?:[^ ]* )?([^,]+),([^,]+),([^,]+)/\u$1\u$2\u$3/</b></p>
<p><b>/(?:[^ ]* )?([^,]+),([^,]+),([^,]+),([^,]+)/\u$1\u$2\u$3\u$4/</b></p>
<p>The accessor and modifier expressions (<b>--*accessor-regex</b> and <b>--*modifier-regex</b>) are evaluated on the name string that has the following format:</p>
<p><i>name</i>[<b>,</b><i>name</i>][<b>,</b><i>name</i>]</p>
<p>After the initial <i>name</i> component, up to two additional <i>name</i> components can be present, separated by commas. For example:</p>
<p><b>foo</b></p>
<p><b>dom,document</b></p>
<p><b>foo,default,value</b></p>
<p>The following set of predefined regular expressions is used to transform accessor names when the <b>java</b> naming convention is selected:</p>
<p><b>/([^,]+)/get\u$1/</b></p>
<p><b>/([^,]+),([^,]+)/get\u$1\u$2/</b></p>
<p><b>/([^,]+),([^,]+),([^,]+)/get\u$1\u$2\u$3/</b></p>
<p>For the parser, serializer, and enumerator categories, the corresponding regular expressions are evaluated on local names of elements and on enumeration values, respectively. For example, the following predefined regular expression is used to transform parsing function names when the <b>java</b> naming convention is selected:</p>
<p><b>/(.+)/parse\u$1/</b></p>
<p>The const category is used to create C++ constant names for the element/wildcard/text content ids in ordered types.</p>
<p>See also the REGEX AND SHELL QUOTING section below.</p>

 <h2>TYPE MAP</h2>
<p>Type map files are used in C++/Parser to define a mapping between XML Schema and C++ types. The compiler uses this information to determine the return types of <b>post_*</b> functions in parser skeletons corresponding to XML Schema types as well as argument types for callbacks corresponding to elements and attributes of these types.</p>
<p>The compiler has a set of predefined mapping rules that map built-in XML Schema types to suitable C++ types (discussed below) and all other types to <b>void</b>. By providing your own type maps you can override these predefined rules. The format of the type map file is presented below:</p>

<p><b>namespace</b> <i>schema-namespace</i> [ <i>cxx-namespace</i> ]
<br/>
<b>{</b>
<br/> ( <b>include</b> <i>file-name</i><b>;</b> )*
<br/> ([ <b>type</b> ] <i>schema-type cxx-ret-type</i> [ <i>cxx-arg-type</i> ]<b>;</b> )*
<br/>
<b>}</b>
</p>
<p>Both <i>schema-namespace</i> and <i>schema-type</i> are regex patterns while <i>cxx-namespace</i>, <i>cxx-ret-type</i>, and <i>cxx-arg-type</i> are regex pattern substitutions. All names can be optionally enclosed in &quot; &quot;, for example, to include white-spaces.</p>
<p><i>schema-namespace</i> determines XML Schema namespace. Optional <i>cxx-namespace</i> is prefixed to every C++ type name in this namespace declaration. <i>cxx-ret-type</i> is a C++ type name that is used as a return type for the <b>post_*</b> functions. Optional <i>cxx-arg-type</i> is an argument type for callback functions corresponding to elements and attributes of this type. If <i>cxx-arg-type</i> is not specified, it defaults to <i>cxx-ret-type</i> if <i>cxx-ret-type</i> ends with <b>*</b> or <b>&amp;</b> (that is, it is a pointer or a reference) and <b>const</b> <i>cxx-ret-type</i><b>&amp;</b> otherwise. <i>file-name</i> is a file name either in the &quot; &quot; or &lt; &gt; format and is added with the <b>#include</b> directive to the generated code.</p>
<p>The <b>#</b> character starts a comment that ends with a new line or end of file. To specify a name that contains <b>#</b> enclose it in &quot; &quot;. For example:</p>

<p>namespace http://www.example.com/xmlns/my my
<br/>
{
<br/> include &quot;my.hxx&quot;;</p><p> <br/> # Pass apples by value. <br/> # <br/> apple apple;</p>
<p> <br/> # Pass oranges as pointers. <br/> # <br/> orange orange_t*; <br/> } <br/>
</p> <p>In the example above, for the <b>http://www.example.com/xmlns/my#orange</b> XML Schema type, the <b>my::orange_t*</b> C++ type will be used as both return and argument types.</p>
<p>Several namespace declarations can be specified in a single file. The namespace declaration can also be completely omitted to map types in a schema without a namespace. For instance:</p>

<p>include &quot;my.hxx&quot;;
<br/>
apple apple;</p><p>namespace http://www.example.com/xmlns/my <br/> { <br/> orange &quot;const orange_t*&quot;; <br/> } <br/>
</p> 
<p>The compiler has a number of predefined mapping rules that can be presented as the following map files. The string-based XML Schema built-in types are mapped to either <b>std::string</b> or <b>std::wstring</b> depending on the character type selected with the <b>--char-type</b> option (<b>char</b> by default).</p>

<p>namespace http://www.w3.org/2001/XMLSchema
<br/>
{
<br/> boolean bool bool;</p><p> <br/> byte &quot;signed char&quot; &quot;signed char&quot;; <br/> unsignedByte &quot;unsigned char&quot; &quot;unsigned char&quot;;</p>
<p> <br/> short short short; <br/> unsignedShort &quot;unsigned short&quot; &quot;unsigned short&quot;;</p>
<p> <br/> int int int; <br/> unsignedInt &quot;unsigned int&quot; &quot;unsigned int&quot;;</p>
<p> <br/> long &quot;long long&quot; &quot;long long&quot;; <br/> unsignedLong &quot;unsigned long long&quot; &quot;unsigned long long&quot;;</p>
<p> <br/> integer &quot;long long&quot; &quot;long long&quot;;</p>
<p> <br/> negativeInteger &quot;long long&quot; &quot;long long&quot;; <br/> nonPositiveInteger &quot;long long&quot; &quot;long long&quot;;</p>
<p> <br/> positiveInteger &quot;unsigned long long&quot; &quot;unsigned long long&quot;; <br/> nonNegativeInteger &quot;unsigned long long&quot; &quot;unsigned long long&quot;;</p>
<p> <br/> float float float; <br/> double double double; <br/> decimal double double;</p>
<p> <br/> string std::string; <br/> normalizedString std::string; <br/> token std::string; <br/> Name std::string; <br/> NMTOKEN std::string; <br/> NCName std::string; <br/> ID std::string; <br/> IDREF std::string; <br/> language std::string; <br/> anyURI std::string;</p>
<p> <br/> NMTOKENS xml_schema::string_sequence; <br/> IDREFS xml_schema::string_sequence;</p>
<p> <br/> QName xml_schema::qname;</p>
<p> <br/> base64Binary std::auto_ptr&lt;xml_schema::buffer&gt; <br/> std::auto_ptr&lt;xml_schema::buffer&gt;; <br/> hexBinary std::auto_ptr&lt;xml_schema::buffer&gt; <br/> std::auto_ptr&lt;xml_schema::buffer&gt;;</p>
<p> <br/> date xml_schema::date; <br/> dateTime xml_schema::date_time; <br/> duration xml_schema::duration; <br/> gDay xml_schema::gday; <br/> gMonth xml_schema::gmonth; <br/> gMonthDay xml_schema::gmonth_day; <br/> gYear xml_schema::gyear; <br/> gYearMonth xml_schema::gyear_month; <br/> time xml_schema::time; <br/> } <br/>
</p> 
<p>The last predefined rule maps anything that wasn't mapped by previous rules to <b>void</b>:</p>

<p>namespace .*
<br/>
{
<br/> .* void void;
<br/>
}
</p>
<p>When you provide your own type maps with the <b>--type-map</b> option, they are evaluated first. This allows you to selectively override predefined rules.</p>
 <h2>REGEX AND SHELL QUOTING</h2>
<p>When entering a regular expression argument in the shell command line it is often necessary to use quoting (enclosing the argument in &quot; &quot; or ' ') in order to prevent the shell from interpreting certain characters, for example, spaces as argument separators and $ as variable expansions.</p>
<p>Unfortunately it is hard to achieve this in a manner that is portable across POSIX shells, such as those found on GNU/Linux and UNIX, and Windows shell. For example, if you use &quot; &quot; for quoting you will get a wrong result with POSIX shells if your expression contains $. The standard way of dealing with this on POSIX systems is to use ' ' instead. Unfortunately, Windows shell does not remove ' ' from arguments when they are passed to applications. As a result you may have to use ' ' for POSIX and &quot; &quot; for Windows ($ is not treated as a special character on Windows).</p>
<p>Alternatively, you can save regular expression options into a file, one option per line, and use this file with the <b>--options-file</b> option. With this approach you don't need to worry about shell quoting.</p>
 <h2>DIAGNOSTICS</h2>
<p>If the input file is not a valid W3C XML Schema definition, <b>xsdcxx</b> will issue diagnostic messages to <b>STDERR</b> and exit with non-zero exit code.</p> <h2>BUGS</h2>
<p>Send bug reports to the xsd-users@codesynthesis.com mailing list.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2014 Code Synthesis Tools CC.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, version 1.2; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts. Copy of the license can be obtained from http://codesynthesis.com/licenses/fdl-1.2.txt</p>
