---
title: "molcif2sdf(1)"
name: "molcif2sdf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-molcif2sdf/"
description: "molcif2sdf – convert CIFs with multiple molecules (similar to those obtained from the 'cif_molecule' script) to an SDF file with a molecule description. Intended to be suitable for upload to PubChem."
---

<p>molcif2sdf – convert CIFs with multiple molecules (similar to those obtained from the 'cif_molecule' script) to an SDF file with a molecule description. Intended to be suitable for upload to PubChem.</p>
 <h2>SYNOPSIS</h2>
<p>molcif2sdf --options &lt; file1.cif</p><p>molcif2sdf --options file1.cif</p><p>molcif2sdf --options file1.cif file2*.cif</p><h2>DESCRIPTION</h2>
<p>Convert CIFs with multiple molecules (similar to those obtained from the 'cif_molecule' script) to an SDF file with a molecule description. Intended to be suitable for upload to PubChem.</p>
 <h2>OPTIONS</h2>
<p>-C, --cod-cif 1000000.cif <br/> Provide the original COD CIF to extract structure metadata.</p>

<p>--tmp-dir /tmp <br/> Use the specified temporary directory (default: '/tmp').</p>

<p>--help, --usage <br/> Output a short help message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report molcif2sdf bugs using e-mail: cod-bugs@ibt.lt</p>
