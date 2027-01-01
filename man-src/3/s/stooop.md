---
title: "stooop(3)"
name: "stooop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stooop/"
description: "stooop – Object oriented extension."
---

<p>stooop – Object oriented extension.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require stooop ?4.4.2?</p><p>::stooop::class name body</p><p>::stooop::new class ?arg arg ...?</p><p>::stooop::delete object ?object ...?</p><p>::stooop::virtual proc name {this ?arg arg ...?} ?body?</p><p>::stooop::classof object</p><p>::stooop::new object</p><p>::stooop::printObjects ?pattern?</p><p>::stooop::record</p><p>::stooop::report ?pattern?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to extend Tcl in an object oriented manner, using a familiar C++ like syntax and behaviour. Stooop only introduces a few new commands: <b>class</b>, <b>new</b>, <b>delete</b>, <b>virtual</b> and <b>classof</b>. Along with a few coding conventions, that is basically all you need to know to use stooop. Stooop is meant to be as simple to use as possible.</p>
<p>This manual is very succinct and is to be used as a quick reminder for the programmer, who should have read the thorough <i>stooop_man.html</i> HTML documentation at this point.</p>
<dl> 
<dt><b>::stooop::class</b> <i>name body</i></dt> 
<dd>This command creates a class. The body, similar in contents to a Tcl namespace (which a class actually also is), contains member procedure definitions. Member procedures can also be defined outside the class body, by prefixing their name with <b>class::</b>, as you would proceed with namespace procedures.</dd>
</dl> <dl> 
<dt><b>proc</b> <i>class</i> {<b>this</b> ?<i>arg arg ...</i>?} ?<i>base</i> {?<i>arg arg ...</i>?} ...? <i>body</i></dt> 
<dd>This is the constructor procedure for the class. It is invoked following a <b>new</b> invocation on the class. It must have the same name as the class and a first argument named <b>this</b>. Any number of base classes specifications, including arguments to be passed to their constructor, are allowed before the actual body of the procedure.</dd> 
<dt><b>proc</b> ~<i>class</i> {<b>this</b>} <i>body</i></dt> 
<dd>This is the destructor procedure for the class. It is invoked following a <b>delete</b> invocation. Its name must be the concatenation of a single <b>~</b> character followed by the class name (as in C++). It must have a single argument named <b>this</b>.</dd> 
<dt><b>proc</b> <i>name</i> {<b>this</b> ?<i>arg arg ...</i>?} <i>body</i></dt> 
<dd>This is a member procedure of the class, as its first argument is named <b>this</b>. It allows a simple access of member data for the object referenced by <b>this</b> inside the procedure. For example:</dd>
</dl> <pre>   set ($this,data) 0
</pre> <dl> 
<dt><b>proc</b> <i>name</i> {?<i>arg arg ...</i>?} <i>body</i></dt> 
<dd>This is a static (as in C++) member procedure of the class, as its first argument is not named <b>this</b>. Static (global) class data can be accessed as in:</dd>
</dl> <pre>   set (data) 0
</pre> <dl> 
<dt><b>proc</b> <i>class</i> {<b>this copy</b>} <i>body</i></dt> 
<dd>This is the optional copy procedure for the class. It must have the same name as the class and exactly 2 arguments named <b>this</b> and <b>copy</b>. It is invoked following a <b>new</b> invocation on an existing object of the class.</dd>
</dl> <dl> 
<dt><b>::stooop::new</b> <i>class</i> ?<i>arg arg ...</i>?</dt> 
<dd>This command is used to create an object. The first argument is the class name and is followed by the arguments needed by the corresponding class constructor. A unique identifier for the object just created is returned.</dd> 
<dt><b>::stooop::delete</b> <i>object</i> ?<i>object ...</i>?</dt> 
<dd>This command is used to delete one or several objects. It takes one or more object identifiers as argument(s).</dd> 
<dt><b>::stooop::virtual</b> <b>proc</b> <i>name</i> {<b>this</b> ?<i>arg arg ...</i>?} ?<i>body</i>?</dt> 
<dd>The <b>virtual</b> specifier may be used on member procedures to achieve dynamic binding. A procedure in a base class can then be redefined (overloaded) in the derived class(es). If the base class procedure is invoked on an object, it is actually the derived class procedure which is invoked, if it exists. If the base class procedure has no body, then it is considered to be a pure virtual and the derived class procedure is always invoked.</dd> 
<dt><b>::stooop::classof</b> <i>object</i></dt> 
<dd>This command returns the class of the existing object passed as single parameter.</dd> 
<dt><b>::stooop::new</b> <i>object</i></dt> 
<dd>This command is used to create an object by copying an existing object. The copy constructor of the corresponding class is invoked if it exists, otherwise a simple copy of the copied object data members is performed.</dd>
</dl> <h2>DEBUGGING</h2>
<dl> 
<dt>Environment variables</dt> 

</dl> <dl> 
<dt><b>STOOOPCHECKDATA</b></dt> 
<dd>Setting this variable to any true value will cause stooop to check for invalid member or class data access.</dd> 
<dt><b>STOOOPCHECKPROCEDURES</b></dt> 
<dd>Setting this variable to any true value will cause stooop to check for invalid member procedure arguments and pure interface classes instanciation.</dd> 
<dt><b>STOOOPCHECKALL</b></dt> 
<dd>Setting this variable to any true value will cause stooop to activate both procedure and data member checking.</dd> 
<dt><b>STOOOPCHECKOBJECTS</b></dt> 
<dd>Setting this variable to any true value will cause stooop to activate object checking. The following stooop namespace procedures then become available for debugging: <b>printObjects</b>, <b>record</b> and <b>report</b>.</dd> 
<dt><b>STOOOPTRACEPROCEDURES</b></dt> 
<dd>Setting this environment variable to either <b>stdout</b>, <b>stderr</b> or a file name, activates procedure tracing. The stooop library will then output to the specified channel 1 line of informational text for each member procedure invocation.</dd> 
<dt><b>STOOOPTRACEPROCEDURESFORMAT</b></dt> 
<dd>Defines the trace procedures output format. Defaults to <b>&quot;class: %C, procedure: %p, object: %O, arguments: %a&quot;</b>.</dd> 
<dt><b>STOOOPTRACEDATA</b></dt> 
<dd>Setting this environment variable to either <b>stdout</b>, <b>stderr</b> or a file name, activates data tracing. The stooop library will then output to the specified channel 1 line of informational text for each member data access.</dd> 
<dt><b>STOOOPTRACEDATAFORMAT</b></dt> 
<dd>Defines the trace data output format. Defaults to <b>&quot;class: %C, procedure: %p, array: %A, object: %O, member: %m, operation: %o, value: %v&quot;</b>.</dd> 
<dt><b>STOOOPTRACEDATAOPERATIONS</b></dt> 
<dd>When tracing data output, by default, all read, write and unsetting accesses are reported, but the user can set this variable to any combination of the letters <b>r</b>, <b>w</b>, and <b>u</b> for more specific tracing (please refer to the <b>trace</b> Tcl manual page for more information).</dd> 
<dt><b>STOOOPTRACEALL</b></dt> 
<dd>Setting this environment variable to either <b>stdout</b>, <b>stderr</b> or a file name, enables both procedure and data tracing.</dd>
</dl> <dl> 
<dt><b>::stooop::printObjects</b> ?<i>pattern</i>?</dt> 
<dd>Prints an ordered list of existing objects, in creation order, oldest first. Each output line contains the class name, object identifier and the procedure within which the creation occurred. The optional pattern argument (as in the Tcl <b>string match</b> command) can be used to limit the output to matching class names.</dd> 
<dt><b>::stooop::record</b></dt> 
<dd>When invoked, a snapshot of all existing stooop objects is taken. Reporting can then be used at a later time to see which objects were created or deleted in the interval.</dd> 
<dt><b>::stooop::report</b> ?<i>pattern</i>?</dt> 
<dd>Prints the created and deleted objects since the <b>::stooop::record</b> procedure was invoked last. If present, the pattern argument limits the output to matching class names.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Please see the full HTML documentation in <i>stooop_man.html</i>.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>stooop</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>C++, class, object, object oriented</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
