---
title: "AnyEvent::FAQ(3)"
name: "anyevent-faq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-faq/"
description: "AnyEvent::FAQ – frequently asked questions"
---

<p>AnyEvent::FAQ – frequently asked questions</p> <h2>FAQs</h2>
<p>The newest version of this document can be found at &lt;http://pod.tst.eu/http://cvs.schmorp.de/AnyEvent/lib/AnyEvent/FAQ.pod&gt;.</p> <h3>My program exits before doing anything, what's going on?</h3>
<p>Programmers new to event-based programming often forget that you can actually do other stuff while &quot;waiting&quot; for an event to occur and therefore forget to actually wait when they do not, in fact, have anything else to do.</p>
<p>Here is an example:</p>

<pre>   use AnyEvent;
   my $timer = AnyEvent-&gt;timer (after =&gt; 5, cb =&gt; sub { say &quot;hi&quot; });
</pre>
<p>The expectation might be for the program to print &quot;hi&quot; after 5 seconds and then probably to exit. However, if you run this, your program will exit almost instantly: Creating the timer does not wait for it, instead the &quot;timer&quot; method returns immediately and perl executes the rest of the program. But there is nothing left to execute, so perl exits.</p>
<p>To force AnyEvent to wait for something, use a condvar:</p>

<pre>   use AnyEvent;
   my $quit_program = AnyEvent-&gt;condvar;
   my $timer = AnyEvent-&gt;timer (after =&gt; 5, cb =&gt; sub { $quit_program-&gt;send });
   $quit_program-&gt;recv;
</pre>
<p>Here the program doesn't immediately exit, because it first waits for the &quot;quit_program&quot; condition.</p>
<p>In most cases, your main program should call the event library &quot;loop&quot; function directly:</p>

<pre>   use EV;
   use AnyEvent;
   ...
   EV::loop;
</pre> <h3>Why is my &quot;tcp_connect&quot; callback never called?</h3>
<p>Tricky: &quot;tcp_connect&quot; (and a few other functions in AnyEvent::Socket) is critically sensitive to the caller context.</p>
<p>In void context, it will just do its thing and eventually call the callback. In any other context, however, it will return a special &quot;guard&quot; object - when it is destroyed (e.g. when you don't store it but throw it away), tcp_connect will no longer try to connect or call any callbacks.</p>
<p>Often this happens when the &quot;tcp_connect&quot; call is at the end of a function:</p>

<pre>   sub do_connect {
      tcp_connect &quot;www.example.com&quot;, 80, sub {
         ... lengthy code
      };
   }
</pre>
<p>Then the caller decides whether there is a void context or not. One can avoid these cases by explicitly returning nothing:</p>

<pre>   sub do_connect {
      tcp_connect &quot;www.example.com&quot;, 80, sub {
         ... lengthy code
      };
      () # return nothing
   }
</pre> <h3>Why do some backends use a lot of CPU in &quot;AE::cv-&gt;recv&quot;?</h3>
<p>Many people try out this simple program, or its equivalent:</p>

<pre>   use AnyEvent;
   AnyEvent-&gt;condvar-&gt;recv;
</pre>
<p>They are then shocked to see that this basically idles with the Perl backend, but uses 100% CPU with the EV backend, which is supposed to be sooo efficient.</p>
<p>The key to understand this is to understand that the above program is actually <i>buggy</i>: Nothing calls &quot;-&gt;send&quot; on the condvar, ever. Worse, there are no event watchers whatsoever. Basically, it creates a deadlock: there is no way to make progress, this program doesn't do anything useful, and this will not change in the future: it is already an ex-parrot.</p>
<p>Some backends react to this by freezing, some by idling, and some do a 100% CPU loop.</p>
<p>Since this program is not useful (and behaves as documented with all backends, as AnyEvent makes no CPU time guarantees), this shouldn't be a big deal: as soon as your program actually implements <i>something</i>, the CPU usage will be normal.</p> <h3>Why does this FAQ not deal with AnyEvent::Handle questions?</h3>
<p>Because AnyEvent::Handle has a NONFAQ on its own that already deals with common issues.</p> <h3>How can I combine Win32::GUI applications with AnyEvent?</h3>
<p>Well, not in the same OS thread, that's for sure :) What you can do is create another ithread (or fork) and run AnyEvent inside that thread, or better yet, run all your GUI code in a second ithread.</p>
<p>For example, you could load Win32::GUI and AnyEvent::Util, then create a portable socketpair for GUI-&gt;AnyEvent communication.</p>
<p>Then fork/create a new ithread, in there, create a Window and send the &quot;$WINDOW-&gt;{-Handle}&quot; to the AnyEvent ithread so it can &quot;PostMessage&quot;.</p>
<p>GUI to AnyEvent communication could work by pushing some data into a Thread::Queue and writing a byte into the socket. The AnyEvent watcher on the other side will then look at the queue.</p>
<p>AnyEvent to GUI communications can also use a Thread::Queue, but to wake up the GUI thread, it would instead use &quot;Win32::GUI::PostMessage $WINDOW, 1030, 0, &quot;&quot;&quot;, and the GUI thread would listen for these messages by using &quot;$WINDOW-&gt;Hook (1030 (), sub { ... })&quot;.</p> <h3>My callback dies and...</h3>
<p>It must not - part of the contract betwene AnyEvent and user code is that callbacks do not throw exceptions (and don't do even more evil things, such as using &quot;last&quot; outside a loop :). If your callback might die sometimes, you need to use &quot;eval&quot;.</p>
<p>If you want to track down such a case and you can reproduce it, you can enable wrapping (by calling &quot;AnyEvent::Debug::wrap&quot; or by setting &quot;PERL_ANYEVENT_DEBUG_WRAP=1&quot; before starting your program). This will wrap every callback into an eval and will report any exception complete with a backtrace and some information about which watcher died, where it was created and so on.</p> <h2>Author</h2>
<p>Marc Lehmann &lt;schmorp@schmorp.de&gt;.</p>
