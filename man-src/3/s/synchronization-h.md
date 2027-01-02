---
title: "Synchronization.h(3)"
name: "synchronization-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-synchronization-h/"
description: "include/Zycore/API/Synchronization.h"
---

<p>include/Zycore/API/Synchronization.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Defines.h&gt;
#include &lt;Zycore/Status.h&gt;</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZyanStatus ZyanCriticalSectionInitialize (ZyanCriticalSection *critical_section)
ZYCORE_EXPORT ZyanStatus ZyanCriticalSectionEnter (ZyanCriticalSection *critical_section)
ZYCORE_EXPORT ZyanBool ZyanCriticalSectionTryEnter (ZyanCriticalSection *critical_section)
ZYCORE_EXPORT ZyanStatus ZyanCriticalSectionLeave (ZyanCriticalSection *critical_section)
ZYCORE_EXPORT ZyanStatus ZyanCriticalSectionDelete (ZyanCriticalSection *critical_section)</code></pre><h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanCriticalSectionDelete (ZyanCriticalSection * critical_section)</h3>
<p>Deletes a critical section.</p>

<p><b>Parameters</b></p>
<p><i>critical_section</i> A pointer to the ZyanCriticalSection struct.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanCriticalSectionEnter (ZyanCriticalSection * critical_section)</h3>
<p>Enters a critical section.</p>

<p><b>Parameters</b></p>
<p><i>critical_section</i> A pointer to the ZyanCriticalSection struct.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanCriticalSectionInitialize (ZyanCriticalSection * critical_section)</h3>
<p>Initializes a critical section.</p>

<p><b>Parameters</b></p>
<p><i>critical_section</i> A pointer to the ZyanCriticalSection struct.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanCriticalSectionLeave (ZyanCriticalSection * critical_section)</h3>
<p>Leaves a critical section.</p>

<p><b>Parameters</b></p>
<p><i>critical_section</i> A pointer to the ZyanCriticalSection struct.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanBool</b> ZyanCriticalSectionTryEnter (ZyanCriticalSection * critical_section)</h3>
<p>Tries to enter a critical section.</p>

<p><b>Parameters</b></p>
<p><i>critical_section</i> A pointer to the ZyanCriticalSection struct.</p>
<p><b>Returns</b></p>
<p>Returns ZYAN_TRUE if the critical section was successfully entered or ZYAN_FALSE, if not.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
