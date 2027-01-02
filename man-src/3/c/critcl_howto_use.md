---
title: "critcl_howto_use(3)"
name: "critcl_howto_use"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_howto_use/"
description: "critcl_howto_use – How To Use CriTcl"
---

<p>critcl_howto_use – How To Use CriTcl</p> <h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document assumes the presence of a working <i>CriTcl</i> installation.</p>
<p>If that is missing follow the instructions on <i>How To Install CriTcl</i>.</p> <h2>BASICS</h2>
<p>To create a minimal working package</p>
<dl> 
<dt>[1]</dt> 
<dd>Choose a directory to develop in and make it the working directory. This should not be a checkout of <i>CriTcl</i> itself.</dd> 
<dt>[2]</dt> 
<dd>Save the following example to a file. In the following it is assumed that the file was named &quot;<i>example.tcl</i>&quot;.</dd>
</dl> <pre># -*- tcl -*-
# Critcl support, absolutely necessary.
package require critcl
# Bail out early if the compile environment is not suitable.
if {![critcl::compiling]} {
    error &quot;Unable to build project, no proper compiler found.&quot;
}
# Information for the teapot.txt meta data file put into a generated package.
# Free form strings.
critcl::license {Andreas Kupries} {Under a BSD license}
critcl::summary {The first CriTcl-based package}
critcl::description {
    This package is the first example of a CriTcl-based package. It contains all the
    necessary and conventionally useful pieces.
}
critcl::subject example {critcl package}
critcl::subject {basic critcl}
# Minimal Tcl version the package should load into.
critcl::tcl 8.6
# Use to activate Tcl memory debugging
#critcl::debug memory
# Use to activate building and linking with symbols (for gdb, etc.)
#critcl::debug symbols
# ## #### ######### ################ #########################
## A hello world, directly printed to stdout. Bypasses Tcl's channel system.
critcl::cproc hello {} void {
    printf(&quot;hello world\n&quot;);
}
# ## #### ######### ################ #########################
# Forcing compilation, link, and loading now.
critcl::msg -nonewline { Building ...}
if {![critcl::load]} {
    error &quot;Building and loading the project failed.&quot;
}
# Name and version the package. Just like for every kind of Tcl package.
package provide critcl-example 1
</pre> <dl> 
<dt>[3]</dt> 
<dd>Invoke the command</dd>
</dl> <pre> critcl -keep -debug all -pkg example.tcl</pre> <p>This compiles the example and installs it into a &quot;<i>lib/</i>&quot; sub directory of the working directory, generating output similar to</p> <pre>    Config:   linux-x86_64-gcc
    Build:    linux-x86_64-gcc
    Target:   linux-x86_64
    Source:   example.tcl  (provide critcl-example 1) Building ...
    Library:  example.so
     (tclStubsPtr     =&gt;  const TclStubs *tclStubsPtr;)
     (tclPlatStubsPtr =&gt;  const TclPlatStubs *tclPlatStubsPtr;)
    Package:  lib/example
    Files left in /home/aku/.critcl/pkg2567272.1644845439
</pre> <dl> 
 
<dd>during operation. <p>The <b>-keep</b> option suppressed the cleanup of the generated C files, object files, compiler log, etc. normally done at the end of building.</p> </dd>
</dl> <pre>% ls -l /home/aku/.critcl/pkg2567272.1644845439
total 36
-rw-r--r-- 1 aku aku  1260 Feb 14 18:30 v3118_00000000000000000000000000000004.c
-rw-r--r-- 1 aku aku  2096 Feb 14 18:30 v3118_00000000000000000000000000000004_pic.o
-rw-r--r-- 1 aku aku  1728 Feb 14 18:30 v3118_00000000000000000000000000000009.c
-rw-r--r-- 1 aku aku  2448 Feb 14 18:30 v3118_00000000000000000000000000000009_pic.o
-rwxr-xr-x 1 aku aku 14424 Feb 14 18:30 v3118_00000000000000000000000000000009.so
-rw-r--r-- 1 aku aku  1725 Feb 14 18:30 v3118.log
</pre> <dl> 
 
<dd>This enables inspection of the generated C code. Simply drop the option from the command if that is not desired. <p>The option <b>-debug</b>, with argument <b>all</b> activated Tcl's memory debugging and caused the generation of the symbol tables needed by <b>gdb</b> or any other debugger. The alternate arguments <b>memory</b> and <b>symbols</b> activate just one of the these.</p> </dd> 
<dt>[4]</dt> 
<dd>Now invoke an interactive <b>tclsh</b> and enter the commands:</dd>
</dl> <ul> <li><i>lappend auto_path lib</i></li> <li><i>package require critcl-example</i></li> <li><i>info loaded</i></li> <li><i>hello</i></li> <li><i>exit</i></li>
</ul> <dl> 
 
<dd>I.e. extend <b>tclsh</b>'s package search path to include the location of the new package, load the package, verify that the associated shared library is present, invoke the package command, and stop the session. <p>When the package command is invoked the terminal will show <b>hello world</b>, followed by the prompt.</p> </dd>
</dl>
<p>Commands: <i>critcl::compiling</i>, <i>critcl::cproc</i>, <i>critcl::description</i>, <i>critcl::license</i>, <i>critcl::load</i>, <i>critcl::msg</i>, <i>critcl::subject</i>, <i>critcl::summary</i>, <i>critcl::tcl</i>.</p>
<p>Make a copy of &quot;<i>example.tcl</i>&quot; before going through the sub-sections. Keep it as a save point to return to from the editing done in the sub-section.</p> <h3>SIMPLE ARGUMENTS</h3>
<p>A function taking neither arguments nor returning results is not very useful.</p>
<dl> 
<dt>[1]</dt> 
<dd>We are now extending the command to take an argument.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc hello {double x} void {
	/* double x; */
	printf(&quot;hello world, we have %f\n&quot;, x);
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>When testing the package again, entering the simple <b>hello</b> will fail. <p>The changed command is now expecting an argument, and we gave it none.</p> <p>Retry by entering</p> </dd>
</dl> <pre>hello 5</pre> <dl> 
<dt>instead.</dt> 
<dd>Now the command behaves as expected and prints the provided value. <p>Further try and enter</p> </dd>
</dl> <pre>hello world</pre> <dl> 
 
<dd>This will fail again. The command expected a real number and we gave it something decidedly not so. <p>These checks (argument count, argument type) are implemented in the translation layer <i>CriTcl</i> generates for the C function. The function body is never invoked.</p> </dd>
</dl> <h3>SIMPLE RESULTS</h3>
<p>A function taking neither arguments nor returning results is not very useful.</p>
<dl> 
<dt>[1]</dt> 
<dd>We are now extending the command to return a result.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc twice {double x} double {
	return 2*x;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>Note that the name of the command changed. Goodbye <b>hello</b>, hello <b>twice</b>.</dd> 
<dt>[4]</dt> 
<dd>Invoke</dd>
</dl> <pre> twice 4</pre> <dl> 
<dt>and</dt> 
<dd>in the terminal.</dd>
</dl>
<p>An important limitation of the commands implemented so far is that they cannot fail. The types used so far (<b>void</b>, <b>double</b>) and related scalar types can return only a value of the specified type, and nothing else. They have no ability to signal an error to the Tcl script.</p>
<p>We will come back to this after knowing a bit more about the more complex argument and result types.</p>
<p>Of interest to the eager reader: <i>CriTcl cproc Type Reference</i></p> <h3>RANGE-LIMITED SIMPLE ARGUMENTS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc hello {{double &gt; 5 &lt; 22} x} void {
	/* double x, range 6-21; */
	printf(&quot;hello world, we have %f\n&quot;, x);
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[2]</dt> 
<dd>When dealing with simple arguments whose range of legal values is limited to a single continuous interval extend the base type with the necessary relations (<b>&gt;</b>, <b>&gt;=</b>, <b>&lt;</b>, and <b>&lt;=</b>) and limiting values. <p><i>Note</i> that the limiting values have to be proper constant numbers acceptable by the base type. Symbolic values are not accepted.</p> <p>Here the argument <i>x</i> of the changed function will reject all values outside of the interval 6 to 21.</p> </dd>
</dl> <h3>STRING ARGUMENTS</h3>
<p>Tcl prides itself on the fact that <i>Everything Is A String</i>. So how are string values passed into C functions ?</p>
<dl> 
<dt>[1]</dt> 
<dd>We are now extending the command with a string argument.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc hello {pstring x} void {
	/* critcl_pstring x (.s, .len, .o); */
	printf(&quot;hello world, from %s (%d bytes)\n&quot;, x.s, x.len);
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>Testing <b>hello</b> with any kind of argument the information is printed.</dd> 
<dt>[4]</dt> 
<dd>Of note here is that the command argument <b>x</b> is a structure.</dd> 
<dt>[5]</dt> 
<dd>The example uses only two of the three fields, the pointer to the string data (<b>.s</b>), and the length of the string (<b>.len</b>). In bytes, <i>not</i> in characters, because Tcl's internal representation of strings uses a modified UTF-8 encoding. A character consists of between 1 and <b>TCL_UTF_MAX</b> bytes.</dd> 
<dt>[6]</dt> 
<dd><i>Attention</i> The pointers (<b>.s</b>) refer into data structures <i>internal</i> to and managed by the Tcl interpreter. Changing them is highly likely to cause subtle and difficult to track down bugs. Any and all complex arguments must be treated as <i>Read-Only</i>. Never modify them.</dd> 
<dt>[7]</dt> 
<dd>Use the simpler type <b>char*</b> if and only if the length of the string is not relevant to the command, i.e. not computed, or not used by any of the functions called from the body of the command. Its value is essentially just the <b>.s</b> field of <b>pstring</b>'s structure. This then looks like</dd>
</dl> <pre>    critcl::cproc hello {char* x} void {
	/* char* x; */
	printf(&quot;hello world, from %s\n&quot;, x);
    }
</pre> <h3>STRING RESULTS</h3>
<p>Tcl prides itself on the fact that <i>Everything Is A String</i>. So how are string values returned from C functions ?</p>
<dl> 
<dt>[1]</dt> 
<dd>We are now giving the command a string result.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc twice {double x} char* {
	char buf [lb]40[rb];
	sprintf(buf, &quot;%f&quot;, 2*x);
	return buf;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>Note that the name of the command changed. Goodbye <b>hello</b>, hello <b>twice</b>.</dd> 
<dt>[4]</dt> 
<dd>Invoke</dd>
</dl> <pre> twice 4</pre> <dl> 
<dt>and</dt> 
<dd>in the terminal.</dd> 
<dt>[5]</dt> 
<dd><i>Attention</i>. To the translation layer the string pointer is owned by the C code. A copy is made to become the result seen by Tcl. <p>While the C code is certainly allowed to allocate the string on the heap if it so wishes, this comes with the responsibility to free the string as well. Abrogation of that responsibility will cause memory leaks.</p> <p>The type <b>char*</b> is recommended to be used with static string buffers, string constants and the like.</p> </dd> 
<dt>[6]</dt> 
<dd>Conversely, to return heap-allocated strings it is recommended to use the type <b>string</b> instead. <p>Replace the definition of <b>twice</b> with</p> </dd>
</dl> <pre>critcl::cproc twice {double x} string {
    char* buf = Tcl_Alloc (40);
    sprintf(buf, &quot;%f&quot;, 2*x);
    return buf;
}
</pre> <p>Now the translation layer takes ownership of the string from the C code and transfers that ownership to the Tcl interpreter. This means that the string will be released when the Tcl interpreter is done with it. The C code has no say in the lifecycle of the string any longer, and having the C code releasing the string <i>will</i> cause issues. Dangling pointers and associated memory corruption and crashes.</p> <h3>LIST ARGUMENTS</h3>
<p>Even as a string-oriented language Tcl is capable of handling more complex structures. The first of it, with Tcl since the beginning are <i>lists</i>. Sets of values indexed by a numeric value.</p>
<p>In C parlance, <i>arrays</i>.</p>
<dl> 
<dt>[1]</dt> 
<dd>We are now extending the command with a <b>list</b> argument.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc hello {list x} void {
	/* critcl_list x (.o, .v, .c); */
	printf(&quot;hello world, %d elements in (%s)\n&quot;, x.c, Tcl_GetString (x.o));
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>Testing <b>hello</b> with any kind of list argument it will print basic information about it.</dd> 
<dt>[4]</dt> 
<dd>Of note here is that the command argument <b>x</b> is a structure.</dd> 
<dt>[5]</dt> 
<dd>The example uses only two of the three fields, the pointer to the original <b>Tcl_Obj*</b> holding the list (<b>.o</b>), and the length of the list (<b>.c</b>) in elements. <p>The field <b>.v</b>, not used above, is the C array holding the <b>Tcl_Obj*</b> pointers to the list elements.</p> </dd> 
<dt>[6]</dt> 
<dd><i>Attention</i> The pointers <b>.o</b> and <b>.v</b> refer into data structures <i>internal</i> to and managed by the Tcl interpreter. Changing them is highly likely to cause subtle and difficult to track down bugs. Any and all complex arguments must be treated as <i>Read-Only</i>. Never modify them.</dd> 
<dt>[7]</dt> 
<dd>As a last note, this argument type does not place any constraints on the size of the list, or on the type of the elements.</dd>
</dl> <h3>CONSTRAINED LIST ARGUMENTS</h3>
<p>As mentioned at the end of section <b>List Arguments</b> the basic <b>list</b> type places no constraints on the size of the list, nor on the type of the elements.</p>
<p>Both kind of constraints can be done however, alone or together.</p>
<dl> 
<dt>[1]</dt> 
<dd>We are now extending the command with a length-limited list.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc hello {[5] x} void {
	/* critcl_list x (.o, .v, .c); */
	printf(&quot;hello world, %d elements in (%s)\n&quot;, x.c, Tcl_GetString (x.o));
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>Testing the new command will show that only lists holding exactly <b>5</b> elements will be accepted.</dd> 
<dt>[4]</dt> 
<dd>To accept lists of any length use <b>[]</b> or <b>[*]</b>. Both forms are actually aliases of the base type, i.e. <b>list</b>.</dd> 
<dt>[5]</dt> 
<dd>To constrain just the type of elements, for example to type <b>int</b>, use</dd>
</dl> <pre>int[]</pre> <dl> 
 
<dd>or</dd>
</dl> <pre>[]int</pre> <dl> 
<dt>[6]</dt> 
<dd>To combine both type and length constraints use the forms</dd>
</dl> <pre>int[5]</pre> <dl> 
<dt>or</dt> 

</dl> <pre>[5]int</pre> <dl> 
<dt>[7]</dt> 
<dd>The last, most C-like forms of these contraints place the list indicator syntax on the argument instead of the type. I.e</dd>
</dl> <pre>int a[]</pre> <dl> 
<dt>or</dt> 

</dl> <pre>int a[5]</pre> <h3>RAW TCL_OBJ* ARGUMENTS</h3>
<p>When the set of predefined argument types is not enough the oldest way of handling the situation is falling back to the structures used by Tcl to manage values, i.e. <b>Tcl_Obj*</b>.</p>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc hello {object x} void {
	/* Tcl_Obj* x */
	int len;
	char* str = Tcl_GetStringFromObj (x, &amp;len);
	printf(&quot;hello world, from %s (%d bytes)\n&quot;, str, len);
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[2]</dt> 
<dd>Having direct access to the raw <b>Tcl_Obj*</b> value all functions of the public Tcl API for working with Tcl values become usable. The downside of that is that all the considerations for handling them apply as well. <p>In other words, the C code becomes responsible for handling the reference counts correctly, for duplicating shared <b>Tcl_Obj*</b> structures before modifying them, etc.</p> <p>One thing the C code is allowed to do without restriction is to <i>shimmer</i> the internal representation of the value as needed, through the associated Tcl API functions. For example <b>Tcl_GetWideIntFromObj</b> and the like. It actually has to be allowed to do so, as the type checking done as part of such conversions is now the responsibility of the C code as well.</p> <p>For the predefined types this is all hidden in the translation layer generated by <i>CriTcl</i>.</p> <p>If more than one command has to perform the same kind of checking and/or conversion it is recommended to move the core of the code into proper C functions for proper sharing among the commands.</p> </dd> 
<dt>[3]</dt> 
<dd>This is best done by defining a custom argument type using <i>CriTcl</i> commands. This extends the translation layer <i>CriTcl</i> is able to generate. The necessary conversions, type checks, etc. are then again hidden from the bulk of the application C code. <p>We will come back to this.</p> </dd>
</dl> <h3>RAW TCL_OBJ* RESULTS</h3>
<p>When the set of predefined result types is not enough the oldest way of handling the situation is falling back to the structures used by Tcl to manage values, i.e. <b>Tcl_Obj*</b>.</p>
<p>Two builtin types are provided for this, to handle different reference counting requirements.</p>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc twice {double x} object0 {
	return Tcl_NewDoubleObj(2*x);
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[2]</dt> 
<dd>With <b>object0</b> the translation layer assumes that the returned <b>Tcl_Obj*</b> value has a reference count of <b>0</b>. I.e. a value which is unowned and unshared. <p>This value is passed directly to Tcl for its use, without any changes. Tcl increments the reference count and thus takes ownership. The value is still unshared.</p> <p>It would be extremely detrimental if the translation layer had decremented the reference count before passing the value. This action would release the memory and then leave Tcl with a dangling pointer and the associated memory corruption bug to come.</p> </dd> 
<dt>[3]</dt> 
<dd>The situation changes when the C code returns a <b>Tcl_Obj*</b> value with a reference count greater than <b>0</b>. I.e. at least owned (by the C code), and possibly even shared. There are some object constructors and/or mutators in the public Tcl API which do that, although I do not recall their names. The example below simulates this situation by explicitly incrementing the reference count before returning the value.</dd> 
<dt>[4]</dt> 
<dd>In this case use the type <b>object</b> (without the trailing <b>0</b>).</dd> 
<dt>[5]</dt> 
<dd>Edit the file &quot;<i>example.tcl</i>&quot; and replace the definition of <b>twice</b> with</dd>
</dl> <pre>    critcl::cproc twice {double x} object {
	Tcl_Obj* result = Tcl_NewDoubleObj(2*x);
	Tcl_IncrRefCount (result);
	return result;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[6]</dt> 
<dd>After handing the value to Tcl, with the associated incremented reference count, the translation layer decrements the reference count, invalidating the C code's ownership and leaving the final reference count the same. <p>Note, the order matters. If the value has only one reference then decrementing it before Tcl increments it would again release the value, and again leave Tcl with a dangling pointer.</p> <p>Also, not decrementing the reference count at all causes the inverse problem to the memory corruption issues of before, memory leaks.</p> </dd> 
<dt>[7]</dt> 
<dd><i>Note</i> that both types transfer ownership of the value. Their difference is just in the reference count of the value coming out of the function, and the (non-)actions having to be (not) taken to effect said transfer without causing memory issues.</dd>
</dl> <h3>ERRORS &amp; MESSAGES</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc sqrt {
	Tcl_Interp* interp
	double      x
    } object0 {
	if (x &lt; 0) {
	    Tcl_SetObjResult (interp, Tcl_ObjPrintf (&quot;Expected double &gt;=0, but got \&quot;%d\&quot;&quot;, x));
	    Tcl_SetErrorCode (interp, &quot;EXAMPLE&quot;, &quot;BAD&quot;, &quot;DOMAIN&quot;, NULL);
	    return NULL;
	}
	return Tcl_NewDoubleObj(sqrt(x));
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[2]</dt> 
<dd>In standard C-based packages commands signal errors by returning <b>TCL_ERROR</b>, placing the error message as the interpreter result, and maybe providing an error code via <b>Tcl_SetErrorCode</b>.</dd> 
<dt>[3]</dt> 
<dd>When using <b>critcl::cproc</b> this is limited and hidden.</dd> 
<dt>[4]</dt> 
<dd>The simple and string types for results do not allow failure. The value is returned to the translation layer, converted into the interpreter result and then reported as success (<b>TCL_OK</b>).</dd> 
<dt>[5]</dt> 
<dd>The object types on the other hand do allow for failure. Return a <b>NULL</b> value to signal failure to the translation layer, which then reports this to the interpreter via the standard <b>TCL_ERROR</b>.</dd> 
<dt>[6]</dt> 
<dd><i>Attention</i> Setting the desired error message and code into the interpreter is still the responsibility of the function body.</dd>
</dl> <h3>TCL_INTERP* ACCESS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Reread the example in the <b>previous</b> section.</dd> 
<dt>[2]</dt> 
<dd>Note the type <b>Tcl_Interp*</b> used for the first argument.</dd> 
<dt>[3]</dt> 
<dd>This type is special.</dd> 
<dt>[4]</dt> 
<dd>An argument of this type has to be the first argument of a function.</dd> 
<dt>[5]</dt> 
<dd>Using it tells <i>CriTcl</i> that the function needs access to the Tcl interpreter calling it. It then arranges for that to happen in the generated C code. <p>Using functions from Tcl's public C API taking an interpreter argument in the function body is a situation where this is needed.</p> </dd> 
<dt>[6]</dt> 
<dd><i>This special argument is not visible at the script level</i>.</dd> 
<dt>[7]</dt> 
<dd><i>This special argument is not an argument of the Tcl command for the function</i>.</dd> 
<dt>[8]</dt> 
<dd>In our example the <b>sqrt</b> command is called with a single argument.</dd> 
<dt>[9]</dt> 
<dd>The name of the argument can be freely chosen. It is the type which is important and triggers the special behaviour. My prefered names are <b>ip</b> and <b>interp</b>.</dd>
</dl> <h3>BINARY DATA ARGUMENTS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc hello {bytes x} void {
        /* critcl_bytes x (.s, .len, .o); */
        printf(&quot;hello world, with %d bytes \n data: &quot;, x.len);
        for (i = 0; i &lt; x.len; i++) {
            printf(&quot; %02x&quot;, x.s[i]);
            if (i % 16 == 15) printf (&quot;\ndata: &quot;);
        }
        if (i % 16 != 0) printf (&quot;\n&quot;);
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[2]</dt> 
<dd>To deal with strings holding binary data use the type <b>bytes</b>. It ensures that the function sees the proper binary data, and not how Tcl is encoding it internally, as the string types would.</dd>
</dl> <h3>CONSTANT BINARY DATA RESULTS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Use the command <b>critcl::cdata</b> to create a command taking no arguments and returning a constant ByteArray value.  </dd>
</dl> <pre>    # P5 3 3 255 \n ...
    critcl::cdata cross3x3pgm {
	80 52 32 51 32 51 32 50 53 53 10
	0   255 0
	255 255 255
	0   255 0
    }
</pre> <h3>TCL RUNTIME VERSION</h3>
<dl> 
<dt>[1]</dt> 
<dd>See and reread the <b>basic package</b> for the introduction of the commands referenced below.</dd> 
<dt>[2]</dt> 
<dd>Use the command <b>critcl::tcl</b> to tell <i>CriTcl</i> the minimal version of Tcl the package is to be used with. <p>This determines which Tcl headers all files are compiled against, and what version of the public Tcl API is available to the C code.</p> <p>Currently <b>8.4</b>, <b>8.5</b> and <b>8.6</b> are supported.</p> <p>If not specified <b>8.4</b> is assumed.</p> </dd>
</dl> <h3>ADDITIONAL TCL CODE</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::cproc greetings::hello {} void {
	printf(&quot;hello world\n&quot;);
    }
    critcl::cproc greetings::hi {} void {
	printf(&quot;hi you\n&quot;);
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[2]</dt> 
<dd>The command <b>hello</b> is now available as <b>greetings::hello</b>, and a second command <b>greetings::hi</b> was added.</dd> 
<dt>[3]</dt> 
<dd>Tcl has automatically created the namespace <b>greetings</b>.</dd> 
<dt>[4]</dt> 
<dd>Create a file &quot;<i>example-policy.tcl</i>&quot; and enter</dd>
</dl> <pre>    namespace eval greetings {
	namespace export hello hi
	namespace ensemble create
    }
</pre> <dl> 
<dt>into</dt> 
 
<dt>[5]</dt> 
<dd>Edit &quot;<i>example.tcl</i>&quot;. Add the code</dd>
</dl> <pre>    critcl::tsources example-policy.tcl
</pre> <dl> 
<dt>and</dt> 
 
<dt>[6]</dt> 
<dd>The added Tcl code makes <b>greetings</b> available as an <i>ensemble</i> command. <p>The commands in the namespace have been registered as methods of the ensemble.</p> <p>They can now be invoked as</p> </dd>
</dl> <pre>    greetings hello
    greetings hi
</pre> <dl> 
<dt>[7]</dt> 
<dd>The Tcl builtin command <b>string</b> is an ensemble as well, as is <b>clock</b>.</dd>
</dl>
<p>New commands: <i>critcl::tsources</i></p> <h3>DEBUGGING SUPPORT</h3>
<dl> 
<dt>[1]</dt> 
<dd>See and reread the <b>basic package</b> for the introduction of the commands referenced below.</dd> 
<dt>[2]</dt> 
<dd>Use the command <b>critcl::debug</b> to activate various features supporting debugging.  </dd>
</dl> <pre>    critcl::debug memory  ;# Activate Tcl memory debugging (-DTCL_MEM_DEBUG)
    critcl::debug symbols ;# Activate building and linking with debugger symbols (-g)
    critcl::debug all     ;# Shorthand for both `memory` and `symbols`.
</pre> <h3>INSTALL THE PACKAGE</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>Basics</b>.</dd> 
<dt>[2]</dt> 
<dd>Use an interactive <b>tclsh</b> seesion to determine the value of <b>info library</b>. <p>For the purpose of this HowTo assume that this path is &quot;<i>/home/aku/opt/ActiveTcl/lib/tcl8.6</i>&quot;</p> </dd> 
<dt>[3]</dt> 
<dd>Invoke the critcl application in a terminal, using</dd>
</dl> <pre>    critcl -libdir /home/aku/opt/ActiveTcl/lib/tcl8.6 -pkg example.tcl
</pre> <dl> 
<dt>[4]</dt> 
<dd>The package is now build and installed into the chosen directory.</dd>
</dl> <pre>   % find /home/aku/opt/ActiveTcl/lib/tcl8.6/example/
    /home/aku/opt/ActiveTcl/lib/tcl8.6/example/
    /home/aku/opt/ActiveTcl/lib/tcl8.6/example/pkgIndex.tcl
    /home/aku/opt/ActiveTcl/lib/tcl8.6/example/critcl-rt.tcl
    /home/aku/opt/ActiveTcl/lib/tcl8.6/example/license.terms
    /home/aku/opt/ActiveTcl/lib/tcl8.6/example/linux-x86_64
    /home/aku/opt/ActiveTcl/lib/tcl8.6/example/linux-x86_64/example.so
    /home/aku/opt/ActiveTcl/lib/tcl8.6/example/teapot.txt
</pre> <h2>USING EXTERNAL LIBRARIES</h2>
<p>To create a minimal package wrapping an external library</p>
<dl> 
<dt>[1]</dt> 
<dd>Choose a directory to develop in and make it the working directory. This should not be a checkout of <i>CriTcl</i> itself.</dd> 
<dt>[2]</dt> 
<dd>Save the following example to a file. In the following it is assumed that the file was named &quot;<i>example.tcl</i>&quot;.</dd>
</dl> <pre># -*- tcl -*-
# Critcl support, absolutely necessary.
package require critcl
# Bail out early if the compile environment is not suitable.
if {![critcl::compiling]} {
    error &quot;Unable to build project, no proper compiler found.&quot;
}
# Information for the teapot.txt meta data file put into a generated package.
# Free form strings.
critcl::license {Andreas Kupries} {Under a BSD license}
critcl::summary {The second CriTcl-based package}
critcl::description {
    This package is the second example of a CriTcl-based package. It contains all the
    necessary and conventionally useful pieces for wrapping an external library.
}
critcl::subject {external library usage} example {critcl package}
critcl::subject {wrapping external library}
# Minimal Tcl version the package should load into.
critcl::tcl 8.6
# Locations for headers and shared library of the library to wrap.
# Required only for non-standard locations, i.e. where CC is not searching by default.
critcl::cheaders   -I/usr/include
critcl::clibraries -L/usr/lib/x86_64-linux-gnu
critcl::clibraries -lzstd
# Import library API, i.e. headers.
critcl::include zstd.h
# ## #### ######### ################ #########################
## (De)compression using Zstd
## Data to (de)compress is passed in and returned as Tcl byte arrays.
critcl::cproc compress {
    Tcl_Interp* ip
    bytes       data
    int         {level ZSTD_CLEVEL_DEFAULT}
} object0 {
    /* critcl_bytes data; (.s, .len, .o) */
    Tcl_Obj* error_message;
    int max = ZSTD_maxCLevel();
    if ((level &lt; 1) || (level &gt; max)) {
	error_message = Tcl_ObjPrintf (&quot;level must be integer between 1 and %d&quot;, max);
	goto err;
    }
    size_t dest_sz  = ZSTD_compressBound (data.len);
    void*  dest_buf = Tcl_Alloc(dest_sz);
    if (!dest_buf) {
	error_message = Tcl_NewStringObj (&quot;can't allocate memory to compress data&quot;, -1);
	goto err;
    }
    size_t compressed_size = ZSTD_compress (dest_buf, dest_sz,
					    data.s,   data.len,
					    level);
    if (ZSTD_isError (compressed_size)) {
	Tcl_Free(dest_buf);
	error_message = Tcl_ObjPrintf (&quot;zstd encoding error: %s&quot;,
				       ZSTD_getErrorName (compressed_size));
	goto err;
    }
    Tcl_Obj* compressed = Tcl_NewByteArrayObj (dest_buf, compressed_size);
    Tcl_Free (dest_buf);
    return compressed;
  err:
    Tcl_SetObjResult (ip, error_message);
    return 0;
}
critcl::cproc decompress {
    Tcl_Interp*  ip
    bytes        data
} object0 {
    Tcl_Obj* error_message;
    size_t dest_sz = ZSTD_getDecompressedSize (data.s, data.len);
    if (dest_sz == 0) {
        error_message = Tcl_NewStringObj(&quot;invalid data&quot;, -1);
	goto err;
    }
    void* dest_buf = Tcl_Alloc (dest_sz);
    if (!dest_buf) {
	error_message = Tcl_NewStringObj(&quot;failed to allocate decompression buffer&quot;, -1);
	goto err;
    }
    size_t decompressed_size = ZSTD_decompress (dest_buf, dest_sz,
						data.s,   data.len);
    if (decompressed_size != dest_sz) {
	Tcl_Free (dest_buf);
        error_message = Tcl_ObjPrintf(&quot;zstd decoding error: %s&quot;,
				      ZSTD_getErrorName (decompressed_size));
	goto err;
    }
    Tcl_Obj* decompressed = Tcl_NewByteArrayObj (dest_buf, dest_sz);
    Tcl_Free (dest_buf);
    return decompressed;
  err:
    Tcl_SetObjResult (ip, error_message);
    return 0;
}
# ## #### ######### ################ #########################
# Forcing compilation, link, and loading now.
critcl::msg -nonewline { Building ...}
if {![critcl::load]} {
    error &quot;Building and loading the project failed.&quot;
}
# Name and version the package. Just like for every kind of Tcl package.
package provide critcl-example 1
</pre> <dl> 
<dt>[3]</dt> 
<dd>Build the package. See the <b>Basics</b>, if necessary.</dd> 
<dt>[4]</dt> 
<dd>Load the package and invoke the commands. <p><i>Attention</i>. The commands take and return binary data. This may look very bad in the terminal.</p> </dd> 
<dt>[5]</dt> 
<dd>To test the commands enter</dd>
</dl> <pre>    set a [compress {hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhello wwwwwwwworld}]
    decompress $a
</pre> <dl> 
<dt>in</dt> 

</dl>
<p>New commands: <i>critcl::cheaders</i>, <i>critcl::clibraries</i>, <i>critcl::include</i>.</p> <h3>DEFAULT VALUES FOR ARGUMENTS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Reread the example of the main section. Note specifically the line</dd>
</dl> <pre>    int {level ZSTD_CLEVEL_DEFAULT}
</pre> <dl> 
<dt>[2]</dt> 
<dd>This line demonstrates that <b>critcl::cproc</b> arguments allowed to have default values, in the same vein as <b>proc</b> arguments, and using the same syntax.</dd> 
<dt>[3]</dt> 
<dd><i>Attention</i> Default values have to be legal C rvalues and match the C type of the argument. <p>They are literally pasted into the generated C code.</p> <p>They bypass any argument validation done in the generated translation layer. This means that it is possible to use a value an invoker of the command cannot use from Tcl.</p> </dd> 
<dt>[4]</dt> 
<dd>This kind of in-band signaling of a default versus a regular argument is however not necessary. <p>Look at</p> </dd>
</dl> <pre>    critcl::cproc default_or_not {int {x 0}} void {
	if !has_x {
	    printf(&quot;called with default\n&quot;);
	    return
	}
	printf(&quot;called with %d\n&quot;, x);
    }
</pre> <p>Any argument <i>x</i> with a default causes <i>CriTcl</i> to create a hidden argument <i>has_x</i>, of type int (boolean). This argument is set to <b>1</b> when <i>x</i> was filled from defaults, and <b>0</b> else.</p> <h3>CUSTOM ARGUMENT VALIDATION</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the <b>base wrapper</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Replace the entire <b>compress</b> function with</dd>
</dl> <pre>    critcl::argtype zstd_compression_level {
        /* argtype: `int` */
        if (Tcl_GetIntFromObj (interp, @@, &amp;@A) != TCL_OK) return TCL_ERROR;
        /* additional validation */
        int max = ZSTD_maxCLevel();
        if ((@A &lt; 1) || (@A &gt; max)) {
            Tcl_SetObjResult (interp,
                Tcl_ObjPrintf (&quot;zstd compression level must be integer between 1 and %d&quot;, max));
            return TCL_ERROR;
        }
        /* @@: current objv[] element
        ** @A: name of argument variable for transfer to C function
        ** interp: predefined variable, access to current interp - error messages, etc.
        */
    } int int ;# C types of transfer variable and function argument.
    critcl::cproc compress {
        Tcl_Interp*            ip
        bytes                  data
        zstd_compression_level {level ZSTD_CLEVEL_DEFAULT}
    } object0 {
        /* critcl_bytes data; (.s, .len, .o) */
        /* int level; validated to be in range 1...ZSTD_maxCLevel() */
        Tcl_Obj* error_message;
        size_t dest_sz  = ZSTD_compressBound (data.len);
        void*  dest_buf = Tcl_Alloc(dest_sz);
        if (!dest_buf) {
            error_message = Tcl_NewStringObj (&quot;can't allocate memory to compress data&quot;, -1);
            goto err;
        }
        size_t compressed_size = ZSTD_compress (dest_buf, dest_sz,
                                                data.s,   data.len,
                                                level);
        if (ZSTD_isError (compressed_size)) {
            Tcl_Free(dest_buf);
            error_message = Tcl_ObjPrintf (&quot;zstd encoding error: %s&quot;,
                                           ZSTD_getErrorName (compressed_size));
            goto err;
        }
        Tcl_Obj* compressed = Tcl_NewByteArrayObj (dest_buf, compressed_size);
        Tcl_Free (dest_buf);
        return compressed;
    err:
        Tcl_SetObjResult (ip, error_message);
        return 0;
    }
</pre> <dl> 
<dt>and</dt> 
<dd> <p>In the original example the <i>level</i> argument of the function was validated in the function itself. This may detract from the funtionality of interest itself, especially if there are lots of arguments requiring validation. If the same kind of argument is used in multiple places this causes code duplication in the functions as well.</p> <p>Use a custom argument type as defined by the modification to move this kind of validation out of the function, and enhance readability.</p> <p>Code duplication however is only partially adressed. While there is no duplication in the visible definitions the C code of the new argument type is replicated for each use of the type.</p> </dd> 
<dt>[2]</dt> 
<dd>Now replace the <b>argtype</b> definition with</dd>
</dl> <pre>    critcl::code {
        int GetCompressionLevel (Tcl_Interp* interp, Tcl_Obj* obj, int* level)
        {
            if (Tcl_GetIntFromObj (interp, obj, level) != TCL_OK) return TCL_ERROR;
            int max = ZSTD_maxCLevel();
            if ((*level &lt; 1) || (*level &gt; max)) {
                Tcl_SetObjResult (interp,
                    Tcl_ObjPrintf (&quot;zstd compression level must be integer between 1 and %d&quot;, max));
                return TCL_ERROR;
            }
            return TCL_OK;
        }
    }
    critcl::argtype zstd_compression_level {
        if (GetCompressionLevel (@@, &amp;@A) != TCL_OK) return TCL_ERROR;
    } int int
</pre> <dl> 
<dt>and</dt> 
<dd> <p>Now only the calls to the new validation function are replicated. The function itself exists only once.</p> </dd>
</dl> <h3>SEPARATING LOCAL C SOURCES</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the end of the <b>previous</b> section. Edit the file &quot;<i>example.tcl</i>&quot;.</dd> 
<dt>[2]</dt> 
<dd>Save the contents of the <b>critcl::ccode</b> block into a file &quot;<i>example.c</i>&quot; and then replace the entire block with</dd>
</dl> <pre>    critcl::csources example.c
    critcl::ccode {
	extern int GetCompressionLevel (Tcl_Interp* interp, Tcl_Obj* obj, int* level);
    }
</pre> <p>When mixing C and Tcl code the different kind of indentation rules for these languages may come into strong conflict. Further, very large blocks of C code may reduce overall readability.</p>
<dl> 
<dt>[3]</dt> 
<dd>The examples fixes this by moving the code block into a local C file and then registering this file with <i>CriTcl</i>. When building the package <i>CriTcl</i> arranges to build all such registered C files as well.</dd> 
<dt>[4]</dt> 
<dd><i>Attention</i>. The C code is now in a separate compilation unit. The example declares the exported function so that the <b>cproc</b>s are again able to see and use it.</dd> 
<dt>[5]</dt> 
<dd>Now go a step further. Save the declaration into a file &quot;<i>example.h</i>&quot;, and then use</dd>
</dl> <pre>    critcl::include example.h
</pre> <dl> 
<dt>to</dt> 

</dl> <pre> critcl::ccode {
	#include &quot;example.h&quot;
    }
</pre> <dl> 
<dt>[6]</dt> 
<dd>As an alternative solution, start from the beginning of the section and move the entire original <b>critcl::ccode</b> block into a file &quot;<i>example-check.tcl</i>&quot;. <p>Then replace it with</p> </dd>
</dl> <pre>    critcl::source example-check.tcl
</pre> <dl> 
<dt>to</dt> 
<dd> <p><i>Attention</i> Tcl's builtin command <b>source</b> is <i>not suitable</i> for importing the separate file due to how <i>CriTcl</i> uses the information from <b>info script</b> to key various internal datastructures.</p> </dd>
</dl> <h3>VERY SIMPLE RESULTS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the end of the <b>validation</b> section. Edit the file &quot;<i>example.tcl</i>&quot;. Add the code below, just before the <b>compress</b> command.</dd>
</dl> <pre>    critcl::cconst version   char* ZSTD_VERSION_STRING
    critcl::cconst min-level int   1
    critcl::cconst max-level int   ZSTD_maxCLevel()
</pre> <dl> 
<dt>and</dt> 
 
<dt>[2]</dt> 
<dd>These declarations create three additional commands, each returning the specified value. A fixed string, an integer, and a function call returning an integer.</dd> 
<dt>[3]</dt> 
<dd><i>Attention</i> The values have to be legal C rvalues and match the C type of the result. They are literally pasted into the generated C code.</dd> 
<dt>[4]</dt> 
<dd>When using <b>critcl::cconst</b> <i>CriTcl</i> is aware that the result of the function does not depend on any parameters and is computed in a single C expression. <p>This enables it do to away with the internal helper function it would need and generate if <b>critcl::cproc</b> had been used instead. For example</p> </dd>
</dl> <pre>    critcl::cproc version {} char* {
	return ZSTD_VERSION_STRING;
    }
</pre> <h3>STRUCTURE ARGUMENTS</h3>
<dl> 
<dt>[1]</dt> 
<dd>For all that this is a part of how to <b>Use External Libraries</b>, for the demonstratation only the basics are needed.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    critcl::ccode {
	typedef struct vec2 {
	    double x;
	    double y;
	} vec2;
	typedef vec2* vec2ptr;
	int
	GetVecFromObj (Tcl_Interp* interp, Tcl_Obj* obj, vec2ptr* vec)
	{
	    int len;
	    if (Tcl_ListObjLength (interp, obj, &amp;len) != TCL_OK) return TCL_ERROR;
	    if (len != 2) {
		Tcl_SetObjResult (interp, Tcl_ObjPrintf (&quot;Expected 2 elements, got %d&quot;, len));
		return TCL_ERROR;
	    }
	    Tcl_Obj* lv[2];
	    if (Tcl_ListObjGetElements (interp, obj, &amp;lv) != TCL_OK) return TCL_ERROR;
	    double x, y;
	    if (Tcl_GetDoubleFromObj (interp, lv[0], &amp;x) != TCL_OK) return TCL_ERROR;
	    if (Tcl_GetDoubleFromObj (interp, lv[1], &amp;y) != TCL_OK) return TCL_ERROR;
	    *vec = Tcl_Alloc (sizeof (vec2));
	    (*vec)-&gt;x = x;
	    (*vec)-&gt;y = y;
	    return TCL_OK;
	}
    }
    critcl::argtype vec2 {
	if (GetVecFromObj (interp, @@, &amp;@A) != TCL_OK) return TCL_ERROR;
    } vec2ptr vec2ptr
    critcl::argtyperelease vec2 {
	/* @A : C variable holding the data to release */
	Tcl_Free ((char*) @A);
    }
    critcl::cproc norm {vec2 vector} double {
	double norm = hypot (vector-&gt;x, vector-&gt;y);
	return norm;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>The structure to pass as argument is a 2-dimensional vector. It is actually passed in as a pointer to a <b>vec2</b> structure. This pointer is created by the <b>GetVecFromObj</b> function. It allocates and fills the structure from the Tcl value, which has to be a list of 2 doubles. The bulk of the code in <b>GetVecFromObj</b> is for verifying this and extracting the doubles.</dd> 
<dt>[4]</dt> 
<dd>The <b>argtyperelease</b> code releases the pointer when the C function returns. In other words, the pointer to the structure is owned by the translation layer and exists only while the function is active.</dd> 
<dt>[5]</dt> 
<dd>While working this code has two disadvantages. First there is memory churn. Each call of <b>norm</b> causes the creation and release of a temporary <b>vec2</b> structure for the argument. Second is the need to always extract the data from the <b>Tcl_Obj*</b> value. <p>Both can be done better.</p> <p>We will come back to this after explaining how to return structures to Tcl.</p> </dd>
</dl> <h3>STRUCTURE RESULTS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the end of the <b>previous</b> section.</dd> 
<dt>[2]</dt> 
<dd>Edit the file &quot;<i>example.tcl</i>&quot; and add the following code, just after the definition of the <b>norm</b> command.</dd>
</dl> <pre>    critcl::resulttype vec2 {
	/* rv: result value of function, interp: current Tcl interpreter */
	if (rv == NULL) return TCL_ERROR;
	Tcl_Obj* lv[2];
	lv[0] = Tcl_NewDoubleObj (rv-&gt;x);
	lv[1] = Tcl_NewDoubleObj (rv-&gt;y);
	Tcl_SetObjResult (interp, Tcl_NewListObj (2, lv));
	Tcl_Free (rv);
	return TCL_OK;
    } vec2ptr ;# C result type
    critcl::cproc add {vec2 a vec2 b} vec2 {
	vec2ptr z = Tcl_Alloc (sizeof (vec2));
	z-&gt;x = a-&gt;x + b-&gt;x;
	z-&gt;y = a-&gt;y + b-&gt;y;
	return z;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>The new command <b>add</b> takes two vectors and return the element-wise sum of both as a new vector.</dd> 
<dt>[4]</dt> 
<dd>The function allocates and initializes a structure and hands it over to the translation layer. Which in turn constructs a Tcl list of 2 doubles from it, sets that as the command's result and at last discards the allocated structure again.</dd> 
<dt>[5]</dt> 
<dd>While working this code has two disadvantages. First there is memory churn. Each call of <b>add</b> causes the creation and release of three temporary <b>vec2</b> structures. One per argument, and one for the result. Second is the need to always construct a complex <b>Tcl_Obj*</b> value from the structure. <p>Both can be done better. This is explained in the next section.</p> </dd>
</dl> <h3>STRUCTURE TYPES</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the end of the previous section.</dd> 
<dt>[2]</dt> 
<dd>Edit the file &quot;<i>example.tcl</i>&quot;.</dd> 
<dt>[3]</dt> 
<dd>Remove the entire functionality (type definitions, related C code, and cprocs). Replace it with</dd>
</dl> <pre>    critcl::ccode {
	typedef struct vec2 {
	    double x;
	    double y;
	} vec2;
	typedef vec2* vec2ptr;
	/* -- Core vector structure management -- */
	static vec2ptr Vec2New (double x, double y) {
	    vec2ptr vec = Tcl_Alloc (sizeof (vec2));
	    vec-&gt;x = x;
	    vec-&gt;y = y;
	    return vec;
	}
	static vec2ptr Vec2Copy (vec2ptr src) {
	    vec2ptr vec = Tcl_Alloc (sizeof (vec2));
	    *vec = *src
	    return vec;
	}
	static void Vec2Release (vec2ptr vec) {
	    Tcl_Free ((char*) vec);
	}
	/* -- Tcl value type for vec2 -- Tcl_ObjType -- */
	static void Vec2Free     (Tcl_Obj* obj);
	static void Vec2StringOf (Tcl_Obj* obj);
	static void Vec2Dup      (Tcl_Obj* obj, Tcl_Obj* dst);
	static int  Vec2FromAny  (Tcl_Interp* interp, Tcl_Obj* obj);
	Tcl_ObjType vec2_objtype = {
	    &quot;vec2&quot;,
	    Vec2Free,
	    Vec2Dup,
	    Vec2StringOf,
	    Vec2FromAny
	};
	static void Vec2Free (Tcl_Obj* obj) {
	    Vec2Release ((vec2ptr) obj-&gt;internalRep.otherValuePtr);
	}
	static void Vec2Dup (Tcl_Obj* obj, Tcl_Obj* dst) {
	    vec2ptr vec = (vec2ptr) obj-&gt;internalRep.otherValuePtr;
	    dst-&gt;internalRep.otherValuePtr = Vec2Copy (vec);
	    dst-&gt;typePtr                   = &amp;vec2_objtype;
	}
	static void Vec2StringOf (Tcl_Obj* obj) {
	    vec2ptr vec = (vec2ptr) obj-&gt;internalRep.otherValuePtr;
	    /* Serialize vector data to string (list of two doubles) */
	    Tcl_DString      ds;
	    Tcl_DStringInit (&amp;ds);
	    char buf [TCL_DOUBLE_SPACE];
	    Tcl_PrintDouble (0, vec-&gt;x, buf); Tcl_DStringAppendElement (&amp;ds, buf);
	    Tcl_PrintDouble (0, vec-&gt;y, buf); Tcl_DStringAppendElement (&amp;ds, buf);
	    int length = Tcl_DStringLength (ds);
	    /* Set string representation */
	    obj-&gt;length = length;
	    obj-&gt;bytes  = Tcl_Alloc(length+1);
	    memcpy (obj-&gt;bytes, Tcl_DStringValue (ds), length);
	    obj-&gt;bytes[length] = '\0';
	    /*
	    ** : package require critcl::cutil ;# get C utilities
	    ** : critcl::cutil::alloc          ;# Activate allocation utilities
	    ** : (Internally cheaders, include)
	    ** : Then all of the above can be written as STREP_DS (obj, ds);
	    ** : STREP_DS = STRing REP from DString
	    */
	    Tcl_DStringFree (&amp;ds);
	}
	static int Vec2FromAny (Tcl_Interp* interp, Tcl_Obj* obj) {
	    /* Change intrep of obj to vec2 structure.
	    ** A Tcl list of 2 doubles is used as an intermediary intrep.
	    */
	    int len;
	    if (Tcl_ListObjLength (interp, obj, &amp;len) != TCL_OK) return TCL_ERROR;
	    if (len != 2) {
		Tcl_SetObjResult (interp, Tcl_ObjPrintf (&quot;Expected 2 elements, got %d&quot;, len));
		return TCL_ERROR;
	    }
	    Tcl_Obj* lv[2];
	    if (Tcl_ListObjGetElements (interp, obj, &amp;lv) != TCL_OK) return TCL_ERROR;
	    double x, y;
	    if (Tcl_GetDoubleFromObj (interp, lv[0], &amp;x) != TCL_OK) return TCL_ERROR;
	    if (Tcl_GetDoubleFromObj (interp, lv[1], &amp;y) != TCL_OK) return TCL_ERROR;
	    obj-&gt;internalRep.otherValuePtr = (void*) Vec2New (x, y);
	    obj-&gt;typePtr                   = &amp;vec2_objtype;
	    return TCL_OK;
	}
	/* -- (un)packing structures from/into Tcl values -- */
	int GetVecFromObj (Tcl_Interp* interp, Tcl_Obj* obj, vec2ptr* vec)
	{
	    if (obj-&gt;typePtr != &amp;vec2_objtype) {
		if (Vec2FromAny (interp, obj) != TCL_OK) return TCL_ERROR;
	    }
	    *vec = (vec2ptr) obj-&gt;internalRep.otherValuePtr;
	    return TCL_OK;
	}
	Tcl_Obj* NewVecObj (vec2ptr vec) {
	    Tcl_Obj* obj = Tcl_NewObj ();
	    Tcl_InvalidateStringRep (obj);
	    obj-&gt;internalRep.otherValuePtr = Vec2Copy (vec);
	    obj-&gt;typePtr                   = &amp;vec2_objtype;
	    return obj;
	}
    }
    critcl::argtype vec2 {
	if (GetVecFromObj (interp, @@, &amp;@A) != TCL_OK) return TCL_ERROR;
    } vec2ptr vec2ptr
    critcl::resulttype vec2 {
	/* rv: result value of function, interp: current Tcl interpreter */
	Tcl_SetObjResult (interp, NewVecObj (&amp;rv));
	return TCL_OK;
    } vec2
    critcl::cproc norm {vec2 vector} double {
	double norm = hypot (vector-&gt;x, vector-&gt;y);
	return norm;
    }
    critcl::cproc add {vec2 a vec2 b} vec2 {
	vec2 z;
	z.x = a-&gt;x + b-&gt;x;
	z.y = a-&gt;y + b-&gt;y;
	return z;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[4]</dt> 
<dd>This implements a new <b>Tcl_ObjType</b> to handle <b>vec2</b> structures. With it <b>vec2</b> structures are become usable as internal representation (<i>intrep</i> of <b>Tcl_Obj*</b> values. <p>The two functions <b>NewVecObj</b> and <b>GetVecFromObj</b> pack and unpack the structures from and into <b>Tcl_Obj*</b> values. The latter performs the complex deserialization into a structure if and only if needed, i.e. when the <b>TclObj*</b> value has no intrep, or the intrep for a different type. This process of changing the intrep of a Tcl value is called <i>shimmering</i>.</p> <p>Intreps cache the interpretation of <b>Tcl_Obj*</b> values as a specific kind of type. Here <b>vec2</b>. This reduces conversion effort and memory churn, as intreps are kept by the Tcl interpreter as long as possible and needed.</p> </dd> 
<dt>[5]</dt> 
<dd>The arguments of <b>norm</b> and <b>add</b> are now converted once on entry, if not yet in the proper type, or not at all, if so.</dd> 
<dt>[6]</dt> 
<dd><i>Attention</i>. This example has the issue of passing result structures by value through the stack, and then packing a copy into a <b>Tcl_Obj*</b> value. While this is no trouble for structures as small as <b>vec2</b> larger structures may pose a problem. <p>We will address this in the next section.</p> </dd>
</dl>
<p>Packages: <i>critcl::cutil</i></p> <h3>LARGE STRUCTURES</h3>
<dl> 
<dt>[1]</dt> 
<dd>Starting from the end of the previous section.</dd> 
<dt>[2]</dt> 
<dd>Edit the file &quot;<i>example.tcl</i>&quot;.</dd> 
<dt>[3]</dt> 
<dd>Describing each individual change is too complex. The following is easier.</dd> 
<dt>[4]</dt> 
<dd>Save the file, then replace the entire functionality with the following.</dd> 
<dt>[5]</dt> 
<dd>After that use a <b>diff</b> of your choice to compare the files and see the critical changes.</dd>
</dl> <pre>    critcl::ccode {
	typedef struct vec2 {
	    unsigned int rc;
	    double x;
	    double y;
	} vec2;
	typedef vec2* vec2ptr;
	/* -- Core vector structure management -- */
	static vec2ptr Vec2New (double x, double y) {
	    vec2ptr vec = Tcl_Alloc (sizeof (vec2));
	    vec-&gt;rc = 0;
	    vec-&gt;x = x;
	    vec-&gt;y = y;
	    return vec;
	}
	static vec2ptr Vec2Copy (vec2ptr src) {
	    scr-&gt;rc ++;
	    return src;
	}
	static void Vec2Release (vec2ptr vec) {
	    if (vec-&gt;rc &gt; 1) {
		vec-&gt;rc --;
		return;
	    }
	    Tcl_Free ((char*) vec);
	}
	/* -- Vector obj type -- */
	static void Vec2Free     (Tcl_Obj* obj);
	static void Vec2StringOf (Tcl_Obj* obj);
	static void Vec2Dup      (Tcl_Obj* obj, Tcl_Obj* dst);
	static int  Vec2FromAny  (Tcl_Interp* interp, Tcl_Obj* obj);
	Tcl_ObjType vec2_objtype = {
	    &quot;vec2&quot;,
	    Vec2Free,
	    Vec2Dup,
	    Vec2StringOf,
	    Vec2FromAny
	};
	static void Vec2Free (Tcl_Obj* obj) {
	    Vec2Release ((vec2ptr) obj-&gt;internalRep.otherValuePtr);
	}
	static void Vec2Dup (Tcl_Obj* obj, Tcl_Obj* dst) {
	    vec2ptr vec = (vec2ptr) obj-&gt;internalRep.otherValuePtr;
	    dst-&gt;internalRep.otherValuePtr = Vec2Copy (vec);
	    dst-&gt;typePtr                   = &amp;vec2_objtype;
	}
	static void Vec2StringOf (Tcl_Obj* obj) {
	    vec2ptr vec = (vec2ptr) obj-&gt;internalRep.otherValuePtr;
	    /* Serialize vector data to string (list of two doubles) */
	    Tcl_DString      ds;
	    Tcl_DStringInit (&amp;ds);
	    char buf [TCL_DOUBLE_SPACE];
	    Tcl_PrintDouble (0, vec-&gt;x, buf); Tcl_DStringAppendElement (&amp;ds, buf);
	    Tcl_PrintDouble (0, vec-&gt;y, buf); Tcl_DStringAppendElement (&amp;ds, buf);
	    int length = Tcl_DStringLength (ds);
	    /* Set string representation */
	    obj-&gt;length = length;
	    obj-&gt;bytes  = Tcl_Alloc(length+1);
	    memcpy (obj-&gt;bytes, Tcl_DStringValue (ds), length);
	    obj-&gt;bytes[length] = '\0';
	    /*
	    ** : package require critcl::cutil ;# get C utilities
	    ** : critcl::cutil::alloc          ;# Activate allocation utilities
	    ** : (Internally cheaders, include)
	    ** : Then all of the above can be written as STREP_DS (obj, ds);
	    ** : STREP_DS = STRing REP from DString
	    */
	    Tcl_DStringFree (&amp;ds);
	}
	static int Vec2FromAny (Tcl_Interp* interp, Tcl_Obj* obj) {
	    /* Change internal rep of obj to vector structure.
	    ** A Tcl list of 2 doubles is used as intermediary int rep.
	    */
	    int len;
	    if (Tcl_ListObjLength (interp, obj, &amp;len) != TCL_OK) return TCL_ERROR;
	    if (len != 2) {
		Tcl_SetObjResult (interp, Tcl_ObjPrintf (&quot;Expected 2 elements, got %d&quot;, len));
		return TCL_ERROR;
	    }
	    Tcl_Obj* lv[2];
	    if (Tcl_ListObjGetElements (interp, obj, &amp;lv) != TCL_OK) return TCL_ERROR;
	    double x, y;
	    if (Tcl_GetDoubleFromObj (interp, lv[0], &amp;x) != TCL_OK) return TCL_ERROR;
	    if (Tcl_GetDoubleFromObj (interp, lv[1], &amp;y) != TCL_OK) return TCL_ERROR;
	    obj-&gt;internalRep.otherValuePtr = (void*) Vec2New (x, y);
	    obj-&gt;typePtr                   = &amp;vec2_objtype;
	    return TCL_OK;
	}
	/* (un)packing structures from/into Tcl values -- */
	int GetVecFromObj (Tcl_Interp* interp, Tcl_Obj* obj, vec2ptr* vec)
	{
	    if (obj-&gt;typePtr != &amp;vec2_objtype) {
		if (VecFromAny (interp, obj) != TCL_OK) return TCL_ERROR;
	    }
	    *vec = (vec2ptr) obj-&gt;internalRep.otherValuePtr;
	    return TCL_OK;
	}
	Tcl_Obj* NewVecObj (vec2ptr vec) {
	    Tcl_Obj* obj = Tcl_NewObj ();
	    Tcl_InvalidateStringRep (obj);
	    obj-&gt;internalRep.otherValuePtr = Vec2Copy (vec);
	    obj-&gt;typePtr                   = &amp;vec2_objtype;
	    return obj;
	}
    }
    critcl::argtype vec2 {
	if (GetVecFromObj (interp, @@, &amp;@A) != TCL_OK) return TCL_ERROR;
    } vec2ptr vec2ptr
    critcl::resulttype vec2 {
	/* rv: result value of function, interp: current Tcl interpreter */
	Tcl_SetObjResult (interp, NewVecObj (rv));
	return TCL_OK;
    } vec2ptr
    critcl::cproc norm {vec2 vector} double {
	double norm = hypot (vector-&gt;x, vector-&gt;y);
	return norm;
    }
    critcl::cproc add {vec2 a vec2 b} vec2 {
	return Vec2New (a-&gt;x + b-&gt;x, a-&gt;y + b-&gt;y);
    }
</pre> <dl> 
<dt>[6]</dt> 
<dd>The <b>vec2</b> structure is now reference counted.</dd> 
<dt>[7]</dt> 
<dd>The core management functions, i.e. <b>Vec2New</b>, <b>Vec2Copy</b>, and <b>Vec2Release</b> are changed to maintain that reference count. Starting at <b>0</b> on creation, copies increment, and releases decrement. A structure is actually only freed when its reference count falls to <b>0</b> or below.</dd> 
<dt>[8]</dt> 
<dd><b>vec2</b> results are changed to pointers, easily passed back through the stack. The modified translation layer just wraps it into a <b>Tcl_Obj*</b> value.</dd> 
<dt>[9]</dt> 
<dd><i>Attention</i>. Duplicating such a <b>Tcl_Obj*</b> does not duplicate the referenced <b>vec2</b> structure anymore, just adds a reference.</dd> 
<dt>[10]</dt> 
<dd>Regarding <b>diff</b> commands, I know of two graphical diffs for Tcl/Tk, <i>TkDiff</i> [https://tkdiff.sourceforge.io], and <i>Eskil</i> [http://eskil.tcl.tk].</dd>
</dl>
<p>Packages: <i>critcl::cutil</i></p> <h3>EXTERNAL STRUCTURES</h3>
<dl> 
<dt>[1]</dt> 
<dd>Handle structures provided by external libraries using either <b>Structure Types</b> or <b>Large Structures</b> as template.</dd> 
<dt>[2]</dt> 
<dd><i>Attention</i>. The choice is with the developer. <p>This is true even if the external structure is not reference counted by itself.</p> <p>To reference count a structure <b>S</b> without such simply wrap <b>S</b> into a local structure which provides the reference count and has a field for <b>S</b> (pointer or value).</p> </dd> 
<dt>[3]</dt> 
<dd><i>Attention</i> Opaque external types, i.e. pointers to structures with hidden fields, can also be handled by the given templates.</dd>
</dl> <h3>EXTERNAL ENUMERATIONS</h3>
<p>This section demonstrates how to convert from any kind of enumeration provided by an external library to Tcl strings, and the converse.</p>
<dl> 
<dt>[1]</dt> 
<dd>For all that this is a part of how to <b>Use External Libraries</b>, for the demonstratation only the basics are needed.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    package require critcl::emap
    # no header included due to use of literal ints instead of symbolic names
    critcl::emap::def yaml_sequence_style_t {
	any   0
	block 1
	flow  2
    }
    # encode: style to int
    critcl::cproc encode {yaml_sequence_style_t style} int {
	return style;
    }
    # decode: int to style
    critcl::cproc decode {int style} yaml_sequence_style_t {
	return style;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>The map converts between the Tcl level strings listed on the left side to the C values on the right side, and the reverse.</dd> 
<dt>[4]</dt> 
<dd>It automatically generates <b>critcl::argtype</b> and <b>critcl::resulttype</b> definitions.</dd> 
<dt>[5]</dt> 
<dd><i>Attention</i> Like the default values for <b>cproc</b> arguments, and the results for <b>cconst</b> definitions the values on the right side have to be proper C rvalues. They have to match C type <b>int</b>. <p>In other words, it is perfectly ok to use the symbolic names provided by the header file of the external library.</p> <p><i>Attention</i> This however comes at a loss in efficiency. As <i>CriTcl</i> then has no insight into the covered range of ints, gaps, etc. it has to perform a linear search when mapping from C to Tcl. When it knows the exact integer values it can use a table lookup instead.</p> <p><i>Attention</i> It also falls back to a search if a lookup table would contain more than 50 entries.</p> </dd>
</dl>
<p>Packages: <i>critcl::emap</i></p> <h3>EXTERNAL BITSETS/BITMAPS/FLAGS</h3>
<p>This section demonstrates how to convert from any kind of bit-mapped flags provided by an external library to lists of Tcl strings, and the converse.</p>
<dl> 
<dt>[1]</dt> 
<dd>For all that this is a part of how to <b>Use External Libraries</b>, for the demonstratation only the basics are needed.</dd> 
<dt>[2]</dt> 
<dd>Starting from the <b>Basics</b>. Edit the file &quot;<i>example.tcl</i>&quot;. Remove the definition of <b>hello</b>. Replace it with</dd>
</dl> <pre>    # http://man7.org/linux/man-pages/man7/inotify.7.html
    package require critcl::bitmap
    # critcl::cheaders - n/a, header is in system directories
    critcl::include sys/inotify.h
    critcl::bitmap::def tcl_inotify_events {
	accessed       IN_ACCESS
	all            IN_ALL_EVENTS
	attribute      IN_ATTRIB
	closed         IN_CLOSE
	closed-nowrite IN_CLOSE_NOWRITE
	closed-write   IN_CLOSE_WRITE
	created        IN_CREATE
	deleted        IN_DELETE
	deleted-self   IN_DELETE_SELF
	dir-only       IN_ONLYDIR
	dont-follow    IN_DONT_FOLLOW
	modified       IN_MODIFY
	move           IN_MOVE
	moved-from     IN_MOVED_FROM
	moved-self     IN_MOVE_SELF
	moved-to       IN_MOVED_TO
	oneshot        IN_ONESHOT
	open           IN_OPEN
	overflow       IN_Q_OVERFLOW
	unmount        IN_UNMOUNT
    } {
	all closed move oneshot
    }
    # encode: flag set to int
    critcl::cproc encode {tcl_inotify_events e} int {
	return e;
    }
    # decode: int to flag set
    critcl::cproc decode {int e} tcl_inotify_events {
	return e;
    }
</pre> <dl> 
<dt>and</dt> 
 
<dt>[3]</dt> 
<dd>The map converts between lists of the Tcl level strings listed on the left side to the bit-union of the C values on the right side, and the reverse. <p>It is noted that the four strings <b>all</b>, <b>closed</b>, <b>move</b>, and <b>oneshot</b> cannot be converted from C flags to list of strings, only from list to bits.</p> </dd> 
<dt>[4]</dt> 
<dd>It automatically generates <b>critcl::argtype</b> and <b>critcl::resulttype</b> definitions.</dd> 
<dt>[5]</dt> 
<dd><i>Attention</i> Like the default values for <b>cproc</b> arguments, and the results for <b>cconst</b> definitions the values on the right side have to be proper C rvalues. They have to match C type <b>int</b>. <p>In other words, it is perfectly ok to use the symbolic names provided by the header file of the external library. As shown.</p> </dd>
</dl>
<p>Packages: <i>critcl::bitmap</i></p> <h3>NON-STANDARD HEADER/LIBRARY LOCATIONS</h3>
<dl> 
<dt>[1]</dt> 
<dd>See and reread the <b>basic wrapper package</b> for the introduction of the commands referenced below.</dd> 
<dt>[2]</dt> 
<dd><i>Attention</i> Relative paths will be resolved relative to the location of the &quot;<i>.tcl</i>&quot; file containing the <i>CriTcl</i> commands.</dd> 
<dt>[3]</dt> 
<dd>Use the command <b>critcl::cheaders</b> to tell <i>CriTcl</i> about non-standard locations for header files. <p>Multiple arguments are allowed, and multiple calls as well. The information accumulates.</p> <p>Arguments of the form &quot;<i>-Idirectory</i>&quot; register the directory directly.</p> <p>For arguments of the form &quot;<i>path</i>&quot; the directory holding the path is registered. In other words, it is assumed to be the full path of a header <i>file</i>, and not a directory.</p>  </dd>
</dl> <pre>    critcl::cheaders -I/usr/local/include
    critcl::cheaders local/types.h
    critcl::cheaders other-support/*.h
</pre> <dl> 
<dt>[4]</dt> 
<dd>Use the command <b>critcl::include</b> to actually use a specific header file.</dd> 
<dt>[5]</dt> 
<dd>Use the command <b>critcl::clibraries</b> to tell <i>CriTcl</i> about non-standard locations for shared libaries, and about shared libaries to link to <p>Multiple arguments are allowed, and multiple calls as well. The information accumulates.</p> <p>Arguments of the form &quot;<i>-Ldirectory</i>&quot; register a directory.</p> <p>Arguments of the form &quot;<i>-lname</i>&quot; register a shared libary to link to by name. The library will be looked for in both standard and registered directories.</p> <p>Arguments of the form &quot;<i>-path</i>&quot; register a shared libary to link to by full path.</p>  </dd>
</dl> <pre>    critcl::clibraries -L/usr/lib/x86_64-linux-gnu
    critcl::clibraries -lzstd
    critcl::clibraries /usr/lib/x86_64-linux-gnu/libzstd.so
</pre> <dl> 
<dt>[6]</dt> 
<dd>On Mac OS X use the command <b>critcl::framework</b> to name the frameworks to use in the package. <p><i>Attention</i> Using the command on other platforms is ok, and will be ignored.</p> </dd> 
<dt>[7]</dt> 
<dd>Not answered in the above is how to find the necessary paths if they are not fixed across machines or platforms. <p>We will come back to this.</p> </dd>
</dl> <h3>NON-STANDARD COMPILE/LINK CONFIGURATION</h3>
<dl> 
<dt>[1]</dt> 
<dd>See and reread the <b>basic wrapper package</b> for the introduction of the commands referenced below.</dd> 
<dt>[2]</dt> 
<dd>Use the command <b>critcl::cflags</b> to provide additional, non-standard flags to the compiler.  </dd>
</dl> <pre>    critcl::cflags -DBYTE_ORDER=bigendian
</pre> <dl> 
<dt>[3]</dt> 
<dd>Use the command <b>critcl::ldflags</b> to provide additional, non-standard flags to the linker.  </dd>
</dl> <pre>    critcl::ldflags -
</pre> <dl> 
<dt>[4]</dt> 
<dd>Not answered in the above is how to determine such flags if they are not fixed across machines or platforms. <p>This is addressed by the next section.</p> </dd>
</dl> <h3>QUERYING THE COMPILATION ENVIRONMENT</h3>
<dl> 
<dt>[1]</dt> 
<dd>Use the command <b>critcl::check</b> to immediately check if a piece of C code can compiled successfully as a means of querying the compiler configuration itself.  </dd>
</dl> <pre>    if {[critcl::check {
        #include &lt;FOO.h&gt;
    }]} {
        Do stuff with FOO.h present.
    } else {
        Do stuff without FOO.h
    }
</pre> <p>All header and library paths which were registered with <i>CriTcl</i> before using <b>critcl::check</b> take part in the attempted compilation.</p>
<p>Use the package <b>critcl::util</b> and various convenience commands it provides.</p>
<dl> 
<dt>[2]</dt> 
<dd>Use the full <i>Power of Tcl (tm)</i> itself.</dd>
</dl> <h3>SHARED C CODE</h3>
<dl> 
<dt>[1]</dt> 
<dd>See and reread the <b>basic wrapper package</b> for the introduction of the commands referenced below.</dd> 
<dt>[2]</dt> 
<dd>Use the command <b>critcl::ccode</b> to write C code residing outside of <b>cproc</b> bodies.</dd> 
<dt>[3]</dt> 
<dd>Or, alternatively, place the C code into one or more &quot;<i>.c</i>&quot; files and use the command <b>critcl::csources</b> to register them with <i>CriTcl</i> for compilation.</dd> 
<dt>[4]</dt> 
<dd>This topic is also treated in section <b>Separating Local C Sources</b>.</dd>
</dl> <h2>VARIOUS</h2> <h3>AUTHOR, LICENSE, DESCRIPTION, KEYWORDS</h3>
<dl> 
<dt>[1]</dt> 
<dd>See and reread the <b>basic package</b> for the introduction of the commands referenced below.</dd> 
<dt>[2]</dt> 
<dd>Use the command <b>critcl::license</b> to set the package license. <p>Use the same command to set the package author.</p> <p>Both arguments are free form text.</p> </dd> 
<dt>[3]</dt> 
<dd>Use the command <b>critcl::summary</b> to set a short package description.</dd> 
<dt>[4]</dt> 
<dd>Use the command <b>critcl::description</b> to set a longer package description. <p>The arguments of both commands are free form text.</p> </dd> 
<dt>[5]</dt> 
<dd>Use the command <b>critcl::subject</b> to set one or more keywords. <p><i>Attention</i> Contrary to the other commands the arguments accumulate.</p> </dd> 
<dt>[6]</dt> 
<dd>All the commands are optional.</dd> 
<dt>[7]</dt> 
<dd>Their information is not placed into the generated C code.</dd> 
<dt>[8]</dt> 
<dd>In <i>package mode</i> the information is placed into the file &quot;<i>teapot.txt</i>&quot; of the generated package.</dd> 
<dt>[9]</dt> 
<dd>This file serves as integration point for <i>Teapot</i>, the package system of <i>ActiveTcl</i>.</dd>
</dl> <h3>GET CRITCL APPLICATION HELP</h3>
<dl> 
<dt>[1]</dt> 
<dd>Invoke the command</dd>
</dl> <pre>    critcl -help
</pre> <dl> 
<dt>in</dt> 

</dl> <h3>SUPPORTED TARGETS &amp; CONFIGURATIONS</h3>
<dl> 
<dt>[1]</dt> 
<dd>Invoke the application as</dd>
</dl> <pre>    critcl -show
</pre> <dl> 
<dt>in</dt> 
 
<dt>[2]</dt> 
<dd>Invoke the application as</dd>
</dl> <pre>    critcl -show -target NAME
</pre> <dl> 
<dt>in</dt> 
 
<dt>[3]</dt> 
<dd>Invoke the application as</dd>
</dl> <pre>    critcl -targets
</pre> <dl> 
<dt>in</dt> 

</dl> <h3>BUILDING A PACKAGE</h3>
<dl> 
<dt>[1]</dt> 
<dd>Start at section <b>Basics</b>.</dd>
</dl> <h3>BUILDING A PACKAGE FOR DEBUGGING</h3>
<dl> 
<dt>[1]</dt> 
<dd>Start at section <b>Basics</b>.</dd>
</dl> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>
