---
title: "qlob.pl(1)"
name: "qlob-pl"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qlob-pl/"
description: "qlob.pl – run quick mursaki compare"
---

<p>qlob.pl -- run quick mursaki compare</p> <h2>SYNOPSIS</h2>
<p>qlob.pl [options] {genome list...}</p><p>qlob is a frontend to murasaki (through qsub if it's available). It automatically generates an output name for you based on the input files, sets a more reasonable memory limit, runs the job, and generates dot-plot outputs.</p><p>In addition to the standard Murasaki options (see murasaki --help), qlob supports some some options of its own:</p><pre><code> Options:
  -P           uses an old pattern of 11111100100001111100000100101111
  --target=&lt;hostname&gt;  requests the job be run on hostname
  -n|--name    name for the job (allows overwriting of old output)
  -m|--mem     specifies a memory requirement to pass to qsub (default 4gb)
  --mpi=N      use MPI across N machines (sets ppn=4 also)
  --myrinet    require myrinet nodes
  --kogfile=&lt;file&gt; Run filter.pl to score alignment using &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>This program</b> runs several sequences through murasaki. When run on an hpc machine it submits the job via qsub.</p>
