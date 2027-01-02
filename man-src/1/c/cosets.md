---
title: "cosets(1)"
name: "cosets"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cosets/"
description: "cosets – generate and print out cosets of a subgroup in a group. Both the group and the subgroup can be given either as H-M symbols of crystallographic groups or as lists of (generating) symmetry operators."
---

<p>cosets – generate and print out cosets of a subgroup in a group. Both the group and the subgroup can be given either as H-M symbols of crystallographic groups or as lists of (generating) symmetry operators.</p>
 <h2>SYNOPSIS</h2>
<p>cosets --options P222 P2</p><p>cosets --options -- "x,y,z -x,-y,z x,y,-z -x,-y,-z" "-x,-y,z"</p><h2>DESCRIPTION</h2>
<p>Generate and print out cosets of a subgroup in a group.</p>
<p>Both the group and the subgroup can be given either as H-M symbols of crystallographic groups or as lists of (generating) symmetry operators.</p>
 <h2>OPTIONS</h2>
<p>-r, --right-cosets</p>
<p>-l, --left-cosets</p>
<p>-a, --all-cosets <br/> Find the specified cosets (left cosets, right <br/> cosets or both (default: both)).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>

<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cosets bugs using e-mail: cod-bugs@ibt.lt</p>
