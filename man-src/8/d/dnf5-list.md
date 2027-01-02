---
title: "dnf5-list(8)"
name: "dnf5-list"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-list/"
description: "dnf5-list – List Command"
---

<p>dnf5-list – List Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 list [options] [&lt;package-spec-NI&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Prints lists of packages based on the provided parameters.</p>
<p>If terminal is available, list of the packages is colored, packages available for reinstall are (by default) colored with bold green and packages available for upgrade with bold blue. This behavior can be adjusted in <b>dnf5.conf(5)</b> via <i>color_list_available_upgrade</i> and <i>color_list_available_reinstall</i> options.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b><b>--json</b></b></dt> 
<dd> <pre>Request JSON output format.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 list</b></b></dt> 
<dd> <pre>List installed and available packages.</pre>  </dd> 
<dt><b><b>dnf5 list --available --showduplicates</b></b></dt> 
<dd> <pre>List all available packages, including all available versions.</pre>  </dd> 
<dt><b><b>dnf5 list kernel*</b></b></dt> 
<dd> <pre>List installed and available packages whose names start with <b>kernel</b>.</pre>  </dd>
</dl><h2>JSON OUTPUT</h2>
<p><b>dnf5 list --json</b></p>
<p>The command returns a JSON object with the following structure:</p> <ul> <li>keys represent a section of the “pretty” CLI output</li> <li>values represent the packages in that section as an array of objects with the following structure:</li>
</ul> <ul> <li><b>name</b> (string): package name</li> <li><b>arch</b> (string): package architecture</li> <li><b>evr</b> (string): available update version</li> <li><b>repository</b> (string): repository ID from which the update is available</li> <li><b>obsoletes</b> (array): (only for the “Obsoleting packages” section) list of the packages that obsolete this package (they have the same structure as above, omitting <b>obsoletes</b>)</li>
</ul>
<h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
