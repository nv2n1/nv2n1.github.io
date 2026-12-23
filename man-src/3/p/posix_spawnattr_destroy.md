---
title: "posix_spawnattr_destroy(3)"
name: "posix_spawnattr_destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_spawnattr_destroy/"
description: "posix_spawnattr_destroy, posix_spawnattr_init – destroy and initialize spawn attributes object (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_spawnattr_destroy, posix_spawnattr_init – destroy and initialize spawn attributes object (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;spawn.h&gt;
int posix_spawnattr_destroy(posix_spawnattr_t *attr);
int posix_spawnattr_init(posix_spawnattr_t *attr);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_spawnattr_destroy</i>() function shall destroy a spawn attributes object. A destroyed <i>attr</i> attributes object can be reinitialized using <i>posix_spawnattr_init</i>(); the results of otherwise referencing the object after it has been destroyed are undefined. An implementation may cause <i>posix_spawnattr_destroy</i>() to set the object referenced by <i>attr</i> to an invalid value.</p>
<p>The <i>posix_spawnattr_init</i>() function shall initialize a spawn attributes object <i>attr</i> with the default value for all of the individual attributes used by the implementation. Results are undefined if <i>posix_spawnattr_init</i>() is called specifying an already initialized <i>attr</i> attributes object.</p>
<p>A spawn attributes object is of type <b>posix_spawnattr_t</b> (defined in <i>&lt;spawn.h&gt;</i>) and is used to specify the inheritance of process attributes across a spawn operation. POSIX.1‐2008 does not define comparison or assignment operators for the type <b>posix_spawnattr_t</b>.</p>
<p>Each implementation shall document the individual attributes it uses and their default values unless these values are defined by POSIX.1‐2008. Attributes not defined by POSIX.1‐2008, their default values, and the names of the associated functions to get and set those attribute values are implementation-defined.</p>
<p>The resulting spawn attributes object (possibly modified by setting individual attribute values), is used to modify the behavior of <i>posix_spawn</i>() or <i>posix_spawnp</i>(). After a spawn attributes object has been used to spawn a process by a call to a <i>posix_spawn</i>() or <i>posix_spawnp</i>(), any function affecting the attributes object (including destruction) shall not affect any process that has been spawned in this way.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>posix_spawnattr_destroy</i>() and <i>posix_spawnattr_init</i>() shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>posix_spawnattr_init</i>() function shall fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory exists to initialize the spawn attributes object.</dd>
</dl>
<p>The <i>posix_spawnattr_destroy</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by attr is invalid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>These functions are part of the Spawn option and need not be provided on all implementations.</p> <h2>RATIONALE</h2>
<p>The original spawn interface proposed in POSIX.1‐2008 defined the attributes that specify the inheritance of process attributes across a spawn operation as a structure. In order to be able to separate optional individual attributes under their appropriate options (that is, the <i>spawn-schedparam</i> and <i>spawn-schedpolicy</i> attributes depending upon the Process Scheduling option), and also for extensibility and consistency with the newer POSIX interfaces, the attributes interface has been changed to an opaque data type. This interface now consists of the type <b>posix_spawnattr_t</b>, representing a spawn attributes object, together with associated functions to initialize or destroy the attributes object, and to set or get each individual attribute. Although the new object-oriented interface is more verbose than the original structure, it is simple to use, more extensible, and easy to implement.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_spawn</i>()</i>, <i><i>posix_spawnattr_getsigdefault</i>()</i>, <i><i>posix_spawnattr_getflags</i>()</i>, <i><i>posix_spawnattr_getpgroup</i>()</i>, <i><i>posix_spawnattr_getschedparam</i>()</i>, <i><i>posix_spawnattr_getschedpolicy</i>()</i>, <i><i>posix_spawnattr_getsigmask</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;spawn.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
