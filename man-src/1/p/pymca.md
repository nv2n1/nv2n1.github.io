---
title: "pymca(1)"
name: "pymca"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pymca/"
description: "pymca – PyMca X-Ray Fluorescence Toolkit main application"
---

<p>pymca – PyMca X-Ray Fluorescence Toolkit main application</p>
 <h2>SYNOPSIS</h2>
<pre><code>pymca [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Start the graphical user interface of the PyMca X-Ray Fluorescence Toolkit main window using latest user defined default settings.</p>

<p>If FILE is given, it will be opened in the program provided its format is supported.</p>
<p><b>-f</b> bypass user defined default settings</p>
 <h2>EXAMPLES</h2>
<p><b>pymca -f</b></p>
<p>Start the program bypassing user defined default settings.</p>
<p><b>pymca -f LShellConstants.dat</b></p>
<p>Open the LShellConstants.dat and list its contents in the source browser.</p>
<p><b>pymca -f your_HDF5_file.h5</b></p>
<p>Allows one to browse the HDF5 file your_HDF5_file.h5 in PyMca if the Python module h5py is installed.</p>
<p><b>pymca --nativefiledialogs=X</b></p>
<p>With X set to 1, the program will use the file dialogs from the operating system. With X set to 0, the program will use Qt file dialogs.</p>
<p><b>pymca --backend=XX</b></p>
<p>Start the program using the selected graphics backend (mpl for matplotlib, gl for OpenGL, silx for silx library)</p>
<p><b>pymca --binding=XX</b></p>
<p>Start the program using the selected Qt binding. It has to be one of PyQt5 (default), PyQt6, PySide6 or PySide2. i <b>pymca --logging=XX</b></p>
<p>Set the logging level. Allowed values are, in increasing order of verbosity: critical, error, warning (default), info, debug. Alternatively, you can specify an integer in range 0 (critical) to 4 (debug).</p>
 <h2>SEE ALSO</h2>
<p>HDF5, h5py</p>
