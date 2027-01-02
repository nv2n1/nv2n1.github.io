---
title: "sdf_add_cod_data(1)"
name: "sdf_add_cod_data"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdf_add_cod_data/"
description: "sdf_add_cod_data – append COD-specific meta-information to an SDF file in a format suitable for PubChem."
---

<p>sdf_add_cod_data – append COD-specific meta-information to an SDF file in a format suitable for PubChem.</p>
 <h2>SYNOPSIS</h2>
<p>sdf_add_cod_data --options --cod-cif cod-input.cif file1.sdf</p><p>sdf_add_cod_data --options --cod-cif cod-input.cif file1.sdf &gt; output.sdf</p><p>sdf_add_cod_data --options --cod-cif cod-input.cif &lt; file1.sdf &gt; output.sdf</p><h2>DESCRIPTION</h2>
<p>Append COD-specific meta-information to an SDF file in a format suitable for PubChem.</p>
 <h2>OPTIONS</h2>
<p>-C, --cod-cif 1000000.cif <br/> Provide the original COD CIF to extract structure metadata.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report sdf_add_cod_data bugs using e-mail: cod-bugs@ibt.lt</p>
