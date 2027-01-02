---
title: "TIFFToDicom(1)"
name: "tifftodicom"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tifftodicom/"
description: "TIFFToDicom – Read a TIFF image input format file and create an image of a specified or appropriate SOP Class."
---

<p>TIFFToDicom – Read a TIFF image input format file and create an image of a specified or appropriate SOP Class.</p> <h2>SYNOPSIS</h2>
<pre><code>TIFFToDicom jsonfile inputFile outputFilePrefix [modality [SOPClass [TransferSyntax]]] [ADDTIFF|DONOTADDTIFF] [USEBIGTIFF|DONOTUSEBIGTIFF] [ALWAYSWSI|NOTALWAYSWSI] [ADDPYRAMID|DONOTADDPYRAMID] [MERGESTRIPS|SPLITSTRIPS] [ADDDCMSUFFIX|DONOTADDDCMSUFFIX] [INCLUDEFILENAME|DONOTINCLUDEFILENAME] [CHANNELFILE channelfile] [SPACINGMM spacingmm] [SPACINGROWCOLMM spacingrowmm(y) spacingcolmm(x)] [THICKNESSMM thickness]</code></pre><h2>DESCRIPTION</h2>
<p>Error: Incorrect number of arguments or bad arguments</p> <h2>OPTIONS</h2><p> jsonfile - JSON file describing the functional groups and attributes and values to be added or replaced <br/> inputFileName - <br/> outputFilePrefix - <br/> outputFileSuffix - <br/> modality - may be null <br/> sopClass - may be null <br/> transferSyntax - may be null, used if multiframe, ignored if single frame (which is always written uncompressed) <br/> addTIFF - whether or not to add a TIFF IFD in the DICOM preamble to make a dual=personality DICOM-TIFF file sharing the same pixel data <br/> useBigTIFF - whether or not to create a BigTIFF rather than Classic TIFF file <br/> alwaysWSI - whether or not to add WSI-related information even if not WSI SOP Class, e.g., for float converted to parametric map <br/> addPyramid - whether or not to add multi-resolution pyramid (downsampled) layers to the TIFF IFD and a corresponding DICOM private data element in the same file <br/> mergeStrips - whether or not to merge an image with more than one strip into a single DICOM image, or to create a separate image or frame for each strip <br/> channelFile - may be null <br/> includeFileName - whether or not to record the original filename in the DICOM output <br/> spacingrowmm - PixelSpacing 1st value - spacing between adjacent rows (i.e. &quot;y&quot; spacing) (in mm) to use to override base layer spacing in case it is incorrect or not present (may be 0 if not supplied) <br/> spacingcolmm - PixelSpacing 2nd value - spacing between adjacent columns (i.e. &quot;x&quot; spacing) (in mm) to use to override base layer spacing in case it is incorrect or not present (may be 0 if not supplied) <br/> thicknessmm - SliceThickness and ImagedVolumeDepth value (in mm) to use (may be 0 if not supplied)</p> <h2>EXAMPLES</h2>
<p>$ TIFFToDicom /etc/pixelmed/TIFFToDicom.WSI.json CMU-1.svs my_wsi SM 1.2.840.10008.5.1.4.1.1.77.1.6</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p>OrthancWSIDicomizer</p>
