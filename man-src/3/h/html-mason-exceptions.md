---
title: "HTML::Mason::Exceptions(3)"
name: "html-mason-exceptions"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-exceptions/"
description: "HTML::Mason::Exceptions – Exception objects thrown by Mason"
---

<p>HTML::Mason::Exceptions – Exception objects thrown by Mason</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::Mason::Exceptions ( abbr =&gt; [ qw(system_error) ] );
  open FH, 'foo' or system_error "cannot open foo: $!";</code></pre><h2>DESCRIPTION</h2>
<p>This module creates the hierarchy of exception objects used by Mason, and provides some extra methods for them beyond those provided by &quot;Exception::Class&quot;</p> <h2>IMPORT</h2>
<p>When this module is imported, it is possible to specify a list of abbreviated function names that you want to use to throw exceptions. In the SYNOPSIS example, we use the &quot;system_error&quot; function to throw a &quot;HTML::Mason::Exception::System&quot; exception.</p>
<p>These abbreviated functions do not allow you to set additional fields in the exception, only the message.</p> <h2>EXCEPTIONS</h2>
<dl> 
<dt>HTML::Mason::Exception</dt> 
<dd>This is the parent class for all exceptions thrown by Mason. Mason sometimes throws exceptions in this class when we could not find a better category for the message. <p>Abbreviated as &quot;error&quot;</p> </dd> 
<dt>HTML::Mason::Exception::Abort</dt> 
<dd>The &quot;$m-&gt;abort&quot; method was called. <p>Exceptions in this class contain the field &quot;aborted_value&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::Decline</dt> 
<dd>The &quot;$m-&gt;decline&quot; method was called. <p>Exceptions in this class contain the field &quot;declined_value&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::Compilation</dt> 
<dd>An exception occurred when attempting to &quot;eval&quot; an existing object file. <p>Exceptions in this class have the field &quot;filename&quot;, which indicates what file contained the code that caused the error.</p> <p>Abbreviated as &quot;compilation_error&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::Compiler</dt> 
<dd>The compiler threw an exception because it received incorrect input. For example, this would be thrown if the lexer told the compiler to initialize compilation while it was in the middle of compiling another component. <p>Abbreviated as &quot;compiler_error&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::Compilation::IncompatibleCompiler</dt> 
<dd>A component was compiled by a compiler or lexer with incompatible options. This is used to tell Mason to recompile a component. <p>Abbreviated as &quot;wrong_compiler_error&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::Params</dt> 
<dd>Invalid parameters were passed to a method or function. <p>Abbreviated as &quot;param_error&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::Syntax</dt> 
<dd>This exception indicates that a component contained invalid syntax. <p>Exceptions in this class have the fields &quot;source_line&quot;, which is the actual source where the error was found, &quot;comp_name&quot;, and &quot;line_number&quot;.</p> <p>Abbreviated as &quot;syntax_error&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::System</dt> 
<dd>A system call of some sort, such as a file open, failed. <p>Abbreviated as &quot;system_error&quot;.</p> </dd> 
<dt>HTML::Mason::Exception::TopLevelNotFound</dt> 
<dd>The requested top level component could not be found. <p>Abbreviated as &quot;top_level_not_found_error&quot;.</p> </dd> 
<dt>HTML::Mason::VirtualMethod</dt> 
<dd>Some piece of code attempted to call a virtual method which was not overridden. <p>Abbreviated as &quot;virtual_error&quot;</p> </dd>
</dl> <h2>FIELDS</h2>
<p>Some of the exceptions mentioned above have additional fields, which are available via accessors. For example, to get the line number of an &quot;HTML::Mason::Exception::Syntax&quot; exception, you call the &quot;line_number&quot; method on the exception object.</p> <h2>EXCEPTION METHODS</h2>
<p>All of the Mason exceptions implement the following methods:</p>
<dl> 
<dt>as_brief</dt> 
<dd>This simply returns the exception message, without any trace information.</dd> 
<dt>as_line</dt> 
<dd>This returns the exception message and its trace information, all on a single line with tabs between the message and each frame of the stack trace.</dd> 
<dt>as_text</dt> 
<dd>This returns the exception message and stack information, with each frame on a separate line.</dd> 
<dt>as_html</dt> 
<dd>This returns the exception message and stack as an HTML page.</dd>
</dl>
<p>Each of these methods corresponds to a valid error_format parameter for the Request object such as &quot;text&quot; or &quot;html&quot;.</p>
<p>You can create your own method in the &quot;HTML::Mason::Exception&quot; namespace, such as &quot;as_you_wish&quot;, in which case you could set this parameter to &quot;you_wish&quot;. This method will receive a single argument, the exception object, and is expected to return some sort of string containing the formatted error message.</p> <h2>EXCEPTION CLASS CHECKING</h2>
<p>This module also exports the &quot;isa_mason_exception&quot; function. This function takes the exception object and an optional string parameter indicating what subclass to check for.</p>
<p>So it can be called either as:</p>

<pre>  if ( isa_mason_exception($@) ) { ... }
</pre>
<p>or</p>

<pre>  if ( isa_mason_exception($@, 'Syntax') ) { ... }
</pre>
<p>Note that when specifying a subclass you should not include the leading &quot;HTML::Mason::Exception::&quot; portion of the class name.</p>
