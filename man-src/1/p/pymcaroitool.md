---
title: "pymcaroitool(1)"
name: "pymcaroitool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pymcaroitool/"
description: "pymcaroitool – PyMca region-of-interest imaging X application"
---

<p>pymcaroitool – PyMca region-of-interest imaging X application</p>
 <h2>SYNOPSIS</h2>
<pre><code>pymcaroitool [OPTIONS]... [FILE(S)]</code></pre><h2>DESCRIPTION</h2>
<p>Start the graphical user interface of the PyMca X-Ray Fluorescence Toolkit region-of-interest imaging tool.</p>
<p>This tool is best suited for handling datasets that can be represented by three-dimensional arrays. Typical cases are stacks of images (first dimension is image number) or 2D maps of 1D spectra (last dimension is spectrum channel number).</p>
<p>It allows one to display maps of particular regions of the spectra or spectra of a particular region of the map.</p>
<p>A system of plugins allows to extend the capabilities of this tool. Plugins for multivariate analysis are already built in.</p>

<p>If FILE is given, it will be opened in the program provided its format is supported.</p>

 <h2>EXAMPLES</h2>
<p><b>pymcaroitool</b></p>
<p>Start the program with a file browser to select the input files.</p>
<p><b>pymcaroitool --binding=XX</b></p>
<p>Start the program using the selected Qt binding. It has to be one of PyQt5 (default), PyQt6, PySide6 or PySide2.</p>
<p><b>pymcaroitool file_0001.edf</b></p>
<p>Tries to open the file named file_0001.edf and all indexed files of the form file_????.edf where ???? is a number.</p>
<p><b>pymcaroitool --imagestack=1 file_0001.edf</b></p>
<p>Tries to open the file named file_0001.edf and all indexed files of the form file_????.edf where ???? is a number as a set of images.</p>
<p><b>pymcaroitool uncompressed_tiff_file_0001.tif</b></p>
<p>Tries to open a series of uncompressed TIFF files as an image stack.</p>
<p><b>pymcaroitool --begin=100 --end=200 --filepattern=file_%05d.edf</b></p>
<p>Start the program loading the single indexed files from file_00100.edf to file_00200.edf</p>
<p><b>pymcaroitool --begin=10,100 --end=20,200 --filepattern=row%d_col%04d.dat</b></p>
<p>Load the double indexed files from row10_col0100.dat, row10_col0101.dat, ... to row20_col0199.dat, row20_col0200.dat</p>
<p><b>pymcaroitool --logging=XX</b></p>
<p>Set the logging level. Allowed values are, in increasing order of verbosity: critical, error, warning (default), info, debug. Alternatively, you can specify a value in range 0 (critical) to 4 (debug).</p>

 <h2>CAVEATS</h2>
<p>If files f_000.xxx and f_001.xxx are present in the same directory, and only one of them is selected, the program will always try to load both of them unless a cumbersome way using a file pattern is used.</p>
 <h2>SEE ALSO</h2>
<p>HDF5, h5py</p>
