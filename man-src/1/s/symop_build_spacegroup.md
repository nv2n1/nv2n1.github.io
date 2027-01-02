---
title: "symop_build_spacegroup(1)"
name: "symop_build_spacegroup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-symop_build_spacegroup/"
description: "symop_build_spacegroup – determine a space group from a list of symmetry operators (generators), using the Ralf's (Ralf Grosse-Kunstleve) algorithm."
---

<p>symop_build_spacegroup – determine a space group from a list of symmetry operators (generators), using the Ralf's (Ralf Grosse-Kunstleve) algorithm.</p>
 <h2>SYNOPSIS</h2>
<p>symop_build_spacegroup &lt; input.symop</p><p>symop_build_spacegroup input.symop</p><p>symop_build_spacegroup input.symop additional*.symop</p><h2>DESCRIPTION</h2>
<p>Determine a space group from a list of symmetry operators (generators), using the Ralf's (Ralf Grosse-Kunstleve) algorithm.</p>
 <h2>OPTIONS</h2>
<p>-o, --use-optimised-spacegroup-builder <br/> Use the space group builder algorithm optimised <br/> for speed as implemented in the <br/> COD::Spacegroups::Builder module (default).</p>
<p>-s, --use-simple-spacegroup-builder <br/> Use the simpler and slower space group builder <br/> algorithm as implemented in the <br/> COD::Spacegroups::SimpleBuilder module.</p>

<p>--debug <br/> Switch on debug printouts.</p>
<p>--no-debug <br/> Switch of debug printouts (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>

<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report symop_build_spacegroup bugs using e-mail: cod-bugs@ibt.lt</p>
