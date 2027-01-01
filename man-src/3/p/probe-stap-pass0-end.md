---
title: "probe::stap.pass0.end(3)"
name: "probe-stap-pass0-end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass0-end/"
description: "probe::stap.pass0.end – Finished stap pass0 (parsing command line arguments)"
---

<p>probe::stap.pass0.end – Finished stap pass0 (parsing command line arguments)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass0.end </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass0.end fires just before the <b>gettimeofday</b> call for pass1.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
