---
title: "Domain.DLS(3)"
name: "domain-dls"
section: "3"
letter: "d"
url: "/docs/linux/man/3-domain-dls/"
description: "Domain.DLS – no description"
---

<p>Domain.DLS – no description</p> <h2>Module</h2>
<p>Module Domain.DLS</p> <h2>Documentation</h2>
<p>Module <b>DLS</b> <br/> : <b>sig end</b></p>

<p>Domain-local Storage</p>
<p><i>type</i> <b>'a</b> <i>key</i></p>

<p>Type of a DLS key</p>

<p><i>val new_key</i> : <b>?split_from_parent:('a -&gt; 'a) -&gt; (unit -&gt; 'a) -&gt; 'a key</b></p>

<p><b>new_key f</b> returns a new key bound to initialiser <b>f</b> for accessing domain-local variables.</p>
<p>If <b>split_from_parent</b> is not provided, the value for a new domain will be computed on-demand by the new domain: the first <b>get</b> call will call the initializer <b>f</b> and store that value.</p>
<p>Warning. <b>f</b> may be called several times if another call to <b>get</b> occurs during initialization on the same domain. Only the 'first' value computed will be used, the other now-useless values will be discarded. Your initialization function should support this situation, or contain logic to detect this case and fail.</p>
<p>If <b>split_from_parent</b> is provided, spawning a domain will derive the child value (for this key) from the parent value. This computation happens in the parent domain and it always happens, regardless of whether the child domain will use it. If the splitting function is expensive or requires child-side computation, consider using <b>'a Lazy.t key</b> :</p>

<pre>        let init () = ...

        let split_from_parent parent_value =
          ... parent-side computation ...;
          lazy (
            ... child-side computation ...
          )

        let key = Domain.DLS.new_key ~split_from_parent init

        let get () = Lazy.force (Domain.DLS.get key)
        
</pre>
<p>In this case a part of the computation happens on the child domain; in particular, it can access <b>parent_value</b> concurrently with the parent domain, which may require explicit synchronization to avoid data races.</p>

<p><i>val get</i> : <b>'a key -&gt; 'a</b></p>

<p><b>get k</b> returns <b>v</b> if a value <b>v</b> is associated to the key <b>k</b> on the calling domain's domain-local state. Sets <b>k</b> 's value with its initialiser and returns it otherwise.</p>

<p><i>val set</i> : <b>'a key -&gt; 'a -&gt; unit</b></p>

<p><b>set k v</b> updates the calling domain's domain-local state to associate the key <b>k</b> with value <b>v</b> . It overwrites any previous values associated to <b>k</b> , which cannot be restored later.</p>
