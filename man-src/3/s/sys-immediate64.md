---
title: "Sys.Immediate64(3)"
name: "sys-immediate64"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-immediate64/"
description: "Sys.Immediate64 – no description"
---

<p>Sys.Immediate64 – no description</p> <h2>Module</h2>
<p>Module Sys.Immediate64</p> <h2>Documentation</h2>
<p>Module <b>Immediate64</b> <br/> : <b>sig end</b></p>

<p>This module allows to define a type <b>t</b> with the <b>immediate64</b> attribute. This attribute means that the type is immediate on 64 bit architectures. On other architectures, it might or might not be immediate.</p>
<p><i>module type Non_immediate =</i> <b>sig end</b></p>

<p><i>module type Immediate =</i> <b>sig end</b></p>

<p><i>module Make :</i> <b>(Immediate : Immediate) (Non_immediate : Non_immediate) -&gt; sig end</b></p>
