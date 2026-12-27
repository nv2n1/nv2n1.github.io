---
title: "destroy(3)"
name: "destroy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy/"
description: "destroy – Destroy one or more windows"
---

<p>destroy – Destroy one or more windows</p> <h2>SYNOPSIS</h2>
<p>destroy ?window window ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command deletes the windows given by the <i>window</i> arguments, plus all of their descendants. If a <i>window</i> “.” is deleted then all windows will be destroyed and the application will (normally) exit. The <i>window</i>s are destroyed in order, and if an error occurs in destroying a window the command aborts without destroying the remaining windows. No error is returned if <i>window</i> does not exist.</p> <h2>EXAMPLE</h2>
<p>Destroy all checkbuttons that are direct children of the given widget:</p> <pre>proc killCheckbuttonChildren {parent} {
   foreach w [winfo children $parent] {
      if {[winfo class $w] eq &quot;Checkbutton&quot;} {
         <b>destroy</b> $w
      }
   }
}</pre> <h2>KEYWORDS</h2>
<p>application, destroy, window</p>
