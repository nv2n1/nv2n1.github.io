---
title: "Safe(3)"
name: "safe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-safe/"
description: "Safe – Compile and execute code in restricted compartments"
---

<p>Safe – Compile and execute code in restricted compartments</p> <h2>SYNOPSIS</h2>
<pre><code>  use Safe;
  $compartment = new Safe;
  $compartment-&gt;permit(qw(time sort :browse));
  $result = $compartment-&gt;reval($unsafe_code);</code></pre><h2>DESCRIPTION</h2>
<p>The Safe extension module allows the creation of compartments in which perl code can be evaluated. Each compartment has</p>
<dl> 
<dt>a new namespace</dt> 
<dd>The &quot;root&quot; of the namespace (i.e. &quot;main::&quot;) is changed to a different package and code evaluated in the compartment cannot refer to variables outside this namespace, even with run-time glob lookups and other tricks. <p>Code which is compiled outside the compartment can choose to place variables into (or <i>share</i> variables with) the compartment's namespace and only that data will be visible to code evaluated in the compartment.</p> <p>By default, the only variables shared with compartments are the &quot;underscore&quot; variables $_ and @_ (and, technically, the less frequently used %_, the _ filehandle and so on). This is because otherwise perl operators which default to $_ will not work and neither will the assignment of arguments to @_ on subroutine entry.</p> </dd> 
<dt>an operator mask</dt> 
<dd>Each compartment has an associated &quot;operator mask&quot;. Recall that perl code is compiled into an internal format before execution. Evaluating perl code (e.g. via &quot;eval&quot; or &quot;do 'file'&quot;) causes the code to be compiled into an internal format and then, provided there was no error in the compilation, executed. Code evaluated in a compartment compiles subject to the compartment's operator mask. Attempting to evaluate code in a compartment which contains a masked operator will cause the compilation to fail with an error. The code will not be executed. <p>The default operator mask for a newly created compartment is the ':default' optag.</p> <p>It is important that you read the Opcode module documentation for more information, especially for detailed definitions of opnames, optags and opsets.</p> <p>Since it is only at the compilation stage that the operator mask applies, controlled access to potentially unsafe operations can be achieved by having a handle to a wrapper subroutine (written outside the compartment) placed into the compartment. For example,</p>  <pre>    $cpt = new Safe;
    sub wrapper {
      # vet arguments and perform potentially unsafe operations
    }
    $cpt-&gt;share('&amp;wrapper');
    </pre> </dd>
</dl> <h2>WARNING</h2>
<p>The Safe module does not implement an effective sandbox for evaluating untrusted code with the perl interpreter.</p>
<p>Bugs in the perl interpreter that could be abused to bypass Safe restrictions are not treated as vulnerabilities. See perlsecpolicy for additional information.</p>
<p>The authors make <b>no warranty</b>, implied or otherwise, about the suitability of this software for safety or security purposes.</p>
<p>The authors shall not in any case be liable for special, incidental, consequential, indirect or other similar damages arising from the use of this software.</p>
<p>Your mileage will vary. If in any doubt <b>do not use it</b>.</p> <h2>METHODS</h2>
<p>To create a new compartment, use</p>

<pre>    $cpt = new Safe;
</pre>
<p>Optional argument is (NAMESPACE), where NAMESPACE is the root namespace to use for the compartment (defaults to &quot;Safe::Root0&quot;, incremented for each new compartment).</p>
<p>Note that version 1.00 of the Safe module supported a second optional parameter, MASK. That functionality has been withdrawn pending deeper consideration. Use the permit and deny methods described below.</p>
<p>The following methods can then be used on the compartment object returned by the above constructor. The object argument is implicit in each case.</p> <h3>permit (OP, ...)</h3>
<p>Permit the listed operators to be used when compiling code in the compartment (in <i>addition</i> to any operators already permitted).</p>
<p>You can list opcodes by names, or use a tag name; see &quot;Predefined Opcode Tags&quot; in Opcode.</p> <h3>permit_only (OP, ...)</h3>
<p>Permit <i>only</i> the listed operators to be used when compiling code in the compartment (<i>no</i> other operators are permitted).</p> <h3>deny (OP, ...)</h3>
<p>Deny the listed operators from being used when compiling code in the compartment (other operators may still be permitted).</p> <h3>deny_only (OP, ...)</h3>
<p>Deny <i>only</i> the listed operators from being used when compiling code in the compartment (<i>all</i> other operators will be permitted, so you probably don't want to use this method).</p> <h3>trap (OP, ...), untrap (OP, ...)</h3>
<p>The trap and untrap methods are synonyms for deny and permit respectfully.</p> <h3>share (NAME, ...)</h3>
<p>This shares the variable(s) in the argument list with the compartment. This is almost identical to exporting variables using the Exporter module.</p>
<p>Each NAME must be the <b>name</b> of a non-lexical variable, typically with the leading type identifier included. A bareword is treated as a function name.</p>
<p>Examples of legal names are '$foo' for a scalar, '@foo' for an array, '%foo' for a hash, '&amp;foo' or 'foo' for a subroutine and '*foo' for a glob (i.e. all symbol table entries associated with &quot;foo&quot;, including scalar, array, hash, sub and filehandle).</p>
<p>Each NAME is assumed to be in the calling package. See share_from for an alternative method (which &quot;share&quot; uses).</p> <h3>share_from (PACKAGE, ARRAYREF)</h3>
<p>This method is similar to <b>share()</b> but allows you to explicitly name the package that symbols should be shared from. The symbol names (including type characters) are supplied as an array reference.</p>

<pre>    $safe-&gt;share_from('main', [ '$foo', '%bar', 'func' ]);
</pre>
<p>Names can include package names, which are relative to the specified PACKAGE. So these two calls have the same effect:</p>

<pre>    $safe-&gt;share_from('Scalar::Util', [ 'reftype' ]);
    $safe-&gt;share_from('main', [ 'Scalar::Util::reftype' ]);
</pre> <h3>varglob (VARNAME)</h3>
<p>This returns a glob reference for the symbol table entry of VARNAME in the package of the compartment. VARNAME must be the <b>name</b> of a variable without any leading type marker. For example:</p>

<pre>    ${$cpt-&gt;varglob('foo')} = &quot;Hello world&quot;;
</pre>
<p>has the same effect as:</p>

<pre>    $cpt = new Safe 'Root';
    $Root::foo = &quot;Hello world&quot;;
</pre>
<p>but avoids the need to know $cpt's package name.</p> <h3>reval (STRING, STRICT)</h3>
<p>This evaluates STRING as perl code inside the compartment.</p>
<p>The code can only see the compartment's namespace (as returned by the <b>root</b> method). The compartment's root package appears to be the &quot;main::&quot; package to the code inside the compartment.</p>
<p>Any attempt by the code in STRING to use an operator which is not permitted by the compartment will cause an error (at run-time of the main program but at compile-time for the code in STRING). The error is of the form &quot;'%s' trapped by operation mask...&quot;.</p>
<p>If an operation is trapped in this way, then the code in STRING will not be executed. If such a trapped operation occurs or any other compile-time or return error, then $@ is set to the error message, just as with an <b>eval()</b>.</p>
<p>If there is no error, then the method returns the value of the last expression evaluated, or a return statement may be used, just as with subroutines and <b>eval()</b>. The context (list or scalar) is determined by the caller as usual.</p>
<p>If the return value of <b>reval()</b> is (or contains) any code reference, those code references are wrapped to be themselves executed always in the compartment. See &quot;wrap_code_refs_within&quot;.</p>
<p>The formerly undocumented STRICT argument sets strictness: if true 'use strict;' is used, otherwise it uses 'no strict;'. <b>Note</b>: if STRICT is omitted 'no strict;' is the default.</p>
<p>Some points to note:</p>
<p>If the entereval op is permitted then the code can use eval &quot;...&quot; to 'hide' code which might use denied ops. This is not a major problem since when the code tries to execute the eval it will fail because the opmask is still in effect. However this technique would allow clever, and possibly harmful, code to 'probe' the boundaries of what is possible.</p>
<p>Any string eval which is executed by code executing in a compartment, or by code called from code executing in a compartment, will be eval'd in the namespace of the compartment. This is potentially a serious problem.</p>
<p>Consider a function <b>foo()</b> in package pkg compiled outside a compartment but shared with it. Assume the compartment has a root package called 'Root'. If <b>foo()</b> contains an eval statement like eval '$foo = 1' then, normally, $pkg::foo will be set to 1. If <b>foo()</b> is called from the compartment (by whatever means) then instead of setting $pkg::foo, the eval will actually set $Root::pkg::foo.</p>
<p>This can easily be demonstrated by using a module, such as the Socket module, which uses eval &quot;...&quot; as part of an AUTOLOAD function. You can 'use' the module outside the compartment and share an (autoloaded) function with the compartment. If an autoload is triggered by code in the compartment, or by any code anywhere that is called by any means from the compartment, then the eval in the Socket module's AUTOLOAD function happens in the namespace of the compartment. Any variables created or used by the eval'd code are now under the control of the code in the compartment.</p>
<p>A similar effect applies to <i>all</i> runtime symbol lookups in code called from a compartment but not compiled within it.</p> <h3>rdo (FILENAME)</h3>
<p>This evaluates the contents of file FILENAME inside the compartment. It uses the same rules as perl's built-in &quot;do&quot; to locate the file, poossibly using @INC.</p>
<p>See above documentation on the <b>reval</b> method for further details.</p> <h3>root (NAMESPACE)</h3>
<p>This method returns the name of the package that is the root of the compartment's namespace.</p>
<p>Note that this behaviour differs from version 1.00 of the Safe module where the root module could be used to change the namespace. That functionality has been withdrawn pending deeper consideration.</p> <h3>mask (MASK)</h3>
<p>This is a get-or-set method for the compartment's operator mask.</p>
<p>With no MASK argument present, it returns the current operator mask of the compartment.</p>
<p>With the MASK argument present, it sets the operator mask for the compartment (equivalent to calling the deny_only method).</p> <h3>wrap_code_ref (CODEREF)</h3>
<p>Returns a reference to an anonymous subroutine that, when executed, will call CODEREF with the Safe compartment 'in effect'. In other words, with the package namespace adjusted and the opmask enabled.</p>
<p>Note that the opmask doesn't affect the already compiled code, it only affects any <i>further</i> compilation that the already compiled code may try to perform.</p>
<p>This is particularly useful when applied to code references returned from <b>reval()</b>.</p>
<p>(It also provides a kind of workaround for RT#60374: &quot;Safe.pm sort {} bug with -Dusethreads&quot;. See &lt;https://rt.perl.org/rt3//Public/Bug/Display.html?id=60374&gt; for <i>much</i> more detail.)</p> <h3>wrap_code_refs_within (...)</h3>
<p>Wraps any CODE references found within the arguments by replacing each with the result of calling &quot;wrap_code_ref&quot; on the CODE reference. Any ARRAY or HASH references in the arguments are inspected recursively.</p>
<p>Returns nothing.</p> <h2>RISKS</h2>
<p>This section is just an outline of some of the things code in a compartment might do (intentionally or unintentionally) which can have an effect outside the compartment.</p>
<dl> 
<dt>Memory</dt> 
<dd>Consuming all (or nearly all) available memory.</dd> 
<dt>CPU</dt> 
<dd>Causing infinite loops etc.</dd> 
<dt>Snooping</dt> 
<dd>Copying private information out of your system. Even something as simple as your user name is of value to others. Much useful information could be gleaned from your environment variables for example.</dd> 
<dt>Signals</dt> 
<dd>Causing signals (especially SIGFPE and SIGALARM) to affect your process. <p>Setting up a signal handler will need to be carefully considered and controlled. What mask is in effect when a signal handler gets called? If a user can get an imported function to get an exception and call the user's signal handler, does that user's restricted mask get re-instated before the handler is called? Does an imported handler get called with its original mask or the user's one?</p> </dd> 
<dt>State Changes</dt> 
<dd>Ops such as chdir obviously effect the process as a whole and not just the code in the compartment. Ops such as rand and srand have a similar but more subtle effect.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally designed and implemented by Malcolm Beattie.</p>
<p>Reworked to use the Opcode module and other changes added by Tim Bunce.</p>
<p>Currently maintained by the Perl 5 Porters, &lt;perl5-porters@perl.org&gt;.</p>
