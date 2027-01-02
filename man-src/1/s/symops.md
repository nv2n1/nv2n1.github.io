---
title: "symops(1)"
name: "symops"
section: "1"
letter: "s"
url: "/docs/linux/man/1-symops/"
description: "symops – print out symmetry operators for a given space group, or print out those symmetry operators that belong to the group, while diagnosing as errors those operators that do not belong to the group."
---

<p>symops – print out symmetry operators for a given space group, or print out those symmetry operators that belong to the group, while diagnosing as errors those operators that do not belong to the group.</p>
 <h2>SYNOPSIS</h2>
<p>symops --options P212121</p><p>symops --options P212121 -- -y,-x,z -x,y,z</p><p>symops --hall -- '-P 2 2'</p><p>symops --hall -- '-P 2 2' "-y,-x,z" "-x,y,z"</p><h2>DESCRIPTION</h2>
<p>Print out symmetry operators for a given space group, or print out those symmetry operators that belong to the group, while diagnosing as errors those operators that do not belong to the group.</p>
 <h2>OPTIONS</h2>
<p>-q, --quiet <br/> Do not output recognised operator names (default).</p>
<p>-v, --verbose <br/> Print out symmetry operators, negate the '-q' option.</p>

<p>--hall Use Hall symbols for lookup</p>
<p>--hermann-mauguin Use Hermann-Mauguin symbols for lookup</p>
<p>--schoenflies Use Schönflies symbols for lookup</p>

<p>--error-messages <br/> Print error messages about unrecognised symmetry <br/> operators (default).</p>
<p>--no-error-messages <br/> Do not print error messages about missing <br/> symmetry operators, just return a non-zero <br/> status if such are encountered.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>

<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report symops bugs using e-mail: cod-bugs@ibt.lt</p>
