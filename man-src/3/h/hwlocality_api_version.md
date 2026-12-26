---

title: "hwlocality_api_version(3)"
name: "hwlocality_api_version"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwlocality_api_version/"
description: "hwlocality_api_version – API version"
---

<p>hwlocality_api_version – API version</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define HWLOC_API_VERSION 0x00020c00
#define HWLOC_COMPONENT_ABI 7</code></pre><h3>Functions</h3><pre><code>unsigned hwloc_get_api_version (void)</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define HWLOC_API_VERSION 0x00020c00</h3>
<p>Indicate at build time which hwloc API version is being used. This number is updated to (X&lt;&lt;16)+(Y&lt;&lt;8)+Z when a new release X.Y.Z actually modifies the API.</p>

<p>Users may check for available features at build time using this number (see <b>How do I handle API changes?</b>).</p>

<p><b>Note</b></p>
<p>This should not be confused with HWLOC_VERSION, the library version. Two stable releases of the same series usually have the same <b>HWLOC_API_VERSION</b> even if their HWLOC_VERSION are different.</p> <h3>#define HWLOC_COMPONENT_ABI 7</h3>
<p>Current component and plugin ABI version (see <b>hwloc/plugins.h</b>).</p> <h2>Function Documentation</h2> <h3>unsigned hwloc_get_api_version (void )</h3>
<p>Indicate at runtime which hwloc API version was used at build time. Should be <b>HWLOC_API_VERSION</b> if running on the same version.</p>

<p><b>Returns</b></p>
<p>the build-time version number.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
