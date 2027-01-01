---
title: "fi_version(3)"
name: "fi_version"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fi_version/"
description: "fi_version – Version of the library interfaces"
---

<p>fi_version – Version of the library interfaces</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;rdma/fabric.h&gt;
uint32_t fi_version(void);
FI_MAJOR(version)
FI_MINOR(version)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This call returns the current version of the library interfaces. The version includes major and minor numbers. These may be extracted from the returned value using the FI_MAJOR() and FI_MINOR() macros.</p> <h2>NOTES</h2>
<p>The library may support older versions of the interfaces.</p> <h2>RETURN VALUE</h2>
<p>Returns the current library version. The upper 16-bits of the version correspond to the major number, and the lower 16-bits correspond with the minor number.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), fi_getinfo(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
