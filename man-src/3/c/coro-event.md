---
title: "Coro::Event(3)"
name: "coro-event"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-event/"
description: "Coro::Event – do events the coro-way, with Event"
---

<p>Coro::Event – do events the coro-way, with Event</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 use Coro::Event;
 sub keyboard : Coro {
    my $w = Coro::Event-&gt;io(fd =&gt; \*STDIN, poll =&gt; 'r');
    while() {
       print "cmd&gt; ";
       my $ev = $w-&gt;next; my $cmd = &lt;STDIN&gt;;
       unloop unless $cmd ne "";
       print "data&gt; ";
       my $ev = $w-&gt;next; my $data = &lt;STDIN&gt;;
    }
 }
 loop;
 # wait for input on stdin for one second
 Coro::Event::do_io (fd =&gt; \*STDIN, timeout =&gt; 1) &amp; Event::Watcher::R
    or die "no input received";
 # use a separate thread for event processing, if impossible in main:
 Coro::async { Event::loop };</code></pre><h2>DESCRIPTION</h2>
<p>This module enables you to create programs using the powerful Event model (and module), while retaining the linear style known from simple or threaded programs.</p>
<p>This module provides a method and a function for every watcher type (<i>flavour</i>) (see Event). The only difference between these and the watcher constructors from Event is that you do not specify a callback function - it will be managed by this module.</p>
<p>Your application should just create all necessary threads and then call &quot;Event::loop&quot;.</p>
<p>Please note that even programs or modules (such as Coro::Handle) that use &quot;traditional&quot; event-based/continuation style will run more efficient with this module then when using only Event.</p> <h2>WARNING</h2>
<p>Please note that Event does not support multithreading. That means that you <b>MUST NOT</b> block in an event callback. Again: In Event callbacks, you <i>must never ever</i> call a Coro function that blocks the current thread.</p>
<p>While this seems to work superficially, it will eventually cause memory corruption and often results in deadlocks.</p>
<p>Best practise is to always use <b>Coro::unblock_sub</b> for your callbacks.</p> <h2>SEMANTICS</h2>
<p>Whenever Event blocks (e.g. in a call to &quot;one_event&quot;, &quot;loop&quot; etc.), this module cede's to all other threads with the same or higher priority. When any threads of lower priority are ready, it will not block but run one of them and then check for events.</p>
<p>The effect is that coroutines with the same or higher priority than the blocking coroutine will keep Event from checking for events, while coroutines with lower priority are being run, but Event checks for new events after every cede. Note that for this to work you actually need to run the event loop in some thread.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$w = Coro::Event-&gt;flavour (args...)</dt> 
<dd>Create and return a watcher of the given type. <p>Examples:</p>  <pre>  my $reader = Coro::Event-&gt;io (fd =&gt; $filehandle, poll =&gt; 'r');
  $reader-&gt;next;
    </pre> </dd> 
<dt>$w-&gt;next</dt> 
<dd>Wait for and return the next event of the event queue of the watcher. The returned event objects support two methods only: &quot;hits&quot; and &quot;got&quot;, both of which return integers: the number this watcher was hit for this event, and the mask of poll events received.</dd> 
<dt>do_flavour args...</dt> 
<dd>Create a watcher of the given type and immediately call its next method, returning the event. <p>This is less efficient then calling the constructor once and the next method often, but it does save typing sometimes.</p> </dd> 
<dt>sweep</dt> 
<dd>Similar to Event::one_event and Event::sweep: The idle task is called once (this has the effect of jumping back into the Event loop once to serve new events). <p>The reason this function exists is that you sometimes want to serve events while doing other work. Calling &quot;Coro::cede&quot; does not work because &quot;cede&quot; implies that the current coroutine is runnable and does not call into the Event dispatcher.</p> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
