---
title: "Gearman::Job(3)"
name: "gearman-job"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-job/"
description: "Gearman::Job – Job in gearman distributed job system"
---

<p>Gearman::Job – Job in gearman distributed job system</p> <h2>DESCRIPTION</h2>
<p><i>Gearman::Job</i> is the object that's handed to the worker subrefs</p> <h2>METHODS</h2> <h3>set_status($numerator, $denominator)</h3>
<p>Updates the status of the job (most likely, a long-running job) and sends it back to the job server. <i>$numerator</i><i></i> and <i></i><i>$denominator</i><i></i> should represent the percentage completion of the job.</p> <h3><b>argref()</b></h3> <h3><b>arg()</b></h3>
<p><b>return</b> the scalar argument that the client sent to the job server.</p> <h3><b>handle()</b></h3>
<p><b>return</b> handle</p>
