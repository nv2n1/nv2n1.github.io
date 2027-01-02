---
title: "dnf5-repoclosure(8)"
name: "dnf5-repoclosure"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-repoclosure/"
description: "dnf5-repoclosure – Repoclosure Command"
---

<p>dnf5-repoclosure – Repoclosure Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 repoclosure [options] [&lt;pkg-spec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>repoclosure</b> command allows you to analyze package metadata from multiple repositories. It checks all dependencies of the packages and provides a list of packages that have unresolved dependencies.</p>
<p>By default, <b>repoclosure</b> considers all enabled repositories when checking dependencies. However, you can customize the set of repositories by using standard DNF5 options such as <b>--repo</b>, <b>--enable-repo</b>, or <b>--disable-repo</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--arch &lt;arch&gt;</b></b></dt> 
<dd> <pre>Query only packages for specified architecture, can be specified multiple times (default is all compatible architectures with your system).</pre>  </dd> 
<dt><b><b>--best</b></b></dt> 
<dd> <pre>Check only the newest packages per arch.</pre>  </dd> 
<dt><b><b>--check=REPO_ID,...</b></b></dt> 
<dd> <pre>Specify repositories to check, can be specified multiple times (default is all enabled repositories).
Accepted values are repository ids, or a glob of ids.</pre>  </dd> 
<dt><b><b>--json</b></b></dt> 
<dd> <pre>Request JSON output format for machine-readable results.</pre>  </dd> 
<dt><b><b>--newest</b></b></dt> 
<dd> <pre>Check only the newest packages in the repos.</pre>  </dd> 
<dt><b><b>&lt;pkg-spec&gt;</b></b></dt> 
<dd> <pre>Check closure for this package only.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 repoclosure</b></b></dt> 
<dd> <pre>Display a list of unresolved dependencies for all enabled repositories.</pre>  </dd> 
<dt><b><b>dnf5 repoclosure --repo rawhide --arch noarch --arch x86_64</b></b></dt> 
<dd> <pre>Display a list of unresolved dependencies for rawhide repository and packages with architecture noarch and x86_64.</pre>  </dd> 
<dt><b><b>dnf5 repoclosure --repo rawhide zmap</b></b></dt> 
<dd> <pre>Display a list of unresolved dependencies for zmap package from rawhide repository.</pre>  </dd> 
<dt><b><b>dnf5 repoclosure --repo rawhide --check myrepo</b></b></dt> 
<dd> <pre>Display a list of unresolved dependencies for myrepo, an add-on for the rawhide repository.</pre>  </dd> 
<dt><b><b>dnf5 repoclosure --json</b></b></dt> 
<dd> <pre>List all unresolved dependencies in JSON format for machine-readable results.</pre>  </dd>
</dl><h2>JSON OUTPUT</h2> <dl> 
<dt>•</dt> 
<dd><b>dnf5 repoclosure --json</b></dd>
</dl><p>The command returns a JSON array, each element describing one package with unresolved dependencies. Each package object contains the following fields:</p> <ul> <li><b>package</b> (string) - Package NEVRA.</li> <li><b>repo</b> (string) - Repository identifier.</li> <li><b>unresolved_dependencies</b> (array) - List of unsatisfied requirements (strings).</li>
</ul><p>For empty results, <b>dnf5 repoclosure --json</b> will return <b>[]</b> (empty array).</p>
<p>If unresolved dependencies are found, the command exits with code <b>1</b>. If any package specifications fail to resolve, error messages are printed to <b>stderr</b> and the command exits with code <b>1</b>.</p> <h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
