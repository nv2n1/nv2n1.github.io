---
title: "sane-bh(5)"
name: "sane-bh"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-bh/"
description: "sane-bh – SANE backend for Bell+Howell Copiscan II series document scanners"
---

<p>sane-bh – SANE backend for Bell+Howell Copiscan II series document scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-bh</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to Bell+Howell Copiscan II series document scanners. The Copiscan II 6338 has been the primary scanner model used during development and testing, but since the programming interface for the entire series is consistent the backend should work for the following scanner models:</p>

<p>COPISCAN II 6338 Duplex Scanner with ACE
<br/>
COPISCAN II 2135 Simplex Scanner
<br/>
COPISCAN II 2137(A) Simplex Scanner (with ACE)
<br/>
COPISCAN II 2138A Simplex Scanner with ACE
<br/>
COPISCAN II 3238 Simplex Scanner
<br/>
COPISCAN II 3338(A) Simplex Scanner (with ACE)
</p>
<p>If you have a Bell+Howell scanner and are able to test it with this backend, please contact <i>sane-devel@alioth-lists.debian.net</i> with the model number and testing results. Have a look at <i>http://www.sane-project.org/mailing-lists.html</i> concerning subscription to sane-devel. Additionally, the author is curious as to the likelihood of using this backend with the newer 4000 and 8000 series scanners. If you have such a beast, please let me know.</p>
<p>The Bell+Howell Copiscan II series document scanners are high volume, high throughput scanners designed for document scanning applications. As such, they are lineart/grayscale scanners supporting a fixed number of fairly low resolutions (e.g. 200/240/300dpi). However, they do have a number of interesting and useful features suited to needs of document imaging applications. This backend attempts to support as many of these features as possible.</p>
<p>The main technical reference used in writing this backend is the <b>Bell and Howell Copiscan II Remote SCSI Controller (RSC) OEM</b> <b>Technical Manual Version 1.5.</b> The Linux SCSI programming HOWTO, the SANE API documentation, and SANE source code were also extremely valuable resources.</p>

<p>The latest backend release, additional information and helpful hints are available from the backend homepage: <br/>
</p>
<p><i>http://www.martoneconsulting.com/sane-bh.html</i></p> <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>special</i></p>
<p>Where <i>special</i> is the path-name for the special device that corresponds to a SCSI scanner. For SCSI scanners, the special device name must be a generic SCSI device or a symlink to such a device. Under Linux, such a device name takes a format such as <i>/dev/sga</i> or <i>/dev/sg0</i>, for example. See <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5) for details.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>Scan Mode Options:</b></dt> 
 
<dt><b>--preview[=(yes|no)] [no]</b></dt> 
<dd>Request a preview-quality scan. When preview is set to yes image compression is disabled and the image is delivered in a <b>SANE_FRAME_GRAY</b> frame.</dd> 
<dt><b>--mode lineart|halftone [lineart]</b></dt> 
<dd>Selects the scan mode (e.g., lineart, monochrome, or color).</dd> 
<dt><b>--resolution 200|240|300dpi [200]</b></dt> 
<dd>Sets the resolution of the scanned image. Each scanner model supports a list of standard resolutions; only these resolutions can be used.</dd> 
<dt><b>--compression none|g31d|g32d|g42d [none]</b></dt> 
<dd>Sets the compression mode of the scanner. Determines the type of data returned from the scanner. Values are:  </dd>
</dl>
<p><br/>
<b>none</b> - uncompressed data - delivered in a SANE_FRAME_GRAY frame
<br/>
<b>g31d</b> - CCITT G3 1 dimension (MH) - delivered in a SANE_FRAME_G31D frame
<br/>
<b>g32d</b> - CCITT G3 2 dimensions (MR, K=4) - delivered in a SANE_FRAME_G32D frame
<br/>
<b>g42d</b> - CCITT G4 (MMR) - delivered in a SANE_FRAME_G42D frame</p><p><b>NOTE</b>: The use of g31d, g32d, and g42d compression values causes the backend to generate optional frame formats which may not be supported by all SANE frontends.</p> 
<dl> 
<dt><b>Geometry Options:</b></dt> 
 
<dt><b>--autoborder[=(yes|no)] [yes]</b></dt> 
<dd>Enable/Disable automatic image border detection. When enabled, the RSC unit automatically detects the image area and sets the window geometry to match.</dd> 
<dt><b>--paper-size Custom|Letter|Legal|A3|A4|A5|A6|B4|B5 [Custom]</b></dt> 
<dd>Specify the scan window geometry by specifying the paper size of the documents to be scanned.</dd> 
<dt><b>--tl-x 0..297.18mm [0]</b></dt> 
<dd>Top-left x position of scan area.</dd> 
<dt><b>--tl-y 0..431.8mm [0]</b></dt> 
<dd>Top-left y position of scan area.</dd> 
<dt><b>--br-x 0..297.18mm [297.18]</b></dt> 
<dd>Bottom-right x position of scan area.</dd> 
<dt><b>--br-y 0..431.8mm [431.8]</b></dt> 
<dd>Bottom-right y position of scan area.</dd> 
<dt><b>Feeder Options:</b></dt> 
 
<dt><b>--source Automatic Document Feeder|Manual Feed Tray [Automatic Document Feeder]</b></dt> 
<dd>Selects the scan source (such as a document feeder). This option is provided to allow multiple image scans with <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1); it has no other purpose.</dd> 
<dt><b>--batch[=(yes|no)] [no]</b></dt> 
<dd>Enable/disable batch mode scanning. Batch mode allows scanning at maximum throughput by buffering within the RSC unit. This option is recommended when performing multiple pages scans until the feeder is emptied.</dd> 
<dt><b>--duplex[=(yes|no)] [no]</b></dt> 
<dd>Enable duplex (dual-sided) scanning. The scanner takes an image of each side of the document during a single pass through the scanner. The front page is delivered followed by the back page. Most options, such as compression, affect both the front and back pages.</dd> 
<dt><b>--timeout-adf 0..255 [0]</b></dt> 
<dd>Sets the timeout in seconds for the automatic document feeder (ADF). The value 0 specifies the hardware default value which varies based on the scanner model.</dd> 
<dt><b>--timeout-manual 0..255 [0]</b></dt> 
<dd>Sets the timeout in seconds for semi-automatic feeder. The value 0 specifies the hardware default value which varies based on the scanner model.</dd> 
<dt><b>--check-adf[=(yes|no)] [no]</b></dt> 
<dd>Check ADF status prior to starting scan using the OBJECT POSITION command. Note that this feature requires RSC firmware level 1.5 or higher and dip switch 4 must be in the on position. NOTE: This option has not been tested extensively and may produce undesirable results.</dd> 
<dt><b>Enhancement:</b></dt> 
 
<dt><b>--control-panel[=(yes|no)] [yes]</b></dt> 
<dd>Enables the scanner's control panel for selecting image enhancement parameters. When the option is set to no the following options are used to control image enhancement. See the Bell+Howell scanner users' guide for complete information on ACE functionality.</dd> 
<dt><b>--ace-function -4..4 [3]</b></dt> 
<dd>Specify the Automatic Contrast Enhancement (ACE) Function.</dd> 
<dt><b>--ace-sensitivity 0..9 [5]</b></dt> 
<dd>Specify the Automatic Contrast Enhancement (ACE) Sensitivity.</dd> 
<dt><b>--brightness 0..255 [0]</b></dt> 
<dd>Controls the brightness of the acquired image. Ignored for ACE capable scanners.</dd> 
<dt><b>--threshold 0..255 [0]</b></dt> 
<dd>Select minimum-brightness to get a white point. Ignored for ACE capable scanners.</dd> 
<dt><b>--contrast 0..255 [inactive]</b></dt> 
<dd>Controls the contrast of the acquired image. This option is not currently used by the scanner (and perhaps never will be).</dd> 
<dt><b>--negative[=(yes|no)] [no]</b></dt> 
<dd>Swap black and white, yielding a reverse-video image.</dd> 
<dt><b>Icon:</b></dt> 
 
<dt><b>--icon-width 0..3600pel (in steps of 8) [0]</b></dt> 
<dd>Width of icon (thumbnail) image in pixels.</dd> 
<dt><b>--icon-length 0..3600pel (in steps of 8) [0]</b></dt> 
<dd>Length of icon (thumbnail) image in pixels.</dd> 
<dt><b>Barcode Options:</b></dt> 
 
<dt><b>--barcode-search-bar &lt;see list&gt; [none]</b></dt> 
<dd>Specifies the barcode type to search for. If this option is not specified, or specified with a value of none, then the barcode decoding feature is completely disabled. The valid barcode type are:  </dd>
</dl>
<p><br/>
<b>none</b>
<br/>
<b>ean-8</b>
<br/>
<b>ean-13</b>
<br/>
<b>reserved-ean-add</b>
<br/>
<b>code39</b>
<br/>
<b>code2-5-interleaved</b>
<br/>
<b>code2-5-3lines-matrix</b>
<br/>
<b>code2-5-3lines-datalogic</b>
<br/>
<b>code2-5-5lines-industrial</b>
<br/>
<b>patchcode</b>
<br/>
<b>codabar</b>
<br/>
<b>codabar-with-start-stop</b>
<br/>
<b>code39ascii</b>
<br/>
<b>code128</b>
<br/>
<b>code2-5-5lines-iata</b>
</p>
<dl> 
<dt><b>--barcode-search-count 1..7 [3]</b></dt> 
<dd>Number of times that the RSC performs the decoding algorithm. Specify the smallest number possible to increase performance. If you are having trouble recognizing barcodes, it is suggested that you increase this option to its maximum value (7).</dd> 
<dt><b>--barcode-search-mode &lt;see list&gt; [horiz-vert]</b></dt> 
<dd>Chooses the orientation of barcodes to be searched. The valid orientations are:  </dd>
</dl>
<p><br/>
<b>horiz-vert</b>
<br/>
<b>horizontal</b>
<br/>
<b>vertical</b>
<br/>
<b>vert-horiz</b></p>
<dl> 
<dt><b>--barcode-hmin 0..1660mm [5]</b></dt> 
<dd>Sets the barcode minimum height in millimeters (larger values increase recognition speed). Of course the actual barcodes in the document must be of sufficient size.</dd> 
<dt><b>--barcode-search-timeout 20..65535us [10000]</b></dt> 
<dd>Sets the timeout for barcode searching in milliseconds. When the timeout expires, the decoder will stop trying to decode barcodes.</dd> 
<dt><b>--section &lt;string&gt; []</b></dt> 
<dd>Specifies a series of image sections. A section can be used to gather a subset image or to provide a small area for barcode decoding. Each section is specified in the following format (units are in millimeters):</dd>
</dl>
<p><b>&lt;width&gt;x&lt;height&gt;+&lt;top-left-x&gt;+&lt;top-left-y&gt;[:functioncode...]</b></p>
<p>Multiple sections can be specified by separating them with commas.</p>
<p>For example <b>76.2x25.4+50.8+0:frontbar</b> identifies an area 3 inches wide and 1 inch high with a top left corner at the top of the page two inches from the left hand edge of the page. This section will be used for barcode decoding on the front page only.</p>
<p>For example <b>50.8x25.4+25.4+0:frontbar:front:g42d</b> identifies an area 2 inches wide and 1 inch high with a top left corner at the top of the page one inch from the left hand edge of the page. This section will be used for barcode decoding on the front page as well as generating an image compressed in g42d format.</p>
<p>Ordinarily barcodes are searched in the entire image. However, when you specify sections all barcode searching is done within the specific sections identified. This can significantly speed up the decoding process.</p>
<p>The following function codes are available:</p>

<p><br/>
<b>front</b> - generate an image for the front page section
<br/>
<b>back</b> - generate an image for the back page section
<br/>
<b>frontbar</b> - perform barcode search in front page section
<br/>
<b>backbar</b> - perform barcode search in back page section
<br/>
<b>frontpatch</b> - perform patchcode search in front page section
<br/>
<b>backpatch</b> - perform patchcode search in back page section
<br/>
<b>none</b> - use no image compression
<br/>
<b>g31d</b> - use Group 3 1 dimension image compression
<br/>
<b>g32d</b> - use Group 3 2 dimensions image compression
<br/>
<b>g42d</b> - use Group 4 2 dimensions image compression
</p>
<p>If you omit a compression functioncode, the full page compression setting is used. If you specify multiple compression functioncodes, only the last one is used.</p>

<dl> 
<dt><b>--barcode-relmax 0..255 [0]</b></dt> 
<dd>Specifies the maximum relation from the widest to the smallest bar.</dd> 
<dt><b>--barcode-barmin 0..255 [0]</b></dt> 
<dd>Specifies the minimum number of bars in Bar/Patch code.</dd> 
<dt><b>--barcode-barmax 0..255 [0]</b></dt> 
<dd>Specifies the maximum number of bars in a Bar/Patch code.</dd> 
<dt><b>--barcode-contrast 0..6 [3]</b></dt> 
<dd>Specifies the image contrast used in decoding. Use higher values when there are more white pixels in the code.</dd> 
<dt><b>--barcode-patchmode 0..1 [0]</b></dt> 
<dd>Controls Patch Code detection.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The contents of the <i>bh.conf</i> file is a list of device names that correspond to Bell+Howell scanners. See <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5) on details of what constitutes a valid device name. Additionally, options can be specified; these lines begin with the word &quot;option&quot;. Each option is described in detail below. Empty lines and lines starting with a hash mark (#) are ignored.</p>
 <h2>OPTIONS</h2>
<p>The following options can be specified in the <i>bh.conf</i> file:</p>
<dl> 
<dt><b>disable-optional-frames</b></dt> 
<dd>This option prevents the backend from sending any optional frames. This option may be useful when dealing with frontends which do not support these optional frames. When this option is in effect, the data is sent in a <b>SANE_FRAME_GRAY</b> frame. The optional frames sent by this backend are: <b>SANE_FRAME_G31D</b>, <b>SANE_FRAME_G32D</b>, <b>SANE_FRAME_G42D</b> and <b>SANE_FRAME_TEXT</b>. These frames are generated based on the compression and barcode options. These frames are never sent in preview mode.</dd> 
<dt><b>fake-inquiry</b></dt> 
<dd>This option is used for debugging purposes and its use is not encouraged. Essentially, it allows the backend to initialize in the absence of a scanner. This is useful for development and not much else. This option must be specified earlier in the configuration file than the devices which are to be &quot;faked&quot;.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/bh.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-bh.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-bh.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_BH</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 255 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl> <h2>SUPPORTED FEATURES</h2>
<dl> 
<dt><b>ADF support</b></dt> 
<dd>With document scanners, automatic document feeder (ADF) support is a key feature. The backend supports the ADF by default and returns <b>SANE_STATUS_NO_DOCS</b> when the out-of-paper condition is detected. The SANE frontend <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1) is a command line frontend that supports multi-page scans. It has been used successfully with this backend. The SANE frontend <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1) is an improved GUI frontend by Oliver Rauch. Support for multi-page scans is included in xsane version 0.35 and above.  </dd> 
<dt><b>Duplex scanning</b></dt> 
<dd>Some models, such as the COPISCAN II 6338, support duplex scanning. That is, they scan both sides of the document during a single pass through the scanner (the scanner has two cameras). This backend supports duplex scanning (with the <b>--duplex</b> option). The front and back page images are delivered consecutively as if they were separately scanned pages.  </dd> 
<dt><b>Hardware compression</b></dt> 
<dd>The scanner is capable of compressing the data into several industry standard formats (CCITT G3, CCITT G3-2D, CCITT G4). This results in increased performance as less data is passed from the scanner to the host over the SCSI bus. The backend supports these compression formats via the <b>--g31d, --g32d, --g42d</b> options, respectively. Many SANE frontends are not equipped to deal with these formats, however. The SANE frontend <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1) supports these optional frame formats. The compressed image data is written directly to a file and can then be processed by a scan-script using the <b>--scan-script</b> option. Examples of this are given on the <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1) homepage.  </dd> 
<dt><b>Automatic Border Detection</b></dt> 
<dd>The scanner can automatically detect the paper size and adjust the scanning window geometry appropriately. The backend supports this useful feature with the <b>--autoborder</b> option. It is enabled by default.  </dd> 
<dt><b>Batch Mode Scanning</b></dt> 
<dd>The batch scan mode allows for maximum throughput. The Set Window parameters must remain constant during the entire batch.  </dd> 
<dt><b>Icon Generation</b></dt> 
<dd>The Icon function generates a thumbnail of the full page image, that can be transferred as if it were a separate page. This allows the host to quickly display a thumbnail representation during the scanning operation. Perhaps this would be a great way of implementing a preview scan, but since a normal scan is so quick, it might not be worth the trouble.  </dd> 
<dt><b>Multiple Sections</b></dt> 
<dd>Multiple sections (scanning sub-windows) can be defined for the front and back pages. Each section can have different characteristics (e.g. geometry, compression). The sections are returned as if they were separately scanned images. Additionally sections can be used to greatly enhance the accuracy and efficiency of the barcode/patchcode decoding process by limiting the search area to a small subset of the page. Most Copiscan II series scanners support up to 8 user-defined sections.  </dd> 
<dt><b>Support Barcode/Patchcode Decoding</b></dt> 
<dd>The RSC unit can recognize Bar and Patch Codes of various types embedded in the scanned image. The codes are decoded and the data is returned to the frontend as a text frame. The text is encoded in xml and contains a great deal of information about the decoded data such as the location where it was found, its orientation, and the time it took to find. Further information on the content of this text frame as well as some barcode decoding examples can be found on the backend homepage.  </dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt><b>Decoding a single barcode type per scan</b></dt> 
<dd>The RSC unit can search for up to six different barcode types at a time. While the code generally supports this as well, the <b>--barcode-search-bar</b> option only allows the user to specify a single barcode type. Perhaps another option which allows a comma separated list of barcode type codes could be added to address this.</dd> 
<dt><b>Scanning a fixed number of pages in batch mode</b></dt> 
<dd>The separation of front and back end functionality in SANE presents a problem in supporting the 'cancel batch' functionality in the scanner. In batch mode, the scanner is always a page ahead of the host. The host, knowing ahead of time which page will be the last, can cancel batch mode prior to initiating the last scan command. Currently, there is no mechanism available for the frontend to pass this knowledge to the backend. If batch mode is enabled and the <b>--end-count</b> terminates a <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1) session, an extra page will be pulled through the scanner, but is neither read nor delivered to the frontend. The issue can be avoided by specifying <b>--batch=no</b> when scanning a fixed number of pages.</dd> 
<dt><b>Revision 1.2 Patch detector</b></dt> 
<dd>There is an enhanced patchcode detection algorithm available in the RSC with revision 1.2 or higher that is faster and more reliable than the standard Bar/Patch code decoder. This is not currently supported.  </dd>
</dl> <h2>BUGS</h2>
<p>Detailed bug reports are welcome -- and expected ;)</p>
<p>If you have found something that you think is a bug, please attempt to recreate it with the <b>SANE_DEBUG_BH</b> environment variable set to 255, and send a report detailing the conditions surrounding the bug to <i>sane-devel@alioth-lists.debian.net</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>The <b>sane-bh backend</b> was written by Tom Martone, based on the <b><a href="/docs/linux/man/5-sane-ricoh/">sane-ricoh</a></b>(5) backend by Feico W. Dillema and the bnhscan program by Sean Reifschneider of tummy.com ltd. Some 8000 enhancements added by Mark Temple.</p>
