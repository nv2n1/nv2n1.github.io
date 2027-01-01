---
title: "PDL::Modules(3)"
name: "pdl-modules"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-modules/"
description: "PDL::Modules – A guide to PDL's module reference."
---

<p>PDL::Modules – A guide to PDL's module reference.</p> <h2>DESCRIPTION</h2>
<p>This page serves as a table of contents for PDL's module documentation. This page does not list every single PDL module. It only shows the ones intended for PDL users, while omitting those which are deemed &quot;for internal use only&quot;. If you wish to see a comprehensive list of all documentation, please see the PDL::Index page.</p> <h2>LOOKING FOR A FUNCTION?</h2>
<p>If you want to search for a function name, you should use the PDL shell along with the &quot;help&quot; or &quot;apropos&quot; command (to do a fuzzy search). For example:</p>

<pre> pdl&gt; apropos xval
 xlinvals        X axis values between endpoints (see xvals).
 xlogvals        X axis values logarithmicly spaced...
 xvals           Fills an ndarray with X index values...
 yvals           Fills an ndarray with Y index values. See the CAVEAT for xvals.
 zvals           Fills an ndarray with Z index values. See the CAVEAT for xvals.
</pre>
<p>To learn more about the PDL shell, see perldl.</p> <h2>FOUNDATION</h2>
<dl> 
<dt>perldl</dt> 
<dd>Learn about the PDL shell.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>PDL::Core</dt> 
<dd>Core module (e.g. creating ndarrays).</dd> 
<dt>PDL::Basic</dt> 
<dd>Simplified interface to the more general PDL::Primitive.</dd> 
<dt>PDL::Ops</dt> 
<dd>Basic operators (e.g. arithmetic, comparisons, etc.).</dd> 
<dt>PDL::Ufunc</dt> 
<dd>Functions that accumulate along a dimension (e.g. sum, max).</dd>
</dl> <h3>Other Features</h3>
<dl> 
<dt>PDL::AutoLoader</dt> 
<dd>MATLAB-style function autoloader.</dd> 
<dt>PDL::Slices</dt> 
<dd>Indexing and slices. How to access a subset of an ndarray.</dd> 
<dt>PDL::NiceSlice</dt> 
<dd>Nicer syntax for slices.</dd>
</dl> <h2>MISCELLANEOUS</h2>
<dl> 
<dt>PDL::Primitive</dt> 
<dd>Fundamental operations on ndarrays.</dd> 
<dt>PDL::Bad</dt> 
<dd>Bad value support.</dd> 
<dt>PDL::Reduce</dt> 
<dd>A 'reduce' function for PDL.</dd> 
<dt>PDL::Lite</dt> 
<dd>Minimum PDL module OO loader.</dd> 
<dt>PDL::LiteF</dt> 
<dd>Minimum PDL module function loader.</dd> 
<dt>PDL::Func</dt> 
<dd>Interpolation-related functions.</dd>
</dl> <h2>IMAGE PROCESSING</h2>
<dl> 
<dt>PDL::Compression</dt> 
<dd>Compression utilities.</dd> 
<dt>PDL::Image2D</dt> 
<dd>2-dimensional image processing.</dd> 
<dt>PDL::ImageND</dt> 
<dd>N-dimensional image processing.</dd> 
<dt>PDL::ImageRGB</dt> 
<dd>RGB image data handling.</dd>
</dl> <h2>NUMERICAL METHODS</h2>
<dl> 
<dt>PDL::FFT</dt> 
<dd>Fast Fourier Transform (native implementation).</dd>
</dl> <h2>COORDINATE TRANSFORMATIONS</h2>
<dl> 
<dt>PDL::Transform</dt> 
<dd>Coordinate transforms, image warping, and N-D functions.</dd> 
<dt>PDL::Transform::Cartography</dt> 
<dd>Cartographic projections.</dd>
</dl> <h2>IO FUNCTIONS</h2>
<dl> 
<dt>PDL::IO</dt> 
<dd>Overview of IO functions.</dd> 
<dt>PDL::IO::Dumper</dt> 
<dd>Data dumper.</dd> 
<dt>PDL::IO::FastRaw</dt> 
<dd>Fast storage format (outdated).</dd> 
<dt>PDL::IO::FlexRaw</dt> 
<dd>Flexible storage format.</dd> 
<dt>PDL::IO::Misc</dt> 
<dd>Misc IO routines.</dd> 
<dt>PDL::IO::Storable</dt> 
<dd>Support for Perl's Storable module.</dd>
</dl> <h3>Image Formats</h3>
<dl> 
<dt>PDL::IO::FITS</dt> 
<dd>PDL support for FITS images.</dd> 
<dt>PDL::IO::Pnm</dt> 
<dd>PDL support for PNM images.</dd>
</dl> <h2>2D MATRICES</h2>
<dl> 
<dt>PDL::Matrix</dt> 
<dd>Convenience class for 2D matrix work.</dd> 
<dt>PDL::MatrixOps</dt> 
<dd>Additional matrix operators.</dd>
</dl> <h2>ADVANCED</h2>
<dl> 
<dt>PDL::Dbg</dt> 
<dd>PDL debugger.</dd> 
<dt>PDL::DiskCache</dt> 
<dd>Manage many ndarrays through a disk cache.</dd> 
<dt>PDL::Objects</dt> 
<dd>If you want to sub-class from PDL.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Daniel Carrera (dcarrera@gmail.com). You can distribute and/or modify this document under the same terms as the current Perl license.</p>
<p>See: http://dev.perl.org/licenses/</p>
