---
title: "inputgen(1)"
name: "inputgen"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inputgen/"
description: "inputgen – manual page for inputgen 3.6.1+dfsg"
---

<p>inputgen – manual page for inputgen 3.6.1+dfsg</p> <h2>DESCRIPTION</h2>
<p>usage: inputgen [-h] [--asynch] [--split] [--potdx]</p>
<dl> 
 
<dd>[--method {para,auto,manual,async}] [--cfac CFAC] [--fadd FADD] [--space SPACE] [--gmemfac GMEMFAC] [--gmemceil GMEMCEIL] [--ofrac OFRAC] [--redfac REDFAC] [--istrng ISTRNG] filename</dd>
</dl>
<p>PDB2PQR v3.6.1: biomolecular structure conversion software. inputgen: generating APBS input files since (at least) 2004</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>filename</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--asynch</b></dt> 
<dd>perform an asynchronous parallel calculation. (default: False)</dd> 
<dt><b>--split</b></dt> 
<dd>split an existing parallel input file to multiple async input files. (default: False)</dd> 
<dt><b>--potdx</b></dt> 
<dd>create an input to compute an electrostatic potential map. (default: False)</dd> 
<dt><b>--method</b> {para,auto,manual,async}</dt> 
<dd>force output file to write a specific APBS ELEC method. (default: None)</dd> 
<dt><b>--cfac</b> CFAC</dt> 
<dd>factor by which to expand molecular dimensions to get coarse grid dimensions. (default: 1.7)</dd> 
<dt><b>--fadd</b> FADD</dt> 
<dd>amount to add to molecular dimensions to get fine grid dimensions. (default: 20.0)</dd> 
<dt><b>--space</b> SPACE</dt> 
<dd>desired fine mesh resolution (default: 0.5)</dd> 
<dt><b>--gmemfac</b> GMEMFAC</dt> 
<dd>number of bytes per grid point required for sequential MG calculation (default: 200)</dd> 
<dt><b>--gmemceil</b> GMEMCEIL</dt> 
<dd>max MB allowed for sequential MG calculation; adjust this to force the script to perform faster calculations (which require more parallelism) (default: 400)</dd> 
<dt><b>--ofrac</b> OFRAC</dt> 
<dd>overlap factor between mesh partitions (parallel) (default: 0.1)</dd> 
<dt><b>--redfac</b> REDFAC</dt> 
<dd>the maximum factor by which a domain dimension can be reduced during focusing (default: 0.25)</dd> 
<dt><b>--istrng</b> ISTRNG</dt> 
<dd>Ionic strength (M); Na+ and Cl- ions will be used (default: None)</dd>
</dl>
