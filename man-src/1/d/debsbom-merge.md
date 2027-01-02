---
title: "debsbom-merge(1)"
name: "debsbom-merge"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-merge/"
description: "debsbom-merge – debsbom merge command"
---

<p>debsbom-merge – debsbom merge command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom merge [-h] [-o OUT] [--distro-name DISTRO_NAME]
              [--distro-supplier DISTRO_SUPPLIER]
              [--distro-version DISTRO_VERSION]
              [--distro-summary DISTRO_SUMMARY]
              [--base-distro-vendor {debian,ubuntu}]
              [--cdx-standard {default,standard-bom}]
              [--spdx-namespace SPDX_NAMESPACE]
              [--cdx-serialnumber CDX_SERIALNUMBER] [--timestamp TIMESTAMP]
              [--add-meta-data key=value] [--validate] [-t {cdx,spdx}]
              [--omit-roots]
              sboms [sboms ...]</code></pre><h2>DESCRIPTION</h2>
<p>Merge multiple sboms</p>
<p>Merge multiple SBOMs into a single one.</p>
<p>The <b>merge</b> command merges multiple SBOMs hierarchically. The most common use-case is combining multiple parts of a Debian-based Linux distribution, like a rootfs and a initrd.</p>
<p>The merged SBOM contains the root components/packages of the input SBOMs at the first dependency level. The following structure in two SBOMs</p> 
<pre>doc1-root
|- binary-dep1
|  |- source-dep1
|- binary-dep2
doc2-root
|- binary-dep3
|  |- source-dep3
|- binary-dep4
</pre>
<p>would turn into this:</p> 
<pre>merged-doc-root
|- doc1-root
|  |- binary-dep1
|  |  |- source-dep1
|  |- binary-dep2
|- doc2-root
|  |- binary-dep3
|  |  |- source-dep3
|  |- binary-dep4
</pre>
<p>Any duplicated components are identified solely by their PURL. If it is missing from a component/package, it can not be matched and is treated as a completely unique. If a component/package can be identified as identical, their contents are merged and their SBOM reference IDs in the merged document are combined too. The ID will be replaced with the one appearing first in the passed list of SBOMs. Any duplicate entries and dependencies are also removed.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>sboms</b></dt> 
<dd>sbom file(s) to process for 'sboms'. Use '-' to read from stdin</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-o='merged'<b>,</b><b> --out='merged'</b></b></dt> 
<dd>filename for output (default: 'merged'). Use '-' to write to stdout</dd> 
<dt><b>--distro-name='Debian'</b></dt> 
<dd>distro name (default: 'Debian')</dd> 
<dt><b>--distro-supplier</b></dt> 
<dd>supplier for the root component</dd> 
<dt><b>--distro-version</b></dt> 
<dd>version for the root component</dd> 
<dt><b>--distro-summary</b></dt> 
<dd>short description of distro component (single line)</dd> 
<dt><b>--base-distro-vendor='debian'</b></dt> 
<dd>vendor of debian distribution (debian or ubuntu) <p>Possible choices: debian, ubuntu</p> </dd> 
<dt><b>--cdx-standard='default'</b></dt> 
<dd>generate SBOM according to this spec (only for CDX) <p>Possible choices: default, standard-bom</p> </dd> 
<dt><b>--spdx-namespace</b></dt> 
<dd>document namespace, must be a valid URI (only for SPDX)</dd> 
<dt><b>--cdx-serialnumber</b></dt> 
<dd>document serial number, must be a UUID in 8-4-4-4-12 format (only for CDX)</dd> 
<dt><b>--timestamp</b></dt> 
<dd>document timestamp in ISO 8601 format</dd> 
<dt><b>--add-meta-data</b></dt> 
<dd>add arbitrary metadata properties to the SBOM</dd> 
<dt><b>--validate=False</b></dt> 
<dd>validate generated SBOM (only for SPDX)</dd> 
<dt><b>-t<b>,</b><b> --sbom-type</b></b></dt> 
<dd>SBOM type to process (default: auto-detect), required when reading from stdin <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>--omit-roots=False</b></dt> 
<dd>omit root nodes when merging SBOMs, this will place all packages directly under a shared new root</dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
