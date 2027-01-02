---
title: "solve-field(1)"
name: "solve-field"
section: "1"
letter: "s"
url: "/docs/linux/man/1-solve-field/"
description: "solve-field – Main high-level command-line user interface."
---

<p>solve-field – Main high-level command-line user interface.</p> <h2>SYNOPSIS</h2>
<pre><code>solve-field [options] [image-file-1 image-file-2 ...] [xyls-file-1 xyls-file-2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Main high-level command-line user interface for astrometry.net</p>
<p>You can specify http:// or ftp:// URLs instead of filenames. The &quot;wget&quot; or &quot;curl&quot; program will be used to retrieve the URL.</p>
<p>The astrometry engine will take any image and return the astrometry world coordinate system (WCS), ie a standards-based description of the (usually nonlinear) transformation between image coordinates and sky coordinates with absolutely no “false positives” (but maybe some “no answers”). It will do its best, even when the input image has no or totally incorrect meta data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the help message</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be more chatty. Repeat for even more verboseness</dd> 
<dt><b>-D</b>, <b>--dir</b> <i>directory</i></dt> 
<dd>Place all output files in the specified directory</dd> 
<dt><b>-o</b>, <b>--out</b> <i>file</i></dt> 
<dd>Name the output files with this base name</dd> 
<dt><b>-b</b>, <b>--backend-config</b> <i>file</i></dt> 
<dd>Use this config file for the &quot;astrometry-engine&quot; program</dd> 
<dt><b>--config</b> <i>file</i></dt> 
<dd>Use this config file for the &quot;astrometry-engine&quot; program</dd> 
<dt><b>--batch</b></dt> 
<dd>Run astrometry-engine once, rather than once per input file</dd> 
<dt><b>-f</b>, <b>--files-on-stdin</b></dt> 
<dd>Read filenames to solve on stdin, one per line</dd> 
<dt><b>-p</b>, <b>--no-plots</b></dt> 
<dd>Don't create any plots of the results</dd> 
<dt><b>--plot-scale</b> <i>scale</i></dt> 
<dd>Scale the plots by this factor (eg, 0.25)</dd> 
<dt><b>--plot-bg</b> <i>file</i></dt> 
<dd>Set the background image to use for plots (JPEG)</dd> 
<dt><b>-G</b>, <b>--use-wget</b></dt> 
<dd>Use wget instead of curl</dd> 
<dt><b>-O</b>, <b>--overwrite</b></dt> 
<dd>Overwrite output files if they already exist</dd> 
<dt><b>-K</b>, <b>--continue</b></dt> 
<dd>Don't overwrite output files if they already exist; continue a previous run</dd> 
<dt><b>-J</b>, <b>--skip-solved</b></dt> 
<dd>Skip input files for which the 'solved' output file already exists; NOTE: this assumes single-field input files</dd> 
<dt><b>--fits-image</b></dt> 
<dd>assume the input files are FITS images</dd> 
<dt><b>-N</b>, <b>--new-fits</b> <i>file</i></dt> 
<dd>Output filename of the new FITS file containing the WCS header; &quot;none&quot; to not create this file</dd> 
<dt><b>-Z</b>, <b>--kmz</b> <i>file</i></dt> 
<dd>Create KMZ file for Google Sky. (requires wcs2kml)</dd> 
<dt><b>-i</b>, <b>--scamp</b> <i>file</i></dt> 
<dd>Create image object catalog for SCAMP</dd> 
<dt><b>-n</b>, <b>--scamp-config</b> <i>file</i></dt> 
<dd>Create SCAMP config file snippet</dd> 
<dt><b>-U</b>, <b>--index-xyls</b> <i>file</i></dt> 
<dd>Output filename for xylist containing the image coordinate of stars from the index</dd> 
<dt><b>--just-augment</b></dt> 
<dd>Just write the augmented xylist files; don't run astrometry-engine.</dd> 
<dt><b>--axy</b> <i>file</i></dt> 
<dd>Output filename for augment xy list (axy)</dd> 
<dt><b>--temp-axy</b></dt> 
<dd>Write 'augmented xy list' (axy) file to a temp file</dd> 
<dt><b>--timestamp</b></dt> 
<dd>Add timestamps to log messages</dd> 
<dt><b>-7</b>, <b>--no-delete-temp</b></dt> 
<dd>Don't delete temp files (for debugging)</dd> 
<dt><b>-L</b>, <b>--scale-low</b> <i>scale</i></dt> 
<dd>Lower bound of image scale estimate</dd> 
<dt><b>-H</b>, <b>--scale-high</b> <i>scale</i></dt> 
<dd>Upper bound of image scale estimate</dd> 
<dt><b>-u</b>, <b>--scale-units</b> <i>units</i></dt> 
<dd>In what units are the lower and upper bounds? Choices:</dd>
</dl> <dl> 
<dt>&quot;degwidth&quot;, &quot;degw&quot;, &quot;dw&quot;</dt> 
<dd>width of the image, in degrees (default)</dd> 
<dt>&quot;arcminwidth&quot;, &quot;amw&quot;, &quot;aw&quot;</dt> 
<dd>width of the image, in arcminutes</dd> 
<dt>&quot;arcsecperpix&quot;, &quot;app&quot;</dt> 
<dd>arcseconds per pixel</dd> 
<dt>&quot;focalmm&quot;</dt> 
<dd>35-mm (width-based) equivalent focal length</dd>
</dl> <dl> 
<dt><b>-8</b>, <b>--parity</b> <i>pos</i>/<i>neg</i></dt> 
<dd>Only check for matches with positive/negative parity (default: try both)</dd> 
<dt><b>-c</b>, <b>--code-tolerance</b> <i>distance</i></dt> 
<dd>Matching distance for quads (default: 0.01)</dd> 
<dt><b>-E</b>, <b>--pixel-error</b> <i>pixels</i></dt> 
<dd>For verification, size of pixel positional error (default: 1)</dd> 
<dt><b>-q</b>, <b>--quad-size-min</b> <i>fraction</i></dt> 
<dd>Minimum size of quads to try, as a fraction of the smaller image dimension, default: 0.1</dd> 
<dt><b>-Q</b>, <b>--quad-size-max</b> <i>fraction</i></dt> 
<dd>Maximum size of quads to try, as a fraction of the image hypotenuse, default 1.0</dd> 
<dt><b>--odds-to-tune-up</b> <i>odds</i></dt> 
<dd>Odds ratio at which to try tuning up a match that isn't good enough to solve (default: 1e6)</dd> 
<dt><b>--odds-to-solve</b> <i>odds</i></dt> 
<dd>Odds ratio at which to consider a field solved (default: 1e9)</dd> 
<dt><b>--odds-to-reject</b> <i>odds</i></dt> 
<dd>Odds ratio at which to reject a hypothesis (default: 1e-100)</dd> 
<dt><b>--odds-to-stop-looking</b> <i>odds</i></dt> 
<dd>Odds ratio at which to stop adding stars when evaluating a hypothesis (default: HUGE_VAL)</dd> 
<dt><b>--use-source-extractor</b></dt> 
<dd>Use Source Extractor rather than built-in image2xy to find sources</dd> 
<dt><b>--source-extractor-config</b> <i>file</i></dt> 
<dd>Use the given Source Extractor config file. Note that CATALOG_NAME and CATALOG_TYPE values will be over-ridden by command-line values. This option implies <b>--use-source-extractor</b>.</dd> 
<dt><b>--source-extractor-path</b> <i>file</i></dt> 
<dd>Use the given path to the Source Extractor executable. Default: just 'source-extractor', assumed to be in your PATH. Note that you can give command line args here too (but put them in quotes), eg:</dd>
<dd><b>--source-extractor-path</b> 'source-extractor -DETECT_TYPE CCD'.</dd> 
 
<dd>This option implies <b>--use-source-extractor</b>.</dd></dl>
<dl> 
<dt><b>-3</b> <i>RA</i>, <b>--ra</b> <i>RA</i></dt> 
<dd>RA of field center for search, format: degrees or hh:mm:ss</dd> 
<dt><b>-4</b> <i>DEC</i>, <b>--dec</b> <i>DEC</i></dt> 
<dd>DEC of field center for search, format: degrees or hh:mm:ss</dd> 
<dt><b>-5</b> <i>degrees</i>, <b>--radius</b> <i>degrees</i></dt> 
<dd>Only search in indexes within 'radius' of the field center given by <b>--ra</b> and <b>--dec</b></dd> 
<dt><b>-d</b>, <b>--depth</b> <i>number</i> or <i>range</i></dt> 
<dd>Number of field objects to look at, or range of numbers; 1 is the brightest star, so &quot;-d 10&quot; or &quot;-d 1-10&quot; mean look at the top ten brightest stars only.</dd> 
<dt><b>--objs</b> <i>int</i></dt> 
<dd>Cut the source list to have this many items (after sorting, if applicable).</dd> 
<dt><b>-l</b>, <b>--cpulimit</b> <i>seconds</i></dt> 
<dd>Give up solving after the specified number of seconds of CPU time</dd> 
<dt><b>-r</b>, <b>--resort</b></dt> 
<dd>Sort the star brightnesses by background-subtracted flux; the default is to sort using acompromise between background-subtracted and non-background-subtracted flux</dd> 
<dt><b>-6</b>, <b>--extension</b> <i>int</i></dt> 
<dd>FITS extension to read image from.</dd> 
<dt><b>--invert</b></dt> 
<dd>Invert the image (for black-on-white images)</dd> 
<dt><b>-z</b>, <b>--downsample</b> <i>int</i></dt> 
<dd>Downsample the image by factor <i>int</i> before running source extraction</dd> 
<dt><b>--no-background-subtraction</b></dt> 
<dd>Don't try to estimate a smoothly-varying sky background during source extraction.</dd> 
<dt><b>--sigma</b> <i>float</i></dt> 
<dd>Set the noise level in the image</dd> 
<dt><b>-9</b>, <b>--no-remove-lines</b></dt> 
<dd>Don't remove horizontal and vertical overdensities of sources.</dd> 
<dt><b>--uniformize</b> <i>int</i></dt> 
<dd>Select sources uniformly using roughly this many boxes (0=disable; default 10)</dd> 
<dt><b>--no-verify-uniformize</b></dt> 
<dd>Don't uniformize the field stars during verification</dd> 
<dt><b>--no-verify-dedup</b></dt> 
<dd>Don't deduplicate the field stars during verification</dd> 
<dt><b>-0</b>, <b>--no-fix-sdss</b></dt> 
<dd>Don't try to fix SDSS idR files.</dd> 
<dt><b>-C</b>, <b>--cancel</b> <i>file</i></dt> 
<dd>Filename whose creation signals the process to stop</dd> 
<dt><b>-S</b>, <b>--solved</b> <i>file</i></dt> 
<dd>Output file to mark that the solver succeeded</dd> 
<dt><b>-I</b>, <b>--solved-in</b> <i>file</i></dt> 
<dd>Input filename for solved file</dd> 
<dt><b>-M</b>, <b>--match</b> <i>file</i></dt> 
<dd>Output filename for match file</dd> 
<dt><b>-R</b>, <b>--rdls</b> <i>file</i></dt> 
<dd>Output filename for RDLS file</dd> 
<dt><b>--sort-rdls</b> <i>column</i></dt> 
<dd>Sort the RDLS file by this column; default is ascending; use &quot;-column&quot; to sort &quot;column&quot; in descending order instead.</dd> 
<dt><b>--tag</b> <i>column</i></dt> 
<dd>Grab tag-along column from index into RDLS file</dd> 
<dt><b>--tag-all</b></dt> 
<dd>Grab all tag-along columns from index into RDLS file</dd> 
<dt><b>-j</b>, <b>--scamp-ref</b> <i>file</i></dt> 
<dd>Output filename for SCAMP reference catalog</dd> 
<dt><b>-B</b>, <b>--corr</b> <i>file</i></dt> 
<dd>Output filename for correspondences</dd> 
<dt><b>-W</b>, <b>--wcs</b> <i>file</i></dt> 
<dd>Output filename for WCS file</dd> 
<dt><b>-P</b>, <b>--pnm</b> <i>file</i></dt> 
<dd>Save the PNM file as <i>file</i></dd> 
<dt><b>-k</b>, <b>--keep-xylist</b> <i>file</i></dt> 
<dd>Save the (unaugmented) xylist to <i>file</i></dd> 
<dt><b>-A</b>, <b>--dont-augment</b></dt> 
<dd>Quit after writing the unaugmented xylist</dd> 
<dt><b>-V</b>, <b>--verify</b> <i>file</i></dt> 
<dd>Try to verify an existing WCS file</dd> 
<dt><b>--verify-ext</b> <i>extension</i></dt> 
<dd>HDU from which to read WCS to verify; set this BEFORE <b>--verify</b></dd> 
<dt><b>-y</b>, <b>--no-verify</b></dt> 
<dd>Ignore existing WCS headers in FITS input images</dd> 
<dt><b>-g</b>, <b>--guess-scale</b></dt> 
<dd>Try to guess the image scale from the FITS headers</dd> 
<dt><b>--crpix-center</b></dt> 
<dd>Set the WCS reference point to the image center</dd> 
<dt><b>--crpix-x</b> <i>pix</i></dt> 
<dd>Set the WCS reference point to the given position</dd> 
<dt><b>--crpix-y</b> <i>pix</i></dt> 
<dd>Set the WCS reference point to the given position</dd> 
<dt><b>-T</b>, <b>--no-tweak</b></dt> 
<dd>Don't fine-tune WCS by computing a SIP polynomial</dd> 
<dt><b>-t</b>, <b>--tweak-order</b> <i>int</i></dt> 
<dd>Polynomial order of SIP WCS corrections</dd> 
<dt><b>-m</b>, <b>--temp-dir</b> <i>dir</i></dt> 
<dd>Where to put temp files, default <i>/tmp</i></dd>
</dl> <h3>The following options are valid for xylist inputs only:</h3>
<dl> 
<dt><b>-F</b>, <b>--fields</b> <i>number or range</i></dt> 
<dd>The FITS extension(s) to solve, inclusive</dd> 
<dt><b>-w</b>, <b>--width</b> <i>pixels</i></dt> 
<dd>Specify the field width</dd> 
<dt><b>-e</b>, <b>--height</b> <i>pixels</i></dt> 
<dd>Specify the field height</dd> 
<dt><b>-X</b>, <b>--x-column</b> <i>column-name</i></dt> 
<dd>The FITS column containing the X coordinate of the sources</dd> 
<dt><b>-Y</b>, <b>--y-column</b> <i>column-name</i></dt> 
<dd>The FITS column containing the Y coordinate of the sources</dd> 
<dt><b>-s</b>, <b>--sort-column</b> <i>column-name</i></dt> 
<dd>The FITS column that should be used to sort the sources</dd> 
<dt><b>-a</b>, <b>--sort-ascending</b></dt> 
<dd>Sort in ascending order (smallest first); default is descending order</dd>
</dl>
<p>Note that most output files can be disabled by setting the filename to &quot;none&quot;. (If you have a sick sense of humour and you really want to name your output file &quot;none&quot;, you can use &quot;./none&quot; instead.)</p> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
