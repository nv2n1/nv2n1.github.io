---

title: "scanadf(1)"
name: "scanadf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scanadf/"
description: "scanadf – acquire multiple images from a scanner equipped with an ADF"
---

<p>scanadf – acquire multiple images from a scanner equipped with an ADF</p> <h2>SYNOPSIS</h2>
<pre><code>scanadf [-d|--device-name dev] [-h|--help] [-L|--list-devices] [-v|--verbose] [-V|--version] [-o|--output-file name] [-N|--no-overwrite] [-S|--scan-script name] [--script-wait] [-s|--start-count num] [-e|--end-count num] [-r|--raw] [device-specific-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>scanadf</b> is a command-line interface to control image acquisition devices which are capable of returning a series of images (e.g. a scanner with an automatic document feeder (ADF)). The device is controlled via command-line options. After command-line processing, <b>scanadf</b> normally proceeds to acquire a series of images until the device returns the <b>SANE_STATUS_NO_DOCS</b> status code.</p>
<p>The images are written to output files, specified by the <b>--output-file</b> option. These files are typically written in one of the PNM (portable aNyMaP) formats (PBM for black-and-white images, PGM for grayscale images, and PPM for color images). Several optional frame formats (SANE_FRAME_JPEG, SANE_FRAME_G31D, SANE_FRAME_G32D, SANE_FRAME_G42D, and SANE_FRAME_TEXT) are supported. In each case, the data is written out to the output file as-is without a header. Unrecognized frame formats are handled in the same way, although a warning message is printed in verbose mode.</p>
<p>Typically, the optional frame formats are used in conjunction with a scan script (specified by the <b>--scanscript</b> option) which is invoked for each acquired image. The script is provided with a series of environment variables which describe the parameters and format of the image file.</p>
<p><b>scanadf</b> accesses image acquisition devices through the SANE (Scanner Access Now Easy) interface and can thus support any device for which there exists a SANE backend (try &quot;apropos sane-&quot; to get a list of available backends).</p> <h2>OPTIONS</h2>
<p>The <b>-d</b> or <b>--device-name</b> options must be followed by a SANE device-name. A (partial) list of available devices can be obtained with the <b>--list-devices</b> option (see below). If no device-name is specified explicitly, <b>scanadf</b> will attempt to open the first available device.</p>
<p>The <b>-h</b> or <b>--help</b> options request help information. The information is printed on standard output and in this case, no attempt will be made to acquire an image.</p>
<p>The <b>-L</b> or <b>--list-devices</b> option requests a (partial) list of devices that are available. The list is not complete since some devices may be available, but are not listed in any of the configuration files (which are typically stored in directory @CONFIGDIR@). This is particularly the case when accessing scanners through the network. If a device is not listed in a configuration file, the only way to access it is by its full device name. You may need to consult your system administrator to find out the names of such devices.</p>
<p>The <b>-v</b> or <b>--verbose</b> options increase the verbosity of the operation of <b>scanadf.</b> The option may be specified repeatedly, each time increasing the verbosity level.</p>
<p>The <b>-V</b> or <b>--version</b> option requests that <b>scanadf</b> print the program and package name, as well as the version number of the SANE distribution that it came with.</p>

<p>The <b>-o</b> or <b>--output-file</b> option specifies a format string used to generate the name of file to write the image data to. You can use %d replacement in the output file name; this will be replaced with the current page number. The default format string is image-%04d.</p>

<p>The <b>-N</b> or <b>--no-overwrite</b> option prevents <b>scanadf</b> from overwriting existing image files.</p>

<p>The <b>-S</b> or <b>--scan-script</b> option specifies the name of script to run after each scanned image is acquired. The script receives the name of the image output file as its first and only command line argument. Additionally the scan script can reference the following environment variables to get information about the parameters of the image.</p>

<p><b>SCAN_RES</b> - the image resolution (in DPI)
<br/>
<b>SCAN_WIDTH</b> - the image width (in pixels)
<br/>
<b>SCAN_HEIGHT</b> - the image height (in pixels)
<br/>
<b>SCAN_DEPTH</b> - the image bit-depth (in bits)
<br/>
<b>SCAN_FORMAT</b> - a string representing the image format (e.g. gray, g42d, text, etc)
<br/>
<b>SCAN_FORMAT_ID</b> - the numeric image format identifier
</p>

<p>If the <b>--script-wait</b> option is given, scanadf will wait until all scan-scripts have been finished before exiting. That will be useful if scanadf is used in conjunction with tools to modify the scanned images.</p>

<p>The <b>-s</b> or <b>--start-count</b> option specifies the page number of first scanned image.</p>

<p>The <b>-e</b> or <b>--end-count</b> option specifies the last page number to scan. Using this option, you can request a specific number of pages to be scanned, rather than scanning until there are no more images available.</p>

<p>The <b>-r</b> or <b>--raw</b> option specifies that the raw image data be written to the output file as-is without interpretation. This disables the writing of the PNM header for basic frame types. This feature is usually used in conjunction with the <b>--scan-script</b> option where the scan script uses the environment variables to understand the format and parameters of the image and converts the file to a more useful format. NOTE: With support for the optional frame types and the default handling of unrecognized frametypes, this option becomes less and less useful.</p>
<p>As you might imagine, much of the power of <b>scanadf</b> comes from the fact that it can control any SANE backend. Thus, the exact set of command-line options depends on the capabilities of the selected device. To see the options for a device named <i>dev</i>, invoke <b>scanadf</b> via a command-line of the form:</p>

<p>scanadf --help --device <i>dev</i></p>
<p>The documentation for the device-specific options printed by <b>--help</b> is explained in the manual page for <b>scanimage.</b></p>
 <h2>FILES</h2>
<dl> 
<dt><i>@CONFIGDIR@</i></dt> 
<dd>This directory holds various configuration files. For details, please refer to the manual pages listed below.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-scanimage/">scanimage</a>(1), xscanimage(1), <a href="/docs/linux/man/7-sane/">sane</a>(7)</p>
 <h2>AUTHOR</h2>
<p>scanadf is an adaptation by Tom Martone of scanimage by David Mosberger, Andreas Beck, and Gordon Matzigkeit following closely the features of bnhscan by Sean Reifschneider of tummy.com, ltd.</p>
 <h2>BUGS</h2>
<p>Please send reports to <i>sane-devel@lists.alioth.debian.org</i>.</p>
<p>This program relies on the backend to return the <b>SANE_STATUS_NO_DOCS</b> status code when the automatic document feeder is out of paper. Use of this program with backends that do not support ADFs (e.g. flatbed scanners) will likely result in repeated scans of the same document. In this case, it is essential to use the start-count and end-count to control the number of images acquired.</p>

<p>Only a subset of the SANE backends support feeders and return SANE_STATUS_NO_DOCS appropriately. Backends which are known to work at this time are:</p>

<p><br/>
<b>sane-bh</b> - Bell+Howell Copiscan II series scanners.
<br/>
<b>sane-hp</b> - Hewlett Packard scanners. A patch to the sane-hp backend is necessary. The --scantype=ADF option must be specified (earlier versions of the backend used the --scan-from-adf option, instead).
<br/>
<b>sane-umax</b> - UMAX scanners. Support exists in build 12 and later. The --source=&quot;Automatic Document Feeder&quot; option must be specified.
</p>
