---
title: "dnf5-download(8)"
name: "dnf5-download"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-download/"
description: "dnf5-download – Download Command"
---

<p>dnf5-download – Download Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 download [options] &lt;package-spec-NPFB&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>download</b> command in <b>DNF5</b> is used for downloading binary and source packages defined in <b>package-spec-NPFB</b> arguments to the current working directory.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--arch</b></b></dt> 
<dd> <pre>Limit to packages of given architectures. This option can be used multiple times.</pre>  </dd> 
<dt><b><b>--resolve</b></b></dt> 
<dd> <pre>Resolve dependencies of specified packages and download missing ones.</pre>  </dd> 
<dt><b><b>--alldeps</b></b></dt> 
<dd> <pre>To be used together with <b>--resolve</b>, it downloads all dependencies, not skipping the already installed ones.</pre>  </dd>
</dl><dl> 
<dt><b><b>--from-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Packages (or their provides) explicitly specified on the command line will only be looked up in the specified repositories.
These repositories are automatically enabled.
Repository enabling and disabling still applies. Dependencies of these packages will be resolved from any enabled repository.</pre>  </dd>
</dl><dl> 
<dt><b><b>--from-vendor=VENDOR,...</b></b></dt> 
<dd> <pre>List of vendors separated by commas or spaces. Globs are supported (e.g., <b>--from-vendor='Fedora\ project, vendorA, vendorB*, vendorC'</b>).
Packages (or their provides) explicitly specified on the command line will only be looked up from the specified vendors.
The vendor change check is <b>bypassed</b> for these packages.
The vendor is ignored or vendor change policies (if <b>allow_vendor_change=0</b>) will still be used for packages that satisfy dependencies.</pre>  </dd>
</dl><dl> 
<dt><b><b>--destdir=&lt;path&gt;</b></b></dt> 
<dd> <pre>Set directory used for downloading packages to. Default location is to the current working directory.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not available in repositories. All available packages will be downloaded.</pre>  </dd> 
<dt><b><b>--srpm</b></b></dt> 
<dd> <pre>Download the source rpm. Enables source repositories of all enabled binary repositories.</pre>  </dd> 
<dt><b><b>--debuginfo</b></b></dt> 
<dd> <pre>Download the debuginfo rpm. Enables debuginfo repositories of all enabled binary repositories.</pre>  </dd> 
<dt><b><b>--debugsource</b></b></dt> 
<dd> <pre>Download the debugsource rpm. Enables debugsource repositories of all enabled binary repositories.</pre>  </dd> 
<dt><b><b>--url</b></b></dt> 
<dd> <pre>Prints the list of URLs where the rpms can be downloaded instead of downloading.</pre>  </dd> 
<dt><b><b>--urlprotocol</b></b></dt> 
<dd> <pre>To be used together with <b>--url</b>. It filters out the URLs to the specified protocols: <b>http</b>, <b>https</b>, <b>ftp</b>, or <b>file</b>. This option can be used multiple times.</pre>  </dd> 
<dt><b><b>--allmirrors</b></b></dt> 
<dd> <pre>To be used together with <b>--url</b>. It prints out space-separated URLs from all available mirrors for each package.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 download kernel-headers-0:5.17.0-300.fc36.i686</b></b></dt> 
<dd> <pre>Download the <b>kernel-headers</b> package using the full NEVRA format.</pre>  </dd> 
<dt><b><b>dnf5 download rpm rpm-devel</b></b></dt> 
<dd> <pre>Download all packages having the name of <b>rpm</b> or <b>rpm-devel</b>.</pre>  </dd> 
<dt><b><b>dnf5 download maven-compiler-plugin --resolve --alldeps</b></b></dt> 
<dd> <pre>Download the <b>maven-compiler-plugin</b> package with all its dependencies.</pre>  </dd> 
<dt><b><b>dnf5 download --destdir /tmp/my_packages maven-compiler-plugin</b></b></dt> 
<dd> <pre>Download the <b>maven-compiler-plugin</b> package to <b>/tmp/my_packages</b> directory.</pre>  </dd> 
<dt><b><b>dnf5 download --url --urlprotocol http python</b></b></dt> 
<dd> <pre>List the http URL to download the python package.</pre>  </dd> 
<dt><b><b>dnf5 download python --arch x86_64</b></b></dt> 
<dd> <pre>Downloads python with the <b>x86_64</b> architecture.</pre>  </dd> 
<dt><b><b>dnf5 download dnf5 --srpm</b></b></dt> 
<dd> <pre>Download the <b>dnf5</b> source rpm.</pre>  </dd> 
<dt><b><b>dnf5 download kernel --debuginfo</b></b></dt> 
<dd> <pre>Download the <b>kernel</b> debuginfo rpm.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
