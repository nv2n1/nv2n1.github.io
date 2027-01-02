---
title: "critcl_package(3)"
name: "critcl_package"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_package/"
description: "critcl_package – CriTcl Package Reference"
---

<p>critcl_package – CriTcl Package Reference</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.3.1?</p><p>package require platform ?1.0.2?</p><p>package require md5 ?2?</p><p>::critcl::ccode fragment</p><p>::critcl::ccommand tclname cname</p><p>::critcl::ccommand tclname arguments body ?option value...?</p><p>::critcl::cdata tclname data</p><p>::critcl::cconst tclname resulttype value</p><p>::critcl::cdefines list of glob patterns ?namespace?</p><p>::critcl::cproc name arguments resulttype body ?option value...?</p><p>::critcl::cproc name arguments resulttype</p><p>::critcl::cinit text externals</p><p>::critcl::include path</p><p>::critcl::api import name version</p><p>::critcl::api function resulttype name arguments</p><p>::critcl::api header ?glob pattern...?</p><p>::critcl::api extheader ?file...?</p><p>::critcl::license author ?text...?</p><p>::critcl::summary text</p><p>::critcl::description text</p><p>::critcl::subject ?key...?</p><p>::critcl::meta key ?word...?</p><p>::critcl::meta? key</p><p>::critcl::buildrequirement script</p><p>::critcl::cheaders ?arg...?</p><p>::critcl::csources ?glob pattern...?</p><p>::critcl::clibraries ?glob pattern...?</p><p>::critcl::source glob pattern</p><p>::critcl::tsources glob pattern...</p><p>::critcl::owns glob pattern...</p><p>::critcl::cflags ?arg...?</p><p>::critcl::ldflags ?arg...?</p><p>::critcl::framework ?arg...?</p><p>::critcl::tcl version</p><p>::critcl::tk</p><p>::critcl::preload lib...</p><p>::critcl::debug area...</p><p>::critcl::check ?label? text</p><p>::critcl::checklink ?label? text</p><p>::critcl::msg ?-nonewline? msg</p><p>::critcl::print ?-nonewline? ?chan? msg</p><p>::critcl::compiled</p><p>::critcl::compiling</p><p>::critcl::done</p><p>::critcl::failed</p><p>::critcl::load</p><p>::critcl::config option ?val?</p><p>::critcl::cache ?path?</p><p>::critcl::clean_cache ?pattern...?</p><p>::critcl::readconfig path</p><p>::critcl::showconfig ?chan?</p><p>::critcl::showallconfig ?chan?</p><p>::critcl::chooseconfig target ?nomatcherr?</p><p>::critcl::setconfig target</p><p>::critcl::actualtarget</p><p>::critcl::buildforpackage ?flag?</p><p>::critcl::cnothingtodo file</p><p>::critcl::cresults ?file?</p><p>::critcl::crosscheck</p><p>::critcl::error msg</p><p>::critcl::knowntargets</p><p>::critcl::sharedlibext</p><p>::critcl::targetconfig</p><p>::critcl::buildplatform</p><p>::critcl::targetplatform</p><p>::critcl::cobjects ?glob pattern...?</p><p>::critcl::scan path</p><p>::critcl::name2c name</p><p>::critcl::argnames arguments</p><p>::critcl::argcnames arguments</p><p>::critcl::argcsignature arguments</p><p>::critcl::argvardecls arguments</p><p>::critcl::argconversion arguments ?n?</p><p>::critcl::argoptional arguments</p><p>::critcl::argdefaults arguments</p><p>::critcl::argsupport arguments</p><p>::critcl::userconfig define name description type ?default?</p><p>::critcl::userconfig query name</p><p>::critcl::userconfig set name value</p><p>::critcl::at::caller</p><p>::critcl::at::caller offset</p><p>::critcl::at::caller offset level</p><p>::critcl::at::here</p><p>::critcl::at::get*</p><p>::critcl::at::get</p><p>::critcl::at::= file line</p><p>::critcl::at::incr n...</p><p>::critcl::at::incrt str...</p><p>::critcl::at::caller!</p><p>::critcl::at::caller! offset</p><p>::critcl::at::caller! offset level</p><p>::critcl::at::here!</p><p>::critcl::collect_begin</p><p>::critcl::collect_end</p><p>::critcl::collect script</p><p>::critcl::make path contents</p><p>::preload library</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>The <b>critcl</b> package is the core of the system. For an overview of the complete system, see <i>Introduction To CriTcl</i>. For the usage of the standalone <b>critcl</b> program, see <i>CriTcl Application</i>. This core package maybe be used to embed C code into Tcl scripts. It also provides access to the internals that other parts of the core use and which are of interest to those wishing to understand the internal workings of the core and of the API it provides to the <i>CriTcl Application</i>. These advanced sections are marked as such so that those simply wishing to use the package can skip them.</p>
<p>This package resides in the Core Package Layer of CriTcl.</p>

<pre>+----------------+
|Applications    |
| critcl         |
| critcl::app    |
+----------------+
*================*
|Core Packages   |
| critcl         |
| critcl::util   |
*================*
+----------------+
|Support Packages|
| stubs::*       |
| md5, platform  |
|  ...           |
+----------------+
</pre> <h2>API</h2>
<p>A short note ahead of the documentation: Instead of repeatedly talking about &quot;a Tcl script with embbedded C code&quot;, or &quot;a Tcl script containing CriTcl commands&quot;, we call such a script a <i>CriTcl script</i>. A file containing a <i>CriTcl script</i> usually has the extension <b>.tcl</b> or <b>.critcl</b>.</p> <h3>EMBEDDED C CODE</h3>
<p>The following commands append C code fragments to the current module. Fragments appear in the module in the order they are appended, so the earlier fragments (variables, functions, macros, etc.) are visible to later fragments.</p>
<dl> 
<dt><b>::critcl::ccode</b> <i>fragment</i></dt> 
<dd>Appends the C code in <i>fragment</i> to the current module and returns the empty string. See <b>Runtime Behaviour</b>.</dd> 
<dt><b>::critcl::ccommand</b> <i>tclname</i> <i>cname</i></dt> 
<dd>As documented below, except that <i>cname</i> is the name of a C function that already exists.</dd> 
<dt><b>::critcl::ccommand</b> <i>tclname</i> <i>arguments</i> <i>body</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Appends the code to create a Tcl command named <i>tclname</i> and a corresponding C function whose body is <i>body</i> and which behaves as documented for Tcl's own <i>Tcl_CreateObjCommand</i> [https://www.tcl-lang.org/man/tcl/TclLib/CrtObjCmd.htm]. <p><i>aguments</i> is a list of zero to four names for the standard arguments <b>clientdata</b>, <b>interp</b>, <b>objc</b>, and <b>objv</b>. The standard default names are used in place of any missing names. This is a more low-level way than <b>critcl::cproc</b> to define a command, as processing of the items in <b>objv</b> is left to the author, affording complete control over the handling of the arguments to the command. See section <b>Runtime Behaviour</b>.</p> <p>Returns the empty string.</p> <p>Each <i>option</i> may be one of:</p> </dd>
</dl> <dl> 
<dt><b>-clientdata</b> <i>c-expression</i></dt> 
<dd>Provides the client data for the new command. <b>NULL</b> by default.</dd> 
<dt><b>-delproc</b> <i>c-expression</i></dt> 
<dd>Provides a function pointer of type <i>Tcl_CmdDeleteProc</i> [https://www.tcl-lang.org/man/tcl/TclLib/CrtObjCmd.htm] as the deletion function for the new command. <b>NULL</b> by default.</dd> 
<dt><b>-cname</b> <i>boolean</i></dt> 
<dd>If <b>false</b> (the default), a name for the corresponding C function is automatically derived from the fully-qualified <i>tclname</i>. Otherwise, name of the C function is the last component of <i>tclname</i>.</dd>
</dl> <dl> 
<dt><b>::critcl::cdata</b> <i>tclname</i> <i>data</i></dt> 
<dd>Appends the code to create a new Tcl command named <i>tclname</i> which returns <i>data</i> as a <b>ByteArray</b> result. <p>Returns the empty string.</p> </dd> 
<dt><b>::critcl::cconst</b> <i>tclname</i> <i>resulttype</i> <i>value</i></dt> 
<dd>Appends the code to create a new Tcl command named <i>tclname</i> which returns the constant <i>value</i> having the Tcl type <i>resulttype</i>. <i>value</i> can be a C macro or a function <i>call</i> (including the parentheses) to any visible C function that does not take arguments. Unlike <b>critcl::cdata</b>, <i>resulttype</i> can be any type known to <b>critcl::cproc</b>. Its semantics are equivalent to:</dd>
</dl> <pre>    cproc $tclname {} $resulttype &quot;return $value ;&quot;
</pre> <p>This is more efficient than <b>critcl::cproc</b> since there is no C function generated.</p>
<p>Returns the empty string.</p>
<dl> 
<dt><b>::critcl::cdefines</b> <i>list of glob patterns</i> ?<i>namespace</i>?</dt> 
<dd>Arranges for <i>C enum</i> and <i>#define</i> values that match one of the patterns in <i>glob patterns</i> to be created in the namespace <i>namespace</i>, each variable having the same as the corresponding C item. The default namespace is the global namespace. A pattern that matches nothing is ignored. <p>The Tcl variables are created when the module is compiled, using the preprocessor in order to properly find all matching C definitions.</p> <p>Produces no C code. The desired C definitions must already exist.</p> </dd> 
<dt><b>::critcl::cproc</b> <i>name</i> <i>arguments</i> <i>resulttype</i> <i>body</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Appends a function having <i>body</i> as its body, another shim function to perform the needed conversions, and the code to create a corresponding Tcl command named <i>tclname</i>. Unlike <b>critcl::ccommand</b> the arguments and result are typed, and CriTcl generates the code to convert between Tcl_Obj values and C data types. See also <b>Runtime Behaviour</b>. <p>Returns the empty string.</p>  </dd>
</dl> <dl> 
<dt>string <i>option</i></dt> 
<dd>Each may be one of:</dd>
</dl> <dl> 
<dt><b>-cname</b> <i>boolean</i></dt> 
<dd>If <b>false</b> (the default), a name for the corresponding C function is automatically derived from the fully-qualified <i>tclname</i>. Otherwise, name of the C function is the last component of <i>tclname</i>.</dd> 
<dt><b>-pass-cdata</b> <i>boolean</i></dt> 
<dd>If <b>false</b> (the default), the shim function performing the conversion to and from Tcl level does not pass the ClientData as the first argument to the function.</dd> 
<dt><b>-arg-offset</b> <i>int</i></dt> 
<dd>A non-negative integer, <b>0</b> by default, indicating the number of hidden arguments preceding the actual procedure arguments. Used by higher-order code generators where there are prefix arguments which are not directly seen by the function but which influence argument counting and extraction.</dd>
</dl> <dl> 
<dt>string <i>resulttype</i></dt> 
<dd>May be a predefined or a custom type. See <i>CriTcl cproc Type Reference</i> for the full list of predefined types and how to extend them. Unless otherwise noted, the Tcl return code is always <b>TCL_OK</b>.</dd> 
<dt>list <i>arguments</i></dt> 
<dd>Is a multi-dictionary where each key is an argument type and its value is the argument name. For example:</dd>
</dl> <pre> int x int y</pre> <p>Each argument name must be a valid C identifier.</p>
<p>If the name is a list containing two items, the first item is the name and the second item is the default value. A limited form of variadic arguments can be accomplished using such default values. For example:</p> <pre> int {x 1}</pre> <dl> 
 
<dd>Here <i>x</i> is an optional argument of type <b>int</b> with a default value of <b>1</b>. <p>Argument conversion is completely bypassed when the argument is not provided, so a custom converter doing validation does not get the chance to validate the default value. In this case, the value should be checked in the body of the function.</p> <p>Each argument type may be a predefined or custom type. See <i>CriTcl cproc Type Reference</i> for the full list of predefined types and how to extend them.</p> </dd>
</dl> <dl> 
<dt><b>::critcl::cproc</b> <i>name</i> <i>arguments</i> <i>resulttype</i></dt> 
<dd>As documented below, but used when the C function named <i>name</i> already exists.</dd> 
<dt><b>::critcl::cinit</b> <i>text</i> <i>externals</i></dt> 
<dd>Appends the C code in <i>text</i> and <i>externals</i>, but only after all the other fragments appended by the previously-listed commands regardless of their placement in the <i>CriTcl script</i> relative to this command. Thus, all their content is visible. See also <b>Runtime Behaviour</b>. <p>The C code in <i>text</i> is placed into the body of the initialization function of the shared library backing the <i>CriTcl script</i>, and is executed when this library is loaded into the interpreter. It has access to the variable <b>Tcl_Interp* interp</b> referencing the Tcl interpreter currently being initialized.</p> <p><i>externals</i> is placed outside and just before the initialization function, making it a good place for any external symbols required by initialization function, but which should not be accessible by any other parts of the C code.</p> <p>Calls to this command are cumulative.</p> <p>Returns the empty string.</p> </dd> 
<dt><b>::critcl::include</b> <i>path</i></dt> 
<dd>This command is a convenient shorthand for</dd>
</dl> <pre>critcl::code {
  #include &lt;${path}&gt;
}
</pre> <h3>STUBS TABLE MANAGEMENT</h3>
<p>CriTcl versions 3 and later provide <b>critcl::api</b> to create and manipulate stubs tables, Tcl's dynamic linking mechanism handling the resolution of symbols between C extensions. See <i>http://wiki.tcl-lang.org/285</i> for an introduction, and section <b>Stubs Tables</b> for the details of CriTcl's particular variant.</p>
<p>Importing stubs tables, i.e. APIs, from another extension:</p>
<dl> 
<dt><b>::critcl::api</b> <b>import</b> <i>name</i> <i>version</i></dt> 
<dd>Adds the following include directives into the <i>CriTcl script</i> <i>and</i> each of its companion &quot;<i>.c</i>&quot; files:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>#include &lt;<b>name</b>/<b>name</b>Decls.h&gt;</dd> 
<dt>[2]</dt> 
<dd>#include &lt;<b>name</b>/<b>name</b>StubLib.h&gt;</dd>
<dd>Returns an error if &quot;<i></i><b>name</b>&quot; isn't in the search path for the compiler. See <b>critcl::cheaders</b> and the critcl application's <b>-I</b> and <b>-includedir</b> options. <p><i>Important:</i> If <b>name</b> is a fully-qualified name in a non-global namespace, e.g. &quot;c::stack&quot;, the namespace separators &quot;::&quot; are converted into underscores (&quot;_&quot;) in path names, C code, etc.</p> <p><b>name</b>/<b>name</b>Decls.h contains the stubs table type declarations, mapping macros, etc., and may include package-specific headers. See <b>critcl::api header</b>, below. An <i>#include</i> directive is added at the beginning of the generated code for <i>CriTcl script</i> and at the beginning of each of its companion &quot;<i>.c</i>&quot; files.</p> <p><b>name</b>/<b>name</b>StubLib.h contains the stubs table variable definition and the function to initialize it. An <i>#include</i> directive for it is added to the initialization code for the <i>CriTcl script</i> , along with a call to the initializer function.</p> <p>If &quot;<i></i><b>name</b>/<b>name</b>.decls&quot; accompanies <b>name</b>/<b>name</b>Decls.h, it should contain the external representation of the stubs table used to generate the headers. The file is read and the internal representation of the stubs table returned for use by the importing package. Otherwise, the empy string is returned.</p> <p>One possible use would be the automatic generation of C code calling on the functions listed in the imported API.</p> <p>When generating a TEA package the names of the imported APIs are used to declare <b>configure</b> options with which the user can declare a non-standard directory for the headers of the API. Any API <b>name</b> is translated into a single configure option <b>--with-</b><b>name</b>-include.</p> </dd></dl>
<p>Declaration and export of a stubs table, i.e. API, for the <i>CriTcl script</i>:</p>
<dl> 
<dt><b>::critcl::api</b> <b>function</b> <i>resulttype</i> <i>name</i> <i>arguments</i></dt> 
<dd>Adds to the public API of the <i>CriTcl script</i> the signature for the function named <i>name</i> and having the signature specified by <i>arguments</i> and <i>resulttype</i>. Code is generated for a &quot;<i>.decls</i>&quot; file, the corresponding public headers, and a stubs table usable by <b>critcl::api import</b>. <p><i>arguments</i> is a multidict where each key is an argument type and its value is the argument name, and <i>resulttype</i> is a C type.</p> </dd> 
<dt><b>::critcl::api</b> <b>header</b> ?<i>glob pattern</i>...?</dt> 
<dd>Each file matching a <i>glob pattern</i> is copied into the directory containing the generated headers, and an <i>#include</i> directive for it is added to &quot;<i>Decls.h</i>&quot; for the <i>CriTcl script</i>. Returns an error if a <i>glob pattern</i> matches nothing. <p>A pattern for a relative path is resolved relative to the directory containing the <i>CriTcl script</i>.</p> </dd> 
<dt><b>::critcl::api</b> <b>extheader</b> ?<i>file</i>...?</dt> 
<dd>Like <b>::critcl::api header</b>, but each <i>file</i> should exist in the external development environment. An <i>#include</i> directive is added to &quot;<i></i><b>foo</b>Decls.h&quot;, but <i>file</i> is not copied to the package header directory. <i>file</i> is not a glob pattern as CriTcl has no context, i.e directory, in which to expand such patterns.</dd>
</dl>
<p>As with the headers for an imported API, an <i>#include</i> directive is added to the generated code for the <i>CriTcl script</i> and to each companion &quot;<i>.c</i>&quot; file.</p>
<p>In &quot;compile &amp; run&quot; mode the generated header files and any companion headers are placed in the <b>Result Cache</b> subdirectory for the <i>CriTcl script</i>. This directory is added to the include search path of any other package importing this API and and building in mode &quot;compile &amp; run&quot;.</p>
<p>In &quot;generate package&quot; mode <b>-includedir</b> specifies the subdirectory in the package to place the generated headers in. This directory is added to the search paths for header files, ensuring that a package importing an API finds it if the package exporting that API used the same setting for <b>-includedir</b>.</p>
<p>In &quot;generate TEA&quot; mode the static scanner recognizes <b>critcl::api header</b> as a source of companion files. It also uses data from calls to <b>critcl::api import</b> to add support for <b>--with-</b><b>foo</b>-include options into the generated &quot;<i>configure(.in)</i>&quot; so that a user may specify custom locations for the headers of any imported API.</p> <h3>PACKAGE META DATA</h3>
<p>CriTcl versions 3 and later can create TEApot meta-data to be placed into &quot;<i>teapot.txt</i>&quot; in a format suitable for use by the <i>TEApot tools</i> [http://docs.activestate.com/activetcl/8.5/tpm/toc.html].</p>
<p>In version 2, some meta data support was already present through <b>::critcl::license</b>, but this was only used to generate &quot;<i>license.txt</i>&quot;.</p>
<dl> 
<dt><b>::critcl::license</b> <i>author</i> ?<i>text</i>...?</dt> 
<dd>Ignored in &quot;compile &amp; run&quot; mode. <p>In &quot;generate package&quot; mode provides information about the author of the package and the license for the package.</p> <p><i>text</i> arguments are concatenated to form the text of the license, which is written to &quot;<i>license.terms</i>&quot; in the same directory as &quot;<i>pkgIndex.tcl</i>&quot;. If no <i>text</i> is provided the license is read from &quot;<i>license.terms</i>&quot; in the same directory as the <i>CriTcl script</i>.</p> <p>This information takes precedence over any information specified through the generic API <b>::critcl::meta</b>. It is additionally placed into the meta data file &quot;<i>teapot.txt</i>&quot; under the keys <i>as::author</i> and <i>license</i>.</p> </dd> 
<dt><b>::critcl::summary</b> <i>text</i></dt> 
<dd>Ignored in &quot;compile &amp; run&quot; mode. <p>In &quot;generate package&quot; mode places a short, preferably one-line description of the package into the meta data file &quot;<i>teapot.txt</i>&quot; under the key <i>summary</i>. This information takes precedence over information specified through the generic API <b>::critcl::meta</b>.</p> </dd> 
<dt><b>::critcl::description</b> <i>text</i></dt> 
<dd>Ignored in &quot;compile &amp; run&quot; mode. <p>In &quot;generate package&quot; mode places a longer description of the package into the meta data file &quot;<i>teapot.txt</i>&quot;, under the key <i>description</i>. The data specified by this command takes precedence over any information specified through the generic API <b>::critcl::meta</b>.</p> </dd> 
<dt><b>::critcl::subject</b> ?<i>key</i>...?</dt> 
<dd>Ignored in &quot;compile &amp; run&quot; mode. <p>In &quot;generate package&quot; mode places each <i>key</i> into the meta data file &quot;<i>teapot.txt</i>&quot;, under the key <i>subject</i>. This information takes precedence over any information specified through the generic API <b>::critcl::meta</b>.</p> <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::meta</b> <i>key</i> ?<i>word</i>...?</dt> 
<dd>Provides arbitrary meta data outside of the following reserved keys: <i>as::author</i>, <i>as::build::date</i>, <i>description</i>, <i>license</i>, <i>name</i>, <i>platform</i>, <i>require</i> <i>subject</i>, <i>summary</i>, and <i>version</i>, Its behaviour is like <b>::critcl::subject</b> in that it treats all keys as list of words, with each call providing one or more words for the key, and multiple calls extending the data for an existing key, if not reserved. <p>While it is possible to declare information for one of the reserved keys with this command such data is ignored when the final meta data is assembled and written.</p> <p>Use the commands <b>::critcl::license</b>, <b>::critcl::summary</b>, <b>::critcl::description</b> <b>::critcl::subject</b>, <b>package require</b>, and <b>package provide</b> to declare data for the reserved keys.</p> <p>The information for the reserved keys <i>as::build::date</i> and <i>platform</i> is automatically generated by <b>critcl</b> itself.</p> </dd> 
<dt><b>::critcl::meta?</b> <i>key</i></dt> 
<dd>Returns the value in the metadata associated with <i>key</i>. <p>Used primarily to retrieve the name of the package from within utility packages having to adapt C code templates to their environment. For example, <b>critcl::class</b> uses does this.</p> </dd> 
<dt><b>::critcl::buildrequirement</b> <i>script</i></dt> 
<dd>Provides control over the capturing of dependencies declared via <b>package require</b>. <i>script</i> is evaluated and any dependencies declared within are ignored, i.e. not recorded in the meta data.</dd>
</dl> <h3>CONTROL &amp; INTERFACE</h3>
<p>These commands control the details of compilation and linking a <i>CriTcl script</i>. The information is used only to compile/link the object for the <i>CriTcl script</i>. For example, information for &quot;<i>FOO.tcl</i>&quot; is kept separate from information for &quot;<i>BAR.tcl</i>&quot;.</p>
<dl> 
<dt><b>::critcl::cheaders</b> ?<i>arg</i>...?</dt> 
<dd>Provides additional header locations. <p>Each argument is a glob pattern. If an argument begins with <b>-</b> it is an argument to the compiler. Otherwise the parent directory of each matching path is a directory to be searched for header files. Returns an error if a pattern matches no files. A pattern for a relative path is resolved relative to the directory containing the <i>CriTcl script</i>.</p> <p><b>#include</b> lines are not automatically generated for matching header files. Use <b>critcl::include</b> or <b>critcl::ccode</b> as necessary to add them.</p> <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::csources</b> ?<i>glob pattern</i>...?</dt> 
<dd>Matching paths become inputs to the compilation of the current object along with the sources for the current <i>CriTcl script</i>. Returns an error if no paths match a pattern. A pattern for a relative path is resolved relative to the directory containing the <i>CriTcl script</i>. <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::clibraries</b> ?<i>glob pattern</i>...?</dt> 
<dd>provides the link step with additional libraries and library locations. A <i>glob pattern</i> that begins with <b>-</b> is added as an argument to the linker. Otherwise matching files are linked into the shared library. Returns an error if no paths match a pattern. A pattern for a relative path is resolved relative to the directory containing the <i>CriTcl script</i>. <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::source</b> <i>glob pattern</i></dt> 
<dd>Evaluates as scripts the files matching each <i>glob pattern</i>. Returns an error if there are no matching files. A pattern for a relative path is resolved relative to the directory containing the <i>CriTcl script</i>.</dd> 
<dt><b>::critcl::tsources</b> <i>glob pattern</i>...</dt> 
<dd>Provides the information about additional Tcl script files to source when the shared library is loaded. <p>Matching paths are made available to the generated shared library when it is loaded for the current <i>CriTcl script</i>. Returns an error if a pattern matches no files. A pattern for a relative path is resolved relative to the directory containing the <i>CriTcl script</i>.</p> <p>Calls to this command are cumulative.</p> <p>After the shared library has been loaded, the declared files are sourced in the same order that they were provided as arguments.</p> </dd> 
<dt><b>::critcl::owns</b> <i>glob pattern</i>...</dt> 
<dd>Ignored in &quot;compile and run&quot; and &quot;generate package&quot; modes. In &quot;generate TEA&quot; mode each file matching a <i>glob pattern</i> is a file to be included in the TEA extension but that could not be ascertained as such from previous commands like <b>critcl::csources</b> and <b>critcl::tsources</b>, either because of they were specified dynamically or because they were directly sourced.</dd> 
<dt><b>::critcl::cflags</b> ?<i>arg</i>...?</dt> 
<dd> <p>Each <i>arg</i> is an argument to the compiler.</p> <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::ldflags</b> ?<i>arg</i>...?</dt> 
<dd> <p>Each <i>arg</i> is an argument to the linker.</p> <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::framework</b> ?<i>arg</i>...?</dt> 
<dd>Each <i>arg</i> is the name of a framework to link on MacOS X. This command is ignored if OS X is not the target so that frameworks can be specified unconditionally. <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::tcl</b> <i>version</i></dt> 
<dd>Specifies the minimum version of the Tcl runtime to compile and link the package for. The default is <b>8.4</b>.</dd> 
<dt><b>::critcl::tk</b></dt> 
<dd>Arranges to include the Tk headers and link to the Tk stubs.</dd> 
<dt><b>::critcl::preload</b> <i>lib</i>...</dt> 
<dd>Arranges for the external shared library <i>lib</i> to be loaded before the shared library for the <i>CriTcl script</i> is loaded. <p>Calls to this command are cumulative.</p> <p>Each library <i>FOO</i> is searched for in the directories listed below, in the order listed. The search stops at the first existing path. Additional notes:</p> </dd>
</dl> <ul> <li><b>platform</b> is the placeholder for the target platform of the package.</li> <li>The extension &quot;<i>.so</i>&quot; is the placeholder for whatever actual extension is used by the target platform for its shared libraries.</li> <li>The search is relative to the current working directory.</li>
</ul> <dl> 
 
<dd>And now the paths, depending on the exact form of the library name:</dd>
</dl> <dl> 
<dt>FOO</dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>FOO.so</dd> 
<dt>[2]</dt> 
<dd>FOO/FOO.so</dd> 
<dt>[3]</dt> 
<dd>FOO/<b>platform</b>/FOO.so</dd>
</dl> <dl> 
<dt>PATH/FOO</dt> 
<dd>The exact set searched depends on the existence of directory &quot;<i>PATH/FOO</i>&quot;. If it exists, critcl searches</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>FOO.so</dd> 
<dt>[2]</dt> 
<dd>PATH/FOO/FOO.so</dd> 
<dt>[3]</dt> 
<dd>PATH/FOO/<b>platform</b>/FOO.so</dd>
<dd>Otherwise it searches</dd></dl> <dl> 
<dt>[1]</dt> 
<dd>FOO.so</dd> 
<dt>[2]</dt> 
<dd>PATH/FOO.so</dd> 
<dt>[3]</dt> 
<dd>PATH/<b>platform</b>/FOO.so</dd>
<dd>instead.</dd></dl>
<dl> 
<dt>/PATH/FOO</dt> 
<dd>Even when specifying FOO with an absolute path the first path searched is relative to the current working directory.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>FOO.so</dd> 
<dt>[2]</dt> 
<dd>/PATH/FOO.so</dd> 
<dt>[3]</dt> 
<dd>/PATH/<b>platform</b>/FOO.so</dd>
<dd>For developers who want to understand or modify the internals of the <b>critcl</b> package, <b>Preloading functionality</b> explains how preloading is implemented.</dd></dl>
<dl> 
<dt><b>::critcl::debug</b> <i>area</i>...</dt> 
<dd>Specifies what debugging features to activate. Internally each area is translated into area-specific flags for the compiler which are then handed over to <b>critcl::cflags</b>.</dd>
</dl> <dl> 
<dt><b>memory</b></dt> 
<dd>Specifies Tcl memory debugging.</dd> 
<dt><b>symbols</b></dt> 
<dd>Specifies compilation and linking with debugging symbols for use by a debugger or other tool.</dd> 
<dt><b>all</b></dt> 
<dd>Specifies all available debugging.</dd>
</dl> <h3>INTROSPECTION</h3>
<p>The following commands control compilation and linking.</p>
<dl> 
<dt><b>::critcl::check</b> ?<i>label</i>? <i>text</i></dt> 
<dd>Returns a <b>true</b> if the C code in <i>text</i> compiles sucessfully, and <b>false</b> otherwise. Used to check for availability of features in the build environment. If provided, <i>label</i> is used to uniquely mark the results in the generated log.</dd> 
<dt><b>::critcl::checklink</b> ?<i>label</i>? <i>text</i></dt> 
<dd>Like <b>critcl::check</b> but also links the compiled objects, returning <b>true</b> if the link is successful and <b>false</b> otherwise. If specified, <i>label</i> is used to uniquely mark the results in the generated log.</dd> 
<dt><b>::critcl::msg</b> ?<b>-nonewline</b>? <i>msg</i></dt> 
<dd>Scripts using <b>critcl::check</b> and <b>critcl::checklink</b> can use this command to report results. Does nothing in <i>compile &amp; run</i> mode. Tools like the <i>CriTcl Aplication</i> may redefine this command to implement their own message reporting. For example, <b>critcl::app</b> and any packages built on it print messages to <i>stdout</i>.</dd> 
<dt><b>::critcl::print</b> ?<b>-nonewline</b>? ?<i>chan</i>? <i>msg</i></dt> 
<dd>Used by the CriTcl internals to report activity. By default, effectively the same thing as <b>::puts</b>. Tools directly using either the CriTcl package or the CriTcl application package may redefine this procedure to implement their own output functionality. <p>For example, the newest revisions of <i>Kettle</i> [https://chiselapp.com/user/andreas_kupries/repository/Kettle/index] use this to highlight build warnings.</p> </dd> 
<dt><b>::critcl::compiled</b></dt> 
<dd>Returns <b>true</b> if the current <i>CriTcl script</i> is already compiled and <b>false</b> otherwise. <p>Enables a <i>CriTcl script</i> used as its own Tcl companion file (see <b>critcl::tsources</b>) to distinguish between being sourced for compilation in <i>compile &amp; run</i> mode and being sourced from either the result of <i>generate package</i> mode or during the load phase of <i>compile &amp; run</i> mode. The result is <b>false</b> in the first case and <b>true</b> in the later two cases.</p> </dd> 
<dt><b>::critcl::compiling</b></dt> 
<dd>Returns <b>true</b> if a working C compiler is available and <b>false</b> otherwise.</dd> 
<dt><b>::critcl::done</b></dt> 
<dd>Returns <b>true</b> when <i>CriTcl script</i> has been built and <b>false</b> otherwise. Only useful from within a <i>CriTcl script</i>. Enables the Tcl parts of a <i>CriTcl script</i> to distinguish between <i>prebuilt package</i> mode and <i>compile &amp; run</i> mode. <p>See also <b>Modes Of Operation/Use</b>.</p> </dd> 
<dt><b>::critcl::failed</b></dt> 
<dd>Returns <b>true</b> if the <i>CriTcl script</i> could not be built, and <b>false</b> otherwise. Forces the building of the package if it hasn't already been done, but not its loading. Thus, a <i>CriTcl script</i> can check itself for availability of the compiled components. Only useful from within a <i>CriTcl script</i>.</dd> 
<dt><b>::critcl::load</b></dt> 
<dd>Like <b>critcl::failed</b> except that it also forces the loading of the generated shared library, and that it returns <b>true</b> on success and <b>false</b> on failure. Thus, a <i>CriTcl script</i> can check itself for availability of the compiled components. Only useful from within a <i>CriTcl script</i>.</dd>
</dl> <h3>BUILD MANAGEMENT</h3>
<p>The following command manages global settings, i.e. configuration options which are independent of any <i>CriTcl script</i>.</p>
<p>This command should not be needed to write a <i>CriTcl script</i>. It is a management command which is only useful to the <i>CriTcl Application</i> or similar tools.</p>
<dl> 
<dt><b>::critcl::config</b> <i>option</i> ?<i>val</i>?</dt> 
<dd>Sets and returns the following global configuration options:</dd>
</dl> <dl> 
<dt><b>force</b> bool</dt> 
<dd>When <b>false</b> (the default), the C files are not built if there is a cached shared library.</dd> 
<dt><b>lines</b> bool</dt> 
<dd>When <b>true</b> (the default), #line directives are embedded into the generated C code. <p>This facility requires the use of a tclsh that provides <b>info frame</b>. Otherwise, no <i>#line</i> directives are emitted. The command is supported by Tcl 8.5 and higher. It is also supported by Tcl 8.4 provided that it was compiled with the define <b>-DTCL_TIP280</b>. An example of such is ActiveState's ActiveTcl.</p> <p>Developers of higher-level packages generating their own C code, either directly or indirectly through critcl, should also read section <b>Advanced: Location management</b> to see how critcl helps them in generating their directives. Examples of such packages come with critcl itself. See <b>critcl::iassoc</b> and <b>critcl::class</b>.</p> </dd> 
<dt><b>trace</b> bool</dt> 
<dd>When <b>false</b> (the default), no code tracing the entry and exit of CriTcl-backed commands in the <i>CriTcl script</i> is inserted. Insertion of such code implicitly activates the tracing facility in general. See <b>critcl::cutil</b>.</dd> 
<dt><b>I</b> path</dt> 
<dd>A single global include path to use for all files. Not set by default.</dd> 
<dt><b>combine</b> enum</dt> 

</dl> <dl> 
<dt><b>dynamic</b> (the default)</dt> 
<dd>Object files have the suffix <b>_pic</b>.</dd> 
<dt><b>static</b></dt> 
<dd>Object files have the suffix <b>_stub</b>.</dd> 
<dt><b>standalone</b></dt> 
<dd>Object files have no suffix, and the generated C files are compiled without using Tcl/Tk stubs. The result are object files usable for static linking into a <i>big shell</i>.</dd>
</dl> <dl> 
<dt><b>language</b> string</dt> 
 
<dt><b>keepsrc</b> bool</dt> 
<dd>When <b>false</b> (the default), the generated &quot;<i>.c</i>&quot; files are deleted after the &quot;<i>.o</i>&quot; files have been built.</dd> 
<dt><b>outdir</b> directory</dt> 
<dd>The directory where to place a generated shared library. By default, it is placed into the <b>Result Cache</b>.</dd>
</dl> <h3>RESULT CACHE MANAGEMENT</h3>
<p>The following commands control the <b>Result Cache</b>. These commands are not needed to simply write a <i>CriTcl script</i>.</p>
<dl> 
<dt><b>::critcl::cache</b> ?path?</dt> 
<dd>Sets and returns the path to the directory for the package's result cache. <p>The default location is &quot;<i>~/.critcl/[platform::generic]</i>&quot; and usually does not require any changes.</p> </dd> 
<dt><b>::critcl::clean_cache</b> ?<i>pattern</i>...?</dt> 
<dd>Cleans the result cache, i.e. removes any and all files and directories in it. If one or more patterns are specified then only the files and directories matching them are removed.</dd>
</dl> <h3>BUILD CONFIGURATION</h3>
<p>The following commands manage the build configuration, i.e. the per-platform information about compilers, linkers, and their commandline options. These commands are not needed to simply write a <i>CriTcl script</i>.</p>
<dl> 
<dt><b>::critcl::readconfig</b> <i>path</i></dt> 
<dd>Reads the build configuration file at <i>path</i> and configures the package using the information for the target platform.</dd> 
<dt><b>::critcl::showconfig</b> ?<i>chan</i>?</dt> 
<dd>Converts the active build configuration into a human-readable string and returns it, or if <i>chan</i> is provided prints the result to that channel.</dd> 
<dt><b>::critcl::showallconfig</b> ?<i>chan</i>?</dt> 
<dd>Converts the set of all known build configurations from the currently active build configuration file last set with <b>critcl::readconfig</b> into a string and returns it, or if <i>chan</i> is provided, prints it to that channel.</dd> 
<dt><b>::critcl::chooseconfig</b> <i>target</i> ?<i>nomatcherr</i>?</dt> 
<dd>Matches <i>target</i> against all known targets, returning a list containing all the matching ones. This search is first done on an exact basis, and then via glob matching. If no known target matches the argument the default is to return an empty list. However, if the boolean <i>nomatcherr</i> is specified and set an error is thrown using <b>critcl::error</b> instead.</dd> 
<dt><b>::critcl::setconfig</b> <i>target</i></dt> 
<dd>Configures the package to use the settings of <i>target</i>.</dd>
</dl> <h3>TOOL API</h3>
<p>The following commands provide tools like <i>CriTcl Application</i> or similar with deeper access to the package's internals. These commands are not needed to simply write a <i>CriTcl script</i>.</p>
<dl> 
<dt><b>::critcl::actualtarget</b></dt> 
<dd>Returns the platform identifier for the target platform, i.e. the platform to build for. Unlike <b>::critcl::targetplatform</b> this is the true target, with any cross-compilation information resolved.</dd> 
<dt><b>::critcl::buildforpackage</b> ?<i>flag</i>?</dt> 
<dd>Signals whether the next file is to be built for inclusion into a package. If not specified the <i>flag</i> defaults to <b>true</b>, i.e. building for a package. This disables a number of things in the backend, namely the linking of that file into a shared library and the loading of that library. It is expected that the build results are later wrapped into a larger collection.</dd> 
<dt><b>::critcl::cnothingtodo</b> <i>file</i></dt> 
<dd>Checks whether there is anything to build for <i>file</i>.</dd> 
<dt><b>::critcl::cresults</b> ?<i>file</i>?</dt> 
<dd>Returns information about building <i>file</i>, or <b>info script</b> If <i>file</i> is not provided. The result in question is a dictionary containing the following items:</dd>
</dl> <dl> 
<dt><b>clibraries</b></dt> 
<dd>A list of external shared libraries and/or directories needed to link <i>file</i>.</dd> 
<dt><b>ldflags</b></dt> 
<dd>A list of linker flags needed to link <i>file</i>.</dd> 
<dt><b>license</b></dt> 
<dd>The text of the license for the package <i>file</i> is located in.</dd> 
<dt><b>mintcl</b></dt> 
<dd>The minimum version of Tcl required by the package <i>file</i> is in to run successfully. A proper Tcl version number.</dd> 
<dt><b>objects</b></dt> 
<dd>A list of object files to link into <i>file</i>.</dd> 
<dt><b>preload</b></dt> 
<dd>A list of libraries to be preloaded in order to sucessfully load and use <i>file</i>.</dd> 
<dt><b>tk</b></dt> 
<dd><b>true</b> if <i>file</i> requires Tk and <b>false</b> otherwise.</dd> 
<dt><b>tsources</b></dt> 
<dd>A list of companion &quot;<i>.tcl</i>&quot; files to source in order to load and use the <i>CriTcl script</i> <i>file</i>.</dd> 
<dt><b>log</b></dt> 
<dd>The full build log generated by the compiler/linker, including command line data from critcl, and other things.</dd> 
<dt><b>exl</b></dt> 
<dd>The raw build log generated by the compiler/linker. Contains the output generated by the invoked applications.</dd>
</dl> <dl> 
<dt><b>::critcl::crosscheck</b></dt> 
<dd>Determines whether the package is configured for cross-compilation and prints a message to the standard error channel if so.</dd> 
<dt><b>::critcl::error</b> <i>msg</i></dt> 
<dd>Used to report internal errors. The default implementation simply returns the error. Tools like the <i>CriTcl Application</i> are allowed to redefine this procedure to perform their own way of error reporting. There is one constraint they are not allowed to change: The procedure must <i>not return</i> to the caller.</dd> 
<dt><b>::critcl::knowntargets</b></dt> 
<dd>Returns a list of the identifiers of all targets found during the last invocation of <b>critcl::readconfig</b>.</dd> 
<dt><b>::critcl::sharedlibext</b></dt> 
<dd>Returns the file extension for shared libraries on the target platform.</dd> 
<dt><b>::critcl::targetconfig</b></dt> 
<dd>Returns the identifier of the target to build for, as specified by either the user or the system.</dd> 
<dt><b>::critcl::buildplatform</b></dt> 
<dd>Returns the identifier of the build platform, i.e. where the package is running on.</dd> 
<dt><b>::critcl::targetplatform</b></dt> 
<dd>Returns the identifier of the target platform, i.e. the platform to compile for. In contrast to <b>::critcl::actualtarget</b> this may be the name of a cross-compilation target.</dd> 
<dt><b>::critcl::cobjects</b> ?<i>glob pattern</i>...?</dt> 
<dd>Like <b>::critcl::clibraries</b>, but instead of matching libraries, each <i>glob pattern</i> matches object files to be linked into the shared object (at compile time, not runtime). If a <i>glob pattern</i> matches nothing an error is returned. Not listed in <b>Control &amp; Interface</b> because it is of no use to package writers. Only tools like the <i>CriTcl Application</i> need it. <p>A pattern for a relative path is resolved relative to the directory containing the <i>CriTcl script</i>.</p> <p>Calls to this command are cumulative.</p> </dd> 
<dt><b>::critcl::scan</b> <i>path</i></dt> 
<dd>The main entry point to CriTcl's static code scanner. Used by tools to implement processing modes like the assembly of a directory hierarchy containing a TEA-lookalike buildystem, etc. <p>Scans <i>path</i> and returns a dictionary containing the following items:</p> </dd>
</dl> <dl> 
<dt>version</dt> 
<dd>Package version.</dd> 
<dt>org</dt> 
<dd>Author(ing organization).</dd> 
<dt>files</dt> 
<dd>List of the companion files, relative to the directory of the input file.</dd>
</dl> <dl> 
<dt><b>::critcl::name2c</b> <i>name</i></dt> 
<dd>Given the Tcl-level identifier <i>name</i>, returns a list containing the following details of its conversion to C:</dd>
</dl> <ul> <li>Tcl namespace prefix</li> <li>C namespace prefix</li> <li>Tcl base name</li> <li>C base name</li>
</ul> <p>For use by utilities that provide Tcl commands without going through standard commands like <b>critcl::ccommand</b> or <b>critcl::cproc</b>. <b>critcl::class</b> does this.</p> <h3>ADVANCED: EMBEDDED C CODE</h3>
<p>For advanced use, the following commands used by <b>critcl::cproc</b> itself are exposed.</p>
<dl> 
<dt><b>::critcl::argnames</b> <i>arguments</i></dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list of the corresponding user-visible names.</dd> 
<dt><b>::critcl::argcnames</b> <i>arguments</i></dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list of the corresponding C variable names for the user-visible names. The names returned here match the names used in the declarations and code returned by <b>::critcl::argvardecls</b> and <b>::critcl::argconversion</b>.</dd> 
<dt><b>::critcl::argcsignature</b> <i>arguments</i></dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list of the corresponding C parameter declarations.</dd> 
<dt><b>::critcl::argvardecls</b> <i>arguments</i></dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list of the corresponding C variable declarations. The names used in these declarations match the names returned by <b>::critcl::argcnames</b>.</dd> 
<dt><b>::critcl::argconversion</b> <i>arguments</i> ?<i>n</i>?</dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list of C code fragments converting the user visible arguments found in the declaration from Tcl_Obj* to C types. The names used in these statements match the names returned by <b>::critcl::argcnames</b>. <p>The generated code assumes that the procedure arguments start at index <i>n</i> of the <b>objv</b> array. The default is <b>1</b>.</p> </dd> 
<dt><b>::critcl::argoptional</b> <i>arguments</i></dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list of boolean values indicating which arguments are optional (<b>true</b>), and which are not (<b>false</b>).</dd> 
<dt><b>::critcl::argdefaults</b> <i>arguments</i></dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list containing the default values for all optional arguments.</dd> 
<dt><b>::critcl::argsupport</b> <i>arguments</i></dt> 
<dd>Given an argument declaration as documented for <b>critcl::cproc</b>, returns a list of C code fragments needed to define the necessary supporting types.</dd>
</dl> <h3>CUSTOM BUILD CONFIGURATION</h3>
<p>This package provides one command for the management of package-specific, i.e. developer-specified custom build configuration options.</p>
<dl> 
<dt><b>::critcl::userconfig</b> <b>define</b> <i>name</i> <i>description</i> <i>type</i> ?<i>default</i>?</dt> 
<dd>This command defines custom build configuration option, with <i>description</i>, <i>type</i> and optional <i>default</i> value. <p>The type can be either <b>bool</b>, or a list of values.</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>For <b>bool</b> the default value, if specified, must be a boolean. If it is not specified it defaults to <b>true</b>.</dd> 
<dt>[2]</dt> 
<dd>For a list of values the default value, if specified, must be a value found in this list. If it is not specified it defaults to the first value of the list.</dd>
</dl> <p>The <i>description</i> serves as in-code documentation of the meaning of the option and is otherwise ignored. When generating a TEA wrapper the description is used for the <b>configure</b> option derived from the option declared by the command.</p>
<p>A boolean option <b>FOO</b> are translated into a pair of configure options, <b>--enable-</b><b>FOO</b> and <b>--disable-</b><b>FOO</b>, whereas an option whose <i>type</i> is a list of values is translated into a single configure option <b>--with-</b><b>FOO</b>.</p>
<dl> 
<dt><b>::critcl::userconfig</b> <b>query</b> <i>name</i></dt> 
<dd>This command queries the database of custom build configuration option for the current &quot;<i>.critcl</i>&quot; file and returns the chosen value. This may be the default if no value was set via <b>::critcl::userconfig set</b>. <p>It is at this point that definitions and set values are brought together, with the latter validated against the definition.</p> </dd> 
<dt><b>::critcl::userconfig</b> <b>set</b> <i>name</i> <i>value</i></dt> 
<dd>This command is for use by a tool, like the <b>critcl</b> application, to specify values for custom build configuration options. <p>At the time this command is used only the association between option name and value is recorded, and nothing else is done. This behaviour is necessary as the system may not know if an option of the specified name exists when the command is invoked, nor its type.</p> <p>Any and all validation is defered to when the value of an option is asked for via <b>::critcl::userconfig query</b>.</p> <p>This means that it is possible to set values for any option we like, and the value will take effect only if such an option is both defined and used later on.</p> </dd>
</dl> <h3>ADVANCED: LOCATION MANAGEMENT</h3>
<p>First a small introduction for whose asking themselves ´what is location management' ?</p>
<p>By default critcl embeds <i>#line</i> directives into the generated C code so that any errors, warnings and notes found by the C compiler during compilation will refer to the &quot;<i>.critcl</i>&quot; file the faulty code comes from, instead of the generated &quot;<i>.c</i>&quot; file.</p>
<p>This facility requires the use of a tclsh that provides <b>info frame</b>. Otherwise, no <i>#line</i> directives are emitted. The command is supported by Tcl 8.5 and higher. It is also supported by Tcl 8.4 provided that it was compiled with the define <b>-DTCL_TIP280</b>. An example of such is ActiveState's ActiveTcl.</p>
<p>Most users will not care about this feature beyond simply wanting it to work and getting proper code references when reading compiler output.</p>
<p>Developers of higher-level packages generating their own C code however should care about this, to ensure that their generated code contains proper references as well. Especially as this is key to separating bugs concerning code generated by the package itself and bug in the user's code going into the package, if any.</p>
<p>Examples of such packages come with critcl itself, see the implementation of packages <b>critcl::iassoc</b> and <b>critcl::class</b>.</p>
<p>To help such developers eight commands are provided to manage such <i>location</i> information. These are listed below.</p>
<p>A main concept is that they all operate on a single <i>stored location</i>, setting, returning and clearing it. Note that this location information is completely independent of the generation of <i>#line</i> directives within critcl itself.</p>
<dl> 
<dt><b>::critcl::at::caller</b></dt> 
<dd>This command stores the location of the caller of the current procedure as a tuple of file name and linenumber. Any previously stored location is overwritten. The result of the command is the empty string.</dd> 
<dt><b>::critcl::at::caller</b> <i>offset</i></dt> 
<dd>As above, the stored line number is modified by the specified offset. In essence an implicit call of <b>critcl::at::incr</b>.</dd> 
<dt><b>::critcl::at::caller</b> <i>offset</i> <i>level</i></dt> 
<dd>As above, but the level the location information is taken from is modified as well. Level <b>0</b> is the caller, <b>-1</b> its caller, etc.</dd> 
<dt><b>::critcl::at::here</b></dt> 
<dd>This command stores the current location in the current procedure as a tuple of file name and linenumber. Any previously stored location is overwritten. The result of the command is the empty string. <p>In terms of <b>::critcl::at::caller</b> this is equivalent to</p> </dd>
</dl> <pre>	critcl::at::caller 0 1
</pre> <dl> 
<dt><b>::critcl::at::get*</b></dt> 
<dd>This command takes the stored location and returns a formatted <i>#line</i> directive ready for embedding into some C code. The stored location is left untouched. Note that the directive contains its own closing newline. <p>For proper nesting and use it is recommended that such directives are always added to the beginning of a code fragment. This way, should deeper layers add their own directives these will come before ours and thus be inactive. End result is that the outermost layer generating a directive will 'win', i.e. have its directive used. As it should be.</p> </dd> 
<dt><b>::critcl::at::get</b></dt> 
<dd>This command is like the above, except that it also clears the stored location.</dd> 
<dt><b>::critcl::at::=</b> <i>file</i> <i>line</i></dt> 
<dd>This command allows the caller to set the stored location to anything they want, outside of critcl's control. The result of the command is the empty string.</dd> 
<dt><b>::critcl::at::incr</b> <i>n</i>...</dt> 
 
<dt><b>::critcl::at::incrt</b> <i>str</i>...</dt> 
<dd>These commands allow the user to modify the line number of the stored location, changing it incrementally. The increment is specified as either a series of integer numbers (<b>incr</b>), or a series of strings to consider (<b>incrt</b>). In case of the latter the delta is the number of lines endings found in the strings.</dd> 
<dt><b>::critcl::at::caller!</b></dt> 
 
<dt><b>::critcl::at::caller!</b> <i>offset</i></dt> 
 
<dt><b>::critcl::at::caller!</b> <i>offset</i> <i>level</i></dt> 
 
<dt><b>::critcl::at::here!</b></dt> 
<dd>These are convenience commands combining <b>caller</b> and <b>here</b> with <b>get</b>. I.e. they store the location and immediately return it formatted as proper <i>#line</i> directive. Also note that after their use the stored location is cleared.</dd>
</dl> <h3>ADVANCED: DIVERSIONS</h3>
<p>Diversions are for higher-level packages generating their own C code, to make their use of critcl's commands generating <b>Embedded C Code</b> easier.</p>
<p>These commands normally generate all of their C code for the current &quot;<i>.critcl</i>&quot; file, which may not be what is wanted by a higher-level package.</p>
<p>With a diversion the generator output can be redirected into memory and from there on then handled and processed as the caller desires before it is committed to an actual &quot;<i>.c</i>&quot; file.</p>
<p>An example of such a package comes with critcl itself, see the implementation of package <b>critcl::class</b>.</p>
<p>To help such developers three commands are provided to manage diversions and the collection of C code in memory. These are:</p>
<dl> 
<dt><b>::critcl::collect_begin</b></dt> 
<dd>This command starts the diversion of C code collection into memory. <p>The result of the command is the empty string.</p> <p>Multiple calls are allowed, with each call opening a new nesting level of diversion.</p> </dd> 
<dt><b>::critcl::collect_end</b></dt> 
<dd>This command end the diversion of C code collection into memory and returns the collected C code. <p>If multiple levels of diversion are open the call only closes and returns the data from the last level.</p> <p>The command will throw an error if no diversion is active, indicating a mismatch in the pairing of <b>collect_begin</b> and <b>collect_end</b>.</p> </dd> 
<dt><b>::critcl::collect</b> <i>script</i></dt> 
<dd>This is a convenience command which runs the <i>script</i> under diversion and returns the collected C code, ensuring the correct pairing of <b>collect_begin</b> and <b>collect_end</b>.</dd>
</dl> <h3>ADVANCED: FILE GENERATION</h3>
<p>While file generation is related to the diversions explained in the previous section they are not the same. Even so, like diversions this feature is for higher-level packages generating their own C code.</p>
<p>Three examples of utility packages using this facility comes with critcl itself. See the implementations of packages <b>critcl::literals</b>, <b>critcl::bitmap</b>, and <b>critcl::enum</b>.</p>
<p>When splitting a package implementation into pieces it is often sensible to have a number of pure C companion files containing low-level code, yet these files may require information about the code in the main &quot;<i>.critcl</i>&quot; file. Such declarations are normally not exportable and using the stub table support does not make sense, as this is completely internal to the package.</p>
<p>With the file generation command below the main &quot;<i>.critcl</i>&quot; file can generate any number of header files for the C companions to pick up.</p>
<dl> 
<dt><b>::critcl::make</b> <i>path</i> <i>contents</i></dt> 
<dd>This command creates the file <i>path</i> in a location where the C companion files of the package are able to pick it up by simple inclusion of <i>path</i> during their compilation, without interfering with the outer system at all. <p>The generated file will contain the specified <i>contents</i>.</p> </dd>
</dl> <h2>CONCEPTS</h2> <h3>MODES OF OPERATION/USE</h3>
<p>CriTcl can be used in three different modes of operation, called</p>
<dl> 
<dt>[1]</dt> 
<dd><i>Compile &amp; Run</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>Generate Package</i></dd> 
<dt>[3]</dt> 
<dd><i>Generate TEA Package</i></dd>
</dl>
<p><i>Compile &amp; Run</i> was the original mode and is the default for <i>critcl_pkg</i>. Collects the C fragments from the <i>CriTcl script</i>, builds them as needed, and caches the results to improve load times later.</p>
<p>The second mode, <i>Generate Package</i>, was introduced to enable the creation of (prebuilt) deliverable packages which do not depend on the existence of a build system, i.e. C compiler, on the target machine. This was originally done through the experimental <b>Critbind</b> tool, and is now handled by the <i>CriTcl Application</i>, also named <b>critcl</b>.</p>
<p>Newly introduced with CriTcl version 3 is <i>Generate TEA Package</i>. This mode constructs a directory hierarchy from the package which can later be built like a regular TEA package, i.e. using</p> <pre>	.../configure --prefix ...
	make all isntall
</pre> <p>Regarding the caching of results please read the section about the <b>Result Cache</b> fore more details.</p> <h3>RUNTIME BEHAVIOUR</h3>
<p>The default behaviour of critcl, the package is to defer the compilation, linking, and loading of any C code as much as possible, given that this is an expensive operation, mainly in the time required. In other words, the C code embedded into a &quot;<i>.critcl</i>&quot; file is built only when the first C command or procedure it provides is invoked. This part of the system uses standard functionality built into the Tcl core, i.e. the <b>auto_index</b> variable to map from commands to scripts providing them and the <b>unknown</b> command using this information when the command is needed.</p>
<p>A <i>limitation</i> of this behaviour is that it is not possible to just use <b>info commands</b> check for the existence of a critcl defined command. It is also necessary to search in the <b>auto_index</b> array, in case it has not been build yet.</p>
<p>This behaviour can be changed by using the control command <b>critcl::load</b>. When invoked, the building, including loading of the result, is forced. After this command has been invoked for a &quot;<i>.critcl</i>&quot; file further definition of C code in this file is not allowed any longer.</p> <h3>FILE MAPPING</h3>
<p>Each &quot;<i>.critcl</i>&quot; file is backed by a single private &quot;<i>.c</i>&quot; file containing that code, plus the boilerplate necessary for its compilation and linking as a single shared library.</p>
<p>The <b>Embedded C Code</b> fragments appear in that file in the exact same order they were defined in the &quot;<i>.critcl</i>&quot; file, with one exception. The C code provided via <b>critcl::cinit</b> is put after all other fragments. In other words all fragments have access to the symbols defined by earlier fragments, and the <b>critcl::cinit</b> fragment has access to all, regardless of its placement in the &quot;<i>.critcl</i>&quot; file.</p>
<p>Note: A <i>limitation</i> of the current system is the near impossibility of C level access between different critcl-based packages. The issue is not the necessity of writing and sharing the proper <b>extern</b> statements, but that the management (export and import) of package-specific stubs-tables is not supported. This means that dependent parts have to be forcibly loaded before their user, with all that entails. See section <b>Runtime Behaviour</b> for the relevant critcl limitation, and remember that many older platforms do not support the necessary resolution of symbols, the reason why stubs were invented for Tcl in the first place.</p> <h3>RESULT CACHE</h3>
<p>The compilation of C code is time-consuming <b>critcl</b> not only defers it as much as possible, as described in section <b>Runtime Behaviour</b>, but also caches the results.</p>
<p>This means that on the first use of a &quot;<i>.critcl</i>&quot; file &quot;<i>FOO.tcl</i>&quot; the resulting object file and shared library are saved into the cache, and on future uses of the same file reused, i.e. loaded directly without requiring compilation, provided that the contents of &quot;<i>FOO.tcl</i>&quot; did not change.</p>
<p>The change detection is based MD5 hashes. A single hash is computed for each &quot;<i>.critcl</i>&quot; file, based on hashes for all C code fragments and configuration options, i.e. everything which affects the resulting binary.</p>
<p>As long as the input file doesn't change as per the hash a previously built shared library found in the cache is reused, bypassing the compilation and link stages.</p>
<p>The command to manage the cache are found in section <b>Result Cache Management</b>. Note however that they are useful only to tools based on the package, like the <i>CriTcl Application</i>. Package writers have no need of them.</p>
<p>As a last note, the default directory for the cache is chosen based on the chosen build target. This means that the cache can be put on a shared (network) filesystem without having to fear interference between machines of different architectures.</p> <h3>PRELOADING FUNCTIONALITY</h3>
<p>The audience of this section are developers wishing to understand and possibly modify the internals of critcl package and application. Package writers can skip this section.</p>
<p>It explains how the preloading of external libraries is realized.</p>
<p>Whenever a package declares libraries for preloading critcl will build a supporting shared library providing a Tcl package named &quot;preload&quot;. This package is not distributed separately, but as part of the package requiring the preload functionality. This support package exports a single Tcl command</p>
<dl> 
<dt><b>::preload</b> <i>library</i></dt> 
<dd>which is invoked once per libraries to preload, with the absolute path of that <i>library</i>. The command then loads the <i>library</i>. <p>On windows the command will further use the Tcl command <b>::critcl::runtime::precopy</b> to copy the <i>library</i> to the disk, should its path be in a virtual filesystem which doesn't directly support the loading of a shared library from it.</p> </dd>
</dl>
<p>The command <b>::critcl::runtime::precopy</b> is provided by the file &quot;<i>critcl-rt.tcl</i>&quot; in the generated package, as is the command <b>::critcl::runtime::loadlib</b> which generates the <i>ifneeded script</i> expected by Tcl's package management. This generated ifneeded script contains the invocations of <b>::preload</b>.</p>
<p>The C code for the supporting library is found in the file &quot;<i>critcl_c/preload.c</i>&quot;, which is part of the <b>critcl</b> package.</p>
<p>The Tcl code for the supporting runtime &quot;<i>critcl-rt.tcl</i>&quot; is found in the file &quot;<i>runtime.tcl</i>&quot;, which is part of the <b>critcl::app</b> package.</p> <h3>CONFIGURATION INTERNALS</h3>
<p>The audience of this section are developers wishing to understand and possibly modify the internals of critcl package and application. Package writers can skip this section.</p>
<p>It explains the syntax of configuration files and the configuration keys used by <b>critcl</b> to configure its build backend, i.e. how this part of the system accesses compiler, linker, etc.</p>
<p>It is recommended to open the file containing the standard configurations (&quot;<i>path/to/critcl/Config</i>&quot;) in the editor of your choice when reading this section of the documentation, using it as an extended set of examples going beyond the simple defaults shown here.</p>
<p>First, the keys and the meaning of their values, plus examples drawn from the standard configurations distributed with the package. Note that when writing a custom configuration it is not necessary to specify all the keys listed below, but only those whose default values are wrong or insufficient for the platform in question.</p>
<dl> 
<dt>version</dt> 
<dd>The command to print the compiler version number. Defaults to</dd>
</dl> <pre> gcc -v</pre> <dl> 
<dt>compile</dt> 
<dd>The command to compile a single C source file to an object file. Defaults to</dd>
</dl> <pre> gcc -c -fPIC</pre> <dl> 
<dt>debug_memory</dt> 
<dd>The list of flags for the compiler to enable memory debugging in Tcl. Defaults to</dd>
</dl> <pre> -DTCL_MEM_DEBUG</pre> <dl> 
<dt>debug_symbols</dt> 
<dd>The list of flags for the compiler to add symbols to the object files and the resulting library. Defaults to</dd>
</dl> <pre> -g</pre> <dl> 
<dt>include</dt> 
<dd>The compiler flag to add an include directory. Defaults to</dd>
</dl> <pre> -I</pre> <dl> 
<dt>tclstubs</dt> 
<dd>The compiler flag to set USE_TCL_STUBS. Defaults to</dd>
</dl> <pre> -DUSE_TCL_STUBS</pre> <dl> 
<dt>tkstubs</dt> 
<dd>The compiler flag to set USE_TK_STUBS. Defaults to</dd>
</dl> <pre> -DUSE_TK_STUBS</pre> <dl> 
<dt>threadflags</dt> 
<dd>The list of compiler flags to enable a threaded build. Defaults to</dd>
</dl> <pre>    -DUSE_THREAD_ALLOC=1 -D_REENTRANT=1 -D_THREAD_SAFE=1
    -DHAVE_PTHREAD_ATTR_SETSTACKSIZE=1 -DHAVE_READDIR_R=1
    -DTCL_THREADS=1
</pre> <dl> 
<dt>.</dt> 

</dl>
<dl> 
<dt>noassert</dt> 
<dd>The compiler flag to turn off assertions in Tcl code. Defaults to</dd>
</dl> <pre> -DNDEBUG</pre> <dl> 
<dt>optimize</dt> 
<dd>The compiler flag to specify optimization level. Defaults to</dd>
</dl> <pre> -O2</pre> <dl> 
<dt>output</dt> 
<dd>The compiler flags to set the output file of a compilation. Defaults to</dd>
</dl> <pre> -o [list $outfile]</pre> <p><i>NOTE</i> the use of Tcl commands and variables here. At the time <b>critcl</b> uses the value of this key the value of the referenced variable is substituted into it. The named variable is the only variable whose value is defined for this substitution.</p>
<dl> 
<dt>object</dt> 
<dd>The file extension for object files on the platform. Defaults to</dd>
</dl> <pre> .o</pre> <dl> 
<dt>preproc_define</dt> 
<dd>The command to preprocess a C source file without compiling it, but leaving #define's in the output. Defaults to</dd>
</dl> <pre> gcc -E -dM</pre> <dl> 
<dt>preproc_enum</dt> 
<dd>See <b>preproc_define</b>, except that #define's are not left in the output. Defaults to</dd>
</dl> <pre> gcc -E</pre> <dl> 
<dt>link</dt> 
<dd>The command to link one or more object files and create a shared library. Defaults to</dd>
</dl> <pre> gcc -shared</pre> <dl> 
<dt>link_preload</dt> 
<dd>The list of linker flags to use when dependent libraries are pre-loaded. Defaults to</dd>
</dl> <pre> --unresolved-symbols=ignore-in-shared-libs</pre> <dl> 
<dt>strip</dt> 
<dd>The flag to tell the linker to strip symbols from the shared library. Defaults to</dd>
</dl> <pre> -Wl,-s</pre> <dl> 
<dt>ldoutput</dt> 
<dd>Like <b>output</b>, but for the linker. Defaults to the value of <b>output</b>.</dd> 
<dt>link_debug</dt> 
<dd>The list of linker flags needed to build a shared library with symbols. Defaults to the empty string. One platform requiring this are all variants of Windows, which uses</dd>
</dl> <pre> -debug:full -debugtype:cv</pre> <dl> 
<dt>link_release</dt> 
<dd>The list of linker flags needed to build a shared library without symbols, i.e. a regular build. Defaults to the empty string. One platform requiring this are all variants of Windows, which uses</dd>
</dl> <pre> -release -opt:ref -opt:icf,3 -ws:aggressive</pre> <dl> 
<dt>sharedlibext</dt> 
<dd>The file extension for shared library files on the platform. Defaults to</dd>
</dl> <pre> [info sharedlibextension]</pre> <dl> 
<dt>platform</dt> 
<dd>The identifier of the platform used in generated packages. Defaults to</dd>
</dl> <pre> [platform::generic]</pre> <dl> 
<dt>target</dt> 
<dd>The presence of this key marks the configuration as a cross-compilation target and the value is the actual platform identifier of the target. No default.</dd>
</dl>
<p>The syntax expected from configuration files is governed by the rules below. Again, it is recommended to open the file containing the standard configurations (&quot;<i>path/to/critcl/Config</i>&quot;) in the editor of your choice when reading this section of the documentation, using it as an extended set of examples for the syntax&gt;</p>
<dl> 
<dt>[1]</dt> 
<dd>Each logical line of the configuration file consists of one or more physical lines. In case of the latter the physical lines have to follow each other and all but the first must be marked by a trailing backslash. This is the same marker for <i>continuation lines</i> as used by Tcl itself.</dd> 
<dt>[2]</dt> 
<dd>A (logical) line starting with the character &quot;#&quot; (modulo whitespace) is a comment which runs until the end of the line, and is otherwise ignored.</dd> 
<dt>[3]</dt> 
<dd>A (logical) line starting with the word &quot;if&quot; (modulo whitespace) is interpreted as Tcl's <b>if</b> command and executed as such. I.e. this command has to follow Tcl's syntax for the command, which may stretch across multiple logical lines. The command will be run in a save interpreter.</dd> 
<dt>[4]</dt> 
<dd>A (logical) line starting with the word &quot;set&quot; (modulo whitespace) is interpreted as Tcl's <b>set</b> command and executed as such. I.e. this command has to follow Tcl's syntax for the command, which may stretch across multiple logical lines. The command will be run in a save interpreter.</dd> 
<dt>[5]</dt> 
<dd>A line of the form &quot;<i>platform</i> <b>variable</b> <i>value</i>&quot; defines a platform specific configuration variable and value. The <b>variable</b> has to be the name of one of the configuration keys listed earlier in this section, and the <i>platform</i> string identifies the platform the setting is for. All settings with the same identification string form the <i>configuration block</i> for this platform.</dd> 
<dt>[6]</dt> 
<dd>A line of the special form &quot;<i>platform</i> <b>when</b> <i>expression</i>&quot; marks the <i>platform</i> and all the settings in its <i>configuration block</i> as conditional on the <i>expression</i>. <p>If the build platform is not a prefix of <i>platform</i>, nor vice versa the whole block is ignored. Otherwise the <i>expression</i> is evaluated via <b>expr</b>, in the same safe interpreter used to run any <b>set</b> and <b>if</b> commands found in the configuration file (see above).</p> <p>If the expression evaluates to <b>true</b> this configuration block is considered to be the build platform fo the host and chosen as the default configuration. An large example of of this feature is the handling of OS X found in the standard configuration file, where it selects the architectures to build based on the version of the operating system, the available SDK, etc. I.e. it chooses whether the output is universal or not, and whether it is old-style (ix86 + ppc) versus new-style (ix86 32+64) of universality.</p> </dd> 
<dt>[7]</dt> 
<dd>A line of the special form &quot;<i>platform</i> <b>copy</b> <i>sourceplatform</i>&quot; copies the configuration variables and values currently defined in the <i>configuration block</i> for <i>sourceplatform</i> to that of <i>platform</i>, overwriting existing values, and creating missing ones. Variables of <i>platform</i> not defined by by <i>sourceplatform</i> are not touched. <p>The copied values can be overridden later in the configuration file. Multiple <b>copy</b> lines may exist for a platform and be intermixed with normal configuration definitions. Only the last definition of a variable is used.</p> </dd> 
<dt>[8]</dt> 
<dd>At last, a line of the form &quot;<b>variable</b> <i>value</i>&quot; defines a default configuration variable and value.</dd>
</dl> <h3>STUBS TABLES 		This section is for developers of extensions not based on critcl, yet</h3>
<p>also wishing to interface with stubs as they are understood and used by critcl, either by exporting their own stubs table to a critcl-based extension, or importing a stubs table of a critcl-based extension into their own.</p>
<p>To this end we describe the stubs table information of a package <b>foo</b>.</p>
<dl> 
<dt>[1]</dt> 
<dd>Note that the differences in the capitalization of &quot;foo&quot;, &quot;Foo&quot;, &quot;FOO&quot;, etc. below demonstrate how to capitalize the actual package name in each context.</dd> 
<dt>[2]</dt> 
<dd>All relevant files must be available in a sub-directory &quot;<i>foo</i>&quot; which can be found on the include search paths.</dd> 
<dt>[3]</dt> 
<dd>The above directory may contain a file &quot;<i>foo.decls</i>&quot;. If present it is assumed to contain the external representation of the stubs table the headers mentioned in the following items are based on. <p>critcl is able to use such a file to give the importing package programmatic access to the imported API, for automatic code generation and the like.</p> </dd> 
<dt>[4]</dt> 
<dd>The above directory must contain a header file &quot;<i>fooDecls.h</i>&quot;. This file <i>declares</i> the exported API. It is used by both exporting and importing packages. It is usually generated and must contain (in the order specified):</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>the declarations of the exported, i.e. public, functions of <b>foo</b>,</dd> 
<dt>[2]</dt> 
<dd>the declaration of structure &quot;FooStubs&quot; for the stub table,</dd> 
<dt>[3]</dt> 
<dd>the C preprocessor macros which route the invocations of the public functions through the stubs table. <p>These macros must be defined if, and only if, the C preprocessor macro USE_FOO_STUBS is defined. Package <b>foo</b> does not define this macro, as it is allowed to use the exported functions directly. All importing packages however must define this macro, to ensure that they do <i>not</i> use any of the exported functions directly, but only through the stubs table.</p> </dd> 
<dt>[4]</dt> 
<dd>If the exported functions need additional types for their proper declaration then these types should be put into a separate header file (of arbitrary name) and &quot;<i>fooDecls.h</i>&quot; should contain an #include directive to this header at the top.</dd>
</dl> <p>A very reduced, yet also complete example, from a package for low-level random number generator functions can be found at the end of this section.</p>
<dl> 
<dt>[5]</dt> 
<dd>The above directory must contain a header file &quot;<i>fooStubLib.h</i>&quot;. This file <i>defines</i> everything needed to use the API of <b>foo</b>. Consequently it is used only by importing packages. It is usually generated and must contain (in the order specified):</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>An #include directive for &quot;<i>tcl.h</i>&quot;, with USE_TCL_STUBS surely defined.</dd> 
<dt>[2]</dt> 
<dd>An #include directive for &quot;<i>fooDecls.h</i>&quot;, with USE_FOO_STUBS surely defined.</dd> 
<dt>[3]</dt> 
<dd>A <i>definition</i> of the stubs table variable, i.e.</dd>
</dl> <pre>const FooStubs* fooStubsPtr;</pre> <dl> 
<dt>[4]</dt> 
<dd>A <i>definition</i> of the stubs initializer function, like</dd>
</dl> <pre>char *
Foo_InitStubs(Tcl_Interp *interp, CONST char *version, int exact)
{
    /*
     * Boiler plate C code initalizing the stubs table variable,
     * i.e. &quot;fooStubsPtr&quot;.
     */
    CONST char *actualVersion;
    actualVersion = Tcl_PkgRequireEx(interp, &quot;foo&quot;, version,
				     exact, (ClientData *) &amp;fooStubsPtr);
    if (!actualVersion) {
	return NULL;
    }
    if (!fooStubsPtr) {
	Tcl_SetResult(interp,
		      &quot;This implementation of Foo does not support stubs&quot;,
		      TCL_STATIC);
	return NULL;
    }
    return (char*) actualVersion;
}</pre> <dl> 
 
<dd>This header file must be included by an importing package <i>exactly once</i>, so that it contains only one definition of both stubs table and stubs initializer function. <p>The importing package's initialization function must further contain a statement like</p> </dd>
</dl> <pre>if (!Foo_InitStubs (ip, &quot;1&quot;, 0)) {
    return TCL_ERROR;
}</pre> <dl> 
 
<dd>which invokes <b>foo</b>'s stubs initializer function to set the local stub table up. <p>For a complete example of such a header file see below, at the end of this section.</p> </dd> 
<dt>[6]</dt> 
<dd>The last item above, about &quot;<i>fooStubLib.h</i>&quot; <i>differs</i> from the regular stub stable system used by Tcl. The regular system assumes that a static library &quot;<i>libfoostub.a</i>&quot; was installed by package <b>foo</b>, and links it. <p>IMVHO critcl's approach is simpler, using <i>only</i> header files found in a single location, vs. header files and static library found in multiple, different locations.</p> <p>A second simplification is that we avoid having to extend critcl's compiler backend with settings for the creation of static libraries.</p> </dd>
</dl>
<p>Below is a complete set of example header files, reduced, yet still complete, from a package for low-level random number generator functions:</p>
<dl> 
<dt>&quot;<i>rngDecls.h</i>&quot;:</dt> 

</dl> <pre>#ifndef rng_DECLS_H
#define rng_DECLS_H
#include &lt;tcl.h&gt;
/*
 * Exported function declarations:
 */
/* 0 */
EXTERN void rng_bernoulli(double p, int*v);
typedef struct RngStubs {
    int magic;
    const struct RngStubHooks *hooks;
    void (*rng_bernoulli) (double p, int*v); /* 0 */
} RngStubs;
#ifdef __cplusplus
extern &quot;C&quot; {
#endif
extern const RngStubs *rngStubsPtr;
#ifdef __cplusplus
}
#endif
#if defined(USE_RNG_STUBS)
/*
 * Inline function declarations:
 */
#define rng_bernoulli  (rngStubsPtr-&gt;rng_bernoulli) /* 0 */
#endif /* defined(USE_RNG_STUBS) */
#endif /* rng_DECLS_H */
</pre> <dl> 
<dt>&quot;<i>rngStubLib.h</i>&quot;:</dt> 

</dl> <pre>/*
 * rngStubLib.c --
 *
 * Stub object that will be statically linked into extensions that wish
 * to access rng.
 */
#ifndef USE_TCL_STUBS
#define USE_TCL_STUBS
#endif
#undef  USE_TCL_STUB_PROCS
#include &lt;tcl.h&gt;
#ifndef USE_RNG_STUBS
#define USE_RNG_STUBS
#endif
#undef  USE_RNG_STUB_PROCS
#include &quot;rngDecls.h&quot;
/*
 * Ensure that Rng_InitStubs is built as an exported symbol.  The other stub
 * functions should be built as non-exported symbols.
 */
#undef  TCL_STORAGE_CLASS
#define TCL_STORAGE_CLASS DLLEXPORT
const RngStubs* rngStubsPtr;
/*
 *----------------------------------------------------------------------
 *
 * Rng_InitStubs --
 *
 * Checks that the correct version of Rng is loaded and that it
 * supports stubs. It then initialises the stub table pointers.
 *
 * Results:
 *  The actual version of Rng that satisfies the request, or
 *  NULL to indicate that an error occurred.
 *
 * Side effects:
 *  Sets the stub table pointers.
 *
 *----------------------------------------------------------------------
 */
#ifdef Rng_InitStubs
#undef Rng_InitStubs
#endif
char *
Rng_InitStubs(Tcl_Interp *interp, CONST char *version, int exact)
{
    CONST char *actualVersion;
    actualVersion = Tcl_PkgRequireEx(interp, &quot;rng&quot;, version,
				     exact, (ClientData *) &amp;rngStubsPtr);
    if (!actualVersion) {
	return NULL;
    }
    if (!rngStubsPtr) {
	Tcl_SetResult(interp,
		      &quot;This implementation of Rng does not support stubs&quot;,
		      TCL_STATIC);
	return NULL;
    }
    return (char*) actualVersion;
}
</pre> <h2>EXAMPLES</h2>
<p>See section &quot;Embedding C&quot; in <i>Using CriTcl</i>.</p> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>
