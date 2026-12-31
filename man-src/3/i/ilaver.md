---

title: "ilaver(3)"
name: "ilaver"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilaver/"
description: "ilaver – ilaver: LAPACK version"
---

<p>ilaver – ilaver: LAPACK version</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ilaver (vers_major, vers_minor, vers_patch) ILAVER returns the LAPACK version.</p> <h2>Function Documentation</h2> <h3>subroutine ilaver (integer vers_major, integer vers_minor, integer vers_patch)</h3>
<p><b>ILAVER</b> returns the LAPACK version.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  This subroutine returns the LAPACK version.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VERS_MAJOR</i> VERS_MAJOR is INTEGER return the lapack major version
<br/>
<i>VERS_MINOR</i> VERS_MINOR is INTEGER return the lapack minor version from the major version
<br/>
<i>VERS_PATCH</i> VERS_PATCH is INTEGER return the lapack patch version from the minor version</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
