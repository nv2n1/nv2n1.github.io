---
title: "Future::Utils(3)"
name: "future-utils"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-utils/"
description: "\"Future::Utils\" – utility functions for working with \"Future\" objects"
---

<p>&quot;Future::Utils&quot; – utility functions for working with &quot;Future&quot; objects</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::Utils qw( call_with_escape );
   my $result_f = call_with_escape {
      my $escape_f = shift;
      my $f = ...
      $escape_f-&gt;done( "immediate result" );
      ...
   };
   use Future::Utils qw( repeat try_repeat try_repeat_until_success );
   my $eventual_f = repeat {
      my $trial_f = ...
      return $trial_f;
   } while =&gt; sub { my $f = shift; return want_more($f) };
   my $eventual_f = repeat {
      ...
      return $trial_f;
   } until =&gt; sub { my $f = shift; return acceptable($f) };
   my $eventual_f = repeat {
      my $item = shift;
      ...
      return $trial_f;
   } foreach =&gt; \@items;
   my $eventual_f = try_repeat {
      my $trial_f = ...
      return $trial_f;
   } while =&gt; sub { ... };
   my $eventual_f = try_repeat_until_success {
      ...
      return $trial_f;
   };
   my $eventual_f = try_repeat_until_success {
      my $item = shift;
      ...
      return $trial_f;
   } foreach =&gt; \@items;
   use Future::Utils qw( fmap_concat fmap_scalar fmap_void );
   my $result_f = fmap_concat {
      my $item = shift;
      ...
      return $item_f;
   } foreach =&gt; \@items, concurrent =&gt; 4;
   my $result_f = fmap_scalar {
      my $item = shift;
      ...
      return $item_f;
   } foreach =&gt; \@items, concurrent =&gt; 8;
   my $done_f = fmap_void {
      my $item = shift;
      ...
      return $item_f;
   } foreach =&gt; \@items, concurrent =&gt; 10;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a number of utility functions for working with Future instances, that cannot generally be provided as methods on the &quot;Future&quot; class itself (mostly as they are prototyped to take a block of code as the first argument).</p>
<p>Unless otherwise noted, the following functions require at least version <i>0.08</i>.</p> <h2>INVOKING A BLOCK OF CODE</h2> <h3>call</h3>
<pre>   $f = call { CODE };
</pre>
<p><i>Since version 0.22.</i></p>
<p>The &quot;call&quot; function invokes a block of code that returns a future, and simply returns the future it returned. The code is wrapped in an &quot;eval {}&quot; block, so that if it throws an exception this is turned into an immediate failed &quot;Future&quot;. If the code does not return a &quot;Future&quot;, then an immediate failed &quot;Future&quot; instead.</p>
<p>(This is equivalent to using &quot;Future-&gt;call&quot;, but is duplicated here for completeness).</p> <h3>call_with_escape</h3>
<pre>   $f = call_with_escape { CODE };
</pre>
<p><i>Since version 0.22.</i></p>
<p>The &quot;call_with_escape&quot; function invokes a block of code that returns a future, and passes in a separate future (called here an &quot;escape future&quot;). Normally this is equivalent to the simple &quot;call&quot; function. However, if the code captures this future and completes it by calling &quot;done&quot; or &quot;fail&quot; on it, the future returned by &quot;call_with_escape&quot; immediately completes with this result, and the future returned by the code itself is cancelled.</p>
<p>This can be used to implement short-circuit return from an iterating loop or complex sequence of code, or immediate fail that bypasses failure handling logic in the code itself, or several other code patterns.</p>

<pre>   $f = $code-&gt;( $escape_f );
</pre>
<p>(This can be considered similar to &quot;call-with-escape-continuation&quot; as found in some Scheme implementations).</p> <h2>REPEATING A BLOCK OF CODE</h2>
<p>The &quot;repeat&quot; function provides a way to repeatedly call a block of code that returns a Future (called here a &quot;trial future&quot;) until some ending condition is satisfied. The &quot;repeat&quot; function itself returns a &quot;Future&quot; to represent running the repeating loop until that end condition (called here the &quot;eventual future&quot;). The first time the code block is called, it is passed no arguments, and each subsequent invocation is passed the previous trial future.</p>
<p>The result of the eventual future is the result of the last trial future.</p>
<p>If the eventual future is cancelled, the latest trial future will be cancelled.</p>
<p>If some specific subclass or instance of &quot;Future&quot; is required as the return value, it can be passed as the &quot;return&quot; argument. Otherwise the return value will be constructed by cloning the first non-immediate trial &quot;Future&quot;.</p> <h3>repeat+while</h3>
<pre>   $future = repeat { CODE } while =&gt; CODE;
</pre>
<p>Repeatedly calls the &quot;CODE&quot; block while the &quot;while&quot; condition returns a true value. Each time the trial future completes, the &quot;while&quot; condition is passed the trial future.</p>

<pre>   $trial_f = $code-&gt;( $previous_trial_f );
   $again = $while-&gt;( $trial_f );
</pre>
<p>If the $code block dies entirely and throws an exception, this will be caught and considered as an immediately-failed &quot;Future&quot; with the exception as the future's failure. The exception will not be propagated to the caller.</p> <h3>repeat+until</h3>
<pre>   $future = repeat { CODE } until =&gt; CODE;
</pre>
<p>Repeatedly calls the &quot;CODE&quot; block until the &quot;until&quot; condition returns a true value. Each time the trial future completes, the &quot;until&quot; condition is passed the trial future.</p>

<pre>   $trial_f = $code-&gt;( $previous_trial_f );
   $accept = $until-&gt;( $trial_f );
</pre> <h3>repeat+foreach</h3>
<pre>   $future = repeat { CODE } foreach =&gt; ARRAY, otherwise =&gt; CODE;
</pre>
<p><i>Since version 0.13.</i></p>
<p>Calls the &quot;CODE&quot; block once for each value obtained from the array, passing in the value as the first argument (before the previous trial future). When there are no more items left in the array, the &quot;otherwise&quot; code is invoked once and passed the last trial future, if there was one, or &quot;undef&quot; if the list was originally empty. The result of the eventual future will be the result of the future returned from &quot;otherwise&quot;.</p>
<p>The referenced array may be modified by this operation.</p>

<pre>   $trial_f = $code-&gt;( $item, $previous_trial_f );
   $final_f = $otherwise-&gt;( $last_trial_f );
</pre>
<p>The &quot;otherwise&quot; code is optional; if not supplied then the result of the eventual future will simply be that of the last trial. If there was no trial, because the &quot;foreach&quot; list was already empty, then an immediate successful future with an empty result is returned.</p> <h3>repeat+foreach+while</h3>
<pre>   $future = repeat { CODE } foreach =&gt; ARRAY, while =&gt; CODE, ...;
</pre>
<p><i>Since version 0.13.</i></p> <h3>repeat+foreach+until</h3>
<pre>   $future = repeat { CODE } foreach =&gt; ARRAY, until =&gt; CODE, ...;
</pre>
<p><i>Since version 0.13.</i></p>
<p>Combines the effects of &quot;foreach&quot; with &quot;while&quot; or &quot;until&quot;. Calls the &quot;CODE&quot; block once for each value obtained from the array, until the array is exhausted or the given ending condition is satisfied.</p>
<p>If a &quot;while&quot; or &quot;until&quot; condition is combined with &quot;otherwise&quot;, the &quot;otherwise&quot; code will only be run if the array was entirely exhausted. If the operation is terminated early due to the &quot;while&quot; or &quot;until&quot; condition being satisfied, the eventual result will simply be that of the last trial that was executed.</p> <h3>repeat+generate</h3>
<pre>   $future = repeat { CODE } generate =&gt; CODE, otherwise =&gt; CODE;
</pre>
<p><i>Since version 0.13.</i></p>
<p>Calls the &quot;CODE&quot; block once for each value obtained from the generator code, passing in the value as the first argument (before the previous trial future). When the generator returns an empty list, the &quot;otherwise&quot; code is invoked and passed the last trial future, if there was one, otherwise &quot;undef&quot; if the generator never returned a value. The result of the eventual future will be the result of the future returned from &quot;otherwise&quot;.</p>

<pre>   $trial_f = $code-&gt;( $item, $previous_trial_f );
   $final_f = $otherwise-&gt;( $last_trial_f );
   ( $item ) = $generate-&gt;();
</pre>
<p>The generator is called in list context but should return only one item per call. Subsequent values will be ignored. When it has no more items to return it should return an empty list.</p>
<p>For backward compatibility this function will allow a &quot;while&quot; or &quot;until&quot; condition that requests a failure be repeated, but it will print a warning if it has to do that. To apply repeating behaviour that can catch and retry failures, use &quot;try_repeat&quot; instead. This old behaviour is now deprecated and will be removed in the next version.</p> <h3>try_repeat</h3>
<pre>   $future = try_repeat { CODE } ...;
</pre>
<p><i>Since version 0.18.</i></p>
<p>A variant of &quot;repeat&quot; that doesn't warn when the trial fails and the condition code asks for it to be repeated.</p>
<p>In some later version the &quot;repeat&quot; function will be changed so that if a trial future fails, then the eventual future will immediately fail as well, making its semantics a little closer to that of a &quot;while {}&quot; loop in Perl. Code that specifically wishes to catch failures in trial futures and retry the block should use &quot;try_repeat&quot; specifically.</p> <h3>try_repeat_until_success</h3>
<pre>   $future = try_repeat_until_success { CODE } ...;
</pre>
<p><i>Since version 0.18.</i></p>
<p>A shortcut to calling &quot;try_repeat&quot; with an ending condition that simply tests for a successful result from a future. May be combined with &quot;foreach&quot; or &quot;generate&quot;.</p>
<p>This function used to be called &quot;repeat_until_success&quot;, and is currently aliased as this name as well.</p> <h2>APPLYING A FUNCTION TO A LIST</h2>
<p>The &quot;fmap&quot; family of functions provide a way to call a block of code that returns a Future (called here an &quot;item future&quot;) once per item in a given list, or returned by a generator function. The &quot;fmap*&quot; functions themselves return a &quot;Future&quot; to represent the ongoing operation, which completes when every item's future has completed.</p>
<p>While this behaviour can also be implemented using &quot;repeat&quot;, the main reason to use an &quot;fmap&quot; function is that the individual item operations are considered as independent, and thus more than one can be outstanding concurrently. An argument can be passed to the function to indicate how many items to start initially, and thereafter it will keep that many of them running concurrently until all of the items are done, or until any of them fail. If an individual item future fails, the overall result future will be marked as failing with the same failure, and any other pending item futures that are outstanding at the time will be cancelled.</p>
<p>The following named arguments are common to each &quot;fmap*&quot; function:</p>
<dl> 
<dt>foreach =&gt; ARRAY</dt> 
<dd>Provides the list of items to iterate over, as an &quot;ARRAY&quot; reference. <p>The referenced array will be modified by this operation, &quot;shift&quot;ing one item from it each time. The can &quot;push&quot; more items to this array as it runs, and they will be included in the iteration.</p> </dd> 
<dt>generate =&gt; CODE</dt> 
<dd>Provides the list of items to iterate over, by calling the generator function once for each required item. The function should return a single item, or an empty list to indicate it has no more items.  <pre>   ( $item ) = $generate-&gt;();
    </pre> <p>This function will be invoked each time any previous item future has completed and may be called again even after it has returned empty.</p> </dd> 
<dt>concurrent =&gt; INT</dt> 
<dd>Gives the number of item futures to keep outstanding. By default this value will be 1 (i.e. no concurrency); larger values indicate that multiple item futures will be started at once.</dd> 
<dt>return =&gt; Future</dt> 
<dd>Normally, a new instance is returned by cloning the first non-immediate future returned as an item future. By passing a new instance as the &quot;return&quot; argument, the result will be put into the given instance. This can be used to return subclasses, or specific instances.</dd>
</dl>
<p>In each case, the main code block will be called once for each item in the list, passing in the item as the only argument:</p>

<pre>   $item_f = $code-&gt;( $item );
</pre>
<p>The expected return value from each item's future, and the value returned from the result future will differ in each function's case; they are documented below.</p>
<p>For similarity with perl's core &quot;map&quot; function, the item is also available aliased as $_.</p> <h3>fmap_concat</h3>
<pre>   $future = fmap_concat { CODE } ...;
</pre>
<p><i>Since version 0.14.</i></p>
<p>This version of &quot;fmap&quot; expects each item future to return a list of zero or more values, and the overall result will be the concatenation of all these results. It acts like a future-based equivalent to Perl's &quot;map&quot; operator.</p>
<p>The results are returned in the order of the original input values, not in the order their futures complete in. Because of the intermediate storage of &quot;ARRAY&quot; references and final flattening operation used to implement this behaviour, this function is slightly less efficient than &quot;fmap_scalar&quot; or &quot;fmap_void&quot; in cases where item futures are expected only ever to return one, or zero values, respectively.</p>
<p>This function is also available under the name of simply &quot;fmap&quot; to emphasise its similarity to perl's &quot;map&quot; keyword.</p> <h3>fmap_scalar</h3>
<pre>   $future = fmap_scalar { CODE } ...;
</pre>
<p><i>Since version 0.14.</i></p>
<p>This version of &quot;fmap&quot; acts more like the &quot;map&quot; functions found in Scheme or Haskell; it expects that each item future returns only one value, and the overall result will be a list containing these, in order of the original input items. If an item future returns more than one value the others will be discarded. If it returns no value, then &quot;undef&quot; will be substituted in its place so that the result list remains in correspondence with the input list.</p>
<p>This function is also available under the shorter name of &quot;fmap1&quot;.</p> <h3>fmap_void</h3>
<pre>   $future = fmap_void { CODE } ...;
</pre>
<p><i>Since version 0.14.</i></p>
<p>This version of &quot;fmap&quot; does not collect any results from its item futures, it simply waits for them all to complete. Its result future will provide no values.</p>
<p>While not a map in the strictest sense, this variant is still useful as a way to control concurrency of a function call iterating over a list of items, obtaining its results by some other means (such as side-effects on captured variables, or some external system).</p>
<p>This function is also available under the shorter name of &quot;fmap0&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
