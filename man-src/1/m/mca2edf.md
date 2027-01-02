---
title: "mca2edf(1)"
name: "mca2edf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mca2edf/"
description: "mca2edf – Convert SPEC file format files to EDF format"
---

<p>mca2edf – Convert SPEC file format files to EDF format</p>
 <h2>SYNOPSIS</h2>
<pre><code>mca2edf [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>X-ray maps were stored at the European Synchrotron Radiation Facility as a set of images in ESRF Data Format (EDF). The image rows being associated to points of a horizontal sample scan and the image columns to the spectrum channels.</p>
<p>This tool allows one to convert a set of files wrapped by the PyMca Toolkit as SPEC file format, and therefore without sample position information, to European Synchrotron Radiation Facility data format (EDF).</p>
<p>Its usefulness is nowdays somehow limited because recent PyMca developements allow to reshape nspectra x nchannels datasets in the tools making use of the shape information (pymcaroitool, pymcapostbatch).</p>
 <h2>EXAMPLES</h2>
<p><b>mca2edf</b> <br/> Open a dialog to select input files, output directory and the <br/> number of spectra on each horizontal row.</p>
<p><b>mca2edf --outdir=/tmp --mcastep=2 *.mca</b> <br/> Convert all the .mca files in current directory to a set of EDF <br/> files containing two spectra. The output is placed in /tmp</p>
<p><b>mca2edf --outdir=/tmp --mcastep=2 --listfile=input_file</b> <br/> Same as before but applied to all the files listed in input_file. <br/> Each line of input_file must contain a valid file name.</p>
 <h2>SEE ALSO</h2>
<p>pymcaroitool, pymcapostbatch</p>
