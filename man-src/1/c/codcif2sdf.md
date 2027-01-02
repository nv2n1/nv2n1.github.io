---
title: "codcif2sdf(1)"
name: "codcif2sdf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-codcif2sdf/"
description: "codcif2sdf – convert CIFs with crystal description (similar to those obtained from the COD) to an SDF file with a molecule description. Intended to be suitable for upload to PubChem."
---

<p>codcif2sdf – convert CIFs with crystal description (similar to those obtained from the COD) to an SDF file with a molecule description. Intended to be suitable for upload to PubChem.</p>
 <h2>SYNOPSIS</h2>
<p>codcif2sdf --options &lt; file1.cif</p><p>codcif2sdf --options file1.cif</p><p>codcif2sdf --options file1.cif file2*.cif</p><h2>DESCRIPTION</h2>
<p>Convert CIFs with crystal description (similar to those obtained from the COD) to an SDF file with a molecule description. Intended to be suitable for upload to PubChem.</p>
 <h2>OPTIONS</h2>
<p>-i, --ignore-bumps <br/> Ignore atomic bumps while running cif_molecule.</p>

<p>--tmp-dir /tmp <br/> Use the specified temporary directory (default: '/tmp').</p>

<p>--help, --usage <br/> Output a short help message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report codcif2sdf bugs using e-mail: cod-bugs@ibt.lt</p>
