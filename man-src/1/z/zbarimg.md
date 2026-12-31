---

title: "zbarimg(1)"
name: "zbarimg"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zbarimg/"
description: "zbarimg – scan and decode bar codes from image file(s)"
---

<p>zbarimg – scan and decode bar codes from image file(s)</p> <h2>SYNOPSIS</h2>
<p>zbarimg [-qv] [--polygon] [--quiet] [--verbose[=n]] {-dD | --display | --nodisplay | --xml | --noxml | -S[symbology.]config[=value] | --set [symbology.]config[=value] | image...}</p><p>zbarimg {-h | --help | --version}</p><h2>DESCRIPTION</h2>
<p>For each specified <i>image</i> file <b>zbarimg</b> scans the image for bar codes and prints any decoded data to stdout. Images may optionally be displayed to the screen.</p>
<p>The underlying library currently supports EAN-13 (including UPC and ISBN subsets), EAN-8, DataBar, DataBar Expanded, Code 128, Code 93, Code 39, Codabar, Interleaved 2 of 5 and QR Code symbologies. The specific type of each detected symbol is printed with the decoded data.</p>
<p>Note that &quot;<i>image</i>&quot; in this context refers to any format supported by ImageMagick, including many vector formats such as PDF and PostScript. Keep in mind that vector formats are rasterized before scanning; manually rasterize vector images before scanning to avoid unintentionally corrupting embedded barcode bitmaps.</p> <h2>OPTIONS</h2>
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
<p>Adjust the density of the scanner passes. Lower values scan more of the image at the cost of decreased performance. Setting to 0 disables scanning along that axis. Defaults are both 1.</p> <p><b>--polygon</b></p>
<p>Ouput points of the polygon containing the code bar. Using a format compatible with The &lt;polygon&gt; element of the Scalable Vector Graphics (SVG) markup language</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet operation; only output decoded symbol data. specifically this disables the statistics line printed (to stderr) before exiting, as well as the warning message printed (also to stderr) when no barcodes are found in an image</p>
<p><b>-d</b>, <b>--display</b>, <b>-D</b>, <b>--nodisplay</b></p>
<p>Enable/disable display of subsequent <i>image</i> files, until next <b>--display</b> or <b>--nodisplay</b> is encountered. This option may appear multiple times to enable display of specific images. Image display is disabled by default</p>
<p><b>--xml</b>, <b>--noxml</b></p>
<p>Enable/disable result output using an XML format. This format wraps the raw data from the symbol with information about the scan (such as page indices) in an easy to parse format. The latest schema is available from <b>http://zbar.sourceforge.net/2008/barcode.xsd</b>.</p>
<p><b>--raw</b></p>
<p>Enable raw symbol data output. This format prints symbol data separated by newlines without the additional symbology type information that is printed by default</p> <h2>EXAMPLES</h2>
<p>Scan a PNG image of a UPC bar code symbol and pass resulting data to a script that searches for the code in a database and does something useful with it:</p>
 <pre><b>zbarimg</b> product.png | <b>upcrpc.py</b></pre> <p>The <b>upcrpc.py</b> example script included in the examples/ subdirectory of the distribution will make an XMLRPC call to a popular internet UPC database and print the product description if found.</p>
<p>Scan a JPEG image containing several barcodes and display the image in a window, also disabling recognition of Interleaved 2 of 5 codes to prevent confusion with other symbologies or background noise:</p>
 <pre><b>zbarimg</b> <b>--display</b> <b>-Si25.disable</b> label.jpg</pre> <p>Look in a scanned document only for Code 39, using XML output format so the page numbers are available. To enable only Code 39, first all symbologies are disabled, then Code 39 is re-enabled:</p>
 <pre><b>zbarimg</b> <b>--xml</b> <b>-Sdisable</b> <b>-Scode39.enable</b> scan.tiff</pre>  <h2>EXIT STATUS</h2>
<p><b>zbarimg</b> returns an exit code to indicate the status of the program execution. Current exit codes are:</p>
<p>0</p>
<p>Barcodes successfully detected in all images. Warnings may have been generated, but no errors.</p>
<p>1</p>
<p>An error occurred while processing some image(s). This includes bad arguments, I/O errors and image handling errors from ImageMagick.</p>
<p>2</p>
<p>ImageMagick fatal error.</p>
<p>3</p>
<p>The user quit the program before all images were scanned. Only applies when running in interactive mode (with <b>--display</b>)</p>
<p>4</p>
<p>No barcode was detected in one or more of the images. No other errors occurred.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-zbarcam/">zbarcam</a>(1)</p>
<p><b>http://zbar.sf.net/</b></p> <h2>BUGS</h2>
<p>See <b>http://sf.net/tracker/?group_id=189236&amp;atid=928515</b></p> <h2>AUTHOR</h2>
<p><b>Jeff Brown</b> &lt;spadix@users.sourceforge.net&gt;</p>
<p>Lead developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2010 Jeff Brown <br/>
</p>
<p>All Rights Reserved</p>
