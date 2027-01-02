---
title: "mrcfile-validate(1)"
name: "mrcfile-validate"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcfile-validate/"
description: "mrcfile – mrcfile Documentation"
---

<p>mrcfile – mrcfile Documentation</p>
<p>Get started by reading the Overview of mrcfile.py and the Usage Guide.</p>
<p>You can also look at the Source documentation.</p> <h2>OVERVIEW OF MRCFILE.PY</h2>
<p><b>mrcfile</b> is a Python implementation of the MRC2014 file format &lt;http://www.ccpem.ac.uk/mrc_format/mrc2014.php&gt;, which is used in structural biology to store image and volume data.</p>
<p>It allows MRC files to be created and opened easily using a very simple API, which exposes the file's header and data as numpy &lt;http://www.numpy.org/&gt; arrays. The code runs in Python 2 and 3 and is fully unit-tested.</p>
<p>This library aims to allow users and developers to read and write standard-compliant MRC files in Python as easily as possible, and with no dependencies on any compiled libraries except numpy &lt;http://www.numpy.org/&gt;. You can use it interactively to inspect files, correct headers and so on, or in scripts and larger software packages to provide basic MRC file I/O functions.</p> <h3>Key Features</h3> <ul> <li>Clean, simple API for access to MRC files</li> <li>Easy to install and use</li> <li>Validation of files according to the MRC2014 format</li> <li>Seamless support for gzip and bzip2 files</li> <li>Memory-mapped file option for fast random access to very large files</li> <li>Asynchronous opening option for background loading of multiple files</li> <li>Runs in Python 2 &amp; 3, on Linux, Mac OS X and Windows</li>
</ul><h3>Installation</h3>
<p>The <b>mrcfile</b> library is available from the Python package index &lt;https://pypi.org/project/mrcfile&gt;:</p> 
<pre>pip install mrcfile
</pre>
<p>Or from conda-forge &lt;https://anaconda.org/conda-forge/mrcfile&gt;:</p> 
<pre>conda install --channel conda-forge mrcfile
</pre>
<p>It is also included in the <b>ccpem-python</b> environment in the CCP-EM &lt;http://www.ccpem.ac.uk&gt; software suite.</p>
<p>The source code (including the full test suite) can be found on GitHub &lt;https://github.com/ccpem/mrcfile&gt;.</p> <h3>Basic usage</h3>
<p>The easiest way to open a file is with the mrcfile.open &lt;http://mrcfile.readthedocs.io/en/latest/source/mrcfile.html#mrcfile.open&gt; and mrcfile.new &lt;http://mrcfile.readthedocs.io/en/latest/source/mrcfile.html#mrcfile.new&gt; functions. These return an MrcFile &lt;http://mrcfile.readthedocs.io/en/latest/usage_guide.html#using-mrcfile-objects&gt; object which represents an MRC file on disk.</p>
<p>To open an MRC file and read a slice of data:</p> 
<pre>&gt;&gt;&gt; import mrcfile
&gt;&gt;&gt; with mrcfile.open('tests/test_data/EMD-3197.map') as mrc:
...     mrc.data[10,10]
...
array([ 2.58179283,  3.1406002 ,  3.64495397,  3.63812137,  3.61837363,
        4.0115056 ,  3.66981959,  2.07317996,  0.1251585 , -0.87975615,
        0.12517013,  2.07319379,  3.66982722,  4.0115037 ,  3.61837196,
        3.6381247 ,  3.64495087,  3.14059472,  2.58178973,  1.92690361], dtype=float32)
</pre>
<p>To create a new file with a 2D data array, and change some values:</p> 
<pre>&gt;&gt;&gt; array = np.zeros((5, 5), dtype=np.int8)
&gt;&gt;&gt; with mrcfile.new('tmp.mrc') as mrc:
...     mrc.set_data(array)
...     mrc.data[1:4,1:4] = 10
...     mrc.data
...
array([[ 0,  0,  0,  0,  0],
       [ 0, 10, 10, 10,  0],
       [ 0, 10, 10, 10,  0],
       [ 0, 10, 10, 10,  0],
       [ 0,  0,  0,  0,  0]], dtype=int8)
</pre>
<p>The data will be saved to disk when the file is closed, either automatically at the end of the <b>with</b> block (like a normal Python file object) or manually by calling <b>close()</b>. You can also call <b>flush()</b> to write any changes to disk and keep the file open.</p>
<p>To validate an MRC file:</p> 
<pre>&gt;&gt;&gt; mrcfile.validate('tests/test_data/EMD-3197.map')
File does not declare MRC format version 20140 or 20141: nversion = 0
False
&gt;&gt;&gt; mrcfile.validate('tmp.mrc')
True
</pre>
<h3>Documentation</h3>
<p>Full documentation is available on Read the Docs &lt;http://mrcfile.readthedocs.org&gt;.</p> <h3>Citing mrcfile</h3>
<p>If you find <b>mrcfile</b> useful in your work, please cite:</p>
<p>Burnley T, Palmer C &amp; Winn M (2017) Recent developments in the CCP-EM software suite. <i>Acta Cryst.</i> D<b>73</b>:469--477. doi: 10.1107/S2059798317007859 &lt;https://doi.org/10.1107/S2059798317007859&gt;</p> <h3>Contributing</h3>
<p>Please use the GitHub issue tracker &lt;https://github.com/ccpem/mrcfile/issues&gt; for bug reports and feature requests, or email CCP-EM &lt;mailto:ccpem@stfc.ac.uk&gt;.</p>
<p>Code contributions are also welcome, please submit pull requests to the GitHub repository &lt;https://github.com/ccpem/mrcfile&gt;.</p>
<p>To run the test suite, go to the top-level project directory (which contains the <b>mrcfile</b> and <b>tests</b> packages) and run <b>python -m unittest tests</b>. (Or, if you have tox &lt;http://tox.readthedocs.org&gt; installed, run <b>tox</b>.)</p> <h3>Licence</h3>
<p>The project is released under the BSD licence.</p> <h2>USAGE GUIDE</h2>
<p>This is a detailed guide to using the <b>mrcfile</b> Python library. For a brief introduction, see the overview.</p> <h3>Opening MRC files</h3> <h3>Normal file access</h3>
<p>MRC files can be opened using the <b>mrcfile.new()</b> or <b>mrcfile.open()</b> functions. These return an instance of the <b>MrcFile</b> class, which represents an MRC file on disk and makes the file's header, extended header and data available for read and write access as numpy arrays &lt;https://docs.scipy.org/doc/numpy/reference/arrays.ndarray.html&gt;. :</p> 
<pre>&gt;&gt;&gt; # First, create a simple dataset
&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; example_data = np.arange(12, dtype=np.int8).reshape(3, 4)
&gt;&gt;&gt; # Make a new MRC file and write the data to it:
&gt;&gt;&gt; import mrcfile
&gt;&gt;&gt; with mrcfile.new('tmp.mrc') as mrc:
...     mrc.set_data(example_data)
...
&gt;&gt;&gt; # The file is now saved on disk. Open it again and check the data:
&gt;&gt;&gt; with mrcfile.open('tmp.mrc') as mrc:
...     mrc.data
...
array([[ 0,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]], dtype=int8)
</pre>
<h3>Simple data access</h3>
<p>Alternatively, for even quicker access to MRC data but with minimal control of the file header, you can use the <b>read()</b> and <b>write()</b> functions. These do not return <b>MrcFile</b> objects but instead work directly with numpy arrays &lt;https://docs.scipy.org/doc/numpy/reference/arrays.ndarray.html&gt;:</p> 
<pre>&gt;&gt;&gt; # First, create a simple dataset
&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; example_data_2 = np.arange(6, dtype=np.int8).reshape(3, 2)
&gt;&gt;&gt; # Write the data to a new MRC file:
&gt;&gt;&gt; mrcfile.write('tmp2.mrc', example_data_2)
&gt;&gt;&gt; # Read it back:
&gt;&gt;&gt; mrcfile.read('tmp2.mrc')
array([[0, 1],
       [2, 3],
       [4, 5]], dtype=int8)
</pre>
<h3>Handling compressed files</h3>
<p>All of the functions shown above can also handle gzip- or bzip2-compressed files very easily:</p> 
<pre>&gt;&gt;&gt; # Make a new gzipped MRC file:
&gt;&gt;&gt; with mrcfile.new('tmp.mrc.gz', compression='gzip') as mrc:
...     mrc.set_data(example_data * 2)
...
&gt;&gt;&gt; # Open it again with the normal open function:
&gt;&gt;&gt; with mrcfile.open('tmp.mrc.gz') as mrc:
...     mrc.data
...
array([[ 0,  2,  4,  6],
       [ 8, 10, 12, 14],
       [16, 18, 20, 22]], dtype=int8)
&gt;&gt;&gt; # Same again for bzip2:
&gt;&gt;&gt; with mrcfile.new('tmp.mrc.bz2', compression='bzip2') as mrc:
...     mrc.set_data(example_data * 3)
...
&gt;&gt;&gt; # Open it again with the normal read function:
&gt;&gt;&gt; mrcfile.read('tmp.mrc.bz2')
array([[ 0,  3,  6,  9],
       [12, 15, 18, 21],
       [24, 27, 30, 33]], dtype=int8)
&gt;&gt;&gt; # The write function applies compression automatically based on the file name
&gt;&gt;&gt; mrcfile.write('tmp2.mrc.gz', example_data * 4)
&gt;&gt;&gt; # The new file is opened as a GzipMrcFile object:
&gt;&gt;&gt; with mrcfile.open('tmp2.mrc.gz') as mrc:
...     print(mrc)
...
GzipMrcFile('tmp2.mrc.gz', mode='r')
</pre>
<h3>Closing files and writing to disk</h3>
<p><b>MrcFile</b> objects should be closed when they are finished with, to ensure any changes are flushed to disk and the underlying file object is closed:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # do things...
&gt;&gt;&gt; mrc.close()
</pre>
<p>As we saw in the examples above, <b>MrcFile</b> objects support Python's <b>with</b> statement, which will ensure the file is closed properly after use (like a normal Python file object). It's generally a good idea to use <b>with</b> if possible, but sometimes when running Python interactively (as in some of these examples), it's more convenient to open a file and keep using it without having to work in an indented block. If you do this, remember to close the file at the end!</p>
<p>There's also a <b>flush()</b> method that writes the MRC data to disk but leaves the file open:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # do things...
&gt;&gt;&gt; mrc.flush()  # make sure changes are written to disk
&gt;&gt;&gt; # continue using the file...
&gt;&gt;&gt; mrc.close()  # close the file when finished
</pre>
<h3>MrcFile subclasses</h3>
<p>For most purposes, the top-level functions in <b>mrcfile</b> should be all you need to open MRC files, but it is also possible to directly instantiate <b>MrcFile</b> and its subclasses, <b>GzipMrcFile</b>, <b>Bzip2MrcFile</b> and <b>MrcMemmap</b>:</p> 
<pre>&gt;&gt;&gt; with mrcfile.mrcfile.MrcFile('tmp.mrc') as mrc:
...     mrc
...
MrcFile('tmp.mrc', mode='r')
&gt;&gt;&gt; with mrcfile.gzipmrcfile.GzipMrcFile('tmp.mrc.gz') as mrc:
...     mrc
...
GzipMrcFile('tmp.mrc.gz', mode='r')
&gt;&gt;&gt; with mrcfile.bzip2mrcfile.Bzip2MrcFile('tmp.mrc.bz2') as mrc:
...     mrc
...
Bzip2MrcFile('tmp.mrc.bz2', mode='r')
&gt;&gt;&gt; with mrcfile.mrcmemmap.MrcMemmap('tmp.mrc') as mrc:
...     mrc
...
MrcMemmap('tmp.mrc', mode='r')
</pre>
<h3>File modes</h3>
<p><b>MrcFile</b> objects can be opened in three modes: <b>r</b>, <b>r+</b> and <b>w+</b>. These correspond to the standard Python file modes, so <b>r</b> opens a file in read-only mode:</p> 
<pre>&gt;&gt;&gt; # The default mode is 'r', for read-only access:
&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc')
&gt;&gt;&gt; mrc
MrcFile('tmp.mrc', mode='r')
&gt;&gt;&gt; mrc.set_data(example_data)
Traceback (most recent call last):
  ...
ValueError: MRC object is read-only
&gt;&gt;&gt; mrc.close()
</pre>
<p><b>r+</b> opens it for reading and writing:</p> 
<pre>&gt;&gt;&gt; # Using mode 'r+' allows read and write access:
&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; mrc
MrcFile('tmp.mrc', mode='r+')
&gt;&gt;&gt; mrc.set_data(example_data)
&gt;&gt;&gt; mrc.data
array([[ 0,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]], dtype=int8)
&gt;&gt;&gt; mrc.close()
</pre>
<p>and <b>w+</b> opens a new, empty file (also for both reading and writing):</p> 
<pre>&gt;&gt;&gt; # Mode 'w+' creates a new empty file:
&gt;&gt;&gt; mrc = mrcfile.open('empty.mrc', mode='w+')
&gt;&gt;&gt; mrc
MrcFile('empty.mrc', mode='w+')
&gt;&gt;&gt; mrc.data
array([], dtype=int8)
&gt;&gt;&gt; mrc.close()
</pre>
<p>The <b>new()</b> function is effectively shorthand for <b>open(name, mode='w+')</b>:</p> 
<pre>&gt;&gt;&gt; # Make a new file
&gt;&gt;&gt; mrc = mrcfile.new('empty.mrc')
Traceback (most recent call last):
  ...
ValueError: File 'empty.mrc' already exists; set overwrite=True to overwrite it
&gt;&gt;&gt; # Ooops, we've already got a file with that name!
&gt;&gt;&gt; # If we're sure we want to overwrite it, we can try again:
&gt;&gt;&gt; mrc = mrcfile.new('empty.mrc', overwrite=True)
&gt;&gt;&gt; mrc
MrcFile('empty.mrc', mode='w+')
&gt;&gt;&gt; mrc.close()
</pre>
<h3>Permissive read mode</h3>
<p>Normally, if an MRC file is badly invalid, an exception is raised when the file is opened. This can be a problem if we want to, say, open a file and fix a header problem. To deal with this situation, <b>open()</b> and <b>mmap()</b> provide an optional <b>permissive</b> argument. If this is set to <b>True</b>, problems with the file will cause warnings to be issued (using Python's <b>warnings</b> module) instead of raising exceptions, and the file will continue to be interpreted as far as possible.</p>
<p>Let's see an example. First we'll deliberately make an invalid file:</p> 
<pre>&gt;&gt;&gt; # Make a new file and deliberately make a mistake in the header
&gt;&gt;&gt; with mrcfile.new('invalid.mrc') as mrc:
...     mrc.header.map = b'map '  # standard requires b'MAP '
...
</pre>
<p>Now when we try to open the file, an exception is raised:</p> 
<pre>&gt;&gt;&gt; # Opening an invalid file raises an exception:
&gt;&gt;&gt; mrc = mrcfile.open('invalid.mrc')
Traceback (most recent call last):
  ...
ValueError: Map ID string not found - not an MRC file, or file is corrupt
</pre>
<p>If we use permissive mode, we can open the file, and we'll see a warning about the problem (except that here, we have to catch the warning and print the message manually, because warnings don't play nicely with doctests!):</p> 
<pre>&gt;&gt;&gt; # Opening in permissive mode succeeds, with a warning:
&gt;&gt;&gt; with warnings.catch_warnings(record=True) as w:
...     mrc = mrcfile.open('invalid.mrc', permissive=True)
...     print(w[0].message)
...
Map ID string not found - not an MRC file, or file is corrupt
</pre>
<p>Now let's fix the file:</p> 
<pre>&gt;&gt;&gt; # Fix the invalid file by correcting the header
&gt;&gt;&gt; with mrcfile.open('invalid.mrc', mode='r+', permissive=True) as mrc:
...     mrc.header.map = mrcfile.constants.MAP_ID
...
</pre>
<p>And now we should be able to open the file again normally:</p> 
<pre>&gt;&gt;&gt; # Now we don't need permissive mode to open the file any more:
&gt;&gt;&gt; mrc = mrcfile.open('invalid.mrc')
&gt;&gt;&gt; mrc.close()
</pre>
<p>The problems that can cause an exception when opening an MRC file are:</p> <dl> 
<dt>1.</dt> 
<dd>The header's <b>map</b> field is not set correctly to confirm the file type. If the file is otherwise correct, permissive mode should be able to read the file normally.</dd> 
<dt>2.</dt> 
<dd>The machine stamp is invalid and so the file's byte order cannot be determined. In this case, permissive mode assumes that the byte order is little-endian and continues trying to read the file. If the file is actually big-endian, the mode and data size checks will also fail because these values depend on the endianness and will be nonsensical.</dd> 
<dt>3.</dt> 
<dd>The mode number is not recognised. Currently accepted modes are 0, 1, 2, 4, 6 and 12.</dd> 
<dt>4.</dt> 
<dd>The data block is not large enough for the specified data type and dimensions.</dd>
</dl><p>In the last two cases, the data block will not be read and the <b>data</b> attribute will be set to <b>None</b>.</p>
<p>Fixing invalid files can be quite complicated! This usage guide might be expanded in future to explain how to analyse and fix problems, or the library itself might be improved to fix certain problems automatically. For now, if you have trouble with an invalid file, inspecting the code in this library might help you to work out how to approach the problem (start with <b>MrcInterpreter._read_header()</b>), or you could try asking on the CCP-EM mailing list &lt;https://www.jiscmail.ac.uk/CCPEM&gt; for advice.</p> <h3>A note on axis ordering</h3>
<p><b>mrcfile</b> follows the Python / C-style convention for axis ordering. This means that the first index is the slowest axis (typically Z for volume data or Y for images) and the last index is the fastest axis (typically X), and the numpy arrays are C-contiguous:</p> 
<pre>&gt;&gt;&gt; data = mrcfile.read('tmp.mrc')
&gt;&gt;&gt; data
array([[ 0,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]], dtype=int8)
&gt;&gt;&gt; data[1, 0]  # x = 0, y = 1
4
&gt;&gt;&gt; data[2, 3]  # x = 3, y = 2
11
&gt;&gt;&gt; data.flags.c_contiguous
True
&gt;&gt;&gt; data.flags.f_contiguous
False
</pre>
<p>Note that this axis order is the opposite of the FORTRAN-style convention that is used by some other software in structural biology. This can cause confusing errors!</p> <h3>Using MrcFile objects</h3> <h3>Accessing the header and data</h3>
<p>The header and data arrays can be accessed using the <b>header</b>, <b>extended_header</b> and <b>data</b> attributes:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc')
&gt;&gt;&gt; mrc.header
rec.array((4, 3, 1, ...),
          dtype=[('nx', ...)])
&gt;&gt;&gt; mrc.extended_header
array([],
      dtype='|V1')
&gt;&gt;&gt; mrc.data
array([[ 0,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]], dtype=int8)
&gt;&gt;&gt; mrc.close()
</pre>
<p>These attributes are read-only and cannot be assigned to directly, but (unless the file mode is <b>r</b>) the arrays can be modified in-place:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # A new data array cannot be assigned directly to the data attribute
&gt;&gt;&gt; mrc.data = np.ones_like(example_data)
Traceback (most recent call last):
  ...
AttributeError: can't set attribute
&gt;&gt;&gt; # But the data can be modified by assigning to a slice or index
&gt;&gt;&gt; mrc.data[0, 0] = 10
&gt;&gt;&gt; mrc.data
array([[10,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]], dtype=int8)
&gt;&gt;&gt; # All of the data values can be replaced this way, as long as the data
&gt;&gt;&gt; # size, shape and type are not changed
&gt;&gt;&gt; mrc.data[:] = np.ones_like(example_data)
&gt;&gt;&gt; mrc.data
array([[1, 1, 1, 1],
       [1, 1, 1, 1],
       [1, 1, 1, 1]], dtype=int8)
&gt;&gt;&gt; mrc.close()
</pre>
<p>To replace the data or extended header completely, call the <b>set_data()</b> and <b>set_extended_header()</b> methods:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; data_3d = np.linspace(-1000, 1000, 20, dtype=np.int16).reshape(2, 2, 5)
&gt;&gt;&gt; mrc.set_data(data_3d)
&gt;&gt;&gt; mrc.data
array([[[-1000,  -895,  -790,  -685,  -579],
        [ -474,  -369,  -264,  -158,   -53]],
       [[   52,   157,   263,   368,   473],
        [  578,   684,   789,   894,  1000]]], dtype=int16)
&gt;&gt;&gt; # Setting a new data array updates the header dimensions to match
&gt;&gt;&gt; mrc.header.nx
array(5, dtype=int32)
&gt;&gt;&gt; mrc.header.ny
array(2, dtype=int32)
&gt;&gt;&gt; mrc.header.nz
array(2, dtype=int32)
&gt;&gt;&gt; # We can also set the extended header in the same way
&gt;&gt;&gt; string_array = np.fromstring(b'The extended header can hold any kind of numpy array', dtype='S52')
&gt;&gt;&gt; mrc.set_extended_header(string_array)
&gt;&gt;&gt; mrc.extended_header
array([b'The extended header can hold any kind of numpy array'],
      dtype='|S52')
&gt;&gt;&gt; # Setting the extended header updates the header's nsymbt field to match
&gt;&gt;&gt; mrc.header.nsymbt
array(52, dtype=int32)
&gt;&gt;&gt; mrc.close()
</pre>
<p>Note that setting an extended header does not automatically set or change the header's <b>exttyp</b> field. You should set this yourself to identify the type of extended header you are using.</p>
<p>For a quick overview of the contents of a file's header, call <b>print_header()</b>:</p> 
<pre>&gt;&gt;&gt; with mrcfile.open('tmp.mrc') as mrc:
...     mrc.print_header()
...
nx              : 5
ny              : 2
nz              : 2
mode            : 1
nxstart ...
</pre>
<h3>Indexing the extended header</h3>
<p>The <b>extended_header</b> attribute will return an array of the bytes in the extended header. However, some extended headers are structured and consist of a sequence of metadata blocks, where each block corresponds to a single image, or slice, in the data array. The attribute <b>indexed_extended_header</b> is intended for more convenient access to the indexed sequence of metadata blocks, for known extended header types. It will return an array with the appropriate numpy dtype set (or <b>None</b> in the case of failure) for an indexable extended header array, even if the extended header itself contains trailing padding bytes.</p>
<p>Currently two extended header types (<b>exttyp</b>) are recognised as indexable: <b>'FEI1'</b> and <b>'FEI2'</b>. Other types may be added in future.</p> <h3>Voxel size</h3>
<p>The voxel (or pixel) size in the file can be accessed using the <b>voxel_size</b> attribute, which returns a <b>numpy record array</b> with three fields, <b>x</b>, <b>y</b> and <b>z</b>, for the voxel size in each dimension:</p> 
<pre>&gt;&gt;&gt; with mrcfile.open('tmp.mrc') as mrc:
...     mrc.voxel_size
...
rec.array((0.,  0.,  0.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
</pre>
<p>In a new file, the voxel size is zero by default. To set the voxel size, you can assign to the <b>voxel_size</b> attribute, using a single number (for an isotropic voxel size), a 3-tuple or a single-item record array with <b>x</b>, <b>y</b> and <b>z</b> fields (which must be in that order):</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # Set a new isotropic voxel size:
&gt;&gt;&gt; mrc.voxel_size = 1.0
&gt;&gt;&gt; mrc.voxel_size
rec.array((1.,  1.,  1.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; # Set an anisotropic voxel size using a tuple:
&gt;&gt;&gt; mrc.voxel_size = (1.0, 2.0, 3.0)
&gt;&gt;&gt; mrc.voxel_size
rec.array((1.,  2.,  3.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; # And set a different anisotropic voxel size using a record array:
&gt;&gt;&gt; mrc.voxel_size = np.rec.array(( 4.,  5.,  6.), dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; mrc.voxel_size
rec.array((4.,  5.,  6.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; mrc.close()
</pre>
<p>The sizes are not stored directly in the MRC header, but are calculated when required from the header's cell and grid size fields. The voxel size can therefore be changed by altering the cell size:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # Check the current voxel size in X:
&gt;&gt;&gt; mrc.voxel_size.x
array(4., dtype=float32)
&gt;&gt;&gt; # And check the current cell dimensions:
&gt;&gt;&gt; mrc.header.cella
rec.array((20.,  10.,  6.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; # Now change the cell's X length:
&gt;&gt;&gt; mrc.header.cella.x = 10
&gt;&gt;&gt; # And we see the voxel size has also changed:
&gt;&gt;&gt; mrc.voxel_size.x
array(2., dtype=float32)
&gt;&gt;&gt; mrc.close()
</pre>
<p>Equivalently, the cell size will be changed if a new voxel size is given:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # Check the current cell dimensions:
&gt;&gt;&gt; mrc.header.cella
rec.array((10.,  10.,  6.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; # Set a new voxel size:
&gt;&gt;&gt; mrc.voxel_size = 1.0
&gt;&gt;&gt; # And our cell size has been updated:
&gt;&gt;&gt; mrc.header.cella
rec.array((5.,  2.,  1.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; mrc.close()
</pre>
<p>Because the voxel size array is calculated on demand, assigning back to it wouldn't work so it's flagged as read-only:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # This doesn't work
&gt;&gt;&gt; mrc.voxel_size.x = 2.0
Traceback (most recent call last):
  ...
ValueError: assignment destination is read-only
&gt;&gt;&gt; # But you can do this
&gt;&gt;&gt; vsize = mrc.voxel_size.copy()
&gt;&gt;&gt; vsize.x = 2.0
&gt;&gt;&gt; mrc.voxel_size = vsize
&gt;&gt;&gt; mrc.voxel_size
rec.array((2.,  1.,  1.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; mrc.close()
</pre>
<p>Note that the calculated voxel size will change if the grid size is changed by replacing the data array:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # Check the current voxel size:
&gt;&gt;&gt; mrc.voxel_size
rec.array((2.,  1.,  1.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; # And the current data dimensions:
&gt;&gt;&gt; mrc.data.shape
(2, 2, 5)
&gt;&gt;&gt; # Replace the data with an array with a different shape:
&gt;&gt;&gt; mrc.set_data(example_data)
&gt;&gt;&gt; mrc.data.shape
(3, 4)
&gt;&gt;&gt; # ...and the voxel size has changed:
&gt;&gt;&gt; mrc.voxel_size
rec.array((2.5, 0.6666667, 1.),
          dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; mrc.close()
</pre>
<h3>Keeping the header and data in sync</h3>
<p>When a new data array is given (using <b>set_data()</b> or the <b>data</b> argument to <b>mrcfile.new()</b>), the header is automatically updated to ensure the file is is valid:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # Check the current data shape and header dimensions match
&gt;&gt;&gt; mrc.data.shape
(3, 4)
&gt;&gt;&gt; mrc.header.nx
array(4, dtype=int32)
&gt;&gt;&gt; mrc.header.nx == mrc.data.shape[-1]  # X axis is always the last in shape
True
&gt;&gt;&gt; # Let's also check the maximum value recorded in the header
&gt;&gt;&gt; mrc.header.dmax
array(11., dtype=float32)
&gt;&gt;&gt; mrc.header.dmax == mrc.data.max()
True
&gt;&gt;&gt; # Now set a data array with a different shape, and check the header again
&gt;&gt;&gt; mrc.set_data(data_3d)
&gt;&gt;&gt; mrc.data.shape
(2, 2, 5)
&gt;&gt;&gt; mrc.header.nx
array(5, dtype=int32)
&gt;&gt;&gt; mrc.header.nx == mrc.data.shape[-1]
True
&gt;&gt;&gt; # The data statistics are updated as well
&gt;&gt;&gt; mrc.header.dmax
array(1000., dtype=float32)
&gt;&gt;&gt; mrc.header.dmax == mrc.data.max()
True
&gt;&gt;&gt; mrc.close()
</pre>
<p>If the data array is modified in place, for example by editing values or changing the shape or dtype attributes, the header will no longer be correct:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; mrc.data.shape
(2, 2, 5)
&gt;&gt;&gt; # Change the data shape in-place and check the header
&gt;&gt;&gt; mrc.data.shape = (5, 4)
&gt;&gt;&gt; mrc.header.nx == mrc.data.shape[-1]
False
&gt;&gt;&gt; # We'll also change some values and check the data statistics
&gt;&gt;&gt; mrc.data[2:] = 0
&gt;&gt;&gt; mrc.data.max()
0
&gt;&gt;&gt; mrc.header.dmax == mrc.data.max()
False
&gt;&gt;&gt; mrc.close()
</pre>
<p>Note that the header is deliberately not updated automatically except when <b>set_data()</b> is called, so if you need to override any of the automatic header values you can do.</p>
<p>To keep the header in sync with the data, three methods can be used to update the header:</p> <ul> <li><b>update_header_from_data()</b>: This updates the header's dimension fields, mode, space group and machine stamp to be consistent with the data array. Because it only inspects the data array's attributes, this method is fast even for very large arrays.</li> <li><b>update_header_stats()</b>: This updates the data statistics fields in the header (dmin, dmax, dmean and rms). This method can be slow with large data arrays because it has to access the full contents of the array.</li> <li><b>reset_header_stats()</b>: If the data values have changed and the statistics fields are invalid, but the data array is very large and you do not want to wait for <b>update_header_stats()</b> to run, you can call this method to reset the header's statistics fields to indicate that the values are undetermined.</li>
</ul><p>The file we just saved had an invalid header, but of course, that's what's used by <b>mrcfile</b> to work out how to read the file from disk! When we open the file again, our change to the shape has disappeared:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; mrc.data.shape
(2, 2, 5)
&gt;&gt;&gt; # Let's change the shape again, as we did before
&gt;&gt;&gt; mrc.data.shape = (5, 4)
&gt;&gt;&gt; mrc.header.nx == mrc.data.shape[-1]
False
&gt;&gt;&gt; # Now let's update the dimensions:
&gt;&gt;&gt; mrc.update_header_from_data()
&gt;&gt;&gt; mrc.header.nx
array(4, dtype=int32)
&gt;&gt;&gt; mrc.header.nx == mrc.data.shape[-1]
True
&gt;&gt;&gt; # The data statistics are still incorrect:
&gt;&gt;&gt; mrc.header.dmax
array(1000., dtype=float32)
&gt;&gt;&gt; mrc.header.dmax == mrc.data.max()
False
&gt;&gt;&gt; # So let's update those as well:
&gt;&gt;&gt; mrc.update_header_stats()
&gt;&gt;&gt; mrc.header.dmax
array(0., dtype=float32)
&gt;&gt;&gt; mrc.header.dmax == mrc.data.max()
True
&gt;&gt;&gt; mrc.close()
</pre>
<p>In general, if you're changing the shape, type or endianness of the data, it's easiest to use <b>set_data()</b> and the header will be kept up to date for you. If you start changing values in the data, remember that the statistics in the header will be out of date until you call <b>update_header_stats()</b> or <b>reset_header_stats()</b>.</p> <h3>Data dimensionality</h3>
<p>MRC files can be used to store several types of data: single images, image stacks, volumes and volume stacks. These are distinguished by the dimensionality of the data array and the space group number (the header's <b>ispg</b> field):</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Data type</td> <td style="border-right-style: solid;">Dimensions</td> <td>Space group</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Single image</td> <td style="border-right-style: solid;">2</td> <td>0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Image stack</td> <td style="border-right-style: solid;">3</td> <td>0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Volume</td> <td style="border-right-style: solid;">3</td> <td>1--230 (1 for normal EM data)</td> </tr> <tr> <td style="border-right-style: solid;">Volume stack</td> <td style="border-right-style: solid;">4</td> <td>401--630 (401 for normal EM data)</td> </tr>
</table>
<p><b>MrcFile</b> objects have methods to allow easy identification of the data type: <b>is_single_image()</b>, <b>is_image_stack()</b>, <b>is_volume()</b> and <b>is_volume_stack()</b>.</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc')
&gt;&gt;&gt; # The file currently contains two-dimensional data
&gt;&gt;&gt; mrc.data.shape
(5, 4)
&gt;&gt;&gt; len(mrc.data.shape)
2
&gt;&gt;&gt; # This is intepreted as a single image
&gt;&gt;&gt; mrc.is_single_image()
True
&gt;&gt;&gt; mrc.is_image_stack()
False
&gt;&gt;&gt; mrc.is_volume()
False
&gt;&gt;&gt; mrc.is_volume_stack()
False
&gt;&gt;&gt; mrc.close()
</pre>
<p>If a file already contains image or image stack data, new three-dimensional data is treated as an image stack; otherwise, 3D data is treated as a volume by default:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # New 3D data in an existing image file is treated as an image stack:
&gt;&gt;&gt; mrc.set_data(data_3d)
&gt;&gt;&gt; len(mrc.data.shape)
3
&gt;&gt;&gt; mrc.is_volume()
False
&gt;&gt;&gt; mrc.is_image_stack()
True
&gt;&gt;&gt; int(mrc.header.ispg)
0
&gt;&gt;&gt; mrc.close()
&gt;&gt;&gt; # But normally, 3D data is treated as a volume:
&gt;&gt;&gt; mrc = mrcfile.new('tmp.mrc', overwrite=True)
&gt;&gt;&gt; mrc.set_data(data_3d)
&gt;&gt;&gt; mrc.is_volume()
True
&gt;&gt;&gt; mrc.is_image_stack()
False
&gt;&gt;&gt; int(mrc.header.ispg)
1
&gt;&gt;&gt; mrc.close()
</pre>
<p>Call <b>set_image_stack()</b> and <b>set_volume()</b> to change the interpretation of 3D data. (Note: as well as changing <b>ispg</b>, these methods also change <b>mz</b> to be 1 for image stacks and equal to <b>nz</b> for volumes.)</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # Change the file to represent an image stack:
&gt;&gt;&gt; mrc.set_image_stack()
&gt;&gt;&gt; mrc.is_volume()
False
&gt;&gt;&gt; mrc.is_image_stack()
True
&gt;&gt;&gt; int(mrc.header.ispg)
0
&gt;&gt;&gt; # And now change it back to representing a volume:
&gt;&gt;&gt; mrc.set_volume()
&gt;&gt;&gt; mrc.is_volume()
True
&gt;&gt;&gt; mrc.is_image_stack()
False
&gt;&gt;&gt; int(mrc.header.ispg)
1
&gt;&gt;&gt; mrc.close()
</pre>
<p>Note that the MRC format &lt;http://www.ccpem.ac.uk/mrc_format/mrc2014.php&gt; allows the data axes to be swapped using the header's <b>mapc</b>, <b>mapr</b> and <b>maps</b> fields. This library does not attempt to swap the axes and simply assigns the columns to X, rows to Y and sections to Z. (The data array is indexed in C style, so data values can be accessed using <b>mrc.data[z][y][x]</b>.) In general, EM data is written using the default axes, but crystallographic data files might use swapped axes in certain space groups -- if this might matter to you, you should check the <b>mapc</b>, <b>mapr</b> and <b>maps</b> fields after opening the file and consider transposing the data array if necessary.</p> <h3>Data types</h3>
<p>Various numpy data types &lt;https://docs.scipy.org/doc/numpy/reference/arrays.dtypes.html&gt; can be used for MRC data arrays. The conversions to MRC mode numbers are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Data type</td> <td>MRC mode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">float16</td> <td>12 (see note below)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">float32</td> <td>2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">int8</td> <td>0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">int16</td> <td>1</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint8</td> <td>6 (note that data will be widened to 16 bits in the file)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint16</td> <td>6</td> </tr> <tr> <td style="border-right-style: solid;">complex64</td> <td>4</td> </tr>
</table>
<p>(Mode 3 and the proposed 4-bit mode 101 are not supported since there are no corresponding numpy dtypes.)</p>
<p>Note that mode 12 is a proposed extension to the MRC2014 format and is not yet widely supported by other software. If you need to write float16 data to MRC files in a compatible way, you should cast to float32 first and use mode 2.</p>
<p>No other data types are accepted, including integer types of more than 16 bits, or float types of more than 32 bits. Many numpy array creation routines use int64 or float64 dtypes by default, which means you will need to give a <b>dtype</b> argument to ensure the array can be used in an MRC file:</p> 
<pre>&gt;&gt;&gt; mrc = mrcfile.open('tmp.mrc', mode='r+')
&gt;&gt;&gt; # This does not work
&gt;&gt;&gt; mrc.set_data(np.zeros((4, 5)))
Traceback (most recent call last):
  ...
ValueError: dtype 'float64' cannot be converted to an MRC file mode
&gt;&gt;&gt; # But this does
&gt;&gt;&gt; mrc.set_data(np.zeros((4, 5), dtype=np.int16))
&gt;&gt;&gt; mrc.data
array([[0, 0, 0, 0, 0],
       [0, 0, 0, 0, 0],
       [0, 0, 0, 0, 0],
       [0, 0, 0, 0, 0]], dtype=int16)
&gt;&gt;&gt; mrc.close()
</pre>
<p>Warning: be careful if you have an existing numpy array in float64, int64 or int32 data types. If they try to convert them into one of the narrower types supported by <b>mrcfile</b> and they contain values outside the range of the target type, the values will silently overflow. For floating point formats this can lead to <b>inf</b> values, and with integers it can lead to entirely meaningless values. A full discussion of this issue is outside the scope of this guide; see the numpy documentation for more information.</p> <h3>Dealing with large files</h3>
<p><b>mrcfile</b> provides two ways of improving performance when handling large files: memory mapping and asynchronous (background) opening. Memory mapping &lt;https://en.wikipedia.org/wiki/Memory-mapped_file&gt; treats the file's data on disk as if it is already in memory, and only actually loads the data in small chunks when it is needed. Asynchronous opening &lt;https://en.wikipedia.org/wiki/Asynchronous_I/O&gt; uses a separate thread to open the file, allowing the main thread to carry on with other work while the file is loaded from disk in parallel.</p>
<p>Which technique is better depends on what you intend to do with the file and the characteristics of your computer, and it's usually worth testing both approaches and seeing what works best for your particular task. In general, memory mapping gives better performance when dealing with a single file, particularly if the file is very large. If you need to process several files, asynchronous opening can be faster because you can work on one file while loading the next one.</p> <h3>Memory-mapped files</h3>
<p>With very large files, it might be helpful to use the <b>mrcfile.mmap()</b> function to open the file, which will open the data as a <b>memory-mapped numpy array</b>. The contents of the array are only read from disk as needed, so this allows large files to be opened very quickly. Parts of the data can then be read and written by slicing the array:</p> 
<pre>&gt;&gt;&gt; # Let's make a new file to work with (only small for this example!)
&gt;&gt;&gt; mrcfile.write('maybe_large.mrc', example_data)
&gt;&gt;&gt; # Open the file in memory-mapped mode
&gt;&gt;&gt; mrc = mrcfile.mmap('maybe_large.mrc', mode='r+')
&gt;&gt;&gt; # Now read part of the data by slicing
&gt;&gt;&gt; mrc.data[1:3]
memmap([[ 4,  5,  6,  7],
        [ 8,  9, 10, 11]], dtype=int8)
&gt;&gt;&gt; # Set some values by assigning to a slice
&gt;&gt;&gt; mrc.data[1:3,1:3] = 0
&gt;&gt;&gt; # Read the entire array - with large files this might take a while!
&gt;&gt;&gt; mrc.data[:]
memmap([[ 0,  1,  2,  3],
        [ 4,  0,  0,  7],
        [ 8,  0,  0, 11]], dtype=int8)
&gt;&gt;&gt; mrc.close()
</pre>
<p>To create new large, empty files quickly, use the <b>mrcfile.new_mmap()</b> function. This creates an empty file with a given shape and data mode. An optional fill value can be provided but filling a very large mmap array can take a long time, so it's best to use this only when needed. If you plan to fill the array with other data anyway, it's better to leave the fill value as <b>None</b>. A typical use case would be to create a new file and then fill it slice by slice:</p> 
<pre>&gt;&gt;&gt; # Make a new, empty memory-mapped MRC file
&gt;&gt;&gt; mrc = mrcfile.new_mmap('mmap.mrc', shape=(3, 3, 4), mrc_mode=0)
&gt;&gt;&gt; # Fill each slice with a different value
&gt;&gt;&gt; for val in range(len(mrc.data)):
...     mrc.data[val] = val
...
&gt;&gt;&gt; mrc.data[:]
memmap([[[0, 0, 0, 0],
         [0, 0, 0, 0],
         [0, 0, 0, 0]],
        [[1, 1, 1, 1],
         [1, 1, 1, 1],
         [1, 1, 1, 1]],
        [[2, 2, 2, 2],
         [2, 2, 2, 2],
         [2, 2, 2, 2]]], dtype=int8)
</pre>
<h3>Asynchronous opening</h3>
<p>When processing several files in a row, asynchronous (background) opening can improve performance by allowing you to open multiple files in parallel. The <b>mrcfile.open_async()</b> function starts a background thread to open a file, and returns a <b>FutureMrcFile</b> object which you can call later to get the file after it's been opened:</p> 
<pre>&gt;&gt;&gt; # Open the first example file
&gt;&gt;&gt; mrc1 = mrcfile.open('maybe_large.mrc')
&gt;&gt;&gt; # Start opening the second example file before we process the first
&gt;&gt;&gt; future_mrc2 = mrcfile.open_async('tmp.mrc.gz')
&gt;&gt;&gt; # Now we'll do some calculations with the first file
&gt;&gt;&gt; mrc1.data.sum()
36
&gt;&gt;&gt; # Get the second file from its &quot;Future&quot; container ('result()' will wait
&gt;&gt;&gt; # until the file is ready)
&gt;&gt;&gt; mrc2 = future_mrc2.result()
&gt;&gt;&gt; # Before we process the second file, we'll start the third one opening
&gt;&gt;&gt; future_mrc3 = mrcfile.open_async('tmp.mrc.bz2')
&gt;&gt;&gt; mrc2.data.max()
22
&gt;&gt;&gt; # Finally, we'll get the third file and process it
&gt;&gt;&gt; mrc3 = future_mrc3.result()
&gt;&gt;&gt; mrc3.data
array([[ 0,  3,  6,  9],
       [12, 15, 18, 21],
       [24, 27, 30, 33]], dtype=int8)
</pre>
<p>As we saw in that example, calling <b>result()</b> will give us the <b>MrcFile</b> from the file opening operation. If the file hasn't been fully opened yet, <b>result()</b> will simply wait until it's ready. To avoid waiting, call <b>done()</b> to check if it's finished.</p> <h3>Validating MRC files</h3>
<p>MRC files can be validated with <b>mrcfile.validate()</b>, which prints an explanation of what is happening and also returns <b>True</b> if the file is valid or <b>False</b> otherwise:</p> 
<pre>&gt;&gt;&gt; mrcfile.validate('tmp.mrc')
Checking if tmp.mrc is a valid MRC2014 file...
File appears to be valid.
True
</pre>
<p>This works equally well for gzip- or bzip2-compressed files:</p> 
<pre>&gt;&gt;&gt; mrcfile.validate('tmp.mrc.gz')
Checking if tmp.mrc.gz is a valid MRC2014 file...
File appears to be valid.
True
&gt;&gt;&gt; mrcfile.validate('tmp.mrc.bz2')
Checking if tmp.mrc.bz2 is a valid MRC2014 file...
File appears to be valid.
True
</pre>
<p>Errors will cause messages to be printed to the console, and <b>validate()</b> will return <b>False</b>:</p> 
<pre>&gt;&gt;&gt; # Let's make a file which is valid except for the header's mz value
&gt;&gt;&gt; with mrcfile.new('tmp.mrc', overwrite=True) as mrc:
...     mrc.set_data(example_data)
...     mrc.header.mz = -1
...
&gt;&gt;&gt; # Now it should fail validation and print a helpful message
&gt;&gt;&gt; mrcfile.validate('tmp.mrc')
Checking if tmp.mrc is a valid MRC2014 file...
Header field 'mz' is negative
False
</pre>
<p>(More serious errors might also cause warnings to be printed to <b>sys.stderr</b>.)</p>
<p>Normally, messages are printed to <b>sys.stdout</b> (as normal for Python <b>print()</b> calls). <b>validate()</b> has an optional <b>print_file</b> argument which allows any text stream to be used for the output instead:</p> 
<pre>&gt;&gt;&gt; # Create a text stream to capture the output
&gt;&gt;&gt; import io
&gt;&gt;&gt; output = io.StringIO()
&gt;&gt;&gt; # Now validate the file...
&gt;&gt;&gt; mrcfile.validate('tmp.mrc', print_file=output)
False
&gt;&gt;&gt; # ...and check the output separately
&gt;&gt;&gt; print(output.getvalue().strip())
Checking if tmp.mrc is a valid MRC2014 file...
Header field 'mz' is negative
</pre>
<p>Behind the scenes, <b>mrcfile.validate()</b> opens the file in permissive mode using <b>mrcfile.open()</b> and then calls <b>MrcFile.validate()</b>. If you already have an <b>MrcFile</b> open, you can call its <b>validate()</b> method directly to check the file -- but note that the file size test might be inaccurate unless you call <b>flush()</b> first. To ensure the file is completely valid, it's best to flush or close the file and then validate it from scratch using <b>mrcfile.validate()</b>.</p>
<p>If you find that a file created with this library is invalid, and you haven't altered anything in the header in a way that might cause problems, please file a bug report on the issue tracker &lt;https://github.com/ccpem/mrcfile/issues&gt;!</p> <h3>Command line usage</h3>
<p>Some <b>mrcfile</b> functionality is available directly from the command line, via scripts that are installed along with the package, or in some cases by running modules with <b>python -m</b>.</p>
<p>(If you've downloaded the source code instead of installing via <b>pip</b>, run <b>pip install &lt;path-to-mrcfile&gt;</b> or <b>python setup.py install</b> to make the command line scripts available.)</p> <h3>Validation</h3>
<p>MRC files can be validated with the <b>mrcfile-validate</b> script:</p> 
<pre>$ mrcfile-validate tests/test_data/EMD-3197.map
Checking if tests/test_data/EMD-3197.map is a valid MRC2014 file...
File does not declare MRC format version 20140 or 20141: nversion = 0
$ # Exit status is 1 if file is invalid
$ echo $?
1
</pre>
<p>This script wraps the <b>mrcfile.validator</b> module, which can also be called directly:</p> 
<pre>$ python -m mrcfile.validator valid_file.mrc
Checking if valid_file.mrc is a valid MRC2014 file...
File appears to be valid.
$ echo $?
0
</pre>
<p>Multiple file names can be passed to either form of the command, and because these commands call <b>mrcfile.validate()</b> behind the scenes, gzip- and bzip2-compressed files can be validated as well:</p> 
<pre>$ mrcfile-validate valid_file_1.mrc valid_file_2.mrc.gz valid_file_3.mrc.bz2
Checking if valid_file_1.mrc is a valid MRC2014 file...
File appears to be valid.
Checking if valid_file_2.mrc is a valid MRC2014 file...
File appears to be valid.
Checking if valid_file_3.mrc is a valid MRC2014 file...
File appears to be valid.
</pre>
<h3>Examining MRC headers</h3>
<p>MRC file headers can be printed to the console with the <b>mrcfile-header</b> script:</p> 
<pre>$ mrcfile-header tests/test_data/EMD-3197.map
MRC header for tests/test_data/EMD-3197.map:
nx              : 20
ny              : 20
nz              : 20
mode            : 2
nxstart         : -2
nystart         : 0
nzstart         : 0
mx              : 20
my              : 20
mz              : 20
cella           : (228.0, 228.0, 228.0)
cellb           : (90.0, 90.0, 90.0)
...
...
</pre>
<p>Like <b>mrcfile-validate</b>, this also works for multiple files. If you want to access the same functionality from within Python, call <b>print_header()</b> on an open <b>MrcFile</b> object, or <b>mrcfile.command_line.print_headers()</b> with a list of file names.</p> <h3>API overview</h3> <h3>Class hierarchy</h3>
<p>The following classes are provided by the mrcfile.py library:</p> <ul> <li><b>MrcObject</b>: Represents a generic MRC-like data object in memory, and provides header, extended header and data arrays and methods for operating on them.</li> <li><b>MrcInterpreter</b>: Subclass of MrcObject that can read and/or write its MRC data from arbitrary byte I/O streams (including Python file objects).</li> <li><b>MrcFile</b>: Subclass of MrcInterpreter that opens a file from disk to use as its I/O stream. This is the normal class used for most interactions with MRC files.</li> <li><b>GzipMrcFile</b>: Reads and writes MRC data using compressed gzip files.</li> <li><b>Bzip2MrcFile</b>: Reads and writes MRC data using compressed bzip2 files.</li> <li><b>MrcMemmap</b>: Uses a memory-mapped data array, for fast random access to very large data files. MrcMemmap overrides various parts of the MrcFile implementation to ensure that the memory-mapped data array is opened, closed and moved correctly when the data or extended header array sizes are changed.</li>
</ul><h3>MrcFile attributes and methods</h3>
<p>Attributes:</p> <ul> <li><b>header</b></li> <li><b>extended_header</b></li> <li><b>indexed_extended_header</b></li> <li><b>data</b></li> <li><b>voxel_size</b></li>
</ul><p>Methods:</p> <ul> <li><b>set_extended_header()</b></li> <li><b>set_data()</b></li> <li><b>is_single_image()</b></li> <li><b>is_image_stack()</b></li> <li><b>is_volume()</b></li> <li><b>is_volume_stack()</b></li> <li><b>set_image_stack()</b></li> <li><b>set_volume()</b></li> <li><b>update_header_from_data()</b></li> <li><b>update_header_stats()</b></li> <li><b>reset_header_stats()</b></li> <li><b>print_header()</b></li> <li><b>validate()</b></li> <li><b>flush()</b></li> <li><b>close()</b></li>
</ul><h2>SOURCE DOCUMENTATION</h2> <h3>mrcfile -- Main package</h3> <h3>mrcfile</h3>
<p>A pure Python implementation of the MRC2014 file format.</p>
<p>For a full introduction and documentation, see &lt;http://mrcfile.readthedocs.io/&gt;</p> <h3>Functions</h3> <ul> <li><b>new()</b>: Create a new MRC file.</li> <li><b>open()</b>: Open an MRC file.</li> <li><b>open_async()</b>: Open an MRC file asynchronously.</li> <li><b>mmap()</b>: Open a memory-mapped MRC file (fast for large files).</li> <li><b>new_mmap()</b>: Create a new empty memory-mapped MRC file (fast for large files).</li> <li><b>validate()</b>: Validate an MRC file</li>
</ul><h3>Basic usage</h3>
<p>Examples assume that this package has been imported as <b>mrcfile</b> and numpy has been imported as <b>np</b>.</p>
<p>To open an MRC file and read a slice of data:</p>

<pre>&gt;&gt;&gt; with mrcfile.open('tests/test_data/EMD-3197.map') as mrc:
...     mrc.data[10,10]
...
array([ 2.58179283,  3.1406002 ,  3.64495397,  3.63812137,  3.61837363,
        4.0115056 ,  3.66981959,  2.07317996,  0.1251585 , -0.87975615,
        0.12517013,  2.07319379,  3.66982722,  4.0115037 ,  3.61837196,
        3.6381247 ,  3.64495087,  3.14059472,  2.58178973,  1.92690361], dtype=float32)
</pre>
<p>To create a new file with a 2D data array, and change some values:</p>

<pre>&gt;&gt;&gt; with mrcfile.new('tmp.mrc') as mrc:
...     mrc.set_data(np.zeros((5, 5), dtype=np.int8))
...     mrc.data[1:4,1:4] = 10
...     mrc.data
...
array([[ 0,  0,  0,  0,  0],
       [ 0, 10, 10, 10,  0],
       [ 0, 10, 10, 10,  0],
       [ 0, 10, 10, 10,  0],
       [ 0,  0,  0,  0,  0]], dtype=int8)
</pre> <h3>Background</h3>
<p>The MRC2014 format was described in the Journal of Structural Biology: &lt;http://dx.doi.org/10.1016/j.jsb.2015.04.002&gt;</p>
<p>The format specification is available on the CCP-EM website: &lt;http://www.ccpem.ac.uk/mrc_format/mrc2014.php&gt;</p> <h3>Members</h3> <dl> 
<dt><b>mrcfile.new(name, data=None, compression=None, overwrite=False)</b></dt> 
<dd>Create a new MRC file.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to use, as a string or <b>Path</b>.</li> <li><b>data</b> -- Data to put in the file, as a <b>numpy array</b>. The default is <b>None</b>, to create an empty file.</li> <li><b>compression</b> -- The compression format to use. Acceptable values are: <b>None</b> (the default; for no compression), <b>'gzip'</b> or <b>'bzip2'</b>. It's good practice to name compressed files with an appropriate extension (for example, <b>.mrc.gz</b> for gzip) but this is not enforced.</li> <li><b>overwrite</b> -- Flag to force overwriting of an existing file. If <b>False</b> and a file of the same name already exists, the file is not overwritten and an exception is raised.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An <b>MrcFile</b> object (or a subclass of it if <b>compression</b> is specified).</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the file already exists and overwrite is <br/> <b>False</b>.</li> <li><b>ValueError</b> -- If the compression format is not recognised.</li>
</ul>
<dl> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data array contains Inf or NaN values.</dd>
</dl>
<dl> 
<dt><b>mrcfile.open(name, mode='r', permissive=False, header_only=False)</b></dt> 
<dd>Open an MRC file. <p>This function opens both normal and compressed MRC files. Supported compression formats are: gzip, bzip2.</p> <p>It is possible to use this function to create new MRC files (using mode <b>w+</b>) but the <b>new()</b> function is more flexible.</p> <p>This function offers a permissive read mode for attempting to open corrupt or invalid files. In permissive mode, <b>warnings</b> are issued instead of exceptions if problems with the file are encountered. See <b>MrcInterpreter</b> or the usage guide for more information.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open, as a string or <b>Path</b>.</li> <li><b>mode</b> -- The file mode to use. This should be one of the following: <b>r</b> for read-only, <b>r+</b> for read and write, or <b>w+</b> for a new empty file. The default is <b>r</b>.</li> <li><b>permissive</b> -- Read the file in permissive mode. The default is <b>False</b>.</li> <li><b>header_only</b> -- Only read the header (and extended header) from the file. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An <b>MrcFile</b> object (or a <b>GzipMrcFile</b> object if the file is gzipped).</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the mode is not one of <b>r</b>, <b>r+</b> or <b>w+</b>.</li> <li><b>ValueError</b> -- If the file is not a valid MRC file and <br/> <b>permissive</b> is <b>False</b>.</li> <li><b>ValueError</b> -- If the mode is <b>w+</b> and the file already exists. <br/> (Call <b>new()</b> with <b>overwrite=True</b> to deliberately overwrite <br/> an existing file.)</li> <li><b>OSError</b> -- If the mode is <b>r</b> or <b>r+</b> and the file does not <br/> exist.</li>
</ul>
<dl> 
<dt><b>Warns</b></dt> 

</dl> <ul> <li><b>RuntimeWarning</b> -- If the file appears to be a valid MRC file but the data block is longer than expected from the dimensions in the header.</li> <li><b>RuntimeWarning</b> -- If the file is not a valid MRC file and <b>permissive</b> is <b>True</b>.</li> <li><b>RuntimeWarning</b> -- If the header's <b>exttyp</b> field is set to a known value but the extended header's size is not a multiple of the number of bytes in the corresponding dtype.</li>
</ul>
<dl> 
<dt><b>mrcfile.read(name)</b></dt> 
<dd>Read an MRC file's data into a numpy array. <p>This is a convenience function to read the data from an MRC file when there is no need for the file's header information. To read the headers as well, or if you need access to an <b>MrcFile</b> object representing the file, use <b>mrcfile.open()</b> instead.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> -- The file name to read, as a string or <b>Path</b>.</dd> 
<dt><b>Returns</b></dt> 
<dd>A <b>numpy array</b> containing the data from the file.</dd>
</dl>
<dl> 
<dt><b>mrcfile.write(name, data=None, overwrite=False, voxel_size=None)</b></dt> 
<dd>Write a new MRC file. <p>This is a convenience function to allow data to be quickly written to a file (with optional compression) using just a single function call. However, there is no control over the file's metadata except for optionally setting the voxel size. For more control, or if you need access to an <b>MrcFile</b> object representing the new file, use <b>mrcfile.new()</b> instead.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to use, as a string or <b>Path</b>. If the name ends with <b>.gz</b> or <b>.bz2</b>, the file will be compressed using gzip or bzip2 respectively.</li> <li><b>data</b> -- Data to put in the file, as a <b>numpy array</b>. The default is <b>None</b>, to create an empty file.</li> <li><b>overwrite</b> -- Flag to force overwriting of an existing file. If <b>False</b> and a file of the same name already exists, the file is not overwritten and an exception is raised.</li> <li><b>voxel_size</b> -- float | 3-tuple The voxel size to be written in the file header.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the file already exists and overwrite is <br/> <b>False</b>.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data array contains Inf or NaN values.</dd>
</dl>
<dl> 
<dt><b>mrcfile.open_async(name, mode='r', permissive=False)</b></dt> 
<dd>Open an MRC file asynchronously in a separate thread. <p>This allows a file to be opened in the background while the main thread continues with other work. This can be a good way to improve performance if the main thread is busy with intensive computation, but will be less effective if the main thread is itself busy with disk I/O.</p> <p>Multiple files can be opened in the background simultaneously. However, this implementation is relatively crude; each call to this function will start a new thread and immediately use it to start opening a file. If you try to open many large files at the same time, performance will decrease as all of the threads attempt to access the disk at once. You'll also risk running out of memory to store the data from all the files.</p> <p>This function returns a <b>FutureMrcFile</b> object, which deliberately mimics the API of the <b>Future</b> object from Python 3's <b>concurrent.futures</b> module. (Future versions of this library might return genuine <b>Future</b> objects instead.)</p> <p>To get the real <b>MrcFile</b> object from a <b>FutureMrcFile</b>, call <b>result()</b>. This will block until the file has been read and the <b>MrcFile</b> object is ready. To check if the <b>MrcFile</b> is ready without blocking, call <b>running()</b> or <b>done()</b>.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open, as a string or <b>Path</b>.</li> <li><b>mode</b> -- The file mode (one of <b>r</b>, <b>r+</b> or <b>w+</b>).</li> <li><b>permissive</b> -- Read the file in permissive mode. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A <b>FutureMrcFile</b> object.</dd>
</dl>
<dl> 
<dt><b>mrcfile.mmap(name, mode='r', permissive=False)</b></dt> 
<dd>Open a memory-mapped MRC file. <p>This allows much faster opening of large files, because the data is only accessed on disk when a slice is read or written from the data array. See the <b>MrcMemmap</b> class documentation for more information.</p> <p>Because the memory-mapped data array accesses the disk directly, compressed files cannot be opened with this function. In all other ways, <b>mmap()</b> behaves in exactly the same way as <b>open()</b>. The <b>MrcMemmap</b> object returned by this function can be used in exactly the same way as a normal <b>MrcFile</b> object.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open, as a string or <b>Path</b>.</li> <li><b>mode</b> -- The file mode (one of <b>r</b>, <b>r+</b> or <b>w+</b>).</li> <li><b>permissive</b> -- Read the file in permissive mode. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An <b>MrcMemmap</b> object.</dd>
</dl>
<dl> 
<dt><b>mrcfile.new_mmap(name, shape, mrc_mode=0, fill=None, overwrite=False, extended_header=None, exttyp=None)</b></dt> 
<dd>Create a new, empty memory-mapped MRC file. <p>This function is useful for creating very large files. The initial contents of the data array can be set with the <b>fill</b> parameter if needed, but be aware that filling a large array can take a long time.</p> <p>If <b>fill</b> is not set, the new data array's contents are unspecified and system-dependent. (Some systems fill a new empty mmap with zeros, others fill it with the bytes from the disk at the newly-mapped location.) If you are definitely going to fill the entire array with new data anyway you can safely leave <b>fill</b> as <b>None</b>, otherwise it is advised to use a sensible fill value (or ensure you are on a system that fills new mmaps with a reasonable default value).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to use, as a string or <b>Path</b>.</li> <li><b>shape</b> -- The shape of the data array to open, as a 2-, 3- or 4-tuple of ints. For example, <b>(nz, ny, nx)</b> for a new 3D volume, or <b>(ny, nx)</b> for a new 2D image.</li> <li><b>mrc_mode</b> -- <p>The MRC mode to use for the new file. One of 0, 1, 2, 4 or 6, which correspond to numpy dtypes as follows:</p> </li>
</ul> <ul> <li>mode 0 -&gt; int8</li> <li>mode 1 -&gt; int16</li> <li>mode 2 -&gt; float32</li> <li>mode 4 -&gt; complex64</li> <li>mode 6 -&gt; uint16</li>
</ul>
<p>The default is 0.</p>

<ul> <li><b>fill</b> -- An optional value to use to fill the new data array. If <b>None</b>, the data array will not be filled and its contents are unspecified. Numpy's usual rules for rounding or rejecting values apply, according to the dtype of the array.</li> <li><b>overwrite</b> -- Flag to force overwriting of an existing file. If <b>False</b> and a file of the same name already exists, the file is not overwritten and an exception is raised.</li> <li><b>extended_header</b> -- The extended header object</li> <li><b>exttyp</b> -- The extended header type</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A new <b>MrcMemmap</b> object.</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the MRC mode is invalid.</li> <li><b>ValueError</b> -- If the file already exists and overwrite is <br/> <b>False</b>.</li> <li><b>ValueError</b> -- If the extended header or any of the dimensions of <br/> the shape have a size greater than 2,147,483,647 (and <br/> therefore the size cannot be stored in the header).</li>
</ul>
<dl> 
<dt><b>mrcfile.validate(name, print_file=None)</b></dt> 
<dd>Validate an MRC file. <p>This function first opens the file by calling <b>open()</b> (with <b>permissive=True</b>), then calls <b>validate()</b>, which runs a series of tests to check whether the file complies with the MRC2014 format specification.</p> <p>If the file is completely valid, this function returns <b>True</b>, otherwise it returns <b>False</b>. Messages explaining the validation result will be printed to <b>sys.stdout</b> by default, but if a text stream is given (using the <b>print_file</b> argument) output will be printed to that instead.</p> <p>Badly invalid files will also cause <b>warning</b> messages to be issued, which will be written to <b>sys.stderr</b> by default. See the documentation of the <b>warnings</b> module for information on how to suppress or capture warning output.</p> <p>Because the file is opened by calling <b>open()</b>, gzip- and bzip2-compressed MRC files can be validated easily using this function.</p> <p>After the file has been opened, it is checked for problems. The tests are:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>MRC format ID string: The <b>map</b> field in the header should contain &quot;MAP &quot;.</dd> 
<dt>2.</dt> 
<dd>Machine stamp: The machine stamp should contain one of <b>0x44 0x44 0x00 0x00</b>, <b>0x44 0x41 0x00 0x00</b> or <b>0x11 0x11 0x00 0x00</b>.</dd> 
<dt>3.</dt> 
<dd>MRC mode: the <b>mode</b> field should be one of the supported mode numbers: 0, 1, 2, 4, 6 or 12. (Note that MRC modes 3 and 101 are also valid according to the MRC 2014 specification but are not supported by mrcfile.)</dd> 
<dt>4.</dt> 
<dd>Map and cell dimensions: The header fields <b>nx</b>, <b>ny</b>, <b>nz</b>, <b>mx</b>, <b>my</b>, <b>mz</b>, <b>cella.x</b>, <b>cella.y</b> and <b>cella.z</b> must all be positive numbers.</dd> 
<dt>5.</dt> 
<dd>Axis mapping: Header fields <b>mapc</b>, <b>mapr</b> and <b>maps</b> must contain the values 1, 2, and 3 (in any order).</dd> 
<dt>6.</dt> 
<dd>Volume stack dimensions: If the spacegroup is in the range 401--630, representing a volume stack, the <b>nz</b> field should be exactly divisible by <b>mz</b> to represent the number of volumes in the stack.</dd> 
<dt>7.</dt> 
<dd>Header labels: The <b>nlabl</b> field should be set to indicate the number of labels in use, and the labels in use should appear first in the label array.</dd> 
<dt>8.</dt> 
<dd>MRC format version: The <b>nversion</b> field should be 20140 or 20141 for compliance with the MRC2014 standard.</dd> 
<dt>9.</dt> 
<dd>Extended header type: If an extended header is present, the <b>exttyp</b> field should be set to indicate the type of extended header.</dd> 
<dt>10.</dt> 
<dd>Data statistics: The statistics in the header should be correct for the actual data in the file, or marked as undetermined.</dd> 
<dt>11.</dt> 
<dd>File size: The size of the file on disk should match the expected size calculated from the MRC header.</dd>
</dl>

<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open and validate.</li> <li><b>print_file</b> -- The output text stream to use for printing messages about the validation. This is passed directly to the <b>file</b> argument of Python's <b>print()</b> function. The default is <b>None</b>, which means output will be printed to <b>sys.stdout</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the file is valid, or <b>False</b> if the file does not meet the MRC format specification in any way.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>OSError</b> -- If the file does not exist or cannot be opened.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the file is seriously invalid because it has no map ID string, an incorrect machine stamp, an unknown mode number, or is not the same size as expected from the header.</dd>
</dl>
<h3>Submodules</h3> <h3>mrcfile.bzip2mrcfile module</h3> <h3>bzip2mrcfile</h3>
<p>Module which exports the <b>Bzip2MrcFile</b> class.</p> <dl> 
<dt><b>Classes:</b></dt> 
<dd><b>Bzip2MrcFile</b>: An object which represents a bzip2-compressed MRC file.</dd>
</dl><dl> 
<dt><b>class mrcfile.bzip2mrcfile.Bzip2MrcFile(name, mode='r', overwrite=False, permissive=False, header_only=False, **kwargs)</b></dt> 
<dd>Bases: <b>MrcFile</b> <p><b>MrcFile</b> subclass for handling bzip2-compressed files.</p> <p>Usage is the same as for <b>MrcFile</b>.</p> </dd>
</dl> <dl> 
<dt><b>_open_file(name)</b></dt> 
<dd>Override _open_file() to open a bzip2 file.</dd>
</dl>

<dl> 
<dt><b>_read(header_only=False)</b></dt> 
<dd>Override _read() to ensure bzip2 file is in read mode.</dd>
</dl>

<dl> 
<dt><b>_ensure_readable_bzip2_stream()</b></dt> 
<dd>Make sure _iostream is a bzip2 stream that can be read.</dd>
</dl>

<dl> 
<dt><b>_get_file_size()</b></dt> 
<dd>Override _get_file_size() to ensure stream is readable first.</dd>
</dl>

<dl> 
<dt><b>_read_bytearray_from_stream(number_of_bytes)</b></dt> 
<dd>Override because BZ2File in Python 2 does not support <b>readinto()</b>.</dd>
</dl>

<dl> 
<dt><b>flush()</b></dt> 
<dd>Override <b>flush()</b> since BZ2File objects need special handling.</dd>
</dl>
<h3>mrcfile.command_line module</h3> <h3>command_line</h3>
<p>Module for functions used as command line entry points.</p>
<p>The names of the corresponding command line scripts can be found in the <b>entry_points</b> section of <b>setup.py</b>.</p> <dl> 
<dt><b>mrcfile.command_line.print_headers(names=None, print_file=None)</b></dt> 
<dd>Print the MRC header contents from a list of files. <p>This function opens files in permissive mode to allow headers of invalid files to be examined.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>names</b> -- A list of file names. If not given or <b>None</b>, the names are taken from the command line arguments.</li> <li><b>print_file</b> -- The output text stream to use for printing the headers. This is passed directly to the <b>print_file</b> argument of <b>print_header()</b>. The default is <b>None</b>, which means output will be printed to <b>sys.stdout</b>.</li>
</ul>
<h3>mrcfile.constants module</h3> <h3>constants</h3>
<p>Constants used by the <b>mrcfile.py</b> library.</p> <h3>mrcfile.dtypes module</h3> <h3>dtypes</h3>
<p>numpy dtypes used by the <b>mrcfile.py</b> library.</p>
<p>The dtypes are defined in a separate module because they do not interact nicely with the <b>from __future__ import unicode_literals</b> feature used in the rest of the package.</p> <dl> 
<dt><b>mrcfile.dtypes.get_ext_header_dtype(exttyp, byte_order='=')</b></dt> 
<dd>Get a dtype for an extended header.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>exttyp</b> -- One of <b>b'FEI1'</b> or <b>b'FEI2'</b>, which are currently the only supported extended header types.</li> <li><b>byte_order</b> -- One of <b>=</b>, <b>&lt;</b> or <b>&gt;</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A <b>numpy dtype</b> object for the extended header, or <b>None</b></dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If <b>byte_order</b> is not one of <b>=</b>, <b>&lt;</b> or <b>&gt;</b>.</dd>
</dl>
<h3>mrcfile.future_mrcfile module</h3> <h3>future_mrcfile</h3>
<p>Module which exports the <b>FutureMrcFile</b> class.</p> <dl> 
<dt><b>Classes:</b></dt> 

</dl> <dl> 
<dt><b><b>FutureMrcFile</b>: An object which represents an MRC file being</b></dt> 
<dd>opened asynchronously.</dd>
</dl>
<dl> 
<dt><b>class mrcfile.future_mrcfile.FutureMrcFile(open_function, args=(), kwargs={})</b></dt> 
<dd>Bases: <b>object</b> <p>Object representing an MRC file being opened asynchronously.</p> <p>This API deliberately mimics a <b>Future</b> object from the <b>concurrent.futures</b> module in Python 3.2+ (which we do not use directly because this code still needs to run in Python 2.7).</p> </dd>
</dl> <dl> 
<dt><b>__init__(open_function, args=(), kwargs={})</b></dt> 
<dd>Initialise a new <b>FutureMrcFile</b> object. <p>This constructor starts a new thread which will invoke the callable given in <b>open_function</b> with the given arguments.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>open_function</b> -- The callable to use to open the MRC file. (This will normally be <b>mrcfile.open()</b>, but could also be <b>MrcFile</b> or any of its subclasses.)</li> <li><b>args</b> -- A tuple of positional arguments to use when <b>open_function</b> is called. (Normally a 1-tuple containing the name of the file to open.)</li> <li><b>kwargs</b> -- A dictionary of keyword arguments to use when <b>open_function</b> is called.</li>
</ul>

<dl> 
<dt><b>_run(*args, **kwargs)</b></dt> 
<dd>Call the open function and store the result in the holder list. <p>(For internal use only.)</p> </dd>
</dl>

<dl> 
<dt><b>cancel()</b></dt> 
<dd>Return <b>False</b>. <p>(See <b>concurrent.futures.Future.cancel()</b> for more details. This implementation does not allow jobs to be cancelled.)</p> </dd>
</dl>

<dl> 
<dt><b>cancelled()</b></dt> 
<dd>Return <b>False</b>. <p>(See <b>concurrent.futures.Future.cancelled()</b> for more details. This implementation does not allow jobs to be cancelled.)</p> </dd>
</dl>

<dl> 
<dt><b>running()</b></dt> 
<dd>Return <b>True</b> if the <b>MrcFile</b> is currently being opened. <p>(See <b>concurrent.futures.Future.running()</b> for more details.)</p> </dd>
</dl>

<dl> 
<dt><b>done()</b></dt> 
<dd>Return <b>True</b> if the file opening has finished. <p>(See <b>concurrent.futures.Future.done()</b> for more details.)</p> </dd>
</dl>

<dl> 
<dt><b>result(timeout=None)</b></dt> 
<dd>Return the <b>MrcFile</b> that has been opened. <p>(See <b>concurrent.futures.Future.result()</b> for more details.)</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>timeout</b> -- Time to wait (in seconds) for the file opening to finish. If <b>timeout</b> is not specified or is <b>None</b>, there is no limit to the wait time.</dd> 
<dt><b>Returns</b></dt> 
<dd>An <b>MrcFile</b> object (or one of its subclasses).</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>RuntimeError</b> -- If the operation has not finished within the <br/> time limit set by <b>timeout</b>. (Note that the type of this <br/> exception will change in future if this class is replaced by <br/> <b>concurrent.futures.Future</b>.)</li> <li><b>Exception</b> -- Any exception raised by the <br/> <b>MrcFile</b> opening operation will be <br/> re-raised here.</li>
</ul>

<dl> 
<dt><b>exception(timeout=None)</b></dt> 
<dd>Return the exception raised by the file opening operation. <p>(See <b>concurrent.futures.Future.exception()</b> for more details.)</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>timeout</b> -- Time to wait (in seconds) for the operation to finish. If <b>timeout</b> is not specified or is <b>None</b>, there is no limit to the wait time.</dd> 
<dt><b>Returns</b></dt> 
<dd>An <b>Exception</b>, if one was raised by the file opening operation, or <b>None</b> if no exception was raised.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>RuntimeError</b> -- If the operation has not finished within the <br/> time limit set by <b>timeout</b>. (Note that the type of this <br/> exception will change in future if this class is replaced by <br/> <b>concurrent.futures.Future</b>.)</dd>
</dl>

<dl> 
<dt><b>_get_result(timeout)</b></dt> 
<dd>Return the result or exception from the file opening operation. <p>(For internal use only.)</p> </dd>
</dl>

<dl> 
<dt><b>add_done_callback(fn)</b></dt> 
<dd>Not implemented. <p>(See <b>concurrent.futures.Future.add_done_callback()</b> for more details.)</p> </dd>
</dl>
<h3>mrcfile.gzipmrcfile module</h3> <h3>gzipmrcfile</h3>
<p>Module which exports the <b>GzipMrcFile</b> class.</p> <dl> 
<dt><b>Classes:</b></dt> 
<dd><b>GzipMrcFile</b>: An object which represents a gzipped MRC file.</dd>
</dl><dl> 
<dt><b>class mrcfile.gzipmrcfile.GzipMrcFile(name, mode='r', overwrite=False, permissive=False, header_only=False, **kwargs)</b></dt> 
<dd>Bases: <b>MrcFile</b> <p><b>MrcFile</b> subclass for handling gzipped files.</p> <p>Usage is the same as for <b>MrcFile</b>.</p> </dd>
</dl> <dl> 
<dt><b>_open_file(name)</b></dt> 
<dd>Override _open_file() to open both normal and gzip files.</dd>
</dl>

<dl> 
<dt><b>_close_file()</b></dt> 
<dd>Override _close_file() to close both normal and gzip files.</dd>
</dl>

<dl> 
<dt><b>_read(header_only=False)</b></dt> 
<dd>Override _read() to ensure gzip file is in read mode.</dd>
</dl>

<dl> 
<dt><b>_ensure_readable_gzip_stream()</b></dt> 
<dd>Make sure _iostream is a gzip stream that can be read.</dd>
</dl>

<dl> 
<dt><b>_get_file_size()</b></dt> 
<dd>Override _get_file_size() to avoid seeking from end.</dd>
</dl>

<dl> 
<dt><b>flush()</b></dt> 
<dd>Override <b>flush()</b> since GzipFile objects need special handling.</dd>
</dl>
<h3>mrcfile.load_functions module</h3> <h3>load_functions</h3>
<p>Module for top-level functions that open MRC files and form the main API of the package.</p> <dl> 
<dt><b>mrcfile.load_functions.new(name, data=None, compression=None, overwrite=False)</b></dt> 
<dd>Create a new MRC file.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to use, as a string or <b>Path</b>.</li> <li><b>data</b> -- Data to put in the file, as a <b>numpy array</b>. The default is <b>None</b>, to create an empty file.</li> <li><b>compression</b> -- The compression format to use. Acceptable values are: <b>None</b> (the default; for no compression), <b>'gzip'</b> or <b>'bzip2'</b>. It's good practice to name compressed files with an appropriate extension (for example, <b>.mrc.gz</b> for gzip) but this is not enforced.</li> <li><b>overwrite</b> -- Flag to force overwriting of an existing file. If <b>False</b> and a file of the same name already exists, the file is not overwritten and an exception is raised.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An <b>MrcFile</b> object (or a subclass of it if <b>compression</b> is specified).</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the file already exists and overwrite is <br/> <b>False</b>.</li> <li><b>ValueError</b> -- If the compression format is not recognised.</li>
</ul>
<dl> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data array contains Inf or NaN values.</dd>
</dl>
<dl> 
<dt><b>mrcfile.load_functions.open(name, mode='r', permissive=False, header_only=False)</b></dt> 
<dd>Open an MRC file. <p>This function opens both normal and compressed MRC files. Supported compression formats are: gzip, bzip2.</p> <p>It is possible to use this function to create new MRC files (using mode <b>w+</b>) but the <b>new()</b> function is more flexible.</p> <p>This function offers a permissive read mode for attempting to open corrupt or invalid files. In permissive mode, <b>warnings</b> are issued instead of exceptions if problems with the file are encountered. See <b>MrcInterpreter</b> or the usage guide for more information.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open, as a string or <b>Path</b>.</li> <li><b>mode</b> -- The file mode to use. This should be one of the following: <b>r</b> for read-only, <b>r+</b> for read and write, or <b>w+</b> for a new empty file. The default is <b>r</b>.</li> <li><b>permissive</b> -- Read the file in permissive mode. The default is <b>False</b>.</li> <li><b>header_only</b> -- Only read the header (and extended header) from the file. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An <b>MrcFile</b> object (or a <b>GzipMrcFile</b> object if the file is gzipped).</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the mode is not one of <b>r</b>, <b>r+</b> or <b>w+</b>.</li> <li><b>ValueError</b> -- If the file is not a valid MRC file and <br/> <b>permissive</b> is <b>False</b>.</li> <li><b>ValueError</b> -- If the mode is <b>w+</b> and the file already exists. <br/> (Call <b>new()</b> with <b>overwrite=True</b> to deliberately overwrite <br/> an existing file.)</li> <li><b>OSError</b> -- If the mode is <b>r</b> or <b>r+</b> and the file does not <br/> exist.</li>
</ul>
<dl> 
<dt><b>Warns</b></dt> 

</dl> <ul> <li><b>RuntimeWarning</b> -- If the file appears to be a valid MRC file but the data block is longer than expected from the dimensions in the header.</li> <li><b>RuntimeWarning</b> -- If the file is not a valid MRC file and <b>permissive</b> is <b>True</b>.</li> <li><b>RuntimeWarning</b> -- If the header's <b>exttyp</b> field is set to a known value but the extended header's size is not a multiple of the number of bytes in the corresponding dtype.</li>
</ul>
<dl> 
<dt><b>mrcfile.load_functions.read(name)</b></dt> 
<dd>Read an MRC file's data into a numpy array. <p>This is a convenience function to read the data from an MRC file when there is no need for the file's header information. To read the headers as well, or if you need access to an <b>MrcFile</b> object representing the file, use <b>mrcfile.open()</b> instead.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> -- The file name to read, as a string or <b>Path</b>.</dd> 
<dt><b>Returns</b></dt> 
<dd>A <b>numpy array</b> containing the data from the file.</dd>
</dl>
<dl> 
<dt><b>mrcfile.load_functions.write(name, data=None, overwrite=False, voxel_size=None)</b></dt> 
<dd>Write a new MRC file. <p>This is a convenience function to allow data to be quickly written to a file (with optional compression) using just a single function call. However, there is no control over the file's metadata except for optionally setting the voxel size. For more control, or if you need access to an <b>MrcFile</b> object representing the new file, use <b>mrcfile.new()</b> instead.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to use, as a string or <b>Path</b>. If the name ends with <b>.gz</b> or <b>.bz2</b>, the file will be compressed using gzip or bzip2 respectively.</li> <li><b>data</b> -- Data to put in the file, as a <b>numpy array</b>. The default is <b>None</b>, to create an empty file.</li> <li><b>overwrite</b> -- Flag to force overwriting of an existing file. If <b>False</b> and a file of the same name already exists, the file is not overwritten and an exception is raised.</li> <li><b>voxel_size</b> -- float | 3-tuple The voxel size to be written in the file header.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the file already exists and overwrite is <br/> <b>False</b>.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data array contains Inf or NaN values.</dd>
</dl>
<dl> 
<dt><b>mrcfile.load_functions.open_async(name, mode='r', permissive=False)</b></dt> 
<dd>Open an MRC file asynchronously in a separate thread. <p>This allows a file to be opened in the background while the main thread continues with other work. This can be a good way to improve performance if the main thread is busy with intensive computation, but will be less effective if the main thread is itself busy with disk I/O.</p> <p>Multiple files can be opened in the background simultaneously. However, this implementation is relatively crude; each call to this function will start a new thread and immediately use it to start opening a file. If you try to open many large files at the same time, performance will decrease as all of the threads attempt to access the disk at once. You'll also risk running out of memory to store the data from all the files.</p> <p>This function returns a <b>FutureMrcFile</b> object, which deliberately mimics the API of the <b>Future</b> object from Python 3's <b>concurrent.futures</b> module. (Future versions of this library might return genuine <b>Future</b> objects instead.)</p> <p>To get the real <b>MrcFile</b> object from a <b>FutureMrcFile</b>, call <b>result()</b>. This will block until the file has been read and the <b>MrcFile</b> object is ready. To check if the <b>MrcFile</b> is ready without blocking, call <b>running()</b> or <b>done()</b>.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open, as a string or <b>Path</b>.</li> <li><b>mode</b> -- The file mode (one of <b>r</b>, <b>r+</b> or <b>w+</b>).</li> <li><b>permissive</b> -- Read the file in permissive mode. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A <b>FutureMrcFile</b> object.</dd>
</dl>
<dl> 
<dt><b>mrcfile.load_functions.mmap(name, mode='r', permissive=False)</b></dt> 
<dd>Open a memory-mapped MRC file. <p>This allows much faster opening of large files, because the data is only accessed on disk when a slice is read or written from the data array. See the <b>MrcMemmap</b> class documentation for more information.</p> <p>Because the memory-mapped data array accesses the disk directly, compressed files cannot be opened with this function. In all other ways, <b>mmap()</b> behaves in exactly the same way as <b>open()</b>. The <b>MrcMemmap</b> object returned by this function can be used in exactly the same way as a normal <b>MrcFile</b> object.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open, as a string or <b>Path</b>.</li> <li><b>mode</b> -- The file mode (one of <b>r</b>, <b>r+</b> or <b>w+</b>).</li> <li><b>permissive</b> -- Read the file in permissive mode. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An <b>MrcMemmap</b> object.</dd>
</dl>
<dl> 
<dt><b>mrcfile.load_functions.new_mmap(name, shape, mrc_mode=0, fill=None, overwrite=False, extended_header=None, exttyp=None)</b></dt> 
<dd>Create a new, empty memory-mapped MRC file. <p>This function is useful for creating very large files. The initial contents of the data array can be set with the <b>fill</b> parameter if needed, but be aware that filling a large array can take a long time.</p> <p>If <b>fill</b> is not set, the new data array's contents are unspecified and system-dependent. (Some systems fill a new empty mmap with zeros, others fill it with the bytes from the disk at the newly-mapped location.) If you are definitely going to fill the entire array with new data anyway you can safely leave <b>fill</b> as <b>None</b>, otherwise it is advised to use a sensible fill value (or ensure you are on a system that fills new mmaps with a reasonable default value).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to use, as a string or <b>Path</b>.</li> <li><b>shape</b> -- The shape of the data array to open, as a 2-, 3- or 4-tuple of ints. For example, <b>(nz, ny, nx)</b> for a new 3D volume, or <b>(ny, nx)</b> for a new 2D image.</li> <li><b>mrc_mode</b> -- <p>The MRC mode to use for the new file. One of 0, 1, 2, 4 or 6, which correspond to numpy dtypes as follows:</p> </li>
</ul> <ul> <li>mode 0 -&gt; int8</li> <li>mode 1 -&gt; int16</li> <li>mode 2 -&gt; float32</li> <li>mode 4 -&gt; complex64</li> <li>mode 6 -&gt; uint16</li>
</ul>
<p>The default is 0.</p>

<ul> <li><b>fill</b> -- An optional value to use to fill the new data array. If <b>None</b>, the data array will not be filled and its contents are unspecified. Numpy's usual rules for rounding or rejecting values apply, according to the dtype of the array.</li> <li><b>overwrite</b> -- Flag to force overwriting of an existing file. If <b>False</b> and a file of the same name already exists, the file is not overwritten and an exception is raised.</li> <li><b>extended_header</b> -- The extended header object</li> <li><b>exttyp</b> -- The extended header type</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A new <b>MrcMemmap</b> object.</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the MRC mode is invalid.</li> <li><b>ValueError</b> -- If the file already exists and overwrite is <br/> <b>False</b>.</li> <li><b>ValueError</b> -- If the extended header or any of the dimensions of <br/> the shape have a size greater than 2,147,483,647 (and <br/> therefore the size cannot be stored in the header).</li>
</ul>
<h3>mrcfile.mrcfile module</h3> <h3>mrcfile</h3>
<p>Module which exports the <b>MrcFile</b> class.</p> <dl> 
<dt><b>Classes:</b></dt> 
<dd><b>MrcFile</b>: An object which represents an MRC file.</dd>
</dl><dl> 
<dt><b>class mrcfile.mrcfile.MrcFile(name, mode='r', overwrite=False, permissive=False, header_only=False, **kwargs)</b></dt> 
<dd>Bases: <b>MrcInterpreter</b> <p>An object which represents an MRC file.</p> <p>The header and data are handled as numpy arrays - see <b>MrcObject</b> for details.</p> <p><b>MrcFile</b> supports a permissive read mode for attempting to open corrupt or invalid files. See <b>mrcfile.mrcinterpreter.MrcInterpreter</b> or the usage guide for more information.</p> </dd>
</dl> <dl> 
<dt><b>Usage:</b></dt> 
<dd>To create a new MrcFile object, pass a file name and optional mode. To ensure the file is written to disk and closed correctly, it's best to use the <b>with</b> statement:  <pre>&gt;&gt;&gt; with MrcFile('tmp.mrc', 'w+') as mrc:
...     mrc.set_data(np.zeros((10, 10), dtype=np.int8))
    </pre> <p>In mode <b>r</b> or <b>r+</b>, the named file is opened from disk and read. In mode <b>w+</b> a new empty file is created and will be written to disk at the end of the <b>with</b> block (or when <b>flush()</b> or <b>close()</b> is called).</p> </dd>
</dl>

<dl> 
<dt><b>__init__(name, mode='r', overwrite=False, permissive=False, header_only=False, **kwargs)</b></dt> 
<dd>Initialise a new <b>MrcFile</b> object. <p>The given file name is opened in the given mode. For mode <b>r</b> or <b>r+</b> the header, extended header and data are read from the file. For mode <b>w+</b> a new file is created with a default header and empty extended header and data arrays.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open, as a string or pathlib Path.</li> <li><b>mode</b> -- The file mode to use. This should be one of the following: <b>r</b> for read-only, <b>r+</b> for read and write, or <b>w+</b> for a new empty file. The default is <b>r</b>.</li> <li><b>overwrite</b> -- Flag to force overwriting of an existing file if the mode is <b>w+</b>. If <b>False</b> and a file of the same name already exists, the file is not overwritten and an exception is raised. The default is <b>False</b>.</li> <li><b>permissive</b> -- Read the file in permissive mode. (See <b>mrcfile.mrcinterpreter.MrcInterpreter</b> for details.) The default is <b>False</b>.</li> <li><b>header_only</b> -- Only read the header (and extended header) from the file. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the mode is not one of <b>r</b>, <b>r+</b> or <br/> <b>w+</b>.</li> <li><b>ValueError</b> -- If the file is not a valid MRC file and <br/> <b>permissive</b> is <b>False</b>.</li> <li><b>ValueError</b> -- If the mode is <b>w+</b>, the file already exists <br/> and overwrite is <b>False</b>.</li> <li><b>OSError</b> -- If the mode is <b>r</b> or <b>r+</b> and the file does <br/> not exist.</li>
</ul>
<dl> 
<dt><b>Warns</b></dt> 

</dl> <ul> <li><b>RuntimeWarning</b> -- If the file appears to be a valid MRC file but the data block is longer than expected from the dimensions in the header.</li> <li><b>RuntimeWarning</b> -- If the file is not a valid MRC file and <b>permissive</b> is <b>True</b>.</li> <li><b>RuntimeWarning</b> -- If the header's <b>exttyp</b> field is set to a known value but the extended header's size is not a multiple of the number of bytes in the corresponding dtype.</li>
</ul>

<dl> 
<dt><b>_open_file(name)</b></dt> 
<dd>Open a file object to use as the I/O stream.</dd>
</dl>

<dl> 
<dt><b>_read(header_only=False)</b></dt> 
<dd>Override _read() to move back to start of file first.</dd>
</dl>

<dl> 
<dt><b>_read_data()</b></dt> 
<dd>Override _read_data() to check file size matches data block size.</dd>
</dl>

<dl> 
<dt><b>_get_file_size()</b></dt> 
<dd>Return the size of the underlying file object, in bytes.</dd>
</dl>

<dl> 
<dt><b>close()</b></dt> 
<dd>Flush any changes to disk and close the file. <p>This override calls <b>MrcInterpreter.close()</b> to ensure the stream is flushed and closed, then closes the file object.</p> </dd>
</dl>

<dl> 
<dt><b>_close_file()</b></dt> 
<dd>Close the file object.</dd>
</dl>

<dl> 
<dt><b>validate(print_file=None)</b></dt> 
<dd>Validate this MRC file. <p>The tests are:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>MRC format ID string: The <b>map</b> field in the header should contain &quot;MAP &quot;.</dd> 
<dt>2.</dt> 
<dd>Machine stamp: The machine stamp should contain one of <b>0x44 0x44 0x00 0x00</b>, <b>0x44 0x41 0x00 0x00</b> or <b>0x11 0x11 0x00 0x00</b>.</dd> 
<dt>3.</dt> 
<dd>MRC mode: the <b>mode</b> field should be one of the supported mode numbers: 0, 1, 2, 4, 6 or 12. (Note that MRC modes 3 and 101 are also valid according to the MRC 2014 specification but are not supported by mrcfile.)</dd> 
<dt>4.</dt> 
<dd>Map and cell dimensions: The header fields <b>nx</b>, <b>ny</b>, <b>nz</b>, <b>mx</b>, <b>my</b>, <b>mz</b>, <b>cella.x</b>, <b>cella.y</b> and <b>cella.z</b> must all be positive numbers.</dd> 
<dt>5.</dt> 
<dd>Axis mapping: Header fields <b>mapc</b>, <b>mapr</b> and <b>maps</b> must contain the values 1, 2, and 3 (in any order).</dd> 
<dt>6.</dt> 
<dd>Volume stack dimensions: If the spacegroup is in the range 401--630, representing a volume stack, the <b>nz</b> field should be exactly divisible by <b>mz</b> to represent the number of volumes in the stack.</dd> 
<dt>7.</dt> 
<dd>Header labels: The <b>nlabl</b> field should be set to indicate the number of labels in use, and the labels in use should appear first in the label array.</dd> 
<dt>8.</dt> 
<dd>MRC format version: The <b>nversion</b> field should be 20140 or 20141 for compliance with the MRC2014 standard.</dd> 
<dt>9.</dt> 
<dd>Extended header type: If an extended header is present, the <b>exttyp</b> field should be set to indicate the type of extended header.</dd> 
<dt>10.</dt> 
<dd>Data statistics: The statistics in the header should be correct for the actual data in the file, or marked as undetermined.</dd> 
<dt>11.</dt> 
<dd>File size: The size of the file on disk should match the expected size calculated from the MRC header.</dd>
</dl>

<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>print_file</b> -- The output text stream to use for printing messages about the validation. This is passed directly to the <b>file</b> argument of Python's <b>print()</b> function. The default is <b>None</b>, which means output will be printed to <b>sys.stdout</b>.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the file is valid, or <b>False</b> if the file does not meet the MRC format specification in any way.</dd>
</dl>
<h3>mrcfile.mrcinterpreter module</h3> <h3>mrcinterpreter</h3>
<p>Module which exports the <b>MrcInterpreter</b> class.</p> <dl> 
<dt><b>Classes:</b></dt> 
<dd><b>MrcInterpreter</b>: An object which can interpret an I/O stream as MRC data.</dd>
</dl><dl> 
<dt><b>class mrcfile.mrcinterpreter.MrcInterpreter(iostream=None, permissive=False, header_only=False, **kwargs)</b></dt> 
<dd>Bases: <b>MrcObject</b> <p>An object which interprets an I/O stream as MRC / CCP4 map data.</p> <p>The header and data are handled as numpy arrays - see <b>MrcObject</b> for details.</p> <p><b>MrcInterpreter</b> can be used directly, but it is mostly intended as a superclass to provide common stream-handling functionality. This can be used by subclasses which will handle opening and closing the stream.</p> <p>This class implements the <b>__enter__()</b> and <b>__exit__()</b> special methods which allow it to be used by the Python context manager in a <b>with</b> block. This ensures that <b>close()</b> is called after the object is finished with.</p> <p>When reading the I/O stream, a <b>ValueError</b> is raised if the data is invalid in one of the following ways:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The header's <b>map</b> field is not set correctly to confirm the file type.</dd> 
<dt>2.</dt> 
<dd>The machine stamp is invalid and so the data's byte order cannot be determined.</dd> 
<dt>3.</dt> 
<dd>The mode number is not recognised. Currently accepted modes are 0, 1, 2, 4 and 6.</dd> 
<dt>4.</dt> 
<dd>The file is not large enough for the specified extended header size.</dd> 
<dt>5.</dt> 
<dd>The data block is not large enough for the specified data type and dimensions.</dd>
</dl>
<p><b>MrcInterpreter</b> offers a permissive read mode for handling problematic files. If <b>permissive</b> is set to <b>True</b> and any of the validity checks fails, a <b>warning</b> is issued instead of an exception, and file interpretation continues. If the mode number is invalid or the data block is too small, the <b>data</b> attribute will be set to <b>None</b>. In this case, it might be possible to inspect and correct the header, and then call <b>_read()</b> again to read the data correctly. See the usage guide for more details.</p>
<p>Methods:</p> <ul> <li><b>flush()</b></li> <li><b>close()</b></li>
</ul>
<p>Methods relevant to subclasses:</p> <ul> <li><b>_read()</b></li> <li><b>_read_data()</b></li> <li><b>_read_bytearray_from_stream()</b></li>
</ul>

<dl> 
<dt><b>__init__(iostream=None, permissive=False, header_only=False, **kwargs)</b></dt> 
<dd>Initialise a new MrcInterpreter object. <p>This initialiser reads the stream if it is given. In general, subclasses should call <b>__init__()</b> without giving an <b>iostream</b> argument, then set the <b>_iostream</b> attribute themselves and call <b>_read()</b> when ready.</p> <p>To use the MrcInterpreter class directly, pass a stream when creating the object (or for a write-only stream, create an MrcInterpreter with no stream, call <b>_create_default_attributes()</b> and set the <b>_iostream</b> attribute directly).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>iostream</b> -- The I/O stream to use to read and write MRC data. The default is <b>None</b>.</li> <li><b>permissive</b> -- Read the stream in permissive mode. The default is <b>False</b>.</li> <li><b>header_only</b> -- Only read the header (and extended header) from the file. The default is <b>False</b>.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If <b>iostream</b> is given, the data it contains <br/> cannot be interpreted as a valid MRC file and <b>permissive</b> <br/> is <b>False</b>.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If <b>iostream</b> is given, the data it contains cannot be interpreted as a valid MRC file and <b>permissive</b> is <b>True</b>.</dd>
</dl>

<dl> 
<dt><b>_read(header_only=False)</b></dt> 
<dd>Read the header, extended header and data from the I/O stream. <p>Before calling this method, the stream should be open and positioned at the start of the header. This method will advance the stream to the end of the data block (or the end of the extended header if <b>header_only</b> is <b>True</b>.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>header_only</b> -- Only read the header and extended header from the stream. The default is <b>False</b>.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the data in the stream cannot be interpreted <br/> as a valid MRC file and <b>permissive</b> is <b>False</b>.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data in the stream cannot be interpreted as a valid MRC file and <b>permissive</b> is <b>True</b>.</dd>
</dl>

<dl> 
<dt><b>_read_header()</b></dt> 
<dd>Read the MRC header from the I/O stream. <p>The header will be read from the current stream position, and the stream will be advanced by 1024 bytes.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the data in the stream cannot be interpreted <br/> as a valid MRC file and <b>permissive</b> is <b>False</b>.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data in the stream cannot be interpreted as a valid MRC file and <b>permissive</b> is <b>True</b>.</dd>
</dl>

<dl> 
<dt><b>_read_extended_header()</b></dt> 
<dd>Read the extended header from the stream. <p>If there is no extended header, a zero-length array is assigned to the extended_header attribute.</p> <p>The dtype is set as void (<b>'V1'</b>).</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the stream is not long enough to contain the <br/> extended header indicated by the header and <b>permissive</b> <br/> is <b>False</b>.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the stream is not long enough to contain the extended header indicated by the header and <b>permissive</b> is <b>True</b>.</dd>
</dl>

<dl> 
<dt><b>_read_data(max_bytes=0)</b></dt> 
<dd>Read the data array from the stream. <p>This method uses information from the header to set the data array's shape and dtype.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>max_bytes</b> -- Read at most this many bytes from the stream. If zero or negative, the full size of the data block as defined in the header will be read, even if this is very large.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the stream is not long enough to contain the <br/> data indicated by the header and <b>permissive</b> is <br/> <b>False</b>.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the stream is not long enough to contain the data indicated by the header and <b>permissive</b> is <b>True</b>.</dd>
</dl>

<dl> 
<dt><b>_read_bytearray_from_stream(number_of_bytes)</b></dt> 
<dd>Read a <b>bytearray</b> from the stream. <p>This default implementation relies on the stream implementing the <b>readinto()</b> method to avoid copying the new array while creating the mutable <b>bytearray</b>. Subclasses should override this if their stream does not support <b>readinto()</b>.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A 2-tuple of the <b>bytearray</b> and the number of bytes that were read from the stream.</dd>
</dl>

<dl> 
<dt><b>close()</b></dt> 
<dd>Flush to the stream and clear the header and data attributes.</dd>
</dl>

<dl> 
<dt><b>flush()</b></dt> 
<dd>Flush the header and data arrays to the I/O stream. <p>This implementation seeks to the start of the stream, writes the header, extended header and data arrays, and then truncates the stream.</p> <p>Subclasses should override this implementation for streams which do not support <b>seek()</b> or <b>truncate()</b>.</p> </dd>
</dl>
<h3>mrcfile.mrcmemmap module</h3> <h3>mrcmemmap</h3>
<p>Module which exports the <b>MrcMemmap</b> class.</p> <dl> 
<dt><b>Classes:</b></dt> 
<dd><b>MrcMemmap</b>: An MrcFile subclass that uses a memory-mapped data array.</dd>
</dl><dl> 
<dt><b>class mrcfile.mrcmemmap.MrcMemmap(name, mode='r', overwrite=False, permissive=False, header_only=False, **kwargs)</b></dt> 
<dd>Bases: <b>MrcFile</b> <p>MrcFile subclass that uses a <b>numpy memmap array</b> for the data.</p> <p>Using a memmap means that the disk access is done lazily: the data array will only be read or written in small chunks when required. To access the contents of the array, use the array slice operator.</p> <p>Usage is the same as for <b>MrcFile</b>.</p> <p>Note that memmap arrays use a fairly small chunk size and so performance could be poor on file systems that are optimised for infrequent large I/O operations.</p> <p>If required, it is possible to create a very large empty file by creating a new MrcMemmap and then calling <b>_open_memmap()</b> to create the memmap array, which can then be filled slice-by-slice. Be aware that the contents of a new, empty memmap array depend on your platform: the data values could be garbage or zeros.</p> </dd>
</dl> <dl> 
<dt><b>set_extended_header(extended_header)</b></dt> 
<dd>Replace the file's extended header. <p>Note that the file's entire data block must be moved if the extended header size changes. Setting a new extended header can therefore be very time consuming with large files, if the new extended header occupies a different number of bytes than the previous one.</p> </dd>
</dl>

<dl> 
<dt><b>flush()</b></dt> 
<dd>Flush the header and data arrays to the file buffer.</dd>
</dl>

<dl> 
<dt><b>_read_data()</b></dt> 
<dd>Read the data block from the file. <p>This method first calculates the parameters needed to read the data (block start position, endian-ness, file mode, array shape) and then opens the data as a numpy memmap array.</p> </dd>
</dl>

<dl> 
<dt><b>_open_memmap(dtype, shape)</b></dt> 
<dd>Open a new memmap array pointing at the file's data block.</dd>
</dl>

<dl> 
<dt><b>_close_data()</b></dt> 
<dd>Delete the existing memmap array, if it exists. <p>The array is flagged as read-only before deletion, so if a reference to it has been kept elsewhere, changes to it should no longer be able to change the file contents.</p> </dd>
</dl>

<dl> 
<dt><b>_set_new_data(data)</b></dt> 
<dd>Override of <b>_set_new_data()</b> to handle opening a new memmap and copying data into it.</dd>
</dl>
<h3>mrcfile.mrcobject module</h3> <h3>mrcobject</h3>
<p>Module which exports the <b>MrcObject</b> class.</p> <dl> 
<dt><b>Classes:</b></dt> 
<dd><b>MrcObject</b>: An object representing image or volume data in the MRC format.</dd>
</dl><dl> 
<dt><b>class mrcfile.mrcobject.MrcObject(**kwargs)</b></dt> 
<dd>Bases: <b>object</b> <p>An object representing image or volume data in the MRC format.</p> <p>The header, extended header and data are stored as numpy arrays and exposed as read-only attributes. To replace the data or extended header, call <b>set_data()</b> or <b>set_extended_header()</b>. The header cannot be replaced but can be modified in place.</p> <p>Voxel size is exposed as a writeable attribute, but is calculated on-the-fly from the header's <b>cella</b> and <b>mx</b>/<b>my</b>/<b>mz</b> fields.</p> <p>Three-dimensional data can represent either a stack of 2D images, or a 3D volume. This is indicated by the header's <b>ispg</b> (space group) field, which is set to 0 for image data and &gt;= 1 for volume data. The <b>is_single_image()</b>, <b>is_image_stack()</b>, <b>is_volume()</b> and <b>is_volume_stack()</b> methods can be used to identify the type of information stored in the data array. For 3D data, the <b>set_image_stack()</b> and <b>set_volume()</b> methods can be used to switch between image stack and volume interpretations of the data.</p> <p>If the data contents have been changed, you can use the <b>update_header_from_data()</b> and <b>update_header_stats()</b> methods to make the header consistent with the data. These methods are called automatically if the data array is replaced by calling <b>set_data()</b>. <b>update_header_from_data()</b> is fast, even with very large data arrays, because it only examines the shape and type of the data array. <b>update_header_stats()</b> calculates statistics from all items in the data array and so can be slow for very large arrays. If necessary, the <b>reset_header_stats()</b> method can be called to set the header fields to indicate that the statistics are undetermined.</p> <p>Attributes:</p> </dd>
</dl> <ul> <li><b>header</b></li> <li><b>extended_header</b></li> <li><b>indexed_extended_header</b></li> <li><b>data</b></li> <li><b>voxel_size</b></li> <li><b>nstart</b></li>
</ul>
<p>Methods:</p> <ul> <li><b>set_extended_header()</b></li> <li><b>set_data()</b></li> <li><b>is_single_image()</b></li> <li><b>is_image_stack()</b></li> <li><b>is_volume()</b></li> <li><b>is_volume_stack()</b></li> <li><b>set_image_stack()</b></li> <li><b>set_volume()</b></li> <li><b>update_header_from_data()</b></li> <li><b>update_header_stats()</b></li> <li><b>reset_header_stats()</b></li> <li><b>print_header()</b></li> <li><b>get_labels()</b></li> <li><b>add_label()</b></li>
</ul>
<p>Attributes and methods relevant to subclasses:</p> <ul> <li><b>_read_only</b></li> <li><b>_check_writeable()</b></li> <li><b>_create_default_attributes()</b></li> <li><b>_close_data()</b></li> <li><b>_set_new_data()</b></li>
</ul>

<dl> 
<dt><b>__init__(**kwargs)</b></dt> 
<dd>Initialise a new <b>MrcObject</b>. <p>This initialiser deliberately avoids creating any arrays and simply sets the header, extended header and data attributes to <b>None</b>. This allows subclasses to call <b>__init__()</b> at the start of their initialisers and then set the attributes themselves, probably by reading from a file, or by calling <b>_create_default_attributes()</b> for a new empty object.</p> <p>Note that this behaviour might change in future: this initialiser could take optional arguments to allow the header and data to be provided by the caller, or might create the standard empty defaults rather than setting the attributes to <b>None</b>.</p> </dd>
</dl>

<dl> 
<dt><b>_check_writeable()</b></dt> 
<dd>Check that this MRC object is writeable.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If this object is read-only.</dd>
</dl>

<dl> 
<dt><b>_create_default_attributes()</b></dt> 
<dd>Set valid default values for the header and data attributes.</dd>
</dl>

<dl> 
<dt><b>_create_default_header()</b></dt> 
<dd>Create a default MRC file header. <p>The header is initialised with standard file type and version information, default values for some essential fields, and zeros elsewhere. The first text label is also set to indicate the file was created by this module.</p> </dd>
</dl>

<dl> 
<dt><b>property header</b></dt> 
<dd>Get the header as a <b>numpy record array</b>.</dd>
</dl>

<dl> 
<dt><b>property extended_header</b></dt> 
<dd>Get the extended header as a <b>numpy array</b>. <p>The dtype will be void (raw data, dtype <b>V'</b>). If the actual data type of the extended header is known, the dtype of the array can be changed to match. For supported types (e.g. <b>'FEI1'</b> and <b>'FEI2'</b>), the indexed part of the extended header (excluding any zero padding) can be accessed using <b>indexed_extended_header()</b>.</p> <p>The extended header may be modified in place. To replace it completely, call <b>set_extended_header()</b>.</p> </dd>
</dl>

<dl> 
<dt><b>property indexed_extended_header</b></dt> 
<dd>Get the indexed part of the extended header as a <b>numpy array</b> with the appropriate dtype set. <p>Currently only <b>'FEI1'</b> and <b>'FEI2'</b> extended headers are supported. Modifications to the indexed extended header will not change the extended header data recorded in this <b>MrcObject</b>. If the extended header type is unrecognised or extended header data is not of sufficient length a warning will be produced and the indexed extended header will be None.</p> </dd>
</dl>

<dl> 
<dt><b>set_extended_header(extended_header)</b></dt> 
<dd>Replace the extended header. <p>If you set the extended header you should also set the <b>header.exttyp</b> field to indicate the type of extended header.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the new extended header has more than <br/> 2,147,483,647 bytes (and therefore its size cannot be stored <br/> in the header).</dd>
</dl>

<dl> 
<dt><b>property data</b></dt> 
<dd>Get the data as a <b>numpy array</b>.</dd>
</dl>

<dl> 
<dt><b>set_data(data)</b></dt> 
<dd>Replace the data array. <p>This replaces the current data with the given array (or a copy of it), and updates the header to match the new data dimensions. The data statistics (min, max, mean and rms) stored in the header will also be updated.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- if the new data has a dimension larger than <br/> 2,147,483,647 (and therefore its size cannot be stored in the <br/> header).</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data array contains Inf or NaN values.</dd>
</dl>

<dl> 
<dt><b>_close_data()</b></dt> 
<dd>Close the data array.</dd>
</dl>

<dl> 
<dt><b>_set_new_data(data)</b></dt> 
<dd>Replace the data array with a new one. <p>The new data array is not checked - it must already be valid for use in an MRC file.</p> </dd>
</dl>

<dl> 
<dt><b>property voxel_size</b></dt> 
<dd>Get or set the voxel size in angstroms. <p>The voxel size is returned as a structured NumPy <b>record array</b> with three fields (x, y and z). For example:</p>  <pre>&gt;&gt;&gt; mrc.voxel_size
rec.array((0.44825, 0.3925, 0.45874998),
  dtype=[('x', '&lt;f4'), ('y', '&lt;f4'), ('z', '&lt;f4')])
&gt;&gt;&gt; mrc.voxel_size.x
array(0.44825, dtype=float32)
    </pre> <p>Note that changing the voxel_size array in-place will <i>not</i> change the voxel size in the file -- to prevent this being overlooked accidentally, the writeable flag is set to <b>False</b> on the voxel_size array.</p> <p>To set the voxel size, assign a new value to the voxel_size attribute. You may give a single number, a 3-tuple <b>(x, y ,z)</b> or a modified version of the voxel_size array. The following examples are all equivalent:</p>  <pre>&gt;&gt;&gt; mrc.voxel_size = 1.0
    </pre>  <pre>&gt;&gt;&gt; mrc.voxel_size = (1.0, 1.0, 1.0)
    </pre>  <pre>&gt;&gt;&gt; vox_sizes = mrc.voxel_size
&gt;&gt;&gt; vox_sizes.flags.writeable = True
&gt;&gt;&gt; vox_sizes.x = 1.0
&gt;&gt;&gt; vox_sizes.y = 1.0
&gt;&gt;&gt; vox_sizes.z = 1.0
&gt;&gt;&gt; mrc.voxel_size = vox_sizes
    </pre> </dd>
</dl>

<dl> 
<dt><b>_set_voxel_size(x_size, y_size, z_size)</b></dt> 
<dd>Set the voxel size.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>x_size</b> -- The voxel size in the X direction, in angstroms</li> <li><b>y_size</b> -- The voxel size in the Y direction, in angstroms</li> <li><b>z_size</b> -- The voxel size in the Z direction, in angstroms</li>
</ul>

<dl> 
<dt><b>property nstart</b></dt> 
<dd>Get or set the grid start locations. <p>This provides a convenient way to get and set the values of the header's <b>nxstart</b>, <b>nystart</b> and <b>nzstart</b> fields. Note that these fields are integers and are measured in voxels, not angstroms. The start locations are returned as a structured NumPy <b>record</b> <b>array</b> with three fields (x, y and z). For example:</p>  <pre>&gt;&gt;&gt; mrc.header.nxstart
array(0, dtype=int32)
&gt;&gt;&gt; mrc.header.nystart
array(-21, dtype=int32)
&gt;&gt;&gt; mrc.header.nzstart
array(-12, dtype=int32)
&gt;&gt;&gt; mrc.nstart
rec.array((0, -21, -12),
  dtype=[('x', '&lt;i4'), ('y', '&lt;i4'), ('z', '&lt;i4')])
&gt;&gt;&gt; mrc.nstart.y
array(-21, dtype=int32)
    </pre> <p>Note that changing the nstart array in-place will <i>not</i> change the values in the file -- to prevent this being overlooked accidentally, the writeable flag is set to <b>False</b> on the nstart array.</p> <p>To set the start locations, assign a new value to the nstart attribute. You may give a single number, a 3-tuple <b>(x, y ,z)</b> or a modified version of the nstart array. The following examples are all equivalent:</p>  <pre>&gt;&gt;&gt; mrc.nstart = -150
    </pre>  <pre>&gt;&gt;&gt; mrc.nstart = (-150, -150, -150)
    </pre>  <pre>&gt;&gt;&gt; starts = mrc.nstart
&gt;&gt;&gt; starts.flags.writeable = True
&gt;&gt;&gt; starts.x = -150
&gt;&gt;&gt; starts.y = -150
&gt;&gt;&gt; starts.z = -150
&gt;&gt;&gt; mrc.nstart = starts
    </pre> </dd>
</dl>

<dl> 
<dt><b>_set_nstart(nxstart, nystart, nzstart)</b></dt> 
<dd>Set the grid start locations.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>nxstart</b> -- The location of the first column in the unit cell</li> <li><b>nystart</b> -- The location of the first row in the unit cell</li> <li><b>nzstart</b> -- The location of the first section in the unit cell</li>
</ul>

<dl> 
<dt><b>is_single_image()</b></dt> 
<dd>Identify whether the file represents a single image.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the data array is two-dimensional.</dd>
</dl>

<dl> 
<dt><b>is_image_stack()</b></dt> 
<dd>Identify whether the file represents a stack of images.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the data array is three-dimensional and the space group is zero.</dd>
</dl>

<dl> 
<dt><b>is_volume()</b></dt> 
<dd>Identify whether the file represents a volume.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the data array is three-dimensional and the space group is not zero.</dd>
</dl>

<dl> 
<dt><b>is_volume_stack()</b></dt> 
<dd>Identify whether the file represents a stack of volumes.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the data array is four-dimensional.</dd>
</dl>

<dl> 
<dt><b>set_image_stack()</b></dt> 
<dd>Change three-dimensional data to represent an image stack. <p>This method changes the space group number (<b>header.ispg</b>) to zero.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the data array is not three-dimensional.</dd>
</dl>

<dl> 
<dt><b>set_volume()</b></dt> 
<dd>Change three-dimensional data to represent a volume. <p>If the space group was previously zero (representing an image stack), this method sets it to one. Otherwise the space group is not changed.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the data array is not three-dimensional.</dd>
</dl>

<dl> 
<dt><b>update_header_from_data()</b></dt> 
<dd>Update the header from the data array. <p>This function updates the header byte order and machine stamp to match the byte order of the data. It also updates the file mode, space group and the dimension fields <b>nx</b>, <b>ny</b>, <b>nz</b>, <b>mx</b>, <b>my</b> and <b>mz</b>.</p> <p>If the data is 2D, the space group is set to 0 (image stack). For 3D data the space group is not changed, and for 4D data the space group is set to 401 (simple P1 volume stack) unless it is already in the volume stack range (401--630).</p> <p>This means that new 3D data will be treated as an image stack if the previous data was a single image or image stack, or as a volume if the previous data was a volume or volume stack.</p> <p>Note that this function does <i>not</i> update the data statistics fields in the header (<b>dmin</b>, <b>dmax</b>, <b>dmean</b> and <b>rms</b>). Use the <b>update_header_stats()</b> function to update the statistics. (This is for performance reasons -- updating the statistics can take a long time for large data sets, but updating the other header information is always fast because only the type and shape of the data array need to be inspected.)</p> </dd>
</dl>

<dl> 
<dt><b>update_header_stats()</b></dt> 
<dd>Update the header's <b>dmin</b>, <b>dmax</b>, <b>dmean</b> and <b>rms</b> fields from the data. <p>Note that this can take some time with large files, particularly with files larger than the currently available memory.</p> </dd>
</dl> <dl> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the data array contains Inf or NaN values.</dd>
</dl>

<dl> 
<dt><b>reset_header_stats()</b></dt> 
<dd>Set the header statistics to indicate that the values are unknown.</dd>
</dl>

<dl> 
<dt><b>print_header(print_file=None)</b></dt> 
<dd>Print the contents of all header fields.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>print_file</b> -- The output text stream to use for printing the header. This is passed directly to the <b>file</b> argument of Python's <b>print()</b> function. The default is <b>None</b>, which means output will be printed to <b>sys.stdout</b>.</dd>
</dl>

<dl> 
<dt><b>get_labels()</b></dt> 
<dd>Get the labels from the MRC header. <p>Up to ten labels are stored in the header as arrays of 80 bytes. This method returns the labels as Python strings, filtered to remove non-printable characters. To access the raw bytes (including any non-printable characters) use the <b>header.label</b> attribute (and note that <b>header.nlabl</b> stores the number of labels currently set).</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>The labels, as a list of strings. The list will contain between 0 and 10 items, each containing up to 80 characters.</dd>
</dl>

<dl> 
<dt><b>add_label(label)</b></dt> 
<dd>Add a label to the MRC header. <p>The new label will be stored after any labels already in the header. If all ten labels are already in use, an exception will be raised.</p> <p>Future versions of this method might add checks to ensure that labels containing valid text are not overwritten even if the <b>nlabl</b> value is incorrect.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>label</b> -- The label value to store, as a string containing only printable ASCII characters.</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>ValueError</b> -- If the label is longer than 80 bytes or contains <br/> non-printable or non-ASCII characters.</li> <li><b>IndexError</b> -- If the file already contains 10 labels and so an <br/> additional label cannot be stored.</li>
</ul>

<dl> 
<dt><b>validate(print_file=None)</b></dt> 
<dd>Validate this MrcObject. <p>This method runs a series of tests to check whether this object complies strictly with the MRC2014 format specification:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>MRC format ID string: The header's <b>map</b> field must contain &quot;MAP &quot;.</dd> 
<dt>2.</dt> 
<dd>Machine stamp: The machine stamp should contain one of <b>0x44 0x44 0x00 0x00</b>, <b>0x44 0x41 0x00 0x00</b> or <b>0x11 0x11 0x00 0x00</b>.</dd> 
<dt>3.</dt> 
<dd>MRC mode: the <b>mode</b> field should be one of the supported mode numbers: 0, 1, 2, 4, 6 or 12. (Note that MRC modes 3 and 101 are also valid according to the MRC 2014 specification but are not supported by mrcfile.)</dd> 
<dt>4.</dt> 
<dd>Map and cell dimensions: The header fields <b>nx</b>, <b>ny</b>, <b>nz</b>, <b>mx</b>, <b>my</b>, <b>mz</b>, <b>cella.x</b>, <b>cella.y</b> and <b>cella.z</b> must all be positive numbers.</dd> 
<dt>5.</dt> 
<dd>Axis mapping: Header fields <b>mapc</b>, <b>mapr</b> and <b>maps</b> must contain the values 1, 2, and 3 (in any order).</dd> 
<dt>6.</dt> 
<dd>Volume stack dimensions: If the spacegroup is in the range 401--630, representing a volume stack, the <b>nz</b> field should be exactly divisible by <b>mz</b> to represent the number of volumes in the stack.</dd> 
<dt>7.</dt> 
<dd>Header labels: The <b>nlabl</b> field should be set to indicate the number of labels in use, and the labels in use should appear first in the label array (that is, there should be no blank labels between text-filled ones).</dd> 
<dt>8.</dt> 
<dd>MRC format version: The <b>nversion</b> field should be 20140 or 20141 for compliance with the MRC2014 standard.</dd> 
<dt>9.</dt> 
<dd>Extended header type: If an extended header is present, the <b>exttyp</b> field should be set to indicate the type of extended header.</dd> 
<dt>10.</dt> 
<dd>Data statistics: The statistics in the header should be correct for the actual data, or marked as undetermined.</dd>
</dl>

<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>print_file</b> -- The output text stream to use for printing messages about the validation. This is passed directly to the <b>file</b> argument of Python's <b>print()</b> function. The default is <b>None</b>, which means output will be printed to <b>sys.stdout</b>.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if this MrcObject is valid, or <b>False</b> if it does not meet the MRC format specification in any way.</dd>
</dl>
<h3>mrcfile.utils module</h3> <h3>utils</h3>
<p>Utility functions used by the other modules in the mrcfile package.</p> <h3>Functions</h3> <ul> <li><b>data_dtype_from_header()</b>: Work out the data <b>dtype</b> from an MRC header.</li> <li><b>data_shape_from_header()</b>: Work out the data array shape from an MRC header</li> <li><b>mode_from_dtype()</b>: Convert a <b>numpy dtype</b> to an MRC mode number.</li> <li><b>dtype_from_mode()</b>: Convert an MRC mode number to a <b>numpy dtype</b>.</li> <li><b>pretty_machine_stamp()</b>: Get a nicely-formatted string from a machine stamp.</li> <li><b>machine_stamp_from_byte_order()</b>: Get a machine stamp from a byte order indicator.</li> <li><b>byte_orders_equal()</b>: Compare two byte order indicators for equal endianness.</li> <li><b>normalise_byte_order()</b>: Convert a byte order indicator to <b>&lt;</b> or <b>&gt;</b>.</li> <li><b>spacegroup_is_volume_stack()</b>: Identify if a space group number represents a volume stack.</li>
</ul><dl> 
<dt><b>mrcfile.utils.data_dtype_from_header(header)</b></dt> 
<dd>Return the data dtype indicated by the given header. <p>This function calls <b>dtype_from_mode()</b> to get the basic dtype, and then makes sure that the byte order of the new dtype matches the byte order of the header's <b>mode</b> field.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>header</b> -- An MRC header as a <b>numpy record array</b>.</dd> 
<dt><b>Returns</b></dt> 
<dd>The <b>numpy dtype</b> object for the data array corresponding to the given header.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If there is no corresponding dtype for the given <br/> mode.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.data_shape_from_header(header)</b></dt> 
<dd>Return the data shape indicated by the given header.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>header</b> -- An MRC header as a <b>numpy record array</b>.</dd> 
<dt><b>Returns</b></dt> 
<dd>The shape tuple for the data array corresponding to the given header.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.mode_from_dtype(dtype)</b></dt> 
<dd>Return the MRC mode number corresponding to the given <b>numpy</b> <b>dtype</b>. <p>The conversion is as follows:</p> </dd>
</dl> <ul> <li>float16 -&gt; mode 12</li> <li>float32 -&gt; mode 2</li> <li>int8 -&gt; mode 0</li> <li>int16 -&gt; mode 1</li> <li>uint8 -&gt; mode 6 (data will be widened to 16 bits in the file)</li> <li>uint16 -&gt; mode 6</li> <li>complex64 -&gt; mode 4</li>
</ul>
<p>Note that there is no numpy dtype which corresponds to MRC mode 3.</p> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>dtype</b> -- A <b>numpy dtype</b> object.</dd> 
<dt><b>Returns</b></dt> 
<dd>The MRC mode number.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If there is no corresponding MRC mode for the given <br/> dtype.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.dtype_from_mode(mode)</b></dt> 
<dd>Return the <b>numpy dtype</b> corresponding to the given MRC mode number. <p>The mode parameter may be given as a Python scalar, numpy scalar or single-item numpy array.</p> <p>The conversion is as follows:</p> </dd>
</dl> <ul> <li>mode 0 -&gt; int8</li> <li>mode 1 -&gt; int16</li> <li>mode 2 -&gt; float32</li> <li>mode 4 -&gt; complex64</li> <li>mode 6 -&gt; uint16</li> <li>mode 12 -&gt; float16</li>
</ul>
<p>Note that modes 3 and 101 are not supported as there is no matching numpy dtype.</p> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>mode</b> -- The MRC mode number. This may be given as any type which can be converted to an int, for example a Python scalar (<b>int</b> or <b>float</b>), a numpy scalar or a single-item numpy array.</dd> 
<dt><b>Returns</b></dt> 
<dd>The <b>numpy dtype</b> object corresponding to the given mode.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If there is no corresponding dtype for the given <br/> mode, or if <b>mode</b> is an array and does not contain exactly one <br/> item.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.pretty_machine_stamp(machst)</b></dt> 
<dd>Return a human-readable hex string for a machine stamp.</dd>
</dl><dl> 
<dt><b>mrcfile.utils.byte_order_from_machine_stamp(machst)</b></dt> 
<dd>Return the byte order corresponding to the given machine stamp.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>machst</b> -- The machine stamp, as a <b>bytearray</b> or a <b>numpy</b> <b>array</b> of bytes.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>&lt;</b> if the machine stamp represents little-endian data, or <b>&gt;</b> if it represents big-endian.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the machine stamp is invalid.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.machine_stamp_from_byte_order(byte_order='=')</b></dt> 
<dd>Return the machine stamp corresponding to the given byte order indicator.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>byte_order</b> -- The byte order indicator: one of <b>=</b>, <b>&lt;</b> or <b>&gt;</b>, as defined and used by numpy dtype objects.</dd> 
<dt><b>Returns</b></dt> 
<dd>The machine stamp which corresponds to the given byte order, as a <b>bytearray</b>. This will be either <b>(0x44, 0x44, 0, 0)</b> for little-endian or <b>(0x11, 0x11, 0, 0)</b> for big-endian. If the given byte order indicator is <b>=</b>, the native byte order is used.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the byte order indicator is unrecognised.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.byte_orders_equal(a, b)</b></dt> 
<dd>Work out if the byte order indicators represent the same endianness.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>a</b> -- The first byte order indicator: one of <b>=</b>, <b>&lt;</b> or <b>&gt;</b>, as defined and used by <b>numpy dtype</b> objects.</li> <li><b>b</b> -- The second byte order indicator.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the byte order indicators represent the same endianness.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If the byte order indicator is not recognised.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.normalise_byte_order(byte_order)</b></dt> 
<dd>Convert a numpy byte order indicator to one of <b>&lt;</b> or <b>&gt;</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>byte_order</b> -- One of <b>=</b>, <b>&lt;</b> or <b>&gt;</b>.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>&lt;</b> if the byte order indicator represents little-endian data, or <b>&gt;</b> if it represents big-endian. Therefore on a little-endian machine, <b>=</b> will be converted to <b>&lt;</b>, but on a big-endian machine it will be converted to <b>&gt;</b>.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If <b>byte_order</b> is not one of <b>=</b>, <b>&lt;</b> or <br/> <b>&gt;</b>.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.spacegroup_is_volume_stack(ispg)</b></dt> 
<dd>Identify if the given space group number represents a volume stack.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ispg</b> -- The space group number, as an integer, numpy scalar or single- element numpy array.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the space group number is in the range 401--630.</dd>
</dl>
<dl> 
<dt><b>mrcfile.utils.is_printable_ascii(string_)</b></dt> 
<dd>Check if a string is entirely composed of printable ASCII characters.</dd>
</dl><dl> 
<dt><b>mrcfile.utils.printable_string_from_bytes(bytes_)</b></dt> 
<dd>Convert bytes into a printable ASCII string by removing non-printable characters.</dd>
</dl><dl> 
<dt><b>mrcfile.utils.bytes_from_string(string_)</b></dt> 
<dd>Convert a string to bytes. <p>Even though this is a one-liner, the details are tricky to get right so things work properly in both Python 2 and 3. It's broken out as a separate function so it can be thoroughly tested.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>UnicodeError</b> -- If the input contains non-ASCII characters.</dd>
</dl>
<h3>mrcfile.validator module</h3> <h3>validator</h3>
<p>Module for top-level functions that validate MRC files.</p>
<p>This module is runnable to allow files to be validated easily from the command line.</p> <dl> 
<dt><b>mrcfile.validator.main(args=None)</b></dt> 
<dd>Validate a list of MRC files given as command arguments. <p>The return value is used as the process exit code when this function is called by running this module or from the corresponding <b>console_scripts</b> entry point.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd><b>0</b> if all command arguments are names of valid MRC files. <b>1</b> if no file names are given or any of the files is not a valid MRC file.</dd>
</dl>
<dl> 
<dt><b>mrcfile.validator.validate_all(names, print_file=None)</b></dt> 
<dd>Validate a list of MRC files. <p>This function calls <b>validate()</b> for each file name in the given list.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>names</b> -- A sequence of file names to open and validate.</li> <li><b>print_file</b> -- The output text stream to use for printing messages about the validation. This is passed directly to the <b>print_file</b> argument of the <b>validate()</b> function. The default is <b>None</b>, which means output will be printed to <b>sys.stdout</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if all of the files are valid, or <b>False</b> if any of the files do not meet the MRC format specification in any way.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>OSError</b> -- If one of the files does not exist or cannot be opened.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If one of the files is seriously invalid because it has no map ID string, an incorrect machine stamp, an unknown mode number, or is not the same size as expected from the header.</dd>
</dl>
<dl> 
<dt><b>mrcfile.validator.validate(name, print_file=None)</b></dt> 
<dd>Validate an MRC file. <p>This function first opens the file by calling <b>open()</b> (with <b>permissive=True</b>), then calls <b>validate()</b>, which runs a series of tests to check whether the file complies with the MRC2014 format specification.</p> <p>If the file is completely valid, this function returns <b>True</b>, otherwise it returns <b>False</b>. Messages explaining the validation result will be printed to <b>sys.stdout</b> by default, but if a text stream is given (using the <b>print_file</b> argument) output will be printed to that instead.</p> <p>Badly invalid files will also cause <b>warning</b> messages to be issued, which will be written to <b>sys.stderr</b> by default. See the documentation of the <b>warnings</b> module for information on how to suppress or capture warning output.</p> <p>Because the file is opened by calling <b>open()</b>, gzip- and bzip2-compressed MRC files can be validated easily using this function.</p> <p>After the file has been opened, it is checked for problems. The tests are:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>MRC format ID string: The <b>map</b> field in the header should contain &quot;MAP &quot;.</dd> 
<dt>2.</dt> 
<dd>Machine stamp: The machine stamp should contain one of <b>0x44 0x44 0x00 0x00</b>, <b>0x44 0x41 0x00 0x00</b> or <b>0x11 0x11 0x00 0x00</b>.</dd> 
<dt>3.</dt> 
<dd>MRC mode: the <b>mode</b> field should be one of the supported mode numbers: 0, 1, 2, 4, 6 or 12. (Note that MRC modes 3 and 101 are also valid according to the MRC 2014 specification but are not supported by mrcfile.)</dd> 
<dt>4.</dt> 
<dd>Map and cell dimensions: The header fields <b>nx</b>, <b>ny</b>, <b>nz</b>, <b>mx</b>, <b>my</b>, <b>mz</b>, <b>cella.x</b>, <b>cella.y</b> and <b>cella.z</b> must all be positive numbers.</dd> 
<dt>5.</dt> 
<dd>Axis mapping: Header fields <b>mapc</b>, <b>mapr</b> and <b>maps</b> must contain the values 1, 2, and 3 (in any order).</dd> 
<dt>6.</dt> 
<dd>Volume stack dimensions: If the spacegroup is in the range 401--630, representing a volume stack, the <b>nz</b> field should be exactly divisible by <b>mz</b> to represent the number of volumes in the stack.</dd> 
<dt>7.</dt> 
<dd>Header labels: The <b>nlabl</b> field should be set to indicate the number of labels in use, and the labels in use should appear first in the label array.</dd> 
<dt>8.</dt> 
<dd>MRC format version: The <b>nversion</b> field should be 20140 or 20141 for compliance with the MRC2014 standard.</dd> 
<dt>9.</dt> 
<dd>Extended header type: If an extended header is present, the <b>exttyp</b> field should be set to indicate the type of extended header.</dd> 
<dt>10.</dt> 
<dd>Data statistics: The statistics in the header should be correct for the actual data in the file, or marked as undetermined.</dd> 
<dt>11.</dt> 
<dd>File size: The size of the file on disk should match the expected size calculated from the MRC header.</dd>
</dl>

<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- The file name to open and validate.</li> <li><b>print_file</b> -- The output text stream to use for printing messages about the validation. This is passed directly to the <b>file</b> argument of Python's <b>print()</b> function. The default is <b>None</b>, which means output will be printed to <b>sys.stdout</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if the file is valid, or <b>False</b> if the file does not meet the MRC format specification in any way.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>OSError</b> -- If the file does not exist or cannot be opened.</dd> 
<dt><b>Warns</b></dt> 
<dd><b>RuntimeWarning</b> -- If the file is seriously invalid because it has no map ID string, an incorrect machine stamp, an unknown mode number, or is not the same size as expected from the header.</dd>
</dl>
<h2>Author</h2>
<p>Colin Palmer</p> <h2>Copyright</h2>
<p>2017, Science and Technology Facilities Council</p>
