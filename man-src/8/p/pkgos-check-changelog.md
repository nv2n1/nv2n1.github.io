---
title: "pkgos-check-changelog(8)"
name: "pkgos-check-changelog"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pkgos-check-changelog/"
description: "pkgos-check-changelog – look for errors of sorting by versions and formatting errors in debian changelog and try to correct them."
---

<p>pkgos-check-changelog – look for errors of sorting by versions and formatting errors in debian changelog and try to correct them.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgos-check-changelog [-a yes|no] [-e disable|notification|perform] [-f &lt;path_to_the_changelog&gt;] [-s disable|notification|perform] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgos-check-changelog</b> tries to find errors of sorting by versions and formatting errors in debian changelog and according to options of the script can display or tries to correct them. Also script has ability to detect situation when newer version of package is older then previous packages.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>If parameter set yes - tells to script display information about found anomalies.</dd> 
<dt><b>-e</b></dt> 
<dd>Setting up mode for finding format errors. Disable means do not perform search of formatting errors, notification - only display errors and perform - try to correct found errors.</dd> 
<dt><b>-f</b></dt> 
<dd>&lt;path&gt; Setting up path to the changelog file.</dd> 
<dt><b>-s</b></dt> 
<dd>Setting up mode for sorting by version. Disable - turm off, notification - display the difference betwean exist sorting versions order and proposed, perform - try to correct sorting order.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help message.  </dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
 <h2>AUTHOR</h2>
<p>Andrii Kroshchenko &lt;akroshchenko@mirantis.com&gt;</p>
