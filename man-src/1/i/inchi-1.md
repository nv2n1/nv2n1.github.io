---
title: "inchi-1(1)"
name: "inchi-1"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inchi-1/"
description: "inchi-1 – inchi-1 executable"
---

<p>inchi-1 – inchi-1 executable</p> <h2>SYNOPSIS</h2>
<pre><code>inchi-1 inputFile [outputFile [logFile [problemFile]]] [-option[ -option...]] inchi-1 inputFiles... -AMI [-option[ -option...]]</code></pre><h2>OPTIONS</h2>
<p><b>Input</b></p>

<p>•STDIO: Use standard input/output streams</p>

<p>•InpAux: Input structures in InChI default aux. info format (for use with STDIO)</p>

<p>•SDF:DataHeader: Read from the input SDfile the ID under this DataHeader</p>

<p>•START:n: Start at n-th input structure</p>

<p>•END:n: Stop after n-th input structure</p>

<p>•RECORD:n: Treat only n-th input structure</p>

<p>•AMI: Allow multiple input files (wildcards supported)</p>

<p>•AMIOutStd: Write output to stdout (in AMI mode)</p>

<p>•AMILogStd: Write log to stderr (in AMI mode)</p>

<p>•AMIPrbNone: Suppress creation of problem files (in AMI mode)</p>
<p><b>Output</b></p>

<p>•NoLabels: Omit structure number, DataHeader and ID from InChI output</p>

<p>•NoWarnings: Suppress all warning messages</p>

<p>•AuxNone: Omit auxiliary information</p>

<p>•SaveOpt: Save custom InChI creation options (non-standard InChI)</p>

<p>•Tabbed: Separate structure number, InChI, and AuxInfo with tabs</p>

<p>•MergeHash: Combine InChIKey with extra hash(es) if present</p>

<p>•NoInChI: Do not print InChI string itself</p>

<p>•OutErrInChI: On fail, print empty InChI (default: nothing)</p>

<p>•OutputSDF: Convert InChI created with default aux. info to SDfile</p>

<p>•SdfAtomsDT: Output Hydrogen Isotopes to SDfile as Atoms D and T</p>
<p><b>Structure perception</b></p>

<p>•SNon: Exclude stereo (default: include absolute stereo)</p>

<p>•NEWPSOFF: Both ends of wedge point to stereocenters (default: a narrow end)</p>

<p>•LooseTSACheck: Relax criteria of ambiguous drawing for in-ring tetrahedral stereo</p>

<p>•DoNotAddH: All H are explicit (default: add H according to usual valences)</p>
<p><b>Stereo perception modifiers (non-standard InChI)</b></p>

<p>•SRel: Relative stereo</p>

<p>•SRac: Racemic stereo</p>

<p>•SUCF: Use Chiral Flag: On means Absolute stereo, Off - Relative</p>
<p><b>Customizing InChI creation (non-standard InChI)</b></p>

<p>•SUU: Always include omitted unknown/undefined stereo</p>

<p>•SLUUD: Make labels for unknown and undefined stereo different</p>

<p>•RecMet: Include reconnected metals results</p>

<p>•FixedH: Include Fixed H layer</p>

<p>•KET: Account for keto-enol tautomerism (experimental)</p>

<p>•15T: Account for 1,5-tautomerism (experimental)</p>

<p>•PT_22_00: Account for PT_22_00 tautomerism (experimental)</p>

<p>•PT_16_00: Account for PT_16_00 tautomerism (experimental)</p>

<p>•PT_06_00: Account for PT_06_00 tautomerism (experimental)</p>

<p>•PT_39_00: Account for PT_39_00 tautomerism (experimental)</p>

<p>•PT_13_00: Account for PT_13_00 tautomerism (experimental)</p>

<p>•PT_18_00: Account for PT_18_00 tautomerism (experimental)</p>
<p><b>Generation</b></p>

<p>•Wnumber: Set time-out per structure in seconds; W0 means unlimited</p>

<p>•WMnumber: Set time-out per structure in milliseconds (int); WM0 means unlimited</p>

<p>•LargeMolecules: Treat molecules up to 32766 atoms (experimental)</p>

<p>•WarnOnEmptyStructure: Warn and produce empty InChI for empty structure</p>

<p>•Polymers: Allow processing of polymers (experimental)</p>

<p>•Polymers105: Allow processing of polymers (experimental, legacy mode of v. 1.05)</p>

<p>•FoldCRU: Fold polymer CRU if inner repeats occur</p>

<p>•NoFrameShift: Disable polymer CRU frame shift</p>

<p>•NoEdits: Disable polymer CRU frame shift and folding</p>

<p>•NPZz: Allow non-polymer-related Zz atoms (pseudo element placeholders)</p>

<p>•SAtZz: Allow stereo at atoms connected to Zz(default: disabled)</p>

<p>•Key: Generate InChIKey</p>

<p>•XHash1: Generate hash extension (to 256 bits) for 1st block of InChIKey</p>

<p>•XHash2: Generate hash extension (to 256 bits) for 2nd block of InChIKey</p>
<p><b>Conversion</b></p>

<p>•InChI2Struct: Convert InChI string(s) to structure(s) in InChI aux.info format</p>

<p>•InChI2InChI: Convert Convert InChI string(s) into InChI string(s)</p>
