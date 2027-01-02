---
title: "rocm-target-arch(1)"
name: "rocm-target-arch"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm-target-arch/"
description: "rocm-target-arch – rocm-target-arch"
---

<p>rocm-target-arch – rocm-target-arch</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>Usage: bin/rocm-target-arch [ <b>--dist</b> &lt;dist&gt; ] [ <b>--sep</b> &lt;sep&gt; ]</dd> 
 
<dd>Package build helper for determining ROCm target architectures.</dd> 
 
<dd>These architectures come from central lists which are maintained per-distribution by the Debian ROCm Team. If no list exists for the current distribution, then the list for Debian's unstable or 'sid' distribution is used as a fallback.</dd> 
 
<dd>The distribution is read from debian/changelog. If the distribution is 'unstable' or 'experimental' and the build host is Ubuntu, 'ubuntu-devel' is used instead. This can be overriden with the <b>--dist</b> option.</dd> 
 
<dd>If the <b>--reduce</b> option is used, then if any build dependency, or one of its dependencies, listed in debian/control has a X-ROCm-GPU-Architecture attribute, then the list of target architectures will be correspondingly reduced. This will entail a call to dpkg-checkbuilddeps.</dd> 
 
<dd>The default separator is the space character ' '. This can be overriden with <b>--sep</b>. The separator can be an arbitrary string.</dd> 
 
<dd>If the environment variable ROCM_TARGET_ARCH_FIXED is set to a spaceseparated of architectures, then that list will be emitted instead. This can be useful to package maintainers who might want quick local builds with fewer or just architecture during development, without having to modify d/rules. This can also be useful to Salsa CI.</dd> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>--dist</b> &lt;dist&gt;</dt> 
<dd>Emit list for &lt;dist&gt; instead</dd> 
<dt><b>--sep</b> &lt;sep&gt;</dt> 
<dd>When emitting the list, use &lt;sep&gt; as separator</dd> 
<dt><b>--reduce</b></dt> 
<dd>Reduce list of supported architectures as per the B-Ds.</dd>
</dl>
