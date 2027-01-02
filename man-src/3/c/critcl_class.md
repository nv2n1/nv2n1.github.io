---
title: "critcl_class(3)"
name: "critcl_class"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_class/"
description: "critcl::class – CriTcl – Code Gen - C Classes"
---

<p>critcl::class – CriTcl - Code Gen - C Classes</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::class ?1.1?</p><p>::critcl::class::define name script</p><p>include path</p><p>support code</p><p>type name</p><p>classconstructor body</p><p>classdestructor body</p><p>constructor body ?postbody?</p><p>destructor body</p><p>classvariable ctype name ?comment? ?constructor? ?destructor?</p><p>classmethod name command arguments body</p><p>classmethod name proc arguments resulttype body</p><p>classmethod name as funname ?arg...?</p><p>insvariable ctype name ?comment? ?constructor? ?destructor?</p><p>method name command arguments body</p><p>method name proc arguments resulttype body</p><p>method name as funname ?arg...?</p><p>method_introspection</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::class</b> package. This package provides convenience commands for advanced functionality built on top of the core.</p>
<p>With it a user wishing to create a C level object with class and instance commands can concentrate on specifying the class- and instance-variables and -methods in a manner similar to a TclOO class, while all the necessary boilerplate around it is managed by this package.</p>
<p>Its intended audience are mainly developers wishing to write Tcl packages with embedded C code.</p>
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
<dl> 
<dt><b>::critcl::class::define</b> <i>name</i> <i>script</i></dt> 
<dd>This is the main command to define a new class <i>name</i>, where <i>name</i> is the name of the Tcl command representing the class, i.e. the <i>class command</i>. The <i>script</i> provides the specification of the class, i.e. information about included headers, class- and instance variables, class- and instance-methods, etc. See the section <b>Class Specification API</b> below for the detailed list of the available commands and their semantics.</dd>
</dl> <h2>CLASS SPECIFICATION API</h2>
<p>Here we documents all class specification commands available inside of the class definition script argument of <b>::critcl::class::define</b>.</p> <h3>GENERAL CONFIGURATION</h3>
<dl> 
<dt><b>include</b> <i>path</i></dt> 
<dd>This command specifies the path of a header file to include within the code generated for the class. This is separate from the <b>support</b> because the generated include directives will be put at the very beginning of the generated code. This is done to allow the use of the imported declarations within the instance type, and elsewhere. <p>Calls to this command are cumulative. It is of course possible to not use this command at all, for classes not making use of external definitions.</p> <p>The result is the empty string.</p> </dd> 
<dt><b>support</b> <i>code</i></dt> 
<dd>This command specifies supporting C code, i.e. any definitions (types, functions, etc.) needed by the <i>whole</i> class and not fitting into class- and instance-methods. The code is embedded at global level, outside of any function or other definition. <p>Calls to this command are cumulative. It is of course possible to not use this command at all, for classes not requiring supporting code.</p> <p>The result of the command is the empty string.</p> </dd> 
<dt><b>type</b> <i>name</i></dt> 
<dd>This command specifies the name of an external C type to be used as the type of the instance structure. <p>Initialization and release of the structure with the given type are the responsibility of the user, through <b>constructor</b> and <b>destructor</b> code fragments.</p> <p><i>Attention:</i> Using this command precludes the use of regular class- and instance variables. It further precludes the use of <b>method-introspection</b> as well, as this make use of generated instance-variables.</p> <p>If class- and/or instance-variable have to be used in conjunction with an external C type, simply create and use a class- or instance-variable with that type.</p> <p>The result of the command is the empty string.</p> </dd>
</dl> <h3>CLASS LIFETIME MANAGEMENT</h3>
<dl> 
<dt><b>classconstructor</b> <i>body</i></dt> 
<dd>This command specifies a C code block surrounding the initialization of the class variables, i.e. the fields of the class structure. <i>Note</i> that allocation and release of the class structure itself is done by the system andf not the responsibility of the user. <p>For the initialization (and release) of a class variable it is recommended to use the <i>constructor</i> and <i>destructor</i> arguments of the variable's definition (See command <b>classvariable</b>) for this instead of using a separate <b>classconstructor</b>.</p> <p>This is an optional command. Using it more than once is allowed too and each use will add another C code fragment to use during construction. I.e. multiple calls aggregate.</p> <p>The C code blocks of multiple calls (including the constructors of classvariable definitions) are executed in order of specification.</p> <p>The result of the command is the empty string.</p> <p>The C code in <i>body</i> has access to the following environment:</p> </dd>
</dl> <dl> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the class structure will be associated with. It enables the generation of a Tcl error message should construction fail.</dd> 
<dt><b>class</b></dt> 
<dd>Pointer to the class structure to initialize.</dd> 
<dt>error</dt> 
<dd>A C code label the constructor can jump to should it have to signal a construction failure. It is the responsibility of the constructor to release any variables already initialized before jumping to this label. This also why the 'execution in order of specification' is documented and can be relied on. It gives us the knowledge which other constructors have already been run and initialized what other fields.</dd>
</dl> <dl> 
<dt><b>classdestructor</b> <i>body</i></dt> 
<dd>This command specifies a C code block surrounding the release of the class variables, i.e. the fields of the class structure. <i>Note</i> that allocation and release of the class structure itself is done by the system and not the responsibility of the user. <p>For the initialization (and release) of a class variable it is recommended to use the <i>constructor</i> and <i>destructor</i> arguments of the variable's definition (See command <b>classvariable</b>) for this instead of using a separate <b>classconstructor</b>.</p> <p>This is an optional command. Using it more than once is allowed too and each use will add another C code fragment to use during construction. I.e. multiple calls aggregate.</p> <p>The C code blocks of multiple calls (including the constructors of class variable definitions) are executed in order of specification.</p> <p>The result of the command is the empty string.</p> <p>The C code in <i>body</i> has access to the same environment as the class constructor code blocks.</p> </dd>
</dl> <h3>INSTANCE LIFETIME MANAGEMENT</h3>
<dl> 
<dt><b>constructor</b> <i>body</i> ?<i>postbody</i>?</dt> 
<dd>This command specifies a C code block surrounding the initialization of the instance variables, i.e. the fields of the instance structure. <i>Note</i> that allocation and release of the instance structure itself is done by the system and not the responsibility of the user. <i>On the other hand</i>, if an external <b>type</b> was specified for the instance structure, then instance variables are not possible, and the system has no knowledge of the type's structure. In that case it is the responsibility of the <i>body</i> to allocate and free the structure itself too. <p>For the initialization (and release) of an instance variable it is recommended to use the <i>constructor</i> and <i>destructor</i> arguments of the variable's definition (See command <b>insvariable</b>) for this instead of using a separate <b>constructor</b>.</p> <p>This is an optional command. Using it more than once is allowed too and each use will add another C code fragment to use during construction. I.e. multiple calls aggregate.</p> <p>The C code blocks of multiple calls (including the constructors of instance variable definitions) are executed in order of specification.</p> <p>The result of the command is the empty string.</p> <p>The C code in <i>body</i> has access to the following environment:</p> </dd>
</dl> <dl> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the instance structure will be associated with. It enables the generation of a Tcl error message should construction fail.</dd> 
<dt><b>instance</b></dt> 
<dd>Pointer to the instance structure to initialize.</dd> 
<dt>error</dt> 
<dd>A C code label the constructor can jump to should it have to signal a construction failure. It is the responsibility of the constructor to release any variables already initialized before jumping to this label. This also why the 'execution in order of specification' is documented and can be relied on. It gives us the knowledge which other constructors have already been run and initialized what other fields.</dd>
</dl> <p>The C code in <i>postbody</i> is responsible for construction actions to be done after the primary construction was done and the Tcl-level instance command was successfully created. It has access to a slightly different environment:</p> <dl> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the instance structure will be associated with. It enables the generation of a Tcl error message should construction fail.</dd> 
<dt><b>instance</b></dt> 
<dd>Pointer to the instance structure to initialize.</dd> 
<dt><b>cmd</b></dt> 
<dd>The Tcl_Command token of the Tcl-level instance command.</dd> 
<dt><b>fqn</b></dt> 
<dd>The fully qualified name of the instance command, stored in a Tcl_Obj*.</dd>
</dl> <dl> 
<dt><b>destructor</b> <i>body</i></dt> 
<dd>This command specifies a C code block surrounding the release of the instance variables, i.e. the fields of the instance structure. <i>Note</i> that allocation and release of the instance structure itself is done by the system and not the responsibility of the user. <i>On the other hand</i>, if an external <b>type</b> was specified for the instance structure, then instance variables are not possible, and the system has no knowledge of the type's structure. In that case it is the responsibility of the <i>body</i> to allocate and free the structure itself too. <p>For the initialization (and release) of an instance variable it is recommended to use the <i>constructor</i> and <i>destructor</i> arguments of the variable's definition (See command <b>insvariable</b>) for this instead of using a separate <b>constructor</b>.</p> <p>This is an optional command. Using it more than once is allowed too and each use will add another C code fragment to use during construction. I.e. multiple calls aggregate.</p> <p>The C code blocks of multiple calls (including the constructors of instance variable definitions) are executed in order of specification.</p> <p>The result of the command is the empty string.</p> <p>The C code in <i>body</i> has access to the following environment:</p> </dd>
</dl> <dl> 
<dt><b>instance</b></dt> 
<dd>Pointer to the instance structure to release.</dd>
</dl> <h3>CLASS VARIABLES AND METHODS</h3>
<dl> 
<dt><b>classvariable</b> <i>ctype</i> <i>name</i> ?<i>comment</i>? ?<i>constructor</i>? ?<i>destructor</i>?</dt> 
<dd>This command specifies a field in the class structure of the class. Multiple fields can be specified, and are saved in the order specified. <p><i>Attention:</i> Specification of a class variable precludes the use of an external C <b>type</b> for the instance structure.</p> <p><i>Attention:</i> Specification of a class variable automatically causes the definition of an instance variable named <b>class</b>, pointing to the class structure.</p> <p>Beyond the basic <i>name</i> and C type of the new variable the definition may also contain a <i>comment</i> describing it, and C code blocks to initialize and release the variable. These are effectively local forms of the commands <b>classconstructor</b> and <b>classdestructor</b>. Please read their descriptions for details regarding the C environment available to the code.</p> <p>The comment, if specified will be embedded into the generated C code for easier cross-referencing from generated &quot;<i>.c</i>&quot; file to class specification.</p> </dd> 
<dt><b>classmethod</b> <i>name</i> <b>command</b> <i>arguments</i> <i>body</i></dt> 
<dd>This command specifies a class method and the C code block implementing its functionality. This is the first of three forms. The method is specified like a <b>critcl::ccommand</b>, with a fixed set of C-level arguments. The <i>body</i> has to perform everything (i.e. argument extraction, checking, result return, and of course the actual functionality) by itself. <p>For this the <i>body</i> has access to</p> </dd>
</dl> <dl> 
<dt><b>class</b></dt> 
<dd>Pointer to the class structure.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the class structure is associated with</dd> 
<dt><b>objc</b></dt> 
<dd>The number of method arguments.</dd> 
<dt><b>objv</b></dt> 
<dd>The method arguments, as C array of Tcl_Obj pointers.</dd>
<dd>The <i>arguments</i> of the definition are only a human readable form of the method arguments and syntax and are not used in the C code, except as comments put into the generated code. Again, it is the responsibility of the <i>body</i> to check the number of arguments, extract them, check their types, etc.</dd></dl>
<dl> 
<dt><b>classmethod</b> <i>name</i> <b>proc</b> <i>arguments</i> <i>resulttype</i> <i>body</i></dt> 
<dd>This command specifies a class method and the C code block implementing its functionality. This is the second of three forms. The method is specified like a <b>critcl::cproc</b>. Contrary to the first variant here the <i>arguments</i> are computer readable, expected to be in the same format as the <i>arguments</i> of <b>critcl::cproc</b>. The same is true for the <i>resulttype</i>. The system automatically generates a wrapper doing argument checking and conversion, and result conversion, like for <b>critcl::cproc</b>. <p>The <i>body</i> has access to</p> </dd>
</dl> <dl> 
<dt><b>class</b></dt> 
<dd>Pointer to the class structure.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the class structure is associated with</dd> 
<dt>...</dt> 
<dd>All <i>arguments</i> under their specified names and C types as per their definition.</dd>
</dl> <dl> 
<dt><b>classmethod</b> <i>name</i> <b>as</b> <i>funname</i> ?<i>arg</i>...?</dt> 
<dd>This command specifies a class method and the C code block implementing its functionality. This is the third and last of three forms. <p>The class method is implemented by the external function <i>funname</i>, i.e. a function which is declared outside of the class code itself, or in a <b>support</b> block.</p> <p>It is assumed that the first four arguments of that function represent the parameters</p> </dd>
</dl> <dl> 
<dt><b>class</b></dt> 
<dd>Pointer to the class structure.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the class structure is associated with</dd> 
<dt><b>objc</b></dt> 
<dd>The number of method arguments.</dd> 
<dt><b>objv</b></dt> 
<dd>The method arguments, as C array of Tcl_Obj pointers.</dd>
<dd>Any additional arguments specified will be added after these and are passed into the C code as is, i.e. are considered to be C expressions.</dd></dl> <h3>INSTANCE VARIABLES AND METHODS</h3>
<dl> 
<dt><b>insvariable</b> <i>ctype</i> <i>name</i> ?<i>comment</i>? ?<i>constructor</i>? ?<i>destructor</i>?</dt> 
<dd>This command specifies a field in the instance structure of the class. Multiple fields can be specified, and are saved in the order specified. <p><i>Attention:</i> Specification of an instance variable precludes the use of an external C <b>type</b> for the instance structure.</p> <p><i>Attention:</i> Specification of an instance variable automatically causes the definition of an instance variable of type <b>Tcl_Command</b>, and named <b>cmd</b>, holding the token of the instance command, and the definition of an instance method named <b>destroy</b>. This implicit instance variable is managed by the system.</p> <p>Beyond the basic <i>name</i> and C type of the new variable the definition may also contain a <i>comment</i> describing it, and C code blocks to initialize and release the variable. These are effectively local forms of the commands <b>constructor</b> and <b>destructor</b>. Please read their descriptions for details regarding the C environment available to the code.</p> <p>The comment, if specified will be embedded into the generated C code for easier cross-referencing from generated &quot;<i>.c</i>&quot; file to class specification.</p> </dd> 
<dt><b>method</b> <i>name</i> <b>command</b> <i>arguments</i> <i>body</i></dt> 
<dd>This command specifies an instance method and the C code block implementing its functionality. This is the first of three forms. The method is specified like a <b>critcl::ccommand</b>, with a fixed set of C-level arguments. The <i>body</i> has to perform everything (i.e. argument extraction, checking, result return, and of course the actual functionality) by itself. <p>For this the <i>body</i> has access to</p> </dd>
</dl> <dl> 
<dt><b>instance</b></dt> 
<dd>Pointer to the instance structure.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the instance structure is associated with</dd> 
<dt><b>objc</b></dt> 
<dd>The number of method arguments.</dd> 
<dt><b>objv</b></dt> 
<dd>The method arguments, as C array of Tcl_Obj pointers.</dd>
<dd>The <i>arguments</i> of the definition are only a human readable form of the method arguments and syntax and are not used in the C code, except as comments put into the generated code. Again, it is the responsibility of the <i>body</i> to check the number of arguments, extract them, check their types, etc.</dd></dl>
<dl> 
<dt><b>method</b> <i>name</i> <b>proc</b> <i>arguments</i> <i>resulttype</i> <i>body</i></dt> 
<dd>This command specifies an instance method and the C code block implementing its functionality. This is the second of three forms. The method is specified like a <b>critcl::cproc</b>. Contrary to the first variant here the <i>arguments</i> are computer readable, expected to be in the same format as the <i>arguments</i> of <b>critcl::cproc</b>. The same is true for the <i>resulttype</i>. The system automatically generates a wrapper doing argument checking and conversion, and result conversion, like for <b>critcl::cproc</b>. <p>The <i>body</i> has access to</p> </dd>
</dl> <dl> 
<dt><b>instance</b></dt> 
<dd>Pointer to the instance structure.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the instance structure is associated with</dd> 
<dt>...</dt> 
<dd>All <i>arguments</i> under their specified names and C types as per their definition.</dd>
</dl> <dl> 
<dt><b>method</b> <i>name</i> <b>as</b> <i>funname</i> ?<i>arg</i>...?</dt> 
<dd>This command specifies an instance method and the C code block implementing its functionality. This is the third and last of three forms. <p>The instance method is implemented by the external function <i>funname</i>, i.e. a function which is declared outside of the instance code itself, or in a <b>support</b> block.</p> <p>It is assumed that the first four arguments of that function represent the parameters</p> </dd>
</dl> <dl> 
<dt><b>instance</b></dt> 
<dd>Pointer to the instance structure.</dd> 
<dt><b>interp</b></dt> 
<dd>Pointer to the Tcl interpreter (Tcl_Interp*) the instance structure is associated with</dd> 
<dt><b>objc</b></dt> 
<dd>The number of method arguments.</dd> 
<dt><b>objv</b></dt> 
<dd>The method arguments, as C array of Tcl_Obj pointers.</dd>
<dd>Any additional arguments specified will be added after these and are passed into the C code as is, i.e. are considered to be C expressions.</dd></dl>
<dl> 
<dt><b>method_introspection</b></dt> 
<dd>This command generates one class- and one instance-method both of which will return a list of the instance methods of the class, and supporting structures, like the function to compute the information, and a class variable caching it. <p>The two methods and the class variable are all named <b>methods</b>.</p> </dd>
</dl> <h3>CONTEXT DEPENDENT INTERACTIONS</h3>
<p>This section documents the various interactions between the specification commands. While these are are all documented with the individual commands here they are pulled together to see at a glance.</p>
<dl> 
<dt>[1]</dt> 
<dd>If you are using the command <b>type</b> to specify an external C type to use for the instance structure you are subject to the following constraints and rules:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>You cannot define your own instance variables.</dd> 
<dt>[2]</dt> 
<dd>You cannot define your own class variables.</dd> 
<dt>[3]</dt> 
<dd>You cannot use <b>method_introspection</b>.</dd> 
<dt>[4]</dt> 
<dd>You have to allocate and release the instance structure on your own, through <b>constructor</b> and <b>destructor</b> code blocks.</dd>
</dl> <dl> 
<dt>[2]</dt> 
<dd>If you declare class variables you are subject to the following constraints and rules:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>You cannot use <b>type</b>.</dd> 
<dt>[2]</dt> 
<dd>The system generates an instance variable <b>class</b> for you, which points from instance to class structure. This makes you also subject to the rules below, for instance variables.</dd>
</dl> <dl> 
<dt>[3]</dt> 
<dd>If you declare instance variables (possibly automatic, see above) you are subject to following constraints and rules:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>You cannot use <b>type</b>.</dd> 
<dt>[2]</dt> 
<dd>The system generates and manages an instance variable <b>cmd</b> for you, which holds the Tcl_Command token of the instance command.</dd> 
<dt>[3]</dt> 
<dd>The system generates an instance method <b>destroy</b> for you.</dd> 
<dt>[4]</dt> 
<dd>The system manages allocation and release of the instance structure for you. You have to care only about the instance variables themselves.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The example shown below is the specification of queue data structure, with most of the method implementations and support code omitted to keep the size down.</p>
<p>The full implementation can be found in the directory &quot;<i>examples/queue</i>&quot; of the critcl source distribution/repository.</p> <pre>package require Tcl 8.6
package require critcl 3.2
critcl::buildrequirement {
    package require critcl::class ; # DSL, easy spec of Tcl class/object commands.
}
critcl::cheaders util.h
critcl::class::define ::queuec {
    include util.h
    insvariable Tcl_Obj* unget {
	List object unget elements
    } {
	instance-&gt;unget = Tcl_NewListObj (0,NULL);
	Tcl_IncrRefCount (instance-&gt;unget);
    } {
	Tcl_DecrRefCount (instance-&gt;unget);
    }
    insvariable Tcl_Obj* queue {
	List object holding the main queue
    } {
	instance-&gt;queue = Tcl_NewListObj (0,NULL);
	Tcl_IncrRefCount (instance-&gt;queue);
    } {
	Tcl_DecrRefCount (instance-&gt;queue);
    }
    insvariable Tcl_Obj* append {
	List object holding new elements
    } {
	instance-&gt;append = Tcl_NewListObj (0,NULL);
	Tcl_IncrRefCount (instance-&gt;append);
    } {
	Tcl_DecrRefCount (instance-&gt;append);
    }
    insvariable int at {
	Index of next element to return from the main queue
    } {
	instance-&gt;at = 0;
    }
    support {... queue_peekget, queue_size, etc.}
    method clear {} {...}
    method destroy {...}
    method get  as queue_peekget 1
    method peek as queue_peekget 0
    method put {item ...}
    method size {} {
	if ((objc != 2)) {
	    Tcl_WrongNumArgs (interp, 2, objv, NULL);
	    return TCL_ERROR;
	}
	Tcl_SetObjResult (interp, Tcl_NewIntObj (queue_size (instance, NULL, NULL, NULL)));
	return TCL_OK;
    }
    method unget {item} {...}
}
package provide queuec 1
</pre> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C class, C code, C instance, C object, Embedded C Code, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>
