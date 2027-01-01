---
title: "MoreLabels(3)"
name: "morelabels"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels/"
description: "MoreLabels – Extra labeled libraries."
---

<p>MoreLabels – Extra labeled libraries.</p> <h2>Module</h2>
<p>Module MoreLabels</p> <h2>Documentation</h2>
<p>Module <b>MoreLabels</b> <br/> : <b>sig end</b></p>

<p>Extra labeled libraries.</p>
<p>This meta-module provides labelized versions of the <b>MoreLabels.Hashtbl</b> , <b>MoreLabels.Map</b> and <b>MoreLabels.Set</b> modules.</p>
<p>This module is intended to be used through <b>open MoreLabels</b> which replaces <b>MoreLabels.Hashtbl</b> , <b>MoreLabels.Map</b> , and <b>MoreLabels.Set</b> with their labeled counterparts.</p>
<p>For example:</p>
<pre>     open MoreLabels

     Hashtbl.iter ~f:(fun ~key ~data -&gt; g key data) table
   
</pre>

<p><i>module Hashtbl :</i> <b>sig end</b></p>

<p><i>module Map :</i> <b>sig end</b></p>

<p><i>module Set :</i> <b>sig end</b></p>
