---
title: "dnf5-check-upgrade(8)"
name: "dnf5-check-upgrade"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-check-upgrade/"
description: "dnf5-check-upgrade – Check-Upgrade Command"
---

<p>dnf5-check-upgrade – Check-Upgrade Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 check-upgrade [options] [&lt;package-spec-N&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Non-interactively checks for available updates of specified packages. If no <b>&lt;package-spec-N&gt;</b> is provided, it checks for updates for the entire system.</p>
<p><b>DNF5</b> will exit with code <i>100</i> if updates are available and list them; <i>0</i> if no updates are available.</p>
<p>If terminal is available, list of the packages is colored, packages available for reinstall are (by default) colored with bold green and packages available for upgrade with bold blue. This behavior can be adjusted in <b>dnf5.conf(5)</b> via <i>color_list_available_upgrade</i> and <i>color_list_available_reinstall</i> options.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--changelogs</b></b></dt> 
<dd> <pre>Print the package changelogs.</pre>  </dd>
</dl><dl> 
<dt><b><b>--advisories=ADVISORY_NAME,...</b></b></dt> 
<dd> <pre>Include content contained in advisories with specified name.
This is a list option.
Expected values are advisory IDs, e.g. <i>FEDORA-2201-123</i>.
Any transaction command (install, upgrade) will fail with an error if there is no existing advisory in the list; this can be bypassed by using the --skip-unavailable switch.</pre>  </dd>
</dl><dl> 
<dt><b><b>--advisory-severities=ADVISORY_SEVERITY,...</b></b></dt> 
<dd> <pre>Include content contained in advisories with specified severity.
This is a list option.
Accepted values are: <i>critical</i>, <i>important</i>, <i>moderate</i>, <i>low</i>, <i>none</i>.</pre>  </dd>
</dl><dl> 
<dt><b><b>--bzs=BUGZILLA_ID,...</b></b></dt> 
<dd> <pre>Include content contained in advisories that fix a ticket of the given Bugzilla ID.
This is a list option.
Expected values are numeric IDs, e.g. <i>123123</i>.
Any transaction command (install, upgrade) will fail with an error if there is no advisory fixing the given ticket; this can be bypassed by using the --skip-unavailable switch.</pre>  </dd>
</dl><dl> 
<dt><b><b>--cves=CVE_ID,...</b></b></dt> 
<dd> <pre>Include content contained in advisories that fix a ticket of the given CVE (Common Vulnerabilities and Exposures) ID.
This is a list option.
Expected values are string IDs in CVE format, e.g. <i>CVE-2201-0123</i>.
Any transaction command (install, upgrade) will fail with an error if there is no advisory fixing the given ticket; this can be bypassed by using the --skip-unavailable switch.</pre>  </dd>
</dl><dl> 
<dt><b><b>--security</b></b></dt> 
<dd> <pre>Include content contained in security advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--bugfix</b></b></dt> 
<dd> <pre>Include content contained in bugfix advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--enhancement</b></b></dt> 
<dd> <pre>Include content contained in enhancement advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--newpackage</b></b></dt> 
<dd> <pre>Include content contained in newpackage advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--minimal</b></b></dt> 
<dd> <pre>Reports the lowest versions of packages that fix advisories of type bugfix, enhancement, security, or
newpackage. In case that any option limiting advisories is used it reports the lowest versions of packages
that fix advisories matching selected advisory properties&quot;</pre>  </dd> 
<dt><b><b>--json</b></b></dt> 
<dd> <pre>Request JSON output format.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 check-upgrade</b></b></dt> 
<dd> <pre>Print a list of packages that have updates available.</pre>  </dd> 
<dt><b><b>dnf5 check-upgrade --changelogs</b></b></dt> 
<dd> <pre>Print changelogs for all packages with pending updates.</pre>  </dd>
</dl><h2>JSON OUTPUT</h2>
<p><b>dnf5 check-upgrade --json</b></p>
<p>The command returns a JSON object with the following structure:</p> <ul> <li>keys represent a section of the “pretty” CLI output</li> <li>values represent the packages in that section as an array of objects with the following structure:</li>
</ul> <ul> <li><b>name</b> (string): package name</li> <li><b>arch</b> (string): package architecture</li> <li><b>evr</b> (string): available update version</li> <li><b>repository</b> (string): repository ID from which the update is available</li> <li><b>obsoletes</b> (array): (only for the “Obsoleting packages” section) list of the packages that obsolete this package (they have the same structure as above, omitting <b>obsoletes</b>)</li>
</ul>
<h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
