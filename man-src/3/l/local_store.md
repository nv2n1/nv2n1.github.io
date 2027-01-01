---
title: "Local_store(3)"
name: "local_store"
section: "3"
letter: "l"
url: "/docs/linux/man/3-local_store/"
description: "Local_store – This module provides some facilities for creating references (and hash tables) which can easily be snapshotted and restored to an arbitrary version."
---

<p>Local_store – This module provides some facilities for creating references (and hash tables) which can easily be snapshotted and restored to an arbitrary version.</p> <h2>Module</h2>
<p>Module Local_store</p> <h2>Documentation</h2>
<p>Module <b>Local_store</b> <br/> : <b>sig end</b></p>

<p>This module provides some facilities for creating references (and hash tables) which can easily be snapshotted and restored to an arbitrary version.</p>
<p>It is used throughout the frontend (read: typechecker), to register all (well, hopefully) the global state. Thus making it easy for tools like Merlin to go back and forth typechecking different files.</p>

 <h3>Creators</h3>
<p><i>val s_ref</i> : <b>'a -&gt; 'a ref</b></p>
<p>Similar to <b>ref</b> , except the allocated reference is registered into the store.</p>

<p><i>val s_table</i> : <b>('a -&gt; 'b) -&gt; 'a -&gt; 'b ref</b></p>
<p>Used to register hash tables. Those also need to be placed into refs to be easily swapped out, but one can't just &quot;snapshot&quot; the initial value to create fresh instances, so instead an initializer is required.</p>
<p>Use it like this:</p>
<pre>      let my_table = s_table Hashtbl.create 42
    
</pre>

 <h3>State management</h3>
<p>Note: all the following functions are currently unused inside the compiler codebase. Merlin is their only user at the moment.</p>
<p><i>type store</i></p>

<p><i>val fresh</i> : <b>unit -&gt; store</b></p>
<p>Returns a fresh instance of the store.</p>
<p>The first time this function is called, it snapshots the value of all the registered references, later calls to <b>fresh</b> will return instances initialized to those values.</p>

<p><i>val with_store</i> : <b>store -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>

<p><b>with_store s f</b> resets all the registered references to the value they have in <b>s</b> for the run of <b>f</b> . If <b>f</b> updates any of the registered refs, <b>s</b> is updated to remember those changes.</p>

<p><i>val reset</i> : <b>unit -&gt; unit</b></p>
<p>Resets all the references to the initial snapshot (i.e. to the same values that new instances start with).</p>

<p><i>val is_bound</i> : <b>unit -&gt; bool</b></p>
<p>Returns <b>true</b> when a store is active (i.e. when called from the callback passed to <b>Local_store.with_store</b> ), <b>false</b> otherwise.</p>
