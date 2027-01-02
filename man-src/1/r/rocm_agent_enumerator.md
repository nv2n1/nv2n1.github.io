---
title: "rocm_agent_enumerator(1)"
name: "rocm_agent_enumerator"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm_agent_enumerator/"
description: "rocm_agent_enumerator – list all available AMD GCN ISA"
---

<p>rocm_agent_enumerator – list all available AMD GCN ISA</p> <h2>SYNOPSIS</h2>
<pre><code>rocm_agent_enumerator</code></pre><h2>DESCRIPTION</h2>
<p><b>rocm_agent_enumerator</b> uses four different ways to generate the list of available AMD Graphics Core Next ISA:</p>
<p>1. ROCM_TARGET_LST : a user defined environment variable, set to the path and filename where to find the &quot;target.lst&quot; file. This can be used in an install environment with sandbox, where execution of &quot;rocminfo&quot; is not possible.</p>
<p>2. target.lst : user-supplied text file, in the same folder as &quot;rocm_agent_enumerator&quot;. This is used in a container setting where ROCm stack may usually not available.</p>
<p>3. rocminfo : a tool shipped with this script to enumerate GPU agents available on a working ROCm stack.</p>
<p>4. lspci : enumerate PCI bus and locate supported devices from a hard-coded lookup table.</p>
