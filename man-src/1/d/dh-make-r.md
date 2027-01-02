---
title: "dh-make-R(1)"
name: "dh-make-r"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-make-r/"
description: "dh-make-R – prepare Debian packaging for an original source archive of R software"
---

<p>dh-make-R – prepare Debian packaging for an original source archive of R software</p> <h2>SYNOPSIS</h2>
<pre><code>dh-make-R [--help] [--team TEAM] [--repo REPO] [--tests TEST1[,TEST2]]</code></pre><h2>DESCRIPTION</h2>
<p>dh-make-R is a tool to convert a regular source code package with R code (from CRAN, BioConductor or other source) into one formatted according to the requirements of the Debian R Policy. Dh-make-R must be invoked within a directory containing the source code.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this help message.</dd> 
<dt><b>--team</b></dt> 
<dd>Generate default maintainer, uploaders, VCS URLs for the given packaging team. Understood values are &quot;science&quot; and &quot;med&quot; for debian-science and debian-med respectively.</dd> 
<dt><b>--repo</b></dt> 
<dd>Set the R repository (used in the package name), overriding automatic detection.</dd>
</dl>
<p><b>--tests</b> Comma-separated list of test templates to generate. Understood</p>
<dl> 
 
<dd>values are &quot;generic&quot; (run tests/*.[Rr]), &quot;run-unit-test&quot; (installs tests as documentation, can be run outside autopkgtest), &quot;bioc&quot; (runs BiocGenerics::testPackage) and &quot;vignette&quot; (attempts to rebuild documentation).</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille.</p>
