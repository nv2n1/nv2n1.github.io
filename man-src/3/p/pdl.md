---
title: "PDL(3)"
name: "pdl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl/"
description: "PDL – the Perl Data Language"
---

<p>PDL – the Perl Data Language</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL;
  $x = zeroes 3,3; # 3x3 matrix
  $y = $x + 0.1 * xvals($x) + 0.01 * yvals($x);
  print $y;
  print $y-&gt;slice(":,1");  # row 2
  print $diag = $y-&gt;diagonal(0,1), "\n"; # 0 and 1 are the dimensions
  $diag += 100;
  print "AFTER, y=$y";
  [
   [   0  0.1  0.2]
   [0.01 0.11 0.21]
   [0.02 0.12 0.22]
  ]
  [
   [0.01 0.11 0.21]
  ]
  [0 0.11 0.22]
  AFTER, y=
  [
   [   100    0.1    0.2]
   [  0.01 100.11   0.21]
   [  0.02   0.12 100.22]
  ]</code></pre><h2>DESCRIPTION</h2>
<p>(For the exported PDL constructor, <b>pdl()</b>, see PDL::Core)</p>
<p>PDL is the Perl Data Language, a perl extension that is designed for scientific and bulk numeric data processing and display. It extends perl's syntax and includes fully vectorized, multidimensional array handling, plus several paths for device-independent graphics output.</p>
<p>PDL is fast, comparable and often outperforming IDL and MATLAB in real world applications. PDL allows large N-dimensional data sets such as large images, spectra, etc to be stored efficiently and manipulated quickly.</p> <h2>VECTORIZATION</h2>
<p>For a description of the vectorization (also called &quot;broadcasting&quot;), see PDL::Core.</p> <h2>INTERACTIVE SHELL</h2>
<p>The PDL package includes an interactive shell. You can learn about it, run &quot;perldoc perldl&quot;, or run the shell &quot;perldl&quot; and type &quot;help&quot;.</p> <h2>LOOKING FOR A FUNCTION?</h2>
<p>If you want to search for a function name, you should use the PDL shell along with the &quot;help&quot; or &quot;apropos&quot; command (to do a fuzzy search). For example:</p>

<pre> pdl&gt; apropos xval
 xlinvals        X axis values between endpoints (see xvals).
 xlogvals        X axis values logarithmicly spaced...
 xvals           Fills an ndarray with X index values...
 yvals           Fills an ndarray with Y index values. See the CAVEAT for xvals.
 zvals           Fills an ndarray with Z index values. See the CAVEAT for xvals.
</pre>
<p>To learn more about the PDL shell, see perldl.</p> <h2>LANGUAGE DOCUMENTATION</h2>
<p>Most PDL documentation describes the language features. The number of PDL pages is too great to list here. The following pages offer some guidance to help you find the documentation you need.</p>
<dl> 
<dt>PDL::FAQ</dt> 
<dd>Frequently asked questions about PDL. This page covers a lot of questions that do not fall neatly into any of the documentation categories.</dd> 
<dt>PDL::Tutorials</dt> 
<dd>A guide to PDL's tutorial-style documentation. With topics from beginner to advanced, these pages teach you various aspects of PDL step by step.</dd> 
<dt>PDL::Modules</dt> 
<dd>A guide to PDL's module reference. Modules are organized by level (foundation to advanced) and by category (graphics, numerical methods, etc) to help you find the module you need as quickly as possible.</dd> 
<dt>PDL::Course</dt> 
<dd>This page compiles PDL's tutorial and reference pages into a comprehensive course that takes you from a complete beginner level to expert.</dd> 
<dt>PDL::Index</dt> 
<dd>List of all available documentation, sorted alphabetically. If you cannot find what you are looking for, try here.</dd> 
<dt>PDL::DeveloperGuide</dt> 
<dd>A guide for people who want to contribute to PDL. Contributions are very welcome!</dd>
</dl> <h2>DATA TYPES</h2>
<p>PDL comes with support for most native numeric data types available in C. 2.027 added support for C99 complex numbers. See PDL::Core, PDL::Ops and PDL::Math for details on usage and behaviour.</p> <h2>MODULES</h2>
<p>PDL includes about a dozen perl modules that form the core of the language, plus additional modules that add further functionality. The perl module &quot;PDL&quot; loads all of the core modules automatically, making their functions available in the current perl namespace. Some notes:</p>
<dl> 
<dt>Modules loaded by default</dt> 
<dd> <pre> use PDL; # Is equivalent to the following:
   use PDL::Core;
   use PDL::Ops;
   use PDL::Primitive;
   use PDL::Ufunc;
   use PDL::Basic;
   use PDL::Slices;
   use PDL::Bad;
   use PDL::MatrixOps;
   use PDL::Math;
   use PDL::IO::Misc;
   use PDL::IO::FITS;
   use PDL::IO::Pic;
   use PDL::IO::Storable;
    </pre> </dd> 
<dt>PDL::Lite and PDL::LiteF</dt> 
<dd>These are lighter-weight alternatives to the standard PDL module. Consider using these modules if startup time becomes an issue. <p>Note that PDL::Math and PDL::MatrixOps are <i>not</i> included in the PDL::Lite and PDL::LiteF start-up modules.</p> </dd> 
<dt>Exports</dt> 
<dd>&quot;use PDL;&quot; exports a large number of routines into the calling namespace. If you want to avoid namespace pollution, you must instead &quot;use PDL::Lite&quot;, and include any additional modules explicitly.</dd> 
<dt>PDL::NiceSlice</dt> 
<dd>Note that the PDL::NiceSlice syntax is NOT automatically loaded by &quot;use PDL;&quot;. If you want to use the extended slicing syntax in a standalone script, you must also say &quot;use PDL::NiceSlice;&quot;.</dd>
</dl> <h2>INTERNATIONALIZATION</h2>
<p>PDL currently does not have internationalization support for its error messages although Perl itself does support i18n and locales. Some of the tests for names and strings are specific to ASCII and English. Please report any issues regarding internationalization to the perldl mailing lists.</p>
<p>Of course, volunteers to implement this or help with the translations would be welcome.</p> <h2>INSTALLATION</h2>
<p>See PDL::InstallGuide for help.</p>
