---
title: "Chemistry::OpenSMILES::Aromaticity(3)"
name: "chemistry-opensmiles-aromaticity"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-opensmiles-aromaticity/"
description: "Chemistry::OpenSMILES::Aromaticity – Aromaticity handling routines"
---

<p>Chemistry::OpenSMILES::Aromaticity – Aromaticity handling routines</p> <h2>DESCRIPTION</h2>
<p>Chemistry::OpenSMILES::Aromaticity encodes some aromaticity handling subroutines for aromatisation and kekulisation. Both implementations are experimental, handle only some specific cases and are neither stable nor bug-free, thus should be used with caution.</p> <h2>METHODS</h2>
<dl> 
<dt>aromatise( $moiety )</dt> 
<dd>Mark electron cycles as aromatic.</dd> 
<dt>kekulise( $moiety, $order_sub )</dt> 
<dd>Find nonfused even-length aromatic cycles consisting only of B, C, N, P, S and mark them with alternating single and double bonds. Subroutine as well accepts an optional subroutine reference $order_sub, providing external order for atoms. This is needed to stabilise the algorithm, as otherwise the outcomes of bond assignment may turn out different. $order_sub is called with an atom as $_[0] and is expected to return a value providing a distinct order indication for every atom. These can be any scalar values, comparable using Perl's &quot;cmp&quot; operator. If $order_sub is not given, initial atom order in input is consulted.</dd> 
<dt>electron_cycles( $moiety )</dt> 
<dd>Find electron cycles according to &quot;Finding Electron Cycles&quot; algorithm from &lt;https://depth-first.com/articles/2021/06/30/writing-aromatic-smiles/&gt;. Use with caution: the implementation is experimental.</dd>
</dl>
