---

title: "cccheck(1)"
name: "cccheck"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cccheck/"
description: "cccheck – Perform static code contracts verification for CLR assemblies."
---

<p>cccheck – Perform static code contracts verification for CLR assemblies.</p> <h2>SYNOPSIS</h2>
<pre><code>cccheck --assembly=&lt;assembly&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Perform static code contracts verification to find bugs and inconsistencies between code and specification. This includes non-null, integer analyses.</p>
<p>The assembly must have been built with the symbol CONTRACTS_FULL defined, otherwise the calls to the contract methods will have been removed by the compiler.</p>
<p>Currently only Contract.Assume() and Contract.Assert() methods are supported. Only non-null analysis is supported, the consecutive analyses are in development. An error message will be shown if cccheck is unable to process all or some of the methods of specified assembly.</p> <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt><i>--assembly &lt;assembly-name&gt;</i></dt> 
<dd>The assembly to perform static verification.</dd> 
<dt><i>--debug</i></dt> 
<dd>Shows debug information about process of proving the assertions. It shows four layers of abstraction, raw layer, stack layer, heap layer, and substituted expression level.</dd> 
<dt><i>--method=&lt;method-name-substring&gt;</i></dt> 
<dd>String for finding method. It filters all methods in assembly where method name has this parameter as a substring.</dd> 
<dt><i>--help</i></dt> 
<dd>Show help for cccheck, listing configuration options.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Suppose you have a method:</dt> 
<dd>void Method() { <br/> object x = null; <br/> int y = 1; <br/> if (y % 2 == 1) <br/> x = new object(); <br/> else <br/> x = new string(); <p> <br/> Contract.Assert(x != null); }</p> <p>After the verification the tool will have results in following format: &quot;Assertion at : [Subroutine: &lt;id&gt; Block &lt;blockId&gt; PC &lt;id&gt;] : <br/> is (true|false|unproven|unreachable)&quot;. (PC is a program counter)</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Alexander Chebaturkin</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Alexander Chebaturkin. Released under MIT license.</p> <h2>WEB SITE</h2>
<p>Visit http://www.mono-project.com for details</p>
