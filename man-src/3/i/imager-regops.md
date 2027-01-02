---
title: "Imager::Regops(3)"
name: "imager-regops"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-regops/"
description: "Imager::Regops – generated information about the register based virtual machine"
---

<p>Imager::Regops – generated information about the register based virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Regops;
  $Imager::Regops::Attr{$opname}-&gt;{opcode} # opcode for given operator
  $Imager::Regops::Attr{$opname}-&gt;{parms} # number of parameters
  $Imager::Regops::Attr{$opname}-&gt;{types} # types of parameters
  $Imager::Regops::Attr{$opname}-&gt;{func} # operator is a function
  $Imager::Regops::Attr{$opname}-&gt;{result} # r for numeric, p for pixel result
  $Imager::Regops::MaxOperands; # maximum number of operands</code></pre><h2>DESCRIPTION</h2>
<p>This module is generated automatically from <i>regmach.h</i> so we don't need to maintain the same information in at least one extra place.</p>
<p>At least that's the idea.</p> <h2>AUTHOR</h2>
<p>Tony Cook, tony@develop-help.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Imager</b>(3), http://imager.perl.org/</p>
