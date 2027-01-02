---
title: "converge_kpoints(1)"
name: "converge_kpoints"
section: "1"
letter: "c"
url: "/docs/linux/man/1-converge_kpoints/"
description: "converge_kpoints – repeat VASP jobs until kpoint convergence"
---

<p>converge_kpoints – repeat VASP jobs until kpoint convergence</p> <h2>DESCRIPTION</h2>
<p>usage: converge_kpoints [-h] [-c [COMMAND]] [-i [{linear,inc}]]</p>
<dl> 
 
<dd>[-m [MAX_STEPS]] [-t [TARGET]]</dd>
</dl>
<p>converge_kpoints perform a KPOINTS convergence. What this script will do is to run a particular VASP run with increasing multiples of the initial KPOINT grid until a target convergence in energy per atom is reached. For example, let's say you have vasp input files that has a k-point grid of 1x1x1. This script will perform sequence jobs with k-point grids of 1x1x1, 2x2x2, 3x3x3, 4x4x4, ... until convergence is achieved. The default convergence criteria is 1meV/atom, but this can be set using the <b>--target</b> option.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> [COMMAND], <b>--command</b> [COMMAND]</dt> 
<dd>VASP command. Defaults to pvasp. If you are using mpirun, set this to something like 'mpirun pvasp'.</dd> 
<dt><b>-i</b> [{linear,inc}], <b>--increment_mode</b> [{linear,inc}]</dt> 
<dd>Mode for increasing kpoints. In linear mode, multiples of the existing kpoints are done. E.g., 2x4x2 -&gt; 4x8x4 -&gt; 6x12x6. In inc mode, all KPOINTS are incremented by 1 at each stage, i.e., 2x4x2 -&gt; 3x5x3 -&gt;4x6x4. Note that the latter mode does not preserve KPOINTS symmetry, though it is probably less expensive.</dd> 
<dt><b>-m</b> [MAX_STEPS], <b>--max_steps</b> [MAX_STEPS]</dt> 
<dd>The maximum number of KPOINTS increment steps. This puts an upper bound on the largest KPOINT converge grid attempted.</dd> 
<dt><b>-t</b> [TARGET], <b>--target</b> [TARGET]</dt> 
<dd>The target converge in energy per atom to achieve convergence. E.g., 1e-3 means the KPOINTS will be increased until a converged of 1meV is reached.</dd>
</dl>
<p>Author: Shyue Ping Ong</p>
