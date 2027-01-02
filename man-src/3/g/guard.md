---
title: "Guard(3)"
name: "guard"
section: "3"
letter: "g"
url: "/docs/linux/man/3-guard/"
description: "Guard – safe cleanup blocks"
---

<p>Guard – safe cleanup blocks</p> <h2>SYNOPSIS</h2>
<pre><code>   use Guard;
   
   # temporarily chdir to "/etc" directory, but make sure
   # to go back to "/" no matter how myfun exits:
   sub myfun {
      scope_guard { chdir "/" };
      chdir "/etc";
   
      code_that_might_die_or_does_other_fun_stuff;
   }
   # create an object that, when the last reference to it is gone,
   # invokes the given codeblock:
   my $guard = guard { print "destroyed!\n" };
   undef $guard; # probably destroyed here</code></pre><h2>DESCRIPTION</h2>
<p>This module implements so-called &quot;guards&quot;. A guard is something (usually an object) that &quot;guards&quot; a resource, ensuring that it is cleaned up when expected.</p>
<p>Specifically, this module supports two different types of guards: guard objects, which execute a given code block when destroyed, and scoped guards, which are tied to the scope exit.</p> <h2>FUNCTIONS</h2>
<p>This module currently exports the &quot;scope_guard&quot; and &quot;guard&quot; functions by default.</p>
<dl> 
<dt>scope_guard BLOCK</dt> 
 
<dt>scope_guard ($coderef)</dt> 
<dd>Registers a block that is executed when the current scope (block, function, method, eval etc.) is exited. <p>See the EXCEPTIONS section for an explanation of how exceptions (i.e. &quot;die&quot;) are handled inside guard blocks.</p> <p>The description below sounds a bit complicated, but that's just because &quot;scope_guard&quot; tries to get even corner cases &quot;right&quot;: the goal is to provide you with a rock solid clean up tool.</p> <p>The behaviour is similar to this code fragment:</p>  <pre>   eval ... code following scope_guard ...
   {
      local $@;
      eval BLOCK;
      eval { $Guard::DIED-&gt;() } if $@;
   }
   die if $@;
    </pre> <p>Except it is much faster, and the whole thing gets executed even when the BLOCK calls &quot;exit&quot;, &quot;goto&quot;, &quot;last&quot; or escapes via other means.</p> <p>If multiple BLOCKs are registered to the same scope, they will be executed in reverse order. Other scope-related things such as &quot;local&quot; are managed via the same mechanism, so variables &quot;local&quot;ised <i>after</i> calling &quot;scope_guard&quot; will be restored when the guard runs.</p> <p>Example: temporarily change the timezone for the current process, ensuring it will be reset when the &quot;if&quot; scope is exited:</p>  <pre>   use Guard;
   use POSIX ();
   if ($need_to_switch_tz) {
      # make sure we call tzset after $ENV{TZ} has been restored
      scope_guard { POSIX::tzset };
      # localise after the scope_guard, so it gets undone in time
      local $ENV{TZ} = &quot;Europe/London&quot;;
      POSIX::tzset;
      # do something with the new timezone
   }
    </pre> </dd> 
<dt>my $guard = guard BLOCK</dt> 
 
<dt>my $guard = guard ($coderef)</dt> 
<dd>Behaves the same as &quot;scope_guard&quot;, except that instead of executing the block on scope exit, it returns an object whose lifetime determines when the BLOCK gets executed: when the last reference to the object gets destroyed, the BLOCK gets executed as with &quot;scope_guard&quot;. <p>See the EXCEPTIONS section for an explanation of how exceptions (i.e. &quot;die&quot;) are handled inside guard blocks.</p> <p>Example: acquire a Coro::Semaphore for a second by registering a timer. The timer callback references the guard used to unlock it again. (Please ignore the fact that &quot;Coro::Semaphore&quot; has a &quot;guard&quot; method that does this already):</p>  <pre>   use Guard;
   use Coro::AnyEvent;
   use Coro::Semaphore;
   my $sem = new Coro::Semaphore;
   sub lock_for_a_second {
      $sem-&gt;down;
      my $guard = guard { $sem-&gt;up };
      Coro::AnyEvent::sleep 1;
      # $sem-&gt;up gets executed when returning
   }
    </pre> <p>The advantage of doing this with a guard instead of simply calling &quot;$sem-&gt;down&quot; in the callback is that you can opt not to create the timer, or your code can throw an exception before it can create the timer (or the thread gets canceled), or you can create multiple timers or other event watchers and only when the last one gets executed will the lock be unlocked. Using the &quot;guard&quot;, you do not have to worry about catching all the places where you have to unlock the semaphore.</p> </dd> 
<dt>$guard-&gt;cancel</dt> 
<dd>Calling this function will &quot;disable&quot; the guard object returned by the &quot;guard&quot; function, i.e. it will free the BLOCK originally passed to &quot;guard &quot;and will arrange for the BLOCK not to be executed. <p>This can be useful when you use &quot;guard&quot; to create a cleanup handler to be called under fatal conditions and later decide it is no longer needed.</p> </dd>
</dl> <h2>EXCEPTIONS</h2>
<p>Guard blocks should not normally throw exceptions (that is, &quot;die&quot;). After all, they are usually used to clean up after such exceptions. However, if something truly exceptional is happening, a guard block should of course be allowed to die. Also, programming errors are a large source of exceptions, and the programmer certainly wants to know about those.</p>
<p>Since in most cases, the block executing when the guard gets executed does not know or does not care about the guard blocks, it makes little sense to let containing code handle the exception.</p>
<p>Therefore, whenever a guard block throws an exception, it will be caught by Guard, followed by calling the code reference stored in $Guard::DIED (with $@ set to the actual exception), which is similar to how most event loops handle this case.</p>
<p>The default for $Guard::DIED is to call &quot;warn &quot;$@&quot;&quot;, i.e. the error is printed as a warning and the program continues.</p>
<p>The $@ variable will be restored to its value before the guard call in all cases, so guards will not disturb $@ in any way.</p>
<p>The code reference stored in $Guard::DIED should not die (behaviour is not guaranteed, but right now, the exception will simply be ignored).</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre> <h2>THANKS</h2>
<p>Thanks to Marco Maisenhelder, who reminded me of the $Guard::DIED solution to the problem of exceptions.</p> <h2>SEE ALSO</h2>
<p>Scope::Guard and Sub::ScopeFinalizer, which actually implement dynamically scoped guards only, not the lexically scoped guards that their documentation promises, and have a lot higher CPU, memory and typing overhead.</p>
<p>Hook::Scope, which has apparently never been finished and can corrupt memory when used.</p>
<p>Scope::Guard seems to have a big SEE ALSO section for even more modules like it.</p>
