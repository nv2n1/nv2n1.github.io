---
title: "dnf5-advisory(8)"
name: "dnf5-advisory"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-advisory/"
description: "dnf5-advisory – Advisory Command"
---

<p>dnf5-advisory – Advisory Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 advisory &lt;subcommand&gt; [options] [&lt;advisory-spec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>advisory</b> command in <b>DNF5</b> offers several queries for getting information about advisories and packages related to them.</p>
<p>Optional <b>advisory-spec</b> arguments could be passed to filter only advisories with given names.</p>
<p><b>Note:</b></p> <p>The <b>updateinfo</b> command is available as a compatibility alias for <b>advisory</b>. For example, <b>dnf5 updateinfo list</b> is equivalent to <b>dnf5 advisory list</b>.</p><h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>list</b></b></dt> 
<dd> <pre>List advisories matching the specified criteria.
Displays a table with the following columns: Name (advisory ID), Type, Severity, Package (NEVRA), and Issued (date).
When <b>--with-bz</b> or <b>--with-cve</b> is specified, the first column shows the Bugzilla or CVE reference ID instead of the advisory name.
Installed advisory packages are highlighted in green.</pre>  </dd> 
<dt><b><b>info</b></b></dt> 
<dd> <pre>Print detailed information about advisories.
For each matching advisory, displays: Name, Title, Severity, Type, Status, Vendor, Issued date, Description, Message, Rights, References (with Title, Id, Type, and URL), and affected packages/modules organized by collection.</pre>  </dd> 
<dt><b><b>summary</b></b></dt> 
<dd> <pre>Print a summary count of advisories by type and severity.
Displays a hierarchical summary showing the number of advisories in each category:
Security (with subcategories: Critical, Important, Moderate, Low, Other), Bugfix, Enhancement, and Other.
The output header indicates the filter mode: Available (default), All, Installed, or Updates.</pre>  </dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b><b>--all</b></b></dt> 
<dd> <pre>Show advisories containing any version of installed packages.</pre>  </dd> 
<dt><b><b>--available</b></b></dt> 
<dd> <pre>Show advisories containing newer versions of installed packages. This is the default behavior.</pre>  </dd> 
<dt><b><b>--installed</b></b></dt> 
<dd> <pre>Show advisories containing equal and older versions of installed packages.</pre>  </dd> 
<dt><b><b>--updates</b></b></dt> 
<dd> <pre>Show advisories containing newer versions of installed packages for which a newer version is available.</pre>  </dd> 
<dt><b><b>--contains-pkgs=PACKAGE_NAME,...</b></b></dt> 
<dd> <pre>Show only advisories containing packages with specified names.
This is a list option.
Only installed packages are matched. Globs are supported.</pre>  </dd>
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
<dt><b><b>--with-bz</b></b></dt> 
<dd> <pre>Show only advisories referencing a Bugzilla ticket.</pre>  </dd> 
<dt><b><b>--with-cve</b></b></dt> 
<dd> <pre>Show only advisories referencing a CVE ticket.</pre>  </dd> 
<dt><b><b>--json</b></b></dt> 
<dd> <pre>Request JSON output format for machine-readable results.
Available for <b>list</b> and <b>info</b> subcommands only.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 advisory info FEDORA-2022-07aa56297a</b></b></dt> 
<dd> <pre>Show detailed info about advisory with given name.</pre>  </dd> 
<dt><b><b>dnf5 advisory summary --contains-pkgs=kernel,kernel-core --with-bz</b></b></dt> 
<dd> <pre>Show a summary of advisories containing <b>kernel</b> or <b>kernel-core</b> packages and referencing any Bugzilla ticket.</pre>  </dd> 
<dt><b><b>dnf5 advisory list --security --advisory-severities=important</b></b></dt> 
<dd> <pre>Show a list of security advisories or advisories with <b>important</b> severity.</pre>  </dd> 
<dt><b><b>dnf5 advisory list --json</b></b></dt> 
<dd> <pre>List all advisories in JSON format for programmatic processing.</pre>  </dd> 
<dt><b><b>dnf5 advisory list --json --with-cve</b></b></dt> 
<dd> <pre>List advisories with CVE references in JSON format (extended format).</pre>  </dd> 
<dt><b><b>dnf5 advisory info FEDORA-2022-07aa56297a --json</b></b></dt> 
<dd> <pre>Show detailed info about advisory in JSON format.</pre>  </dd>
</dl><h2>JSON OUTPUT</h2> <dl> 
<dt>•</dt> 
<dd><b>dnf5 advisory list --json</b></dd>
</dl><p>The command returns a JSON array, each element describing one advisory.</p>
<p><b>Basic format</b> (without <b>--with-cve</b> or <b>--with-bz</b>):</p> <ul> <li><b>name</b> (string) - Advisory identifier.</li> <li><b>type</b> (string) - Advisory type (security, bugfix, enhancement).</li> <li><b>severity</b> (string) - Advisory severity level.</li> <li><b>nevra</b> (string) - Package name-epoch:version-release.architecture.</li> <li><b>buildtime</b> (integer) - Advisory build time, UNIX time.</li>
</ul>
<p><b>Extended format</b> (with <b>--with-cve</b> or <b>--with-bz</b>):</p> <ul> <li><b>advisory_name</b> (string) - Advisory identifier.</li> <li><b>advisory_type</b> (string) - Advisory type (security, bugfix, enhancement).</li> <li><b>advisory_severity</b> (string) - Advisory severity level.</li> <li><b>advisory_buildtime</b> (integer) - Advisory build time, UNIX time.</li> <li><b>nevra</b> (string) - Package name-epoch:version-release.architecture.</li> <li><b>references</b> (array) - List of references (CVE/Bugzilla). Each reference contains:</li>
</ul>
 <ul> <li><b>reference_id</b> (string) - Reference identifier (e.g., CVE-2024-1234).</li> <li><b>reference_type</b> (string) - Reference type (cve or bugzilla).</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>dnf5 advisory info --json</b></dd>
</dl><p>The command returns a JSON array, each element containing detailed advisory information. Each advisory object contains the following fields:</p> <ul> <li><b>Name</b> (string) - Advisory name/identifier.</li> <li><b>Title</b> (string) - Advisory title.</li> <li><b>Type</b> (string) - Advisory type (security, bugfix, enhancement).</li> <li><b>Severity</b> (string) - Advisory severity level.</li> <li><b>Status</b> (string) - Advisory status.</li> <li><b>Vendor</b> (string) - Advisory vendor.</li> <li><b>Issued</b> (integer) - Advisory issue time, UNIX time.</li> <li><b>Description</b> (string) - Detailed advisory description.</li> <li><b>Message</b> (string) - Advisory message.</li> <li><b>Rights</b> (string) - Advisory rights/copyright information.</li> <li><b>references</b> (array) - List of references (CVE, Bugzilla, etc.). Each reference contains:</li>
</ul> <ul> <li><b>Title</b> (string) - Reference title.</li> <li><b>Id</b> (string) - Reference identifier (e.g., CVE-2024-1234).</li> <li><b>Type</b> (string) - Reference type (cve, bugzilla, etc.).</li> <li><b>Url</b> (string) - Reference URL.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>collections</b> (object) - Package and module collections affected by the advisory:</dd>
</dl> <ul> <li><b>packages</b> (array) - List of affected package NEVRAs (only present if packages exist).</li> <li><b>modules</b> (array) - List of affected module NSVCAs (only present if modules exist).</li>
</ul>
<p>For empty results:</p> <ul> <li><b>dnf5 advisory list --json</b> returns <b>[]</b> (empty array).</li> <li><b>dnf5 advisory info --json</b> returns <b>[]</b> (empty array).</li>
</ul><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
