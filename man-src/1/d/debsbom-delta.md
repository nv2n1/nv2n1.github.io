---
title: "debsbom-delta(1)"
name: "debsbom-delta"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-delta/"
description: "debsbom-delta – debsbom delta command"
---

<p>debsbom-delta – debsbom delta command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom delta [-h] [-o OUT] [--distro-name DISTRO_NAME]
              [--distro-supplier DISTRO_SUPPLIER]
              [--distro-version DISTRO_VERSION]
              [--distro-summary DISTRO_SUMMARY]
              [--base-distro-vendor {debian,ubuntu}]
              [--cdx-standard {default,standard-bom}]
              [--spdx-namespace SPDX_NAMESPACE]
              [--cdx-serialnumber CDX_SERIALNUMBER] [--timestamp TIMESTAMP]
              [--add-meta-data key=value] [--validate] [-t {cdx,spdx}]
              base_sbom target_sbom</code></pre><h2>DESCRIPTION</h2>
<p>List components changed in target sbom</p>
<p>Compute the delta between base and target SBOMs, producing a new SBOM containing only additional components from the target.</p>
<p>The <b>delta</b> command compares two SBOMs and produces a new SBOM containing only the components that are present in the target SBOM but not in the base (reference) SBOM.</p>
<p>The most common use-case is identifying new or added components between two builds, images, or distribution states (for example, comparing a previous release SBOM against a newer one), including filtering out already license-cleared components to generate an SBOM containing only components pending license clearance.</p>
<p>The comparison is directional:</p> <ul> <li>Base SBOM – treated as the reference</li> <li>Target SBOM – treated as the new or updated SBOM</li>
</ul><p>Given the following structure:</p>
<p>Base SBOM</p> 
<pre>base-root
|- binary-dep1
|  |- source-dep1
|- binary-dep2
</pre>
<p>Target SBOM</p> 
<pre>target-root
|- binary-dep1
|  |- source-dep1
|- binary-dep2
|- binary-dep3
|  |- source-dep3
</pre>
<p>Running delta would produce:</p> 
<pre>delta-doc-root
|- binary-dep3
|  |- source-dep3
</pre>
<p>Components are considered the same if they share the same PURL (Package URL). Only components that are new in the target SBOM, along with their nested dependencies, are included in the resulting SBOM.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>base_sbom</b></dt> 
<dd>sbom file(s) to process for 'base_sbom'. Use '-' to read from stdin</dd> 
<dt><b>target_sbom</b></dt> 
<dd>sbom file(s) to process for 'target_sbom'. Use '-' to read from stdin</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-o='extras'<b>,</b><b> --out='extras'</b></b></dt> 
<dd>filename for output (default: 'extras'). Use '-' to write to stdout</dd> 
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
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
