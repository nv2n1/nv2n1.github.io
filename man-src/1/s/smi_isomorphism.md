---
title: "smi_isomorphism(1)"
name: "smi_isomorphism"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smi_isomorphism/"
description: "smi_isomorphism – detect isomorphism between SMILES"
---

<p>smi_isomorphism – detect isomorphism between SMILES</p> <h2>DESCRIPTION</h2>
<p>USAGE</p>
<dl> 
 
<dd>smi_isomorphism [&lt;args&gt;] [&lt;files&gt;]</dd>
</dl>
<p>DESCRIPTION</p>
<dl> 
 
<dd>smi_isomorphism reads in files with three tab-separated columns:</dd> 
 
<dd>&lt;ID&gt; &lt;SMILES_1&gt; &lt;SMILES_2&gt;</dd> 
 
<dd>The program then attempts to detect isomorphism between &lt;SMILES_1&gt; and &lt;SMILES_2&gt; on each line. If immediate isomorphism is not detected, step-by-step simplifications are performed in order to lead both SMILES to isomorphism.</dd>
</dl>
<p>OPTIONS</p>
<dl> 
<dt><b>--remove-alkali-bonds</b></dt> 
<dd>add alkali bond removal to the list of simplifications</dd> 
<dt><b>--remove-metal-bonds</b></dt> 
<dd>add metal bond removal to the list of simplifications</dd> 
<dt><b>--print-side-of-superfluous-moieties</b></dt> 
<dd>identify which of the compared sides has superfluous molecular entities</dd> 
<dt><b>--check-isomorphism</b></dt> 
<dd>perform an extra isomorphism check on molecular entities detected as isomorphic by comparing their canonical representations</dd> 
<dt><b>--help</b></dt> 
<dd>print usage message and exit</dd>
</dl>
