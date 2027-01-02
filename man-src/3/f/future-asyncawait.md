---
title: "Future::AsyncAwait(3)"
name: "future-asyncawait"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-asyncawait/"
description: "\"Future::AsyncAwait\" – deferred subroutine syntax for futures"
---

<p>&quot;Future::AsyncAwait&quot; – deferred subroutine syntax for futures</p> <h2>SYNOPSIS</h2>
<pre><code>   use v5.14;
   use Future::AsyncAwait;
   async sub do_a_thing
   {
      my $first = await do_first_thing();
      my $second = await do_second_thing();
      return combine_things( $first, $second );
   }
   do_a_thing()-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides syntax for deferring and resuming subroutines while waiting for Futures to complete. This syntax aims to make code that performs asynchronous operations using futures look neater and more expressive than simply using &quot;then&quot; chaining and other techniques on the futures themselves. It is also a similar syntax used by a number of other languages; notably C# 5, EcmaScript 6, Python 3, Dart, Rust, C++20.</p>
<p>This module is still under active development. While it now seems relatively stable enough for most use-cases and has received a lot of &quot;battle-testing&quot; in a wide variety of scenarios, there may still be the occasional case of memory leak left in it, especially if still-pending futures are abandoned.</p>
<p>The new syntax takes the form of two new keywords, &quot;async&quot; and &quot;await&quot;.</p> <h3>&quot;async&quot;</h3>
<p>The &quot;async&quot; keyword should appear just before the &quot;sub&quot; keyword that declares a new function. When present, this marks that the function performs its work in a <i>potentially</i> asynchronous fashion. This has two effects: it permits the body of the function to use the &quot;await&quot; expression, and it wraps the return value of the function in a Future instance.</p>

<pre>   async sub myfunc
   {
      return 123;
   }
   my $f = myfunc();
   my $result = $f-&gt;get;
</pre>
<p>As well as named function declarations it is also supported on anonymous function expressions.</p>

<pre>   my $code = async sub { return 456 };
   my $f = $code-&gt;();
   my $result = $f-&gt;get;
</pre>
<p>This &quot;async&quot;-declared function always returns a &quot;Future&quot; instance when invoked. The returned future instance will eventually complete when the function returns, either by the &quot;return&quot; keyword or by falling off the end; the result of the future will be the return value from the function's code. Alternatively, if the function body throws an exception, this will cause the returned future to fail.</p>
<p>If the final expression in the body of the function returns a &quot;Future&quot;, don't forget to &quot;await&quot; it rather than simply returning it as it is, or else this return value will become double-wrapped - almost certainly not what you wanted.</p>

<pre>   async sub otherfunc { ... }
   async sub myfunc
   {
      ...
      return await otherfunc();
   }
</pre>
<p><i>Since version 0.69</i> this module also supports the &quot;async&quot; keyword on lexical subroutine declarations when running on Perl version 5.18 or later. Note that the &quot;my&quot; keyword has to come first:</p>

<pre>   use v5.18;
   my async sub lexfunc { ... }
   my $f = lexfunc(@args);
</pre>
<p><i>Since version 0.70</i> this module supports using the &quot;async&quot; keyword to declare named subs in other packages.</p>

<pre>   async sub Some::Other::Package::myfunc { ... }
</pre> <h3>&quot;await&quot;</h3>
<p>The &quot;await&quot; keyword forms an expression which takes a &quot;Future&quot; instance as an operand and yields the eventual result of it. Superficially it can be thought of similar to invoking the &quot;get&quot; method on the future.</p>

<pre>   my $result = await $f;
   my $result = $f-&gt;get;
</pre>
<p>However, the key difference (and indeed the entire reason for being a new syntax keyword) is the behaviour when the future is still pending and is not yet complete. Whereas the simple &quot;get&quot; method would block until the future is complete, the &quot;await&quot; keyword causes its entire containing function to become suspended, making it return a new (pending) future instance. It waits in this state until the future it was waiting on completes, at which point it wakes up and resumes execution from the point of the &quot;await&quot; expression. When the now-resumed function eventually finishes (either by returning a value or throwing an exception), this value is set as the result of the future it had returned earlier.</p>
<p>&quot;await&quot; provides scalar context to its controlling expression.</p>

<pre>   async sub func {
      # this function is invoked in scalar context
   }
   await func();
</pre>
<p>Because the &quot;await&quot; keyword may cause its containing function to suspend early, returning a pending future instance, it is only allowed inside &quot;async&quot;-marked subs.</p>
<p>The converse is not true; just because a function is marked as &quot;async&quot; does not require it to make use of the &quot;await&quot; expression. It is still useful to turn the result of that function into a future, entirely without &quot;await&quot;ing on any itself.</p>
<p>Any function that doesn't actually await anything, and just returns immediate futures can be neatened by this module too.</p>
<p>Instead of writing</p>

<pre>   sub imm
   {
      ...
      return Future-&gt;done( @result );
   }
</pre>
<p>you can now simply write</p>

<pre>   async sub imm
   {
      ...
      return @result;
   }
</pre>
<p>with the added side-benefit that any exceptions thrown by the elided code will be turned into an immediate-failed &quot;Future&quot; rather than making the call itself propagate the exception, which is usually what you wanted when dealing with futures.</p> <h3>await (toplevel)</h3>
<p><i>Since version 0.47.</i></p>
<p>An &quot;await&quot; expression is also permitted directly in the main script at toplevel, outside of &quot;async sub&quot;. This is implemented by simply invoking the &quot;get&quot; method on the future value. Thus, the following two lines are directly equivalent:</p>

<pre>   await afunc();
   afunc()-&gt;get;
</pre>
<p>This is provided as a syntax convenience for unit tests, toplevel scripts, and so on. It allows code to be written in a style that can be easily moved into an &quot;async sub&quot;, and avoids encouraging &quot;bad habits&quot; of invoking the &quot;get&quot; method directly.</p> <h3>&quot;CANCEL&quot;</h3>
<p><i>Experimental. Since version 0.44.</i></p>
<p>The &quot;CANCEL&quot; keyword declares a block of code which will be run in the event that the future returned by the &quot;async sub&quot; is cancelled.</p>

<pre>   async sub f
   {
      CANCEL { warn &quot;This task was cancelled&quot;; }
      await ...
   }
   f()-&gt;cancel;
</pre>
<p>A &quot;CANCEL&quot; block is a self-contained syntax element, similar to perl constructions like &quot;BEGIN&quot;, and does not need a terminating semicolon.</p>
<p>When a &quot;CANCEL&quot; block is encountered during execution of the &quot;async sub&quot;, the code in its block is stored for the case that the returned future is cancelled. Each will take effect as it is executed, possibly multiple times if it appears inside a loop, or not at all if it appears conditionally in a branch that was not executed.</p>

<pre>   async sub g
   {
      if(0) {
         CANCEL { warn &quot;This does not happen&quot;; }
      }
      foreach my $x ( 1..3 ) {
         CANCEL { warn &quot;This happens for x=$x&quot;; }
      }
      await ...
   }
   g()-&gt;cancel;
</pre>
<p>&quot;CANCEL&quot; blocks are only invoked if a still-pending future is cancelled. They are discarded without being executed if the function finishes; either successfully or if it throws an exception.</p> <h2>Experimental Features</h2>
<p>Some of the features of this module are currently marked as experimental. They will provoke warnings in the &quot;experimental&quot; category, unless silenced.</p>
<p>You can silence this with &quot;no warnings 'experimental'&quot; but then that will silence every experimental warning, which may hide others unintentionally. For a more fine-grained approach you can instead use the import line for this module to only silence this module's warnings selectively:</p>

<pre>   use Future::AsyncAwait qw( :experimental(cancel) );
   use Future::AsyncAwait qw( :experimental );  # all of the above
</pre> <h2>SUPPORTED USES</h2>
<p>Most cases involving awaiting on still-pending futures should work fine:</p>

<pre>   async sub foo
   {
      my ( $f ) = @_;
      BEFORE();
      await $f;
      AFTER();
   }
   async sub bar
   {
      my ( $f ) = @_;
      return 1 + await( $f ) + 3;
   }
   async sub splot
   {
      while( COND ) {
         await func();
      }
   }
   async sub wibble
   {
      if( COND ) {
         await func();
      }
   }
   async sub wobble
   {
      foreach my $var ( THINGs ) {
         await func();
      }
   }
   async sub wubble
   {
      # on perl 5.35.5 and above
      foreach my ($k, $v) ( KVTHINGs ) {
         await func();
      }
   }
   async sub quux
   {
      my $x = do {
         await func();
      };
   }
   async sub splat
   {
      eval {
         await func();
      };
   }
</pre>
<p>Plain lexical variables are preserved across an &quot;await&quot; deferral:</p>

<pre>   async sub quux
   {
      my $message = &quot;Hello, world\n&quot;;
      await func();
      print $message;
   }
</pre>
<p>On perl versions 5.26 and later &quot;async sub&quot; syntax supports the &quot;signatures&quot; feature if it is enabled:</p>

<pre>   use v5.26;
   use feature 'signatures';
   async sub quart($x, $y)
   {
      ...
   }
</pre>
<p><i>Since version 0.55</i> any exceptions thrown by signature validation (because of too few or too many arguments being passed) are thrown synchronously, and do not result in a failed Future instance.</p> <h3>Cancellation</h3>
<p>Cancelled futures cause a suspended &quot;async sub&quot; to simply stop running.</p>

<pre>   async sub fizz
   {
      await func();
      say &quot;This is never reached&quot;;
   }
   my $f = fizz();
   $f-&gt;cancel;
</pre>
<p>Cancellation requests can propagate backwards into the future the &quot;async sub&quot; is currently waiting on.</p>

<pre>   async sub floof
   {
      ...
      await $f1;
   }
   my $f2 = floof();
   $f2-&gt;cancel;  # $f1 will be cancelled too
</pre>
<p>This behaviour is still more experimental than the rest of the logic. The following should be noted:</p>
<dl> 
<dt>•</dt> 
<dd>Cancellation propagation is only implemented on Perl version 5.24 and above. An &quot;async sub&quot; in an earlier perl version will still stop executing if cancelled, but will not propagate the request backwards into the future that the &quot;async sub&quot; is currently waiting on. See &quot;TODO&quot;.</dd>
</dl> <h2>SUBCLASSING Future</h2>
<p>By default when an &quot;async sub&quot; returns a result or fails immediately before awaiting, it will return a new completed instance of the Future class. In order to allow code that wishes to use a different class to represent futures the module import method can be passed the name of a class to use instead.</p>

<pre>   use Future::AsyncAwait future_class =&gt; &quot;Subclass::Of::Future&quot;;
   async sub func { ... }
</pre>
<p>This has the usual lexically-scoped effect, applying only to &quot;async sub&quot;s defined within the block; others are unaffected.</p>

<pre>   use Future::AsyncAwait;
   {
      use Future::AsyncAwait future_class =&gt; &quot;Different::Future&quot;;
      async sub x { ... }
   }
   async sub y { ... }  # returns a regular Future
</pre>
<p>This will only affect immediate results. If the &quot;await&quot; keyword has to suspend the function and create a new pending future, it will do this by using the prototype constructor on the future it itself is waiting on, and the usual subclass-respecting semantics of &quot;new&quot; in Future will remain in effect there. As such it is not usually necessary to use this feature just for wrapping event system modules or other similar situations.</p>
<p>Such an alternative subclass should implement the API documented by Future::AsyncAwait::Awaitable.</p> <h2>WITH OTHER MODULES</h2> <h3>Syntax::Keyword::Try</h3>
<p>As of Future::AsyncAwait version 0.10 and Syntax::Keyword::Try version 0.07, cross-module integration tests assert that basic &quot;try/catch&quot; blocks inside an &quot;async sub&quot; work correctly, including those that attempt to &quot;return&quot; from inside &quot;try&quot;.</p>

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
</pre>
<p>As of Future::AsyncAwait version 0.50, &quot;finally&quot; blocks are invoked even during cancellation.</p> <h3>Syntax::Keyword::Dynamically</h3>
<p>As of Future::AsyncAwait version 0.32, cross-module integration tests assert that the &quot;dynamically&quot; correctly works across an &quot;await&quot; boundary.</p>

<pre>   use Future::AsyncAwait;
   use Syntax::Keyword::Dynamically;
   our $var;
   async sub trial
   {
      dynamically $var = &quot;value&quot;;
      await func();
      say &quot;Var is still $var&quot;;
   }
</pre> <h3>Syntax::Keyword::Defer</h3>
<p>As of Future::AsyncAwait version 0.50, &quot;defer&quot; blocks are invoked even during cancellation.</p>

<pre>   use Future::AsyncAwait;
   use Syntax::Keyword::Defer;
   async sub perhaps
   {
      defer { say &quot;Cleaning up now&quot; }
      await $f1;
   }
   my $fouter = perhaps();
   $fouter-&gt;cancel;
</pre> <h3>Object::Pad</h3>
<p>As of Future::AsyncAwait version 0.38 and Object::Pad version 0.15, both modules now use XS::Parse::Sublike to parse blocks of code. Because of this the two modules can operate together and allow class methods to be written as async subs which await expressions:</p>

<pre>   use Future::AsyncAwait;
   use Object::Pad;
   class Example
   {
      async method perform($block)
      {
         say &quot;$self is performing code&quot;;
         await $block-&gt;();
         say &quot;code finished&quot;;
      }
   }
</pre> <h3>Syntax::Keyword::MultiSub</h3>
<p>As of Future::AsyncAwait version 0.55 and Syntax::Keyword::MultiSub version 0.02 a cross-module integration test asserts that the &quot;multi&quot; modifier can be applied to &quot;async sub&quot;.</p>

<pre>   use Future::AsyncAwait;
   use Syntax::Keyword::MultiSub;
   async multi sub f () { return &quot;nothing&quot;; }
   async multi sub f ($key) { return await get_thing($key); }
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;Awaiting The Future&quot; - TPC in Amsterdam 2017 <p>&lt;https://www.youtube.com/watch?v=Xf7rStpNaT0&gt; (slides) &lt;https://docs.google.com/presentation/d/13x5l8Rohv_RjWJ0OTvbsWMXKoNEWREZ4GfKHVykqUvc/edit#slide=id.p&gt;</p> </dd>
</dl> <h2>TODO</h2>
<ul> <li>Suspend and resume with some consideration for the savestack; i.e. the area used to implement &quot;local&quot; and similar. While in general &quot;local&quot; support has awkward questions about semantics, there are certain situations and cases where internally-implied localisation of variables would still be useful and can be supported without the semantic ambiguities of generic &quot;local&quot;.  <pre>   our $DEBUG = 0;
   async sub quark
   {
      local $DEBUG = 1;
      await func();
   }
    </pre> <p>Since &quot;foreach&quot; loops on non-lexical iterator variables (usually the $_ global variable) effectively imply a &quot;local&quot;-like behaviour, these are also disallowed.</p>  <pre>   async sub splurt
   {
      foreach ( LIST ) {
         await ...
      }
   }
    </pre> <p>Some notes on what makes the problem hard can be found at</p> <p>&lt;https://rt.cpan.org/Ticket/Display.html?id=122793&gt;</p> </li> <li>Currently this module requires perl version 5.16 or later. Additionally, threaded builds of perl earlier than 5.22 are not supported. <p>&lt;https://rt.cpan.org/Ticket/Display.html?id=122252&gt;</p> <p>&lt;https://rt.cpan.org/Ticket/Display.html?id=124351&gt;</p> </li> <li>Implement cancel back-propagation for Perl versions earlier than 5.24. Currently this does not work due to some as-yet-unknown effects that installing the back-propagation has, causing future instances to be reclaimed too early. <p>&lt;https://rt.cpan.org/Ticket/Display.html?id=129202&gt;</p> </li>
</ul> <h2>KNOWN BUGS</h2>
<p>This is not a complete list of all known issues, but rather a summary of the most notable ones that currently prevent the module from working correctly in a variety of situations. For a complete list of known bugs, see the RT queue at &lt;https://rt.cpan.org/Dist/Display.html?Name=Future-AsyncAwait&gt;.</p>
<ul> <li>&quot;await&quot; inside &quot;map&quot; or &quot;grep&quot; blocks does not work. This is due to the difficulty of detecting the map or grep context from internal perl state at suspend time, sufficient to be able to restore it again when resuming. <p>&lt;https://rt.cpan.org/Ticket/Display.html?id=129748&gt;</p> <p>As a workaround, consider converting a &quot;map&quot; expression to the equivalent form using &quot;push&quot; onto an accumulator array with a &quot;foreach&quot; loop:</p>  <pre>   my @results = map { await func($_) } ITEMS;
    </pre> <p>becomes</p>  <pre>   my @results;
   foreach my $item ( ITEMS ) {
      push @results, await func($item);
   }
    </pre> <p>with a similar transformation for &quot;grep&quot; expressions.</p> <p>Alternatively, consider using the &quot;fmap*&quot; family of functions from Future::Utils to provide a concurrent version of the same code, which can keep multiple items running concurrently:</p>  <pre>   use Future::Utils qw( fmap );
   my @results = await fmap { func( shift ) }
      foreach    =&gt; [ ITEMS ],
      concurrent =&gt; 5;
    </pre> </li> <li>The default arguments array (@_) is not saved and restored by an &quot;await&quot; call on perl versions before v5.24. On such older perls, the value seen in the @_ array after an await will not be the same as it was before. <p>&lt;https://rt.cpan.org/Ticket/Display.html?id=130683&gt;</p> <p>As a workaround, make sure to unpack the values out of it into regular lexical variables early on, before the the first &quot;await&quot;. The values of these lexicals will be saved and restored as normal.</p>  <pre>   async sub f
   {
      my ($vars, $go, @here) = @_;
      # do not make further use of @_ afterwards
      await thing();
      # $vars, $go, @here are all fine for use
   }
    </pre> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>With thanks to &quot;Zefram&quot;, &quot;ilmari&quot; and others from &quot;irc.perl.org/#p5p&quot; for assisting with trickier bits of XS logic.</p>
<p>Thanks to &quot;genio&quot; for project management and actually reminding me to write some code.</p>
<p>Thanks to The Perl Foundation for sponsoring me to continue working on the implementation.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
