---
title: "qemu-cpu-models(7)"
name: "qemu-cpu-models"
section: "7"
letter: "q"
url: "/docs/linux/man/7-qemu-cpu-models/"
description: "qemu-cpu-models – QEMU CPU Models"
---

<p>qemu-cpu-models – QEMU CPU Models</p> <h2>SYNOPSIS</h2>
<pre><code>QEMU CPU Modelling Infrastructure manual</code></pre><h2>DESCRIPTION</h2> <h3>Recommendations for KVM CPU model configuration on x86 hosts</h3>
<p>The information that follows provides recommendations for configuring CPU models on x86 hosts. The goals are to maximise performance, while protecting guest OS against various CPU hardware flaws, and optionally enabling live migration between hosts with heterogeneous CPU models.</p> <h3>Two ways to configure CPU models with QEMU / KVM</h3> <dl> 
<dt>1.</dt> 
<dd><b>Host passthrough</b> <p>This passes the host CPU model features, model, stepping, exactly to the guest. Note that KVM may filter out some host CPU model features if they cannot be supported with virtualization. Live migration is unsafe when this mode is used as libvirt / QEMU cannot guarantee a stable CPU is exposed to the guest across hosts. This is the recommended CPU to use, provided live migration is not required.</p> </dd> 
<dt>2.</dt> 
<dd><b>Named model</b> <p>QEMU comes with a number of predefined named CPU models, that typically refer to specific generations of hardware released by Intel and AMD. These allow the guest VMs to have a degree of isolation from the host CPU, allowing greater flexibility in live migrating between hosts with differing hardware. @end table</p> </dd>
</dl><p>In both cases, it is possible to optionally add or remove individual CPU features, to alter what is presented to the guest by default.</p>
<p>Libvirt supports a third way to configure CPU models known as &quot;Host model&quot;. This uses the QEMU &quot;Named model&quot; feature, automatically picking a CPU model that is similar the host CPU, and then adding extra features to approximate the host model as closely as possible. This does not guarantee the CPU family, stepping, etc will precisely match the host CPU, as they would with &quot;Host passthrough&quot;, but gives much of the benefit of passthrough, while making live migration safe.</p> <h3>ABI compatibility levels for CPU models</h3>
<p>The x86_64 architecture has a number of ABI compatibility levels &lt;https://gitlab.com/x86-psABIs/x86-64-ABI/&gt; defined. Traditionally most operating systems and toolchains would only target the original baseline ABI. It is expected that in future OS and toolchains are likely to target newer ABIs. The table that follows illustrates which ABI compatibility levels can be satisfied by the QEMU CPU models. Note that the table only lists the long term stable CPU model versions (eg Haswell-v4). In addition to what is listed, there are also many CPU model aliases which resolve to a different CPU model version, depending on the machine type is in use.</p> <h3>x86-64 ABI compatibility levels</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Model</td> <td style="border-right-style: solid;">baseline</td> <td style="border-right-style: solid;">v2</td> <td style="border-right-style: solid;">v3</td> <td>v4</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">486-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Broadwell-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Broadwell-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Broadwell-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Broadwell-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Cascadelake-Server-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Cascadelake-Server-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Cascadelake-Server-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Cascadelake-Server-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Cascadelake-Server-v5</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Conroe-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Cooperlake-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Cooperlake-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Denverton-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Denverton-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Denverton-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Dhyana-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Dhyana-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-Genoa-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-Milan-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-Milan-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-Rome-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-Rome-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-Rome-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-Rome-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EPYC-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">GraniteRapids-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Haswell-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Haswell-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Haswell-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Haswell-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Icelake-Server-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Icelake-Server-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Icelake-Server-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Icelake-Server-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Icelake-Server-v5</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Icelake-Server-v6</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IvyBridge-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IvyBridge-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">KnightsMill-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Nehalem-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Nehalem-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Opteron_G1-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Opteron_G2-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Opteron_G3-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Opteron_G4-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Opteron_G5-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Penryn-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SandyBridge-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SandyBridge-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SapphireRapids-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SapphireRapids-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Client-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Client-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Client-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Client-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Server-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Server-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Server-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Server-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Skylake-Server-v5</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td>✅</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Snowridge-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Snowridge-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Snowridge-v3</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Snowridge-v4</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Westmere-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Westmere-v2</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">athlon-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">core2duo-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">coreduo-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">kvm32-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">kvm64-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">n270-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pentium-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pentium2-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pentium3-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">phenom-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">qemu32-v1</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">qemu64-v1</td> <td style="border-right-style: solid;">✅</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Preferred CPU models for Intel x86 hosts</h3>
<p>The following CPU models are preferred for use on Intel hosts. Administrators / applications are recommended to use the CPU model that matches the generation of the host CPUs in use. In a deployment with a mixture of host CPU models between machines, if live migration compatibility is required, use the newest CPU model that is compatible across all desired hosts.</p> <dl> 
<dt><b><b>DiamondRapids</b></b></dt> 
<dd>Intel Xeon Processor (DiamondRapids, 2026) <p>This does not include SMT but allows the module (dual core module - DCM) and die (core building block - CBB) topology levels. The cache hierarchy is L1 i/d cache per thread, L2 cache per module, and L3 cache per die, which can be emulated using the smp-cache option:</p> </dd>
</dl> 
<pre>-machine smp-cache.0.cache=l1d,smp-cache.0.topology=thread,\
         smp-cache.1.cache=l1i,smp-cache.1.topology=thread,\
         smp-cache.2.cache=l2,smp-cache.2.topology=module,\
         smp-cache.3.cache=l3,smp-cache.3.topology=die
</pre>
<dl> 
<dt><b><b>ClearwaterForest</b></b></dt> 
<dd>Intel Xeon Processor (ClearwaterForest, 2025)</dd> 
<dt><b><b>SierraForest</b>, <b>SierraForest-v2</b></b></dt> 
<dd>Intel Xeon Processor (SierraForest, 2024), SierraForest-v2 mitigates the GDS and RFDS vulnerabilities with stepping 3.</dd> 
<dt><b><b>GraniteRapids</b>, <b>GraniteRapids-v2</b></b></dt> 
<dd>Intel Xeon Processor (GraniteRapids, 2024)</dd> 
<dt><b><b>Cascadelake-Server</b>, <b>Cascadelake-Server-noTSX</b></b></dt> 
<dd>Intel Xeon Processor (Cascade Lake, 2019), with &quot;stepping&quot; levels 6 or 7 only. (The Cascade Lake Xeon processor with <i>stepping 5 is</i> <i>vulnerable to MDS variants</i>.)</dd> 
<dt><b><b>Skylake-Server</b>, <b>Skylake-Server-IBRS</b>, <b>Skylake-Server-IBRS-noTSX</b></b></dt> 
<dd>Intel Xeon Processor (Skylake, 2016)</dd> 
<dt><b><b>Skylake-Client</b>, <b>Skylake-Client-IBRS</b>, <b>Skylake-Client-noTSX-IBRS}</b></b></dt> 
<dd>Intel Core Processor (Skylake, 2015)</dd> 
<dt><b><b>Broadwell</b>, <b>Broadwell-IBRS</b>, <b>Broadwell-noTSX</b>, <b>Broadwell-noTSX-IBRS</b></b></dt> 
<dd>Intel Core Processor (Broadwell, 2014)</dd> 
<dt><b><b>Haswell</b>, <b>Haswell-IBRS</b>, <b>Haswell-noTSX</b>, <b>Haswell-noTSX-IBRS</b></b></dt> 
<dd>Intel Core Processor (Haswell, 2013)</dd> 
<dt><b><b>IvyBridge</b>, <b>IvyBridge-IBR</b></b></dt> 
<dd>Intel Xeon E3-12xx v2 (Ivy Bridge, 2012)</dd> 
<dt><b><b>SandyBridge</b>, <b>SandyBridge-IBRS</b></b></dt> 
<dd>Intel Xeon E312xx (Sandy Bridge, 2011)</dd> 
<dt><b><b>Westmere</b>, <b>Westmere-IBRS</b></b></dt> 
<dd>Westmere E56xx/L56xx/X56xx (Nehalem-C, 2010)</dd> 
<dt><b><b>Nehalem</b>, <b>Nehalem-IBRS</b></b></dt> 
<dd>Intel Core i7 9xx (Nehalem Class Core i7, 2008)</dd> 
<dt><b><b>Penryn</b></b></dt> 
<dd>Intel Core 2 Duo P9xxx (Penryn Class Core 2, 2007)</dd> 
<dt><b><b>Conroe</b></b></dt> 
<dd>Intel Celeron_4x0 (Conroe/Merom Class Core 2, 2006)</dd>
</dl><h3>Important CPU features for Intel x86 hosts</h3>
<p>The following are important CPU features that should be used on Intel x86 hosts, when available in the host CPU. Some of them require explicit configuration to enable, as they are not included by default in some, or all, of the named CPU models listed above. In general all of these features are included if using &quot;Host passthrough&quot; or &quot;Host model&quot;.</p> <dl> 
<dt><b><b>pcid</b></b></dt> 
<dd>Recommended to mitigate the cost of the Meltdown (CVE-2017-5754) fix. <p>Included by default in Haswell, Broadwell &amp; Skylake Intel CPU models.</p> <p>Should be explicitly turned on for Westmere, SandyBridge, and IvyBridge Intel CPU models. Note that some desktop/mobile Westmere CPUs cannot support this feature.</p> </dd> 
<dt><b><b>spec-ctrl</b></b></dt> 
<dd>Required to enable the Spectre v2 (CVE-2017-5715) fix. <p>Included by default in Intel CPU models with -IBRS suffix.</p> <p>Must be explicitly turned on for Intel CPU models without -IBRS suffix.</p> <p>Requires the host CPU microcode to support this feature before it can be used for guest CPUs.</p> </dd> 
<dt><b><b>stibp</b></b></dt> 
<dd>Required to enable stronger Spectre v2 (CVE-2017-5715) fixes in some operating systems. <p>Must be explicitly turned on for all Intel CPU models.</p> <p>Requires the host CPU microcode to support this feature before it can be used for guest CPUs.</p> </dd> 
<dt><b><b>ssbd</b></b></dt> 
<dd>Required to enable the CVE-2018-3639 fix. <p>Not included by default in any Intel CPU model.</p> <p>Must be explicitly turned on for all Intel CPU models.</p> <p>Requires the host CPU microcode to support this feature before it can be used for guest CPUs.</p> </dd> 
<dt><b><b>pdpe1gb</b></b></dt> 
<dd>Recommended to allow guest OS to use 1GB size pages. <p>Not included by default in any Intel CPU model.</p> <p>Should be explicitly turned on for all Intel CPU models.</p> <p>Note that not all CPU hardware will support this feature.</p> </dd> 
<dt><b><b>md-clear</b></b></dt> 
<dd>Required to confirm the MDS (CVE-2018-12126, CVE-2018-12127, CVE-2018-12130, CVE-2019-11091) fixes. <p>Not included by default in any Intel CPU model.</p> <p>Must be explicitly turned on for all Intel CPU models.</p> <p>Requires the host CPU microcode to support this feature before it can be used for guest CPUs.</p> </dd> 
<dt><b><b>mds-no</b></b></dt> 
<dd>Recommended to inform the guest OS that the host is <i>not</i> vulnerable to any of the MDS variants ([MFBDS] CVE-2018-12130, [MLPDS] CVE-2018-12127, [MSBDS] CVE-2018-12126). <p>This is an MSR (Model-Specific Register) feature rather than a CPUID feature, therefore it will not appear in the Linux <b>/proc/cpuinfo</b> in the host or guest. Instead, the host kernel uses it to populate the MDS vulnerability file in <b>sysfs</b>.</p> <p>So it should only be enabled for VMs if the host reports @code{Not affected} in the <b>/sys/devices/system/cpu/vulnerabilities/mds</b> file.</p> </dd> 
<dt><b><b>taa-no</b></b></dt> 
<dd>Recommended to inform the guest that the host is <b>not</b> vulnerable to CVE-2019-11135, TSX Asynchronous Abort (TAA). <p>This is also an MSR feature, therefore it does not show up in the Linux <b>/proc/cpuinfo</b> in the host or guest.</p> <p>It should only be enabled for VMs if the host reports <b>Not affected</b> in the <b>/sys/devices/system/cpu/vulnerabilities/tsx_async_abort</b> file.</p> </dd> 
<dt><b><b>tsx-ctrl</b></b></dt> 
<dd>Recommended to inform the guest that it can disable the Intel TSX (Transactional Synchronization Extensions) feature; or, if the processor is vulnerable, use the Intel VERW instruction (a processor-level instruction that performs checks on memory access) as a mitigation for the TAA vulnerability. (For details, refer to Intel's deep dive into MDS &lt;https://software.intel.com/security-software-guidance/insights/deep-dive-intel-analysis-microarchitectural-data-sampling&gt;.) <p>Expose this to the guest OS if and only if: (a) the host has TSX enabled; <i>and</i> (b) the guest has <b>rtm</b> CPU flag enabled.</p> <p>By disabling TSX, KVM-based guests can avoid paying the price of mitigating TSX-based attacks.</p> <p>Note that <b>tsx-ctrl</b> is also an MSR feature, therefore it does not show up in the Linux <b>/proc/cpuinfo</b> in the host or guest.</p> <p>To validate that Intel TSX is indeed disabled for the guest, there are two ways: (a) check for the <i>absence</i> of <b>rtm</b> in the guest's <b>/proc/cpuinfo</b>; or (b) the <b>/sys/devices/system/cpu/vulnerabilities/tsx_async_abort</b> file in the guest should report <b>Mitigation: TSX disabled</b>.</p> </dd> 
<dt><b><b>bhi-no</b></b></dt> 
<dd>Recommended to inform the guest that the host is <b>not</b> vulnerable to CVE-2022-0001, Branch History Injection (BHI). <p>This is also an MSR feature, therefore it does not show up in the Linux <b>/proc/cpuinfo</b> in the host or guest.</p> <p>It should only be enabled for VMs if the host reports <b>BHI: Not affected</b> in the <b>/sys/devices/system/cpu/vulnerabilities/spectre_v2</b> file.</p> </dd> 
<dt><b><b>gds-no</b></b></dt> 
<dd>Recommended to inform the guest that the host is <b>not</b> vulnerable to CVE-2022-40982, Gather Data Sampling (GDS). <p>This is also an MSR feature, therefore it does not show up in the Linux <b>/proc/cpuinfo</b> in the host or guest.</p> <p>It should only be enabled for VMs if the host reports <b>Not affected</b> in the <b>/sys/devices/system/cpu/vulnerabilities/gather_data_sampling</b> file.</p> </dd> 
<dt><b><b>rfds-no</b></b></dt> 
<dd>Recommended to inform the guest that the host is <b>not</b> vulnerable to CVE-2023-28746, Register File Data Sampling (RFDS). <p>This is also an MSR feature, therefore it does not show up in the Linux <b>/proc/cpuinfo</b> in the host or guest.</p> <p>It should only be enabled for VMs if the host reports <b>Not affected</b> in the <b>/sys/devices/system/cpu/vulnerabilities/reg_file_data_sampling</b> file.</p> </dd>
</dl><h3>Preferred CPU models for AMD x86 hosts</h3>
<p>The following CPU models are preferred for use on AMD hosts. Administrators / applications are recommended to use the CPU model that matches the generation of the host CPUs in use. In a deployment with a mixture of host CPU models between machines, if live migration compatibility is required, use the newest CPU model that is compatible across all desired hosts.</p> <dl> 
<dt><b><b>EPYC</b>, <b>EPYC-IBPB</b></b></dt> 
<dd>AMD EPYC Processor (2017)</dd> 
<dt><b><b>Opteron_G5</b></b></dt> 
<dd>AMD Opteron 63xx class CPU (2012)</dd> 
<dt><b><b>Opteron_G4</b></b></dt> 
<dd>AMD Opteron 62xx class CPU (2011)</dd> 
<dt><b><b>Opteron_G3</b></b></dt> 
<dd>AMD Opteron 23xx (Gen 3 Class Opteron, 2009)</dd> 
<dt><b><b>Opteron_G2</b></b></dt> 
<dd>AMD Opteron 22xx (Gen 2 Class Opteron, 2006)</dd> 
<dt><b><b>Opteron_G1</b></b></dt> 
<dd>AMD Opteron 240 (Gen 1 Class Opteron, 2004)</dd>
</dl><h3>Important CPU features for AMD x86 hosts</h3>
<p>The following are important CPU features that should be used on AMD x86 hosts, when available in the host CPU. Some of them require explicit configuration to enable, as they are not included by default in some, or all, of the named CPU models listed above. In general all of these features are included if using &quot;Host passthrough&quot; or &quot;Host model&quot;.</p> <dl> 
<dt><b><b>ibpb</b></b></dt> 
<dd>Required to enable the Spectre v2 (CVE-2017-5715) fix. <p>Included by default in AMD CPU models with -IBPB suffix.</p> <p>Must be explicitly turned on for AMD CPU models without -IBPB suffix.</p> <p>Requires the host CPU microcode to support this feature before it can be used for guest CPUs.</p> </dd> 
<dt><b><b>stibp</b></b></dt> 
<dd>Required to enable stronger Spectre v2 (CVE-2017-5715) fixes in some operating systems. <p>Must be explicitly turned on for all AMD CPU models.</p> <p>Requires the host CPU microcode to support this feature before it can be used for guest CPUs.</p> </dd> 
<dt><b><b>virt-ssbd</b></b></dt> 
<dd>Required to enable the CVE-2018-3639 fix <p>Not included by default in any AMD CPU model.</p> <p>Must be explicitly turned on for all AMD CPU models.</p> <p>This should be provided to guests, even if amd-ssbd is also provided, for maximum guest compatibility.</p> <p>Note for some QEMU / libvirt versions, this must be force enabled when when using &quot;Host model&quot;, because this is a virtual feature that doesn't exist in the physical host CPUs.</p> </dd> 
<dt><b><b>amd-ssbd</b></b></dt> 
<dd>Required to enable the CVE-2018-3639 fix <p>Not included by default in any AMD CPU model.</p> <p>Must be explicitly turned on for all AMD CPU models.</p> <p>This provides higher performance than <b>virt-ssbd</b> so should be exposed to guests whenever available in the host. <b>virt-ssbd</b> should none the less also be exposed for maximum guest compatibility as some kernels only know about <b>virt-ssbd</b>.</p> </dd> 
<dt><b><b>amd-no-ssb</b></b></dt> 
<dd>Recommended to indicate the host is not vulnerable CVE-2018-3639 <p>Not included by default in any AMD CPU model.</p> <p>Future hardware generations of CPU will not be vulnerable to CVE-2018-3639, and thus the guest should be told not to enable its mitigations, by exposing amd-no-ssb. This is mutually exclusive with virt-ssbd and amd-ssbd.</p> </dd> 
<dt><b><b>pdpe1gb</b></b></dt> 
<dd>Recommended to allow guest OS to use 1GB size pages <p>Not included by default in any AMD CPU model.</p> <p>Should be explicitly turned on for all AMD CPU models.</p> <p>Note that not all CPU hardware will support this feature.</p> </dd>
</dl><h3>Default x86 CPU models</h3>
<p>The default QEMU CPU models are designed such that they can run on all hosts. If an application does not wish to do perform any host compatibility checks before launching guests, the default is guaranteed to work.</p>
<p>The default CPU models will, however, leave the guest OS vulnerable to various CPU hardware flaws, so their use is strongly discouraged. Applications should follow the earlier guidance to setup a better CPU configuration, with host passthrough recommended if live migration is not needed.</p> <dl> 
<dt><b><b>qemu32</b>, <b>qemu64</b></b></dt> 
<dd>QEMU Virtual CPU version 2.5+ (32 &amp; 64 bit variants)</dd>
</dl><p><b>qemu64</b> is used for x86_64 guests and <b>qemu32</b> is used for i686 guests, when no <b>-cpu</b> argument is given to QEMU, or no <b>&lt;cpu&gt;</b> is provided in libvirt XML.</p> <h3>Other non-recommended x86 CPUs</h3>
<p>The following CPUs models are compatible with most AMD and Intel x86 hosts, but their usage is discouraged, as they expose a very limited featureset, which prevents guests having optimal performance.</p> <dl> 
<dt><b><b>kvm32</b>, <b>kvm64</b></b></dt> 
<dd>Common KVM processor (32 &amp; 64 bit variants). <p>Legacy models just for historical compatibility with ancient QEMU versions.</p> </dd> 
<dt><b><b>486</b>, <b>athlon</b>, <b>phenom</b>, <b>coreduo</b>, <b>core2duo</b>, <b>n270</b>, <b>pentium</b>, <b>pentium2</b>, <b>pentium3</b></b></dt> 
<dd>Various very old x86 CPU models, mostly predating the introduction of hardware assisted virtualization, that should thus not be required for running virtual machines.</dd>
</dl><h3>Syntax for configuring CPU models</h3>
<p>The examples below illustrate the approach to configuring the various CPU models / features in QEMU and libvirt.</p> <h3>QEMU command line</h3>
<p>Host passthrough:</p> 
<pre>qemu-system-x86_64 -cpu host
</pre>
<p>Host passthrough with feature customization:</p> 
<pre>qemu-system-x86_64 -cpu host,vmx=off,...
</pre>
<p>Named CPU models:</p> 
<pre>qemu-system-x86_64 -cpu Westmere
</pre>
<p>Named CPU models with feature customization:</p> 
<pre>qemu-system-x86_64 -cpu Westmere,pcid=on,...
</pre>
<h3>Libvirt guest XML</h3>
<p>Host passthrough:</p> 
<pre>&lt;cpu mode='host-passthrough'/&gt;
</pre>
<p>Host passthrough with feature customization:</p> 
<pre>&lt;cpu mode='host-passthrough'&gt;
    &lt;feature name=&quot;vmx&quot; policy=&quot;disable&quot;/&gt;
    ...
&lt;/cpu&gt;
</pre>
<p>Host model:</p> 
<pre>&lt;cpu mode='host-model'/&gt;
</pre>
<p>Host model with feature customization:</p> 
<pre>&lt;cpu mode='host-model'&gt;
    &lt;feature name=&quot;vmx&quot; policy=&quot;disable&quot;/&gt;
    ...
&lt;/cpu&gt;
</pre>
<p>Named model:</p> 
<pre>&lt;cpu mode='custom'&gt;
    &lt;model name=&quot;Westmere&quot;/&gt;
&lt;/cpu&gt;
</pre>
<p>Named model with feature customization:</p> 
<pre>&lt;cpu mode='custom'&gt;
    &lt;model name=&quot;Westmere&quot;/&gt;
    &lt;feature name=&quot;pcid&quot; policy=&quot;require&quot;/&gt;
    ...
&lt;/cpu&gt;
</pre>
<h3>Supported CPU model configurations on MIPS hosts</h3>
<p>QEMU supports variety of MIPS CPU models:</p> <h3>Supported CPU models for MIPS32 hosts</h3>
<p>The following CPU models are supported for use on MIPS32 hosts. Administrators / applications are recommended to use the CPU model that matches the generation of the host CPUs in use. In a deployment with a mixture of host CPU models between machines, if live migration compatibility is required, use the newest CPU model that is compatible across all desired hosts.</p> <dl> 
<dt><b><b>mips32r6-generic</b></b></dt> 
<dd>MIPS32 Processor (Release 6, 2015)</dd> 
<dt><b><b>P5600</b></b></dt> 
<dd>MIPS32 Processor (P5600, 2014)</dd> 
<dt><b><b>M14K</b>, <b>M14Kc</b></b></dt> 
<dd>MIPS32 Processor (M14K, 2009)</dd> 
<dt><b><b>74Kf</b></b></dt> 
<dd>MIPS32 Processor (74K, 2007)</dd> 
<dt><b><b>34Kf</b></b></dt> 
<dd>MIPS32 Processor (34K, 2006)</dd> 
<dt><b><b>24Kc</b>, <b>24KEc</b>, <b>24Kf</b></b></dt> 
<dd>MIPS32 Processor (24K, 2003)</dd> 
<dt><b><b>4Kc</b>, <b>4Km</b>, <b>4KEcR1</b>, <b>4KEmR1</b>, <b>4KEc</b>, <b>4KEm</b></b></dt> 
<dd>MIPS32 Processor (4K, 1999)</dd>
</dl><h3>Supported CPU models for MIPS64 hosts</h3>
<p>The following CPU models are supported for use on MIPS64 hosts. Administrators / applications are recommended to use the CPU model that matches the generation of the host CPUs in use. In a deployment with a mixture of host CPU models between machines, if live migration compatibility is required, use the newest CPU model that is compatible across all desired hosts.</p> <dl> 
<dt><b><b>I6400</b></b></dt> 
<dd>MIPS64 Processor (Release 6, 2014)</dd> 
<dt><b><b>Loongson-2E</b></b></dt> 
<dd>MIPS64 Processor (Loongson 2, 2006)</dd> 
<dt><b><b>Loongson-2F</b></b></dt> 
<dd>MIPS64 Processor (Loongson 2, 2008)</dd> 
<dt><b><b>Loongson-3A1000</b></b></dt> 
<dd>MIPS64 Processor (Loongson 3, 2010)</dd> 
<dt><b><b>Loongson-3A4000</b></b></dt> 
<dd>MIPS64 Processor (Loongson 3, 2018)</dd> 
<dt><b><b>mips64dspr2</b></b></dt> 
<dd>MIPS64 Processor (Release 2, 2006)</dd> 
<dt><b><b>MIPS64R2-generic</b>, <b>5KEc</b>, <b>5KEf</b></b></dt> 
<dd>MIPS64 Processor (Release 2, 2002)</dd> 
<dt><b><b>20Kc</b></b></dt> 
<dd>MIPS64 Processor (20K, 2000</dd> 
<dt><b><b>5Kc</b>, <b>5Kf</b></b></dt> 
<dd>MIPS64 Processor (5K, 1999)</dd> 
<dt><b><b>VR5432</b></b></dt> 
<dd>MIPS64 Processor (VR, 1998)</dd> 
<dt><b><b>R4000</b></b></dt> 
<dd>MIPS64 Processor (MIPS III, 1991)</dd>
</dl><h3>Supported CPU models for nanoMIPS hosts</h3>
<p>The following CPU models are supported for use on nanoMIPS hosts. Administrators / applications are recommended to use the CPU model that matches the generation of the host CPUs in use. In a deployment with a mixture of host CPU models between machines, if live migration compatibility is required, use the newest CPU model that is compatible across all desired hosts.</p> <dl> 
<dt><b><b>I7200</b></b></dt> 
<dd>MIPS I7200 (nanoMIPS, 2018)</dd>
</dl><h3>Preferred CPU models for MIPS hosts</h3>
<p>The following CPU models are preferred for use on different MIPS hosts:</p> <dl> 
<dt><b><b>MIPS III</b></b></dt> 
<dd>R4000</dd> 
<dt><b><b>MIPS32R2</b></b></dt> 
<dd>34Kf</dd> 
<dt><b><b>MIPS64R6</b></b></dt> 
<dd>I6400</dd> 
<dt><b><b>nanoMIPS</b></b></dt> 
<dd>I7200</dd>
</dl><h2>SEE ALSO</h2>
<p>The HTML documentation of QEMU for more precise information and Linux user mode emulator invocation.</p> <h2>Author</h2>
<p>The QEMU Project developers</p> <h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
