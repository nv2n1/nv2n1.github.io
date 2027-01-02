---
title: "gthbssmbuild(1)"
name: "gthbssmbuild"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gthbssmbuild/"
description: "gthbssmbuild – build splice site model"
---

<p>gthbssmbuild – build splice site model</p> <h2>SYNOPSIS</h2>
<pre><code>gthbssmbuild [option ...] genomic_file cDNA_file</code></pre><h2>DESCRIPTION</h2>
<p>Build a BSSM file from a directory tree containing the training data.</p> <h2>OPTIONS</h2>
<p><b>-bssmfile</b></p>
<p>specify name of BSSM file to store parameters in default: undefined</p>
<p><b>-datapath</b></p>
<p>specify root of species-specific training data directory tree default: undefined</p>
<p><b>-gtdonor</b></p>
<p>train GT donor model default: no</p>
<p><b>-gcdonor</b></p>
<p>train GC donor model default: no</p>
<p><b>-agacceptor</b></p>
<p>train AG acceptor model default: no</p>
<p><b>-gzip</b></p>
<p>use gzip’ed input files default: no</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
