---
title: "cmtk-dcm2image(1)"
name: "cmtk-dcm2image"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-dcm2image/"
description: "dcm2image – DICOM to Image"
---

<p>dcm2image – DICOM to Image</p> <h2>SYNOPSIS</h2>
<pre><code>dcm2image SearchDirList</code></pre><h2>DESCRIPTION</h2>
<p>Combine sets of DICOM slices to 3D image stacks</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--version</b></dt> 
<dd>Write toolkit version to standard output.</dd> 
<dt><b>--echo</b></dt> 
<dd>Write the current command line to standard output.</dd> 
<dt><b>--verbose-level</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set verbosity level.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increment verbosity level by 1 (deprecated; supported for backward compatibility).</dd> 
<dt><b>--threads</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set maximum number of parallel threads (for POSIX threads and OpenMP).</dd>
</dl> <h3>Main Options</h3>
<dl> 
<dt><b>--no-progress</b></dt> 
<dd>Disable progress reporting.</dd>
</dl> <h3>Input Options</h3>
<dl> 
<dt><b>--recurse</b>, <b>-r</b></dt> 
<dd>Recurse into directories</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--out-pattern</b> <i>&lt;string&gt;</i>, <b>-O</b> <i>&lt;string&gt;</i></dt> 
<dd>Output image path pattern. Use the following substitutions: printf-style %d variante (image number); %n (image number with automatic number of digits); %N (like %n, but with a hyphen '-' before number if there is more than one image); %D (DICOM SeriesDescription); %R (DICOM RepetitionTime - MRI only); %E (DICOM EchoTime - MRI only); %T (RawDataType - vendor-specific, currently GE MRI only) <b>[Default: image%n.nii ]</b></dd> 
<dt><b>--xml</b>, <b>-x</b></dt> 
<dd>Write XML sidecar file for each created image.</dd> 
<dt><b>--include-identifiers</b></dt> 
<dd>Include potentially protected identifying information (e.g., UIDs, device serial numbers, dates) in the created XML sidecar files.</dd> 
<dt><b>--embed</b></dt> 
<dd>Embed DICOM information into output images as 'description' (if supported by output file format). Supported values: &quot;StudyID_StudyDate&quot;, &quot;PatientName&quot;, &quot;SeriesDescription&quot;, &quot;None&quot;, where the default is &quot;None&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--StudyID_StudyDate</b></dt> 
<dd>StudyID, tag (0020,0010), then underscore, followed by StudyDate, tag (0008,0020). Date is appended because StudyID is four digits only and will repeat sooner or later.</dd> 
<dt><b>--PatientName</b></dt> 
<dd>Patient name, tag (0010,0010)</dd> 
<dt><b>--SeriesDescription</b></dt> 
<dd>Series description, tag (0008,103e)</dd> 
<dt><b>--None</b></dt> 
<dd>Embed no information - leave 'description' field empty. <b>[This is the default]</b></dd>
</dl> <h3>Filtering Options</h3>
<dl> 
<dt><b>--filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Filter DICOM files and include only those matching the given pattern of the form 'TagName=text', such that the value of the DICOM tag with the given name contains the given text. If multiple filter patterns are provided via repeated use of this option, only files that match ALL patterns are included.</dd> 
<dt><b>--exclude</b> <i>&lt;string&gt;</i></dt> 
<dd>Exclude all DICOM files matching the given pattern of the form 'TagName=text', such that the value of the DICOM tag with the given name contains the given text. If multiple exclusion patterns are provided, all files are excluded that match ANY of the patterns.</dd>
</dl> <h3>Sorting Options</h3>
<dl> 
<dt><b>--no-sort</b></dt> 
<dd>Do NOT sort files by file name (sorting determines image stack order when resolving spatial collisions)</dd> 
<dt><b>--sort-by-name</b></dt> 
<dd>Sort files lexicographically by file name. Use this when instance numbers are non-unique.</dd> 
<dt><b>--sort-by-instance</b></dt> 
<dd>Sort files by image instance number. Use this when file names are different lengths, etc. <b>[This is the default]</b></dd>
</dl> <h3>Stacking Options</h3>
<dl> 
<dt><b>--write-single-slices</b></dt> 
<dd>Also write output images for single-slice DICOM files that could not be assigned to any 3D stacks. By default, these are skipped.</dd> 
<dt><b>--ignore-acq-number</b></dt> 
<dd>Ignore 'AcquisitionNumber' tag for image grouping, i.e., do not separate stacks based on this tag.</dd> 
<dt><b>--no-orientation-check</b></dt> 
<dd>Disable checking of image orientations (to avoid rounding issues)</dd> 
<dt><b>--tolerance</b> <i>&lt;double&gt;</i></dt> 
<dd>Tolerance for floating-point comparisons (must be &gt;= 0; 0 = exact matches only; default: 1e-5). If one or more volumes cannot be stacked because of non-uniform slice spacing that exceeds this threshold, dcm2image will return an exit code of 3. <b>[Default: 1e-05]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
