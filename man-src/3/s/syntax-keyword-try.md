---
title: "Syntax::Keyword::Try(3)"
name: "syntax-keyword-try"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-keyword-try/"
description: "\"Syntax::Keyword::Try\" – a \"try/catch/finally\" syntax for perl"
---

<p>&quot;Syntax::Keyword::Try&quot; – a &quot;try/catch/finally&quot; syntax for perl</p> <h2>SYNOPSIS</h2>
<pre><code>   use Syntax::Keyword::Try;
   sub foo {
      try {
         attempt_a_thing();
         return "success";
      }
      catch ($e) {
         warn "It failed - $e";
         return "failure";
      }
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a syntax plugin that implements exception-handling semantics in a form familiar to users of other languages, being built on a block labeled with the &quot;try&quot; keyword, followed by at least one of a &quot;catch&quot; or &quot;finally&quot; block.</p>
<p>As well as providing a handy syntax for this useful behaviour, this module also serves to contain a number of code examples for how to implement parser plugins and manipulate optrees to provide new syntax and behaviours for perl code.</p>
<p>Syntax similar to this module has now been added to core perl, starting at version 5.34.0. If you are writing new code, it is suggested that you instead use the Feature::Compat::Try module instead, as that will enable the core feature on those supported perl versions, falling back to &quot;Syntax::Keyword::Try&quot; on older perls.</p> <h2>Experimental Features</h2>
<p>Some of the features of this module are currently marked as experimental. They will provoke warnings in the &quot;experimental&quot; category, unless silenced.</p>
<p>You can silence this with &quot;no warnings 'experimental'&quot; but then that will silence every experimental warning, which may hide others unintentionally. For a more fine-grained approach you can instead use the import line for this module to only silence this module's warnings selectively:</p>

<pre>   use Syntax::Keyword::Try qw( try :experimental(typed) );
   use Syntax::Keyword::Try qw( try :experimental );  # all of the above
</pre>
<p>Don't forget to import the main &quot;try&quot; symbol itself, to activate the syntax.</p> <h2>KEYWORDS</h2> <h3>try</h3>
<pre>   try {
      STATEMENTS...
   }
   ...
</pre>
<p>A &quot;try&quot; statement provides the main body of code that will be invoked, and must be followed by either a &quot;catch&quot; statement, a &quot;finally&quot; statement, or both.</p>
<p>Execution of the &quot;try&quot; statement itself begins from the block given to the statement and continues until either it throws an exception, or completes successfully by reaching the end of the block. What will happen next depends on the presence of a &quot;catch&quot; or &quot;finally&quot; statement immediately following it.</p>
<p>The body of a &quot;try {}&quot; block may contain a &quot;return&quot; expression. If executed, such an expression will cause the entire containing function to return with the value provided. This is different from a plain &quot;eval {}&quot; block, in which circumstance only the &quot;eval&quot; itself would return, not the entire function.</p>
<p>The body of a &quot;try {}&quot; block may contain loop control expressions (&quot;redo&quot;, &quot;next&quot;, &quot;last&quot;) which will have their usual effect on any loops that the &quot;try {}&quot; block is contained by.</p>
<p>The parsing rules for the set of statements (the &quot;try&quot; block and its associated &quot;catch&quot; and &quot;finally&quot;) are such that they are parsed as a self- contained statement. Because of this, there is no need to end with a terminating semicolon.</p>
<p>Even though it parses as a statement and not an expression, a &quot;try&quot; block can still yield a value if it appears as the final statement in its containing &quot;sub&quot; or &quot;do&quot; block. For example:</p>

<pre>   my $result = do {
      try { attempt_func() }
      catch ($e) { &quot;Fallback Value&quot; }
   };
</pre>
<p>Note (especially to users of Try::Tiny and similar) that the &quot;try {}&quot; block itself does not necessarily stop exceptions thrown inside it from propagating outside. It is the presence of a later &quot;catch {}&quot; block which causes this to happen. A &quot;try&quot; with only a &quot;finally&quot; and no &quot;catch&quot; will still propagate exceptions up to callers as normal.</p> <h3>catch</h3>
<pre>   ...
   catch ($var) {
      STATEMENTS...
   }
</pre>
<p>or</p>

<pre>   ...
   catch {
      STATEMENTS...
   }
</pre>
<p>A &quot;catch&quot; statement provides a block of code to the preceding &quot;try&quot; statement that will be invoked in the case that the main block of code throws an exception. Optionally a new lexical variable can be provided to store the exception in. If not provided, the &quot;catch&quot; block can inspect the raised exception by looking in $@ instead.</p>
<p>Presence of this &quot;catch&quot; statement causes any exception thrown by the preceding &quot;try&quot; block to be non-fatal to the surrounding code. If the &quot;catch&quot; block wishes to optionally handle some exceptions but not others, it can re-raise it (or another exception) by calling &quot;die&quot; in the usual manner.</p>
<p>As with &quot;try&quot;, the body of a &quot;catch {}&quot; block may also contain a &quot;return&quot; expression, which as before, has its usual meaning, causing the entire containing function to return with the given value. The body may also contain loop control expressions (&quot;redo&quot;, &quot;next&quot; or &quot;last&quot;) which also have their usual effect.</p>
<p>If a &quot;catch&quot; statement is not given, then any exceptions raised by the &quot;try&quot; block are raised to the caller in the usual way.</p> <h3>catch (Typed)</h3>
<pre>   ...
   catch ($var isa Class) { ... }
   ...
   catch ($var =~ m/^Regexp match/) { ... }
</pre>
<p><i>Experimental; since version 0.15.</i></p>
<p>Optionally, multiple catch statements can be provided, where each block is given a guarding condition, to control whether or not it will catch particular exception values. Use of this syntax will provoke an &quot;experimental&quot; category warning on supporting perl versions, unless silenced by importing the :experimental(typed) tag (see above).</p>
<p>Two kinds of condition are supported:</p>
<ul> <li>   <pre>   catch ($var isa Class)
    </pre> <p>The block is invoked only if the caught exception is a blessed object, and derives from the given package name.</p> <p>On Perl version 5.32 onwards, this condition test is implemented using the same op type that the core &quot;$var isa Class&quot; syntax is provided by and works in exactly the same way.</p> <p>On older perl versions it is emulated by a compatibility function. Currently this function does not respect a &quot;-&gt;isa&quot; method overload on the exception instance. Usually this should not be a problem, as exception class types rarely provide such a method.</p> </li> <li>   <pre>   catch ($var =~ m/regexp/)
    </pre> <p>The block is invoked only if the caught exception is a string that matches the given regexp.</p> </li>
</ul>
<p>When an exception is caught, each condition is tested in the order they are written in, until a matching case is found. If such a case is found the corresponding block is invoked, and no further condition is tested. If no contional block matched and there is a default (unconditional) block at the end then that is invoked instead. If no such block exists, then the exception is propagated up to the calling scope.</p> <h3>finally</h3>
<pre>   ...
   finally {
      STATEMENTS...
   }
</pre>
<p>A &quot;finally&quot; statement provides a block of code to the preceding &quot;try&quot; statement (or &quot;try/catch&quot; pair) which is executed afterwards, both in the case of a normal execution or a thrown exception. This code block may be used to provide whatever clean-up operations might be required by preceding code.</p>
<p>Because it is executed during a stack cleanup operation, a &quot;finally {}&quot; block may not cause the containing function to return, or to alter the return value of it. It also cannot see the containing function's @_ arguments array (though as it is block scoped within the function, it will continue to share any normal lexical variables declared up until that point). It is protected from disturbing the value of $@. If the &quot;finally {}&quot; block code throws an exception, this will be printed as a warning and discarded, leaving $@ containing the original exception, if one existed.</p> <h2>OTHER MODULES</h2>
<p>There are already quite a number of modules on CPAN that provide a &quot;try/catch&quot;-like syntax for Perl.</p>
<ul> <li>Try</li> <li>TryCatch</li> <li>Try::Tiny</li> <li>Syntax::Feature::Try</li>
</ul>
<p>In addition, core perl itself gained a &quot;try/catch&quot; syntax based on this module at version 5.34.0. It is available as &quot;use feature 'try'&quot;.</p>
<p>They are compared here, by feature:</p> <h3>True syntax plugin</h3>
<p>Like Try and Syntax::Feature::Try, this module is implemented as a true syntax plugin, allowing it to provide new parsing rules not available to simple functions. Most notably here it means that the resulting combination does not need to end in a semicolon.</p>
<p>The core &quot;feature 'try'&quot; is also implemented as true native syntax in the perl parser.</p>
<p>In comparison, Try::Tiny is plain perl and provides its functionality using regular perl functions; as such its syntax requires the trailing semicolon.</p>
<p>TryCatch is a hybrid that uses Devel::Declare to parse the syntax tree.</p> <h3>@_ in a try or catch block</h3>
<p>Because the &quot;try&quot; and &quot;catch&quot; block code is contained in a true block rather than an entire anonymous subroutine, invoking it does not interfere with the @_ arguments array. Code inside these blocks can interact with the containing function's array as before.</p>
<p>This feature is unique among these modules; none of the others listed have this ability.</p>
<p>The core &quot;feature 'try'&quot; also behaves in this manner.</p> <h3>&quot;return&quot; in a try or catch block</h3>
<p>Like TryCatch and Syntax::Feature::Try, the &quot;return&quot; statement has its usual effect within a subroutine containing syntax provided by this module. Namely, it causes the containing &quot;sub&quot; itself to return.</p>
<p>It also behaves this way using the core &quot;feature 'try'&quot;.</p>
<p>In comparison, using Try or Try::Tiny mean that a &quot;return&quot; statement will only exit from the &quot;try&quot; block.</p> <h3>&quot;next&quot;/&quot;last&quot;/&quot;redo&quot; in a try or catch block</h3>
<p>The loop control keywords of &quot;next&quot;, &quot;last&quot; and &quot;redo&quot; have their usual effect on dynamically contained loops.</p>
<p>These also work fine when using the core &quot;feature 'try'&quot;.</p>
<p>Syntax::Feature::Try documents that these do not work there. The other modules make no statement either way.</p> <h3>Value Semantics</h3>
<p>Like Try and Syntax::Feature::Try, the syntax provided by this module only works as a syntax-level statement and not an expression. You cannot assign from the result of a &quot;try&quot; block. A common workaround is to wrap the &quot;try/catch&quot; statement inside a &quot;do&quot; block, where its final expression can be captured and used as a value.</p>
<p>The same &quot;do&quot; block wrapping also works for the core &quot;feature 'try'&quot;.</p>
<p>In comparison, the behaviour implemented by Try::Tiny can be used as a valued expression, such as assigned to a variable or returned to the caller of its containing function.</p> <h3>&quot;try&quot; without &quot;catch&quot;</h3>
<p>Like Syntax::Feature::Try, the syntax provided by this module allows a &quot;try&quot; block to be followed by only a &quot;finally&quot; block, with no &quot;catch&quot;. In this case, exceptions thrown by code contained by the &quot;try&quot; are not suppressed, instead they propagate as normal to callers. This matches the behaviour familiar to Java or C++ programmers.</p>
<p>In comparison, the code provided by Try and Try::Tiny always suppress exception propagation even without an actual &quot;catch&quot; block.</p>
<p>The TryCatch module does not allow a &quot;try&quot; block not followed by &quot;catch&quot;.</p>
<p>The core &quot;feature 'try'&quot; does not implement &quot;finally&quot; at all, and also requires that every &quot;try&quot; block be followed by a &quot;catch&quot;.</p> <h3>Typed &quot;catch&quot;</h3>
<p>Try and Try::Tiny make no attempt to perform any kind of typed dispatch to distinguish kinds of exception caught by &quot;catch&quot; blocks.</p>
<p>Likewise the core &quot;feature 'try'&quot; currently does not provide this ability, though it remains an area of ongoing design work.</p>
<p>TryCatch and Syntax::Feature::Try both attempt to provide a kind of typed dispatch where different classes of exception are caught by different blocks of code, or propagated up entirely to callers.</p>
<p>This module provides such an ability, via the currently-experimental &quot;catch (VAR cond...)&quot; syntax.</p>
<p>The design thoughts continue on the RT ticket &lt;https://rt.cpan.org/Ticket/Display.html?id=123918&gt;.</p> <h2>WITH OTHER MODULES</h2> <h3>Future::AsyncAwait</h3>
<p>As of &quot;Future::AsyncAwait&quot; version 0.10 and Syntax::Keyword::Try version 0.07, cross-module integration tests assert that basic &quot;try/catch&quot; blocks inside an &quot;async sub&quot; work correctly, including those that attempt to &quot;return&quot; from inside &quot;try&quot;.</p>

<pre>   use Future::AsyncAwait;
   use Syntax::Keyword::Try;
   async sub attempt
   {
      try {
         await func();
         return &quot;success&quot;;
      }
      catch {
         return &quot;failed&quot;;
      }
   }
</pre> <h2>ISSUES</h2> <h3>Thread-safety at load time cannot be assured before perl 5.16</h3>
<p>On <i>perl</i> versions 5.16 and above this module is thread-safe.</p>
<p>On <i>perl</i> version 5.14 this module is thread-safe provided that it is &quot;use&quot;d before any additional threads are created.</p>
<p>However, when using 5.14 there is a race condition if this module is loaded late in the program startup, after additional threads have been created. This leads to the potential for it to be started up multiple times concurrently, which creates data races when modifying internal structures and likely leads to a segmentation fault, either during load or soon after when more code is compiled.</p>
<p>As a workaround, for any such program that creates multiple threads, loads additional code (such as dynamically-discovered plugins), and has to run on 5.14, it should make sure to</p>

<pre>   use Syntax::Keyword::Try;
</pre>
<p>early on in startup, before it spins out any additional threads.</p>
<p>(See also &lt;https://rt.cpan.org/Public/Bug/Display.html?id=123547&gt;)</p> <h3>$@ is not local'ised by &quot;try do&quot; before perl 5.24</h3>
<p>On <i>perl</i> versions 5.24 and above, or when using only control-flow statement syntax, $@ is always correctly &quot;local&quot;ised.</p>
<p>However, when using the experimental value-yielding expression version &quot;try do {...}&quot; on perl versions 5.22 or older, the &quot;local&quot;isation of $@ does not correctly apply around the expression. After such an expression, the value of $@ will leak out if a failure happened and the &quot;catch&quot; block was invoked, overwriting any previous value that was visible there.</p>
<p>(See also &lt;https://rt.cpan.org/Public/Bug/Display.html?id=124366&gt;)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>With thanks to &quot;Zefram&quot;, &quot;ilmari&quot; and others from &quot;irc.perl.org/#p5p&quot; for assisting with trickier bits of XS logic.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
