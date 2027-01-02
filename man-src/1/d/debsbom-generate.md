---
title: "debsbom-generate(1)"
name: "debsbom-generate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-generate/"
description: "debsbom-generate – debsbom generate command"
---

<p>debsbom-generate – debsbom generate command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom generate [-h] [-o OUT] [--distro-name DISTRO_NAME]
                 [--distro-supplier DISTRO_SUPPLIER]
                 [--distro-version DISTRO_VERSION]
                 [--distro-summary DISTRO_SUMMARY]
                 [--base-distro-vendor {debian,ubuntu}]
                 [--cdx-standard {default,standard-bom}]
                 [--spdx-namespace SPDX_NAMESPACE]
                 [--cdx-serialnumber CDX_SERIALNUMBER] [--timestamp TIMESTAMP]
                 [--add-meta-data key=value] [--validate] [-t {cdx,spdx}]
                 [-r ROOT] [--from-pkglist] [--distro-arch DISTRO_ARCH]
                 [--with-licenses] [--recommends-deps | --no-recommends-deps]
                 [--suggests-deps | --no-suggests-deps]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a sbom for a debian system</p>
<p>The command creates comprehensive SBOMs that include all installed software packages and their dependencies. This command can be executed in an air-gapped environment.</p> <h2>OPTIONS</h2>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-o='sbom'<b>,</b><b> --out='sbom'</b></b></dt> 
<dd>filename for output (default: 'sbom'). Use '-' to write to stdout</dd> 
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
<dd>SBOM type to generate, can be passed multiple times (default: all) <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>-r='/'<b>,</b><b> --root='/'</b></b></dt> 
<dd>root directory to look for dpkg status file and apt cache</dd> 
<dt><b>--from-pkglist=False</b></dt> 
<dd>create SBOM from a package list passed via stdin</dd> 
<dt><b>--distro-arch='auto'</b></dt> 
<dd>native dpkg architecture of the distro ('auto')</dd> 
<dt><b>--with-licenses=False</b></dt> 
<dd>parse and include license information</dd> 
<dt><b>--recommends-deps=True<b>,</b><b> --no-recommends-deps=True</b></b></dt> 
<dd>track recommended package dependencies (default: True)</dd> 
<dt><b>--suggests-deps=False<b>,</b><b> --no-suggests-deps=False</b></b></dt> 
<dd>track suggested package dependencies (default: False)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-decisions(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
