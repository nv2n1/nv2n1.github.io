---
title: "MPIX_Comm_shrink(3)"
name: "mpix_comm_shrink"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpix_comm_shrink/"
description: "MPIX_Comm_shrink – Creates a new communitor from an existing communicator while excluding failed processes"
---

<p>MPIX_Comm_shrink – Creates a new communitor from an existing communicator while excluding failed processes</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPIX_Comm_shrink(MPI_Comm comm, MPI_Comm *newcomm)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm</b></dt> 
<dd>- communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>newcomm</b></dt> 
<dd>- new communicator (handle)  </dd>
</dl>
