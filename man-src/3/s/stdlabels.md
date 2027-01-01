---
title: "StdLabels(3)"
name: "stdlabels"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlabels/"
description: "StdLabels – Standard labeled libraries."
---

<p>StdLabels – Standard labeled libraries.</p> <h2>Module</h2>
<p>Module StdLabels</p> <h2>Documentation</h2>
<p>Module <b>StdLabels</b> <br/> : <b>sig end</b></p>

<p>Standard labeled libraries.</p>
<p>This meta-module provides versions of the <b>StdLabels.Array</b> , <b>StdLabels.Bytes</b> , <b>StdLabels.List</b> and <b>StdLabels.String</b> modules where function arguments are systematically labeled. It is intended to be opened at the top of source files, as shown below.</p>

<pre>     open StdLabels

     let to_upper = String.map ~f:Char.uppercase_ascii
     let seq len = List.init ~f:(fun i -&gt; i) ~len
     let everything = Array.create_matrix ~dimx:42 ~dimy:42 42
   
</pre>

<p><i>module Array :</i> <b>(module ArrayLabels)</b></p>

<p><i>module Bytes :</i> <b>(module BytesLabels)</b></p>

<p><i>module List :</i> <b>(module ListLabels)</b></p>

<p><i>module String :</i> <b>(module StringLabels)</b></p>
