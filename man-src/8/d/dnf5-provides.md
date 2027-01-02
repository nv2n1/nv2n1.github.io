---
title: "dnf5-provides(8)"
name: "dnf5-provides"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-provides/"
description: "dnf5-provides – Provides Command"
---

<p>dnf5-provides – Provides Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 provides [global options] &lt;package-spec-PFB&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>provides</b> command in <b>DNF5</b> finds the packages providing the given <b>&lt;package-spec-PFB&gt;</b>.</p> <h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 provides tito</b></b></dt> 
<dd> <pre>Outputs which packages provide the command <b>tito</b>.</pre>  </dd> 
<dt><b><b>dnf5 provides /usr/bin/tito</b></b></dt> 
<dd> <pre>Outputs which package provides the file <b>/usr/bin/tito</b></pre>  </dd> 
<dt><b><b>dnf5 provides zless</b></b></dt> 
<dd> <pre>There is no <b>Provides</b> for zless but a package that contains <b>zless</b> exist.
Outputs the package that provides the file <b>/usr/bin/zless</b></pre>  </dd>
</dl><p><b>Note:</b></p> <p>New behavior: if one or more packages are not found by provides DNF5 will now return exit code 1 and list all provides that do not match at the end of the output.</p><dl> 
<dt><b><b>dnf5 provides rpm nonexistent_package</b></b></dt> 
<dd> <pre>Output provides for <b>rpm</b> and inform in <b>stderr</b> that <b>nonexistent_package</b>
did not match any result.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
