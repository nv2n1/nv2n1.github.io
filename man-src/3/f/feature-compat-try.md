---
title: "Feature::Compat::Try(3)"
name: "feature-compat-try"
section: "3"
letter: "f"
url: "/docs/linux/man/3-feature-compat-try/"
description: "\"Feature::Compat::Try\" – make \"try/catch\" syntax available"
---

<p>&quot;Feature::Compat::Try&quot; – make &quot;try/catch&quot; syntax available</p> <h2>SYNOPSIS</h2>
<pre><code>   use Feature::Compat::Try;
   sub foo
   {
      try {
         attempt_a_thing();
         return "success";
      }
      catch ($e) {
         warn "It failed - $e";
         return "failure";
      }
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module makes syntax support for &quot;try/catch&quot; control flow easily available.</p>
<p>Perl added such syntax at version 5.34.0, and extended it to support optional &quot;finally&quot; blocks at 5.35.9, which is enabled by</p>

<pre>   use feature 'try';
</pre>
<p>On that version of perl or later, this module simply enables the core feature equivalent to using it directly. On such perls, this module will install with no non-core dependencies, and requires no C compiler.</p>
<p>On older versions of perl before such syntax is available, it is currently provided instead using the Syntax::Keyword::Try module, imported with a special set of options to configure it to recognise exactly and only the same syntax as the core perl feature, thus ensuring that any code using it will still continue to function on that newer perl.</p> <h2>KEYWORDS</h2> <h3>try</h3>
<pre>   try {
      STATEMENTS...
   }
   ...
</pre>
<p>A &quot;try&quot; statement provides the main body of code that will be invoked, and must be followed by a &quot;catch&quot; statement. It may optionally be followed by a &quot;finally&quot; statement.</p>
<p>Execution of the &quot;try&quot; statement itself begins from the block given to the statement and continues until either it throws an exception, or completes successfully by reaching the end of the block.</p>
<p>The body of a &quot;try {}&quot; block may contain a &quot;return&quot; expression. If executed, such an expression will cause the entire containing function to return with the value provided. This is different from a plain &quot;eval {}&quot; block, in which circumstance only the &quot;eval&quot; itself would return, not the entire function.</p>
<p>The body of a &quot;try {}&quot; block may contain loop control expressions (&quot;redo&quot;, &quot;next&quot;, &quot;last&quot;) which will have their usual effect on any loops that the &quot;try {}&quot; block is contained by.</p>
<p>The parsing rules for the set of statements (the &quot;try&quot; block and its associated &quot;catch&quot;) are such that they are parsed as a self-contained statement. Because of this, there is no need to end with a terminating semicolon.</p>
<p>Even though it parses as a statement and not an expression, a &quot;try&quot; block can still yield a value if it appears as the final statement in its containing &quot;sub&quot; or &quot;do&quot; block. For example:</p>

<pre>   my $result = do {
      try { attempt_func() }
      catch ($e) { &quot;Fallback Value&quot; }
   };
</pre> <h3>catch</h3>
<pre>   ...
   catch ($var) {
      STATEMENTS...
   }
</pre>
<p>A &quot;catch&quot; statement provides a block of code to the preceding &quot;try&quot; statement that will be invoked in the case that the main block of code throws an exception. A new lexical variable is created to store the exception in.</p>
<p>Presence of this &quot;catch&quot; statement causes any exception thrown by the preceding &quot;try&quot; block to be non-fatal to the surrounding code. If the &quot;catch&quot; block wishes to optionally handle some exceptions but not others, it can re-raise it (or another exception) by calling &quot;die&quot; in the usual manner.</p>
<p>As with &quot;try&quot;, the body of a &quot;catch {}&quot; block may also contain a &quot;return&quot; expression, which as before, has its usual meaning, causing the entire containing function to return with the given value. The body may also contain loop control expressions (&quot;redo&quot;, &quot;next&quot; or &quot;last&quot;) which also have their usual effect.</p> <h3>finally</h3>
<pre>   ...
   finally {
      STATEMENTS...
   }
</pre>
<p>A &quot;finally&quot; statement provides an optional block of code to the preceding &quot;try&quot;/&quot;catch&quot; pair which is executed afterwards, both in the case of a normal execution or a thrown exception. This code block may be used to provide whatever clean-up operations might be required by preceding code.</p>
<p>Because it is executed during a stack cleanup operation, a &quot;finally {}&quot; block may not cause the containing function to return, or to alter the return value of it. It also cannot see the containing function's @_ arguments array (though as it is block scoped within the function, it will continue to share any normal lexical variables declared up until that point). It is protected from disturbing the value of $@. If the &quot;finally {}&quot; block code throws an exception, this will be printed as a warning and discarded, leaving $@ containing the original exception, if one existed.</p> <h2>COMPATIBILITY NOTES</h2>
<p>This module may use either Syntax::Keyword::Try or the perl core &quot;try&quot; feature to implement its syntax. While the two behave very similarly, and both conform to the description given above, the following differences should be noted.</p>
<ul> <li>Visibility to &quot;caller()&quot; <p>The &quot;Syntax::Keyword::Try&quot; module implements &quot;try&quot; blocks by using &quot;eval&quot; frames. As a result, they are visible to the &quot;caller()&quot; function and hence to things like &quot;Carp::longmess&quot; when viewed as stack traces.</p> <p>By comparison, core's &quot;feature 'try'&quot; creates a new kind of context stack entry that is ignored by &quot;caller()&quot; and hence these blocks do not show up in stack traces.</p> <p>This should not matter to most use-cases - e.g. even &quot;Carp::croak&quot; will be fine here. But if you are using &quot;caller()&quot; with calculated indexes to inspect the state of callers to your code and there may be &quot;try&quot; frames in the way, you will need to somehow account for the difference in stack height.</p> </li> <li>&quot;B::Deparse&quot; <p>The core &quot;feature 'try'&quot; is implemented by emitting real opcodes that represent its behaviour, which is recognised by the version of B::Deparse that ships with core perl. As a result, any code using this implementation will deparse currently with tools like &quot;perl -MO=Deparse ...&quot;, or others related to it such as coverage checkers.</p> <p>By comparison, since &quot;Syntax::Keyword::Try&quot; uses &quot;OP_CUSTOM&quot; it is not recognised by &quot;B::Deparse&quot; and so attempts to deparse this will result in error messages like</p>  <pre>   unexpected OP_CUSTOM (catch) at ...
    </pre> <p>This is rather unavoidable due to the way that &quot;B::Deparse&quot; is implemented and does not easily support custom operators.</p> <p>See also &lt;https://rt.cpan.org/Ticket/Display.html?id=134812&gt;.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
