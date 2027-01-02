---
title: "Coro::Select(3)"
name: "coro-select"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-select/"
description: "Coro::Select – a (slow but coro-aware) replacement for CORE::select"
---

<p>Coro::Select – a (slow but coro-aware) replacement for CORE::select</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::Select;          # replace select globally (be careful, see below)
 use Core::Select 'select'; # only in this module
 use Coro::Select ();       # use Coro::Select::select</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to create a fully working replacement for perl's &quot;select&quot; built-in, using &quot;AnyEvent&quot; watchers to do the job, so other threads can run in parallel to any select user. As many libraries that only have a blocking API do not use global variables and often use select (or IO::Select), this effectively makes most such libraries &quot;somewhat&quot; non-blocking w.r.t. other threads.</p>
<p>This implementation works fastest when only very few bits are set in the fd set(s).</p>
<p>To be effective globally, this module must be &quot;use&quot;'d before any other module that uses &quot;select&quot;, so it should generally be the first module &quot;use&quot;'d in the main program. Note that overriding &quot;select&quot; globally might actually cause problems, as some &quot;AnyEvent&quot; backends use &quot;select&quot; themselves, and asking AnyEvent to use Coro::Select, which in turn asks AnyEvent will not quite work.</p>
<p>You can also invoke it from the commandline as &quot;perl -MCoro::Select&quot;.</p>
<p>To override select only for a single module (e.g. &quot;Net::DBus::Reactor&quot;), use a code fragment like this to load it:</p>

<pre>   {
      package Net::DBus::Reactor;
      use Coro::Select qw(select);
      use Net::DBus::Reactor;
   }
</pre>
<p>Some modules (notably POE::Loop::Select) directly call &quot;CORE::select&quot;. For these modules, we need to patch the opcode table by sandwiching it between calls to &quot;Coro::Select::patch_pp_sselect&quot; and &quot;Coro::Select::unpatch_pp_sselect&quot;:</p>

<pre> BEGIN {
    use Coro::Select ();
    Coro::Select::patch_pp_sselect;
    require evil_poe_module_using_CORE::SELECT;
    Coro::Select::unpatch_pp_sselect;
 }
</pre> <h2>BUGS</h2>
<p>For performance reasons, Coro::Select's select function might not properly detect bad file descriptors (but relying on EBADF is inherently non-portable).</p> <h2>SEE ALSO</h2>
<p>Coro::LWP.</p> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
