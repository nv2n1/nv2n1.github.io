---
title: "Domain(3)"
name: "domain"
section: "3"
letter: "d"
url: "/docs/linux/man/3-domain/"
description: "Domain – Domains."
---

<p>Domain – Domains.</p> <h2>Module</h2>
<p>Module Domain</p> <h2>Documentation</h2>
<p>Module <b>Domain</b> <br/> : <b>sig end</b></p>

<p>Domains.</p>
<p>See 'Parallel programming' chapter in the manual.</p>

<p><b>Since</b> 5.0</p>

<p><b>Alert unstable.</b> The Domain interface may change in incompatible ways in the future.</p>

<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p>A domain of type <b>'a t</b> runs independently, eventually producing a result of type 'a, or an exception</p>

<p><i>val spawn</i> : <b>(unit -&gt; 'a) -&gt; 'a t</b></p>

<p><b>spawn f</b> creates a new domain that runs in parallel with the current domain.</p>

<p><b>Raises Failure</b> if the program has insufficient resources to create another domain.</p>

<p><i>val join</i> : <b>'a t -&gt; 'a</b></p>

<p><b>join d</b> blocks until domain <b>d</b> runs to completion. If <b>d</b> results in a value, then that is returned by <b>join d</b> . If <b>d</b> raises an uncaught exception, then that is re-raised by <b>join d</b> .</p>

<p><i>type id</i> = private <b>int</b></p>

<p>Domains have unique integer identifiers</p>

<p><i>val get_id</i> : <b>'a t -&gt; id</b></p>

<p><b>get_id d</b> returns the identifier of the domain <b>d</b></p>

<p><i>val self</i> : <b>unit -&gt; id</b></p>

<p><b>self ()</b> is the identifier of the currently running domain</p>

<p><i>val before_first_spawn</i> : <b>(unit -&gt; unit) -&gt; unit</b></p>

<p><b>before_first_spawn f</b> registers <b>f</b> to be called before the first domain is spawned by the program. The functions registered with <b>before_first_spawn</b> are called on the main (initial) domain. The functions registered with <b>before_first_spawn</b> are called in 'first in, first out' order: the oldest function added with <b>before_first_spawn</b> is called first.</p>

<p><b>Raises Invalid_argument</b> if the program has already spawned a domain.</p>

<p><i>val at_exit</i> : <b>(unit -&gt; unit) -&gt; unit</b></p>

<p><b>at_exit f</b> registers <b>f</b> to be called when the current domain exits. Note that <b>at_exit</b> callbacks are domain-local and only apply to the calling domain. The registered functions are called in 'last in, first out' order: the function most recently added with <b>at_exit</b> is called first. An example:</p>

<pre>let temp_file_key = Domain.DLS.new_key (fun _ -&gt;
  let tmp = snd (Filename.open_temp_file &quot;&quot; &quot;&quot;) in
  Domain.at_exit (fun () -&gt; close_out_noerr tmp);
  tmp)
    
</pre>
<p>The snippet above creates a key that when retrieved for the first time will open a temporary file and register an <b>at_exit</b> callback to close it, thus guaranteeing the descriptor is not leaked in case the current domain exits.</p>

<p><i>val cpu_relax</i> : <b>unit -&gt; unit</b></p>
<p>If busy-waiting, calling cpu_relax () between iterations will improve performance on some CPU architectures</p>

<p><i>val is_main_domain</i> : <b>unit -&gt; bool</b></p>

<p><b>is_main_domain ()</b> returns true if called from the initial domain.</p>

<p><i>val recommended_domain_count</i> : <b>unit -&gt; int</b></p>
<p>The recommended maximum number of domains which should be running simultaneously (including domains already running).</p>
<p>The value returned is at least <b>1</b> .</p>

<p><i>val self_index</i> : <b>unit -&gt; int</b></p>
<p>The index of the current domain. It is an integer unique among currently-running domains, in the interval <b>0; N-1</b> where N is the peak number of domains running simultaneously so far.</p>
<p>The index of a terminated domain may be reused for a new domain. Use <b>(Domain.self () :&gt; int)</b> instead for an identifier unique among all domains ever created by the program.</p>

<p><b>Since</b> 5.3</p>

<p><i>module DLS :</i> <b>sig end</b></p>
