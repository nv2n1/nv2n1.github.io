---
title: "Imager::Expr(3)"
name: "imager-expr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-expr/"
description: "Imager::Expr – implements expression parsing and compilation for the expression evaluation engine used by Imager::transform2()"
---

<p>Imager::Expr – implements expression parsing and compilation for the expression evaluation engine used by Imager::transform2()</p> <h2>SYNOPSIS</h2>
<pre><code>my $code = Imager::Expr-&gt;new({rpnexpr=&gt;$someexpr})
or die "Cannot compile $someexpr: ",Imager::Expr::error();</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally by the <b>Imager::transform2()</b> function. You shouldn't have much need to use it directly, but you may want to extend it.</p>
<p>To create a new Imager::Expr object, call:</p>

<pre> my %options;
 my $expr = Imager::Expr-&gt;new(\%options)
   or die Imager::Expr::error();
</pre>
<p>You will need to set an expression value and you may set any of the following:</p>
<ul> <li>constants <p>A hashref defining extra constants for expression parsing. The names of the constants must be valid identifiers (/[^\W\d]\w*/) and the values must be valid numeric constants (that Perl recognizes in scalars).</p> <p>Imager::Expr may define it's own constants (currently just pi.)</p> </li> <li>variables <p>A reference to an array of variable names. These are allocated numeric registers starting from register zero.</p> </li>
</ul>
<p>By default you can define a &quot;rpnexpr&quot; key (which emulates RPN) or &quot;expr&quot; (an infix expression). It's also possible to write other expression parsers that will use other keys. Only one expression key should be defined.</p> <h3>Instance methods</h3>
<p>The <b>Imager::Expr::error()</b> method is used to retrieve the error if the expression object cannot be created.</p> <h3>Methods</h3>
<p>Imager::Expr provides only a few simple methods meant for external use:</p>
<dl> 
<dt>Imager::Expr-&gt;type_registered($keyword)</dt> 
<dd>Returns true if the given expression type is available. The parameter is the key supplied to the <b>new()</b> method.  <pre>  if (Imager::Expr-&gt;type_registered('expr')) {
    # use infix expressions
  }
    </pre> </dd> 
<dt>$expr-&gt;<b>code()</b></dt> 
<dd>Returns the compiled code.</dd> 
<dt>$expr-&gt;<b>nregs()</b></dt> 
<dd>Returns a reference to the array of numeric registers.</dd> 
<dt>$expr-&gt;<b>cregs()</b></dt> 
<dd>Returns a reference to the array of color registers.</dd> 
<dt>$expr-&gt;<b>dumpops()</b></dt> 
<dd>Returns a string with the generated VM &quot;machine code&quot;.</dd> 
<dt>$expr-&gt;<b>dumpcode()</b></dt> 
<dd>Returns a string with the disassembled VM &quot;machine code&quot;.</dd>
</dl> <h3>Creating a new parser</h3>
<p>I'll write this one day.</p>
<p>Methods used by parsers:</p>
<dl> 
<dt>compile</dt> 
<dd>This is the main method you'll need to implement in a parser. See the existing parsers for a guide. <p>It's supplied the following parameters:</p> </dd>
</dl> <ul> <li>$expr - the expression to be parsed</li> <li>$options - the options hash supplied to transform2.</li>
</ul> <p>Return an array ref of array refs containing opcodes and operands.</p> <dl> 
<dt>@vars = $self-&gt;<b>_variables()</b></dt> 
<dd>A list (not a reference) of the input variables. This should be used to allocate as many registers as there are variable as input registers.</dd> 
<dt>$self-&gt;error($message)</dt> 
<dd>Set the return value of <b>Imager::Expr::error()</b></dd> 
<dt>@ops = $self-&gt;stack_to_reg(@stack_ops)</dt> 
<dd>Converts marginally parsed RPN to register code.</dd> 
<dt><b>assemble()</b></dt> 
<dd>Called to convert op codes into byte code.</dd> 
<dt><b>numre()</b></dt> 
<dd>Returns a regular expression that matches floating point numbers.</dd> 
<dt><b>optimize()</b></dt> 
<dd>Optimizes the assembly code, including attempting common subexpression elimination and strength reducing division by a constant into multiplication by a constant.</dd> 
<dt><b>register_type()</b></dt> 
<dd>Called by a new expression parser implementation to register itself, call as:  <pre>  YourClassName-&gt;register_type('type code');
    </pre> <p>where type code is the parameter that will accept the expression.</p> </dd>
</dl> <h3>Future compatibility</h3>
<p>Try to avoid doing your own optimization beyond literal folding - if we add some sort of jump, the existing optimizer will need to be rewritten, and any optimization you perform may well be broken too (well, your code generation will probably be broken anyway &lt;sigh&gt;).</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p>
