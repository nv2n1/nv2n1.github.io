---
title: "phonopy-qe-born(1)"
name: "phonopy-qe-born"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-qe-born/"
description: "phonopy-qe-born – manual page for phonopy-qe-born 2.48.0"
---

<p>phonopy-qe-born – manual page for phonopy-qe-born 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-qe-born [-h] [--no-symmetrize-tensors] [--tolerance SYMPREC]</p>
<dl> 
 
<dd>file_pw_in file_ph_out</dd>
</dl>
<p>Parse phonopy BORN file from QE output</p> <h3>positional arguments:</h3>
<dl> 
<dt>file_pw_in</dt> 
<dd>Input file for pw.x</dd> 
<dt>file_ph_out</dt> 
<dd>Output file of ph.x</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--no-symmetrize-tensors</b></dt> 
<dd>Symmetrize tensors.</dd> 
<dt><b>--tolerance</b> SYMPREC</dt> 
<dd>Symmetry tolerance used to symmetrize tensors.</dd>
</dl>
