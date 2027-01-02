---
title: "Coro::Storable(3)"
name: "coro-storable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-storable/"
description: "Coro::Storable – offer a more fine-grained Storable interface"
---

<p>Coro::Storable – offer a more fine-grained Storable interface</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::Storable;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a few functions from the Storable module in a way so that it cede's more often. Some applications (such as the Deliantra game server) sometimes need to load large Storable objects without blocking the server for a long time.</p>
<p>This is being implemented by using a perlio layer that feeds only small amounts of data (4096 bytes per call) into Storable, and &quot;Coro::cede&quot;'ing regularly (at most 100 times per second by default, though).</p>
<p>As Storable is not reentrant, this module also wraps most functions of the Storable module so that only one freeze or thaw is done at any one moment (and recursive invocations are not currently supported).</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$ref = thaw $pst</dt> 
<dd>Retrieve an object from the given $pst, which must have been created with &quot;Coro::Storable::freeze&quot; or &quot;Storable::store_fd&quot;/&quot;Storable::store&quot; (sorry, but Storable uses incompatible formats for disk/mem objects). <p>This function will cede regularly.</p> </dd> 
<dt>$pst = freeze $ref</dt> 
<dd>Freeze the given scalar into a Storable object. It uses the same format as &quot;Storable::store_fd&quot;. <p>This functino will cede regularly.</p> </dd> 
<dt>$pst = nfreeze $ref</dt> 
<dd>Same as &quot;freeze&quot; but is compatible to &quot;Storable::nstore_fd&quot; (note the &quot;n&quot;).</dd> 
<dt>$pst = blocking_freeze $ref</dt> 
<dd>Same as &quot;freeze&quot; but is guaranteed to block. This is useful e.g. in &quot;Coro::Util::fork_eval&quot; when you want to serialise a data structure for use with the &quot;thaw&quot; function for this module. You cannot use &quot;Storable::freeze&quot; for this as Storable uses incompatible formats for memory and file images, and this module uses file images.</dd> 
<dt>$pst = blocking_nfreeze $ref</dt> 
<dd>Same as &quot;blocking_freeze&quot; but uses &quot;nfreeze&quot; internally.</dd> 
<dt>$guard = guard</dt> 
<dd>Acquire the Storable lock, for when you want to call Storable yourself. <p>Note that this module already wraps all Storable functions, so there is rarely the need to do this yourself.</p> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
