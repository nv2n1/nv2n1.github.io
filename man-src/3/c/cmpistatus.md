---
title: "cmpistatus(3)"
name: "cmpistatus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmpistatus/"
description: "CMPIStatus – CMPIStatus class implementation"
---

<p>CMPIStatus – CMPIStatus class implementation</p> <h2>SYNOPSIS</h2>
<h3>Public Attributes</h3><p>CMPIrc rc; status code for operation. CMPIString * msg; String description for status code, when errors occur.</p> <h2>DESCRIPTION</h2>
<p>Native CMPIStatus implementation.</p>
<p>This is the native CMPIStatus implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIStatus object, however, it works independently from the management broker.</p>
<p>It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.</p> <h2>SEE ALSO</h2>
<p>Common Manageability Programming Interface (CMPI) - OpenGroup</p>
