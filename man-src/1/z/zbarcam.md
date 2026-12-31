---

title: "zbarcam(1)"
name: "zbarcam"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zbarcam/"
description: "zbarcam – scan and decode bar codes from a video device"
---

<p>zbarcam – scan and decode bar codes from a video device</p> <h2>SYNOPSIS</h2>
<p>zbarcam [-qv] [--quiet] [--nodisplay] [--xml] [--verbose[=n]] [--prescale=WxH] [-S[symbology.]config[=value]] [--set [symbology.]config[=value]] [device]</p><p>zbarcam {-h | --help | --version}</p><h2>DESCRIPTION</h2>
<p><b>zbarcam</b> scans a video4linux video source (eg, a webcam) for bar codes and prints any decoded data to the standard output. The video stream is also displayed to the screen.</p>
<p><i>device</i> is the path to the video4linux (version 1 or 2) character device special file (major number 81 and minor number 0 thru 63). It defaults to /dev/video0</p>
<p>The underlying library currently supports EAN-13 (including UPC and ISBN subsets), EAN-8, DataBar, DataBar Expanded, Code 128, Code 93, Code 39, Codabar, Interleaved 2 of 5 and QR Code symbologies. The specific type of each detected symbol is printed with the decoded data.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Single letter options may be bundled, long options start with two dashes (`-').</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help message describing command line options to standard output and exit</p>
<p><b>--version</b></p>
<p>Print program version information to standard output and exit</p>
<p><b>-v</b>, <b>--verbose</b><b>[=</b><i>n</i>]</p>
<p>Increase debug output level. Multiple <b>-v</b> options create more spew. Alternatively specify <i>n</i> to set the debug level directly</p>
<p><b>-S</b><b>[</b><i>symbology</i>.]<b></b><i>config</i><b>[=</b><i>value</i>], <b>--set </b><b>[</b><i>symbology</i>.]<b></b><i>config</i><b>[=</b><i>value</i>]</p>
<p>Set decoder configuration option <i>config</i> for <i>symbology</i> to <i>value</i>. <i>value</i> defaults to 1 if omitted. <i>symbology</i> is one of <b>ean13</b>, <b>ean8</b>, <b>upca</b>, <b>upce</b>, <b>isbn13</b>, <b>isbn10</b>, <b>i25</b>, <b>codabar</b>, <b>code39</b>, <b>code93</b>, <b>code128</b>, <b>qrcode</b> or the special value <b>*</b>. If <i>symbology</i> is omitted or <b>*</b>, the <i>config</i> will be set for all applicable symbologies. These are the currently recognized <i>config</i>s. Prefix a config with &quot;no-&quot; to negate it. Not all configs are appropriate for every symbology.</p><p><b>enable</b></p>
<p>Control decoding/reporting of a symbology. For symbologies which are just subsets of <b>ean13</b> (<b>upca</b>, <b>upce</b>, <b>isbn13</b>, <b>isbn10</b>), this config controls whether the subsets are detected and reported as such. These special cases are disabled by default, all other symbologies default to enabled</p>
<p><b>disable</b></p>
<p>Antonym for <b>enable</b></p>
<p><b>emit-check</b></p>
<p>Control whether check digits are included in the decoded output. Enabled by default. This config does not apply for <b>code128</b>, which never returns the check digit. It also not apply for cases where the check digit is disabled (see <b>add-check</b>). Check digits are currently not implemented for <b>i25</b> or <b>code39</b></p>
<p><b>add-check</b></p>
<p>Enable decode and verification of a check digit for symbologies where it is optional: this will include <b>code39</b> and <b>i25</b>, neither of which implements the check digit yet</p>
<p><b>ascii</b></p>
<p>Enable escape sequences that encode the full ASCII character set. This would apply to <b>code39</b>, except that it's not implemented either...</p>
<p><b>position</b></p>
<p>Enable collection of symbol position information. Enabled by default. Currently, the position information is unusable, so you can save a few cycles by disabling this.</p>
<p><b>test-inverted</b></p>
<p>Specially for QR code images, sometimes the image is inverted, e. g. lines are written in white instead of black. This option makes ZBar to invert the image and parse again, in case it fails using the normal order. Enabling it affects all decoders.</p>
<p><b>min-length=</b><b></b><i>n</i>, <b>max-length=</b><b></b><i>n</i></p>
<p>Bound the number of decoded characters in a valid symbol. If a decode result is outside the configured min/max range (inclusive), it will not be reported. Set to 0 to disable the corresponding check. This setting applies to variable-length symbologies: <b>i25</b>, <b>codabar</b>, <b>code39</b>, <b>code128</b> and <b>pdf417</b>. <b>min-length</b> defaults to 6 for <b>i25</b> and 1 for <b>code39</b> (per Code 39 autodiscrimination recommendation); all others default to 0</p>
<p><b>x-density=</b><b></b><i>n</i>, <b>y-density=</b><b></b><i>n</i></p>
<p>Adjust the density of the scanner passes. Lower values scan more of the image at the cost of decreased performance. Setting to 0 disables scanning along that axis. Defaults are both 1.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet operation; disable the audible beep otherwise emitted when a symbol is decoded</p>
<p><b>--nodisplay</b></p>
<p>Disable output video window. Video input will be scanned until the program is interrupted or otherwise signaled</p>
<p><b>--xml</b></p>
<p>Stream results using an XML output format. This format wraps the raw data from the symbol with information about the scan in an easy to parse format. The latest schema is available from <b>http://zbar.sourceforge.net/2008/barcode.xsd</b></p>
<p><b>--raw</b></p>
<p>Use raw symbol data output format. This format prints symbol data separated by newlines without the additional symbology type information that is printed by default</p>
<p><b>--prescale=</b><b></b><i>W</i><b>x</b><b></b><i>H</i></p>
<p>Request video input scaling from the camera driver. Possibly useful for reducing huge frames to achieve a higher frame rate. Note that the driver may adjust or completely ignore the scaling request</p> <h2>EXAMPLES</h2>
<p>Scan for barcodes using the second video device and pipe the resulting data through a script that searches for each code in a database and does something useful with them:</p>
 <pre><b>zbarcam</b> /dev/video1 | <b>upcrpc.py</b></pre> <p>The <b>upcrpc.py</b> example script included in the examples/ subdirectory of the distribution will make an XMLRPC call to a popular internet UPC database and print the product description if found.</p>
<p>Scan for barcodes using the default video device and stream results to stdout in XML format, also disable recognition of Interleaved 2 of 5 codes to prevent confusion with other symbologies or background noise:</p>
 <pre><b>zbarcam</b> <b>--xml</b> <b>-Si25.disable</b></pre> <p>Scan only for Code 39, without using the preview window - maybe for a fixed installation. To enable only Code 39, first all symbologies are disabled, then Code 39 is re-enabled:</p>
 <pre><b>zbarcam</b> <b>--nodisplay</b> <b>-Sdisable</b> <b>-Scode39.enable</b></pre>  <h2>EXIT STATUS</h2>
<p><b>zbarcam</b> returns an exit code to indicate the status of the program execution. Current exit codes are:</p>
<p>0</p>
<p>Successful program completion.</p>
<p>1</p>
<p>An error occurred. This includes bad arguments and I/O errors.</p>
<p>2</p>
<p>A fatal error occurred.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-zbarimg/">zbarimg</a>(1)</p>
<p><b>http://zbar.sf.net/</b></p> <h2>BUGS</h2>
<p>See <b>http://sf.net/tracker/?group_id=189236&amp;atid=928515</b></p> <h2>AUTHOR</h2>
<p><b>Jeff Brown</b> &lt;spadix@users.sourceforge.net&gt;</p>
<p>Lead developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2010 Jeff Brown <br/>
</p>
<p>All Rights Reserved</p>
