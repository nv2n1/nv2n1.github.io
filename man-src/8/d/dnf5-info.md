---
title: "dnf5-info(8)"
name: "dnf5-info"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-info/"
description: "dnf5-info – Info Command"
---

<p>dnf5-info – Info Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 info [options] [&lt;package-spec-NI&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Prints detailed information about packages based on the provided parameters.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--showduplicates</b></b></dt> 
<dd> <pre>Show all versions of the packages, not only the latest one.</pre>  </dd>
</dl><dl> 
<dt><b><b>--installed-from-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Filters installed packages by the ID of the repository they were installed from.</pre>  </dd>
</dl><dl> 
<dt><b><b>--installed</b></b></dt> 
<dd> <pre>List only installed packages.</pre>  </dd> 
<dt><b><b>--available</b></b></dt> 
<dd> <pre>List only available packages.</pre>  </dd> 
<dt><b><b>--extras</b></b></dt> 
<dd> <pre>List only extras: packages installed on the system that are not available in any known repository.</pre>  </dd> 
<dt><b><b>--obsoletes</b></b></dt> 
<dd> <pre>List only packages installed on the system that are obsoleted by packages in any known repository.</pre>  </dd> 
<dt><b><b>--recent</b></b></dt> 
<dd> <pre>List only packages recently added to the repositories.</pre>  </dd> 
<dt><b><b>--upgrades</b></b></dt> 
<dd> <pre>List only available upgrades for installed packages.</pre>  </dd> 
<dt><b><b>--autoremove</b></b></dt> 
<dd> <pre>List only packages that will be removed by the autoremove command.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 info</b></b></dt> 
<dd> <pre>Display detailed information about installed and available packages.</pre>  </dd> 
<dt><b><b>dnf5 info --recent gnome*</b></b></dt> 
<dd> <pre>Print information about recent packages whose names start with <b>gnome</b>.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
