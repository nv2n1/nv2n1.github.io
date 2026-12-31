---

title: "img2dcm(1)"
name: "img2dcm"
section: "1"
letter: "i"
url: "/docs/linux/man/1-img2dcm/"
description: "img2dcm – Convert standard image formats into DICOM format"
---

<p>img2dcm – Convert standard image formats into DICOM format</p>
 <h2>SYNOPSIS</h2>
<pre><code>img2dcm [options] imgfile-in... dcmfile-out</code></pre><h2>DESCRIPTION</h2>
<p>The <b>img2dcm</b> tool serves as a conversion tool from a standard image format like JPEG (including JPEG-LS) or BMP to DICOM. Different output SOP Classes can be selected. The additional information (regarding patients, series, etc.) stored in the DICOM output file can be extracted from other DICOM files which serve as a 'template' for the resulting DICOM object. <b>img2dcm</b> can also be configured to invent missing DICOM type 1 and type 2 attributes to work even without any template dataset.</p> <h2>PARAMETERS</h2>
<pre>imgfile-in   image input filename
dcmfile-out  DICOM output filename (&quot;-&quot; for stdout)</pre> <h2>OPTIONS</h2> <h3>general options</h3>
<pre>  -h    --help
          print this help text and exit
        --version
          print version information and exit
        --arguments
          print expanded command line arguments
  -q    --quiet
          quiet mode, print no warnings and errors
  -v    --verbose
          verbose mode, print processing details
  -d    --debug
          debug mode, print debug information
  -ll   --log-level  [l]evel: string constant
          (fatal, error, warn, info, debug, trace)
          use level l for the logger
  -lc   --log-config  [f]ilename: string
          use config file f for the logger</pre> <h3>input options</h3>
<pre>general:
  -i    --input-format  [i]nput file format: string
          supported formats: JPEG (default), BMP
  -df   --dataset-from  [f]ilename: string
          use dataset from DICOM file f
  -dx   --dataset-from-xml  [f]ilename: string
          use dataset from XML file f
  -stf  --study-from  [f]ilename: string
          read patient/study from DICOM file f
  -sef  --series-from  [f]ilename: string
          read patient/study/series from DICOM file f
  -ii   --instance-inc
          increase instance number read from DICOM file
JPEG format:
  -dp   --disable-progr
          disable support for progressive JPEG
  -de   --disable-ext
          disable support for extended sequential JPEG
  -jf   --insist-on-jfif
          insist on JFIF header existence
  -ka   --keep-appn
          keep APPn sections (except JFIF)
  -rc   --remove-com
          remove COM segment
XML validation:
  +Vd   --validate-document
          validate XML document against DTD
  +Vn   --check-namespace
          check XML namespace in document root</pre> <h3>processing options</h3>
<pre>attribute checking:
        --do-checks
          enable attribute validity checking (default)
        --no-checks
          disable attribute validity checking
  +i2   --insert-type2
          insert missing type 2 attributes (default)
          (only with --do-checks)
  -i2   --no-type2-insert
          do not insert missing type 2 attributes
          (only with --do-checks)
  +i1   --invent-type1
          invent missing type 1 attributes (default)
          (only with --do-checks)
  -i1   --no-type1-invent
          do not invent missing type 1 attributes
          (only with --do-checks)
character set conversion of study/series file:
  -Ct   --transliterate
          try to approximate characters that cannot be
          represented through similar looking characters
  -Cd   --discard-illegal
          discard characters that cannot be represented
          in destination character set
other processing options:
  -k    --key  [k]ey: gggg,eeee=&quot;str&quot;, path or dictionary name=&quot;str&quot;
          add further attribute</pre> <h3>output options</h3>
<pre>target SOP class:
  -sc   --sec-capture
          write Secondary Capture SOP class (default)
  -nsc  --new-sc
          write new Secondary Capture SOP classes
  -vlp  --vl-photo
          write Visible Light Photographic SOP class
  -oph  --oph-photo
          write Ophthalmic Photography SOP classes
output file format:
  +F    --write-file
          write file format (default)
  -F    --write-dataset
          write data set without file meta information
group length encoding:
  +g=   --group-length-recalc
          recalculate group lengths if present (default)
  +g    --group-length-create
          always write with group length elements
  -g    --group-length-remove
          always write without group length elements
length encoding in sequences and items:
  +e    --length-explicit
          write with explicit lengths (default)
  -e    --length-undefined
          write with undefined lengths
data set trailing padding (not with --write-dataset):
  -p    --padding-off
          no padding (implicit if --write-dataset)
  +p    --padding-create  [f]ile-pad [i]tem-pad: integer
          align file on multiple of f bytes
          and items on multiple of i bytes</pre> <h2>NOTES</h2> <h3>Attribute Sources</h3>
<p>For converting a general image format into DICOM format, the <b>img2dcm</b> application may be fed with some additional input for filling mandatory (and optional) attributes in the new DICOM file like patient, study and series information. This information can be collected using different approaches, which can be combined and are applied to the result file in the following order:</p>
<ul> <li>Using the <i>--dataset-from</i> option <b>img2dcm</b> is forced to import attributes from an existing DICOM file. The given DICOM file is fully imported and serves as the basis for all further export operations. As an exception, the SOP Instance UID is not copied by this option. Also image related data like Rows, Columns etc. is exchanged during conversion. Note that <b>img2dcm</b> does not check any other attribute values for validity, e.g. it does not look into sequences to adapt any attributes to the new object (referenced images etc.). Therefore, it is recommended to use the templates in the data directory for (old) SC and VLP objects. See also section 'Input Templates'. As an alternative to option <i>--dataset-from</i> the mutually exclusive option <i>--dataset-from-xml</i> can be used. In this case, however, the file must contain XML data in the format as produced by <b>dcm2xml</b>.</li> <li>The <i>--study-from</i> and <i>--series-from</i> options can be used to import patient, study and series information from an existing DICOM file. If <i>--series-from</i> is specified, then the given DICOM file is opened by <b>img2dcm</b> and all mandatory information down to the series level is imported. Note that this includes patient, study and series information. In case of <i>--study-from</i>, the series information is excluded. Using <i>--study-from</i> and <i>--series-from</i> at the same time does make sense. If both options are provided on the command line, the rightmost option wins. The following attributes are taken over:</li>
</ul>

<pre>      Patient Level:
        Patient's Name
        Patient ID
        Patient's Sex
        Patient's Birth Date
        Specific Character Set
      Study Level:
        Study Instance UID
        Study Date
        Study Time
        Referring Physician's Name
        Study ID
        Accession Number
      Series Level (only in case of option --series-from):
        Series Instance UID
        Series Number
        Manufacturer</pre>
<ul> <li>With the <i>--insert-type2</i> and <i>--invent-type1</i> options (both enabled per default), missing attributes (type 2 attributes) and/or missing attribute values (for type 1 attributes) are automatically added and invented by <b>img2dcm</b>. Please note that these options are only evaluated if option <i>--do-checks</i> is enabled (default). If the <i>--no-checks</i> options is enabled, no automatic attribute insertion will take place.</li> <li>The <i>--key</i> option can be used to add further attributes to the DICOM output file. It is also possible to specify sequences, items and nested attributes using the <i>--key</i> option. In these cases, a special 'path' notation has to be used. Details on this path notation can be found in the documentation of <b>dcmodify</b>. The <i>--key</i> option can be present more than once. The value part (after the '=') may be absent causing the attribute to be set with zero length. Please be advised that the <i>--key</i> option is applied at the very end, just before saving the DICOM file, so there is no value checking whatsoever.</li>
</ul> <h3>UIDs</h3>
<p>New Study and Series Instance UIDs are generated <b>if necessary</b> after applying the <i>--study-from</i> and <i>--series-from</i> options. If Study Instance UID or Series Instance UID are not present after these steps, they are newly generated, independently from each other.</p>
<p>A contrary behavior is chosen for the SOP Instance UID that one could expect to be taken over when using the <i>--dataset-from</i> or <i>--dataset-from-xml</i> option. This is <b>not</b> the case, the SOP Instance UID is <b>not</b> copied to the new object. This should be the desirable behavior for most use cases. However, if a certain SOP Instance UID should be inserted into the new object, the <i>--key</i> option should be used.</p> <h3>Input Templates</h3>
<p>For supporting the conversion into DICOM, <b>img2dcm</b> comes with some pre-defined templates which can be used for the <i>--dataset-from</i> option (see sample files <i>SC.dump</i> and <i>VLP.dump</i>). These templates should be filled with the desired values and then must be dumped (converted) to a DICOM file before actually being used with <b>img2dcm</b>. Use <b>dump2dcm</b> to convert the dump to DICOM. Example:</p>

<pre>  dump2dcm SC.dump SC.dcm</pre>
<p>For Ophthalmic Photography images, XML templates are provided (see sample file <i>OP_template_utf_8.xml</i> and <i>OP_template_latin_1.xml</i>).</p>
<p>It is possible to use any DICOM file as a template. Please note that the complete DICOM dataset is imported; hence, it should be assured that only attributes are present which should be part of the constructed DICOM object. The SOP Class UID and the Pixel Data attributes (including attributes like Rows, Columns etc.) are not copied but replaced by <b>img2dcm</b> during conversion.</p> <h3>Multiframe Images</h3>
<p>It is possible to convert multiple input files into one DICOM multiframe image if the selected DICOM SOP class supports multiframe. In particular, the Multi-frame Secondary Capture SOP Classes support this feature. They are selected through the <i>--new-sc</i> command line option.</p> <h3>Character Sets</h3>
<p>When an input template is loaded using <i>--dataset-from</i> or <i>--dataset-from-xml</i>, the specific character set of that template is used for the generated DICOM file. If the <i>--study-from</i> or <i>--series-from</i> options are used additionally, <b>img2dcm</b> will try to convert the character set of these attributes to that of the template, and will report an error if that is not possible.</p>
<p>If the <i>--study-from</i> or <i>--series-from</i> options are used without a template, the specific character set of this source is used for the generated DICOM file. Any keys specified on the command line with the <i>--key</i> option are treated as raw bytes and override any attributes that may already be present due to a template or study/series file. Therefore, care should be taken to not specify a specific character set on the command line if one might be loaded from another file. It is also the user's responsibility to ensure that attribute values specified on the command line use the correct encoding, as no conversion will take place before the values are stored in the DICOM file.</p> <h3>Input Plugins</h3>
<p>The <b>img2dcm</b> application currently supports the JPEG, JPEG-LS and the BMP image format as input.</p> <h3>JPEG Input Plugin</h3>
<p>For JPEG, the original JPEG from the source file is not decoded but extracted and slightly transformed (e.g. JFIF header is cut off) to allow fast conversion of even big JPEG files without the need of decoding and re-encoding. The JPEG plugin chooses the necessary output transfer syntax automatically depending on the actual encoding of the data inside the JPEG file. Therefore, the following Transfer Syntaxes (and their corresponding JPEG encodings) are used by the JPEG plugin:</p>
<ul> <li>JPEG Coding Process 1 <br/> Baseline, Lossy, Non-Hierarchical, Sequential, DCT, Huffman, 8 Bit <br/> Transfer Syntax UID = 1.2.840.10008.1.2.4.50</li> <li>JPEG Coding Process 2 (8-bit) and 4 (12-bit) <br/> Extended, Lossy, Non-Hierarchical, Sequential, DCT, Huffman, 8/12 Bit <br/> Transfer Syntax UID = 1.2.840.10008.1.2.4.51</li> <li>JPEG Coding Process 10 (8-bit) and 12 (12-bit) <br/> Full Progression, lossy, Non-Hierarch., Progressive, DCT, Huffman, 8/12 Bit <br/> Transfer Syntax UID = 1.2.840.10008.1.2.4.55</li>
</ul>
<p>Color and grayscale images are supported.</p>
<p>The support for the Extended JPEG Transfer Syntax can be disabled (<i>--disable-ext</i> option) as well as the support for the (retired) Progressive JPEG Transfer Syntax (<i>--disable-progr</i> option).</p>
<p>JPEG lossless encoding as well as any arithmetic or hierarchical JPEG encoding modes are not supported by the plugin.</p>
<p>JFIF (JPEG File Interchange Format) information facilitates optional APPn markers in a JPEG file. Many digital cameras do not integrate such JFIF information into the JPEG output they create. For example, JFIF contains information about the pixel aspect ratio of the compressed image. If you want the <b>img2dcm</b> application to insist on a JFIF header in the JPEG stream, you can use the option <i>--insist-on-jfif</i> which will abort if no JFIF information can be found. By default, missing JFIF information is ignored.</p>
<p>For DICOM it is kind of a 'gray zone', whether the integration of JFIF (or any other APPn) data into the DICOM object's internal JPEG stream is allowed or not. However, the most reliable approach is to cut those markers and their information off the JPEG stream. This approach is also taken by the <b>img2dcm</b> application. By default, all APPn markers are cut off from the original JPEG stream. However, if you want to keep other APPn markers than JFIF (e.g. EXIF information) inside the DICOM stream, the option <i>--keep-appn</i> does the trick. It should also be slightly faster than cutting off APPn information, because it is not necessary to scan the whole JPEG stream for such data. As stated before, JFIF information is always removed by <b>img2dcm</b>. However, when using this option, the APP2 marker is retained, but <b>img2dcm</b> does not create an equivalent ICC Profile (0028,2000) attribute.</p> <h3>JPEG-LS Input Plugin</h3>
<p>The JPEG-LS plugin has been integrated directly into the main JPEG plugin. There is no need for the user to explicitly state in advance if input is JPEG or JPEG-LS.</p>
<p>For JPEGL-LS, the original JPEG-LS from the source file is not decoded but extracted and slightly transformed (e. g. APP8 marker is cut off) to allow fast conversion of even big JPEG-LS files without the need of decoding and re-encoding.</p>
<p>The JPEG-LS plugin chooses the necessary output transfer syntax automatically depending on the actual encoding of the data inside the JPEG-LS file. Therefore, the following Transfer Syntaxes (and there corresponding JPEG-LS encodings) are used by the JPEG-LS plugin:</p>
<ul> <li>JPEG-LS Lossless Image Compression <br/> Transfer Syntax UID = 1.2.840.10008.1.2.4.80</li> <li>JPEG-LS Lossy (Near-Lossless) Image Compression <br/> Transfer Syntax UID = 1.2.840.10008.1.2.4.81</li>
</ul>
<p>Color and grayscale images are supported. CP-1843 enforce that the value of Planar Configuration (0028,0006) is irrelevant since the manner of encoding components is specified in the JPEG-LS bit stream as component, line or sample interleaved, hence it shall be set to 0. Since no color transformation specific for JPEG-LS is currently defined in DICOM, it is assumed that the JPEG-LS stream is encoded in RGB color space.</p>
<p>For DICOM it is clear that SPIFF header should not be present in the DICOM object's internal JPEG-LS stream. The plugin will simply rejects any input JPEG-LS file containing a SPIFF header at marker APP8.</p>
<p>By default, all APPn markers are cut off from the original JPEG-LS stream. However, if you want to keep APPn markers (e.g. APP8/HP color transform information, aka 'mrfx') inside the DICOM stream, the option <i>--keep-appn</i> does the trick. Pay attention that the plugin will check the actual color transform specified in the APP8/HP marker. Since DICOM does not allow any color transform to be specified in the APP8 marker, only a value of 0 (no color transform) is accepted.</p> <h3>BMP Input Plugin</h3>
<p><b>img2dcm</b> supports BMP as input format. However, so far only the most common BMP images are supported. In particular, BMP images which use bit fields or run length encoding will be rejected. Such images are uncommon. Input images will either be converted into a DICOM image with RGB color model and a bit depth of 24, or into an image with MONOCHROME2 color model an 8 bits per pixel. There are no specific options for fine-tuning BMP format conversion.</p> <h3>Output Plugins</h3>
<p>The desired output SOP Class can be selected on the command line. Currently, export plugins for the Secondary Capture Image SOP Class (default, option <i>-sc</i>), the Multi-frame Secondary Capture Image SOP Classes (option <i>-nsc</i>), Visible Light Photographic Image SOP Class (option <i>-vl</i>), and the Ophthalmic Photography Image SOP Classes (option <i>-oph</i>) are available. Please note that the first one is deprecated according to the DICOM standard but is selected as a default because it is widely supported. Future versions of <b>img2dcm</b> might provide further output plugins for other SOP Classes.</p>
<p>For the new Secondary Capture SOP Classes, it is not possible to specify which specific SOP Class should be used for output. That is because these new SOP classes are differentiated from each other by color depth (1/8/16) and the fact whether the image is black/white or color. That is why <b>img2dcm</b> decides during conversion, which output SOP Class is suitable for a given source image.</p> <h2>EXAMPLES</h2>
<p>Here are some examples that show how the <b>img2dcm</b> application can be used.</p>
<dl> 
<dt>1.</dt> 
<dd>img2dcm image.jpg out.dcm <br/> Read JPEG file 'image.jpg', convert to the old Secondary Capture SOP Class and save the result to DICOM file 'out.dcm'. This is the easiest way of using <b>img2dcm</b>. Any type 1 and type 2 attributes required for writing valid objects of this SOP Class are inserted automatically.</dd> 
<dt>2.</dt> 
<dd>img2dcm -i BMP image.bmp out.dcm <br/> Same as above but tells <b>img2dcm</b> to read a BMP file instead of JPEG.</dd> 
<dt>3.</dt> 
<dd>img2dcm image.jpg out.dcm -vlp -k 'PatientName=Bond^James' <br/> Same as first example, but writes Visible Light Photographic Image object to 'out.dcm' and sets PatientName to 'Bond^James' which otherwise would be left empty.</dd> 
<dt>4.</dt> 
<dd>img2dcm image.jpg out.dcm --series-from template.dcm -k 'PatientName=Bond^James' <br/> Same as 1), but imports patient/study/series information from DICOM file 'template.dcm'. Please note that attribute PatientName will contain 'Bond^James' at the end, any value from 'template.dcm' will be overwritten. That is, because the <i>-k</i> option is applied at the very end of the conversion pipeline (see above).</dd> 
<dt>5.</dt> 
<dd>img2dcm image.jpg out.dcm --no-checks <br/> Same as 1), but does not perform any attribute checking and no type 1 and type 2 attribute insertion! So in this case, an invalid DICOM object would be generated. This can be interesting if the output file is not meant to be completed but will undergo further transformations, e.g. adding attributes using <b>dcmodify</b>. Only use option <i>--no-checks</i> if you know what you are doing!</dd> 
<dt>6.</dt> 
<dd>img2dcm image.jpg out.dcm --no-type1-invent <br/> Same as 1), but does not insert missing type 1 attributes and/or their values. Type 2 attributes will be inserted. Note that in this case it must be assured that all type 1 attributes are provided by other means, i.e. by adding them with the <i>--key</i> option. Otherwise, <b>img2dcm</b> will report an error and will stop converting.</dd> 
<dt>7.</dt> 
<dd>img2dcm image.jpg out.dcm --keep-appn --insist-on-jfif <br/> Same as 1), but takes over APPn information like EXIF into the DICOM object's resulting JPEG stream. Further, <i>--insist-on-jfif</i> will force <b>img2dcm</b> to abort if no JFIF information is existent in the source file.</dd> 
<dt>8.</dt> 
<dd>img2dcm image1.jpg image2.jpg out.dcm --new-sc <br/> Read the JPEG files 'image1.jpg' and 'image2.jpg', convert to a multiframe image of the appropriate Multi-frame Secondary Capture SOP Class, and save the result to DICOM file 'out.dcm'.</dd>
</dl> <h2>LOGGING</h2>
<p>The level of logging output of the various command line tools and underlying libraries can be specified by the user. By default, only errors and warnings are written to the standard error stream. Using option <i>--verbose</i> also informational messages like processing details are reported. Option <i>--debug</i> can be used to get more details on the internal activity, e.g. for debugging purposes. Other logging levels can be selected using option <i>--log-level</i>. In <i>--quiet</i> mode only fatal errors are reported. In such very severe error events, the application will usually terminate. For more details on the different logging levels, see documentation of module 'oflog'.</p>
<p>In case the logging output should be written to file (optionally with logfile rotation), to syslog (Unix) or the event log (Windows) option <i>--log-config</i> can be used. This configuration file also allows for directing only certain messages to a particular output stream and for filtering certain messages based on the module or application where they are generated. An example configuration file is provided in <i>&lt;etcdir&gt;/logger.cfg</i>.</p> <h2>COMMAND LINE</h2>
<p>All command line tools use the following notation for parameters: square brackets enclose optional values (0-1), three trailing dots indicate that multiple values are allowed (1-n), a combination of both means 0 to n values.</p>
<p>Command line options are distinguished from parameters by a leading '+' or '-' sign, respectively. Usually, order and position of command line options are arbitrary (i.e. they can appear anywhere). However, if options are mutually exclusive the rightmost appearance is used. This behavior conforms to the standard evaluation rules of common Unix shells.</p>
<p>In addition, one or more command files can be specified using an '@' sign as a prefix to the filename (e.g. <i>@command.txt</i>). Such a command argument is replaced by the content of the corresponding text file (multiple whitespaces are treated as a single separator unless they appear between two quotation marks) prior to any further evaluation. Please note that a command file cannot contain another command file. This simple but effective approach allows one to summarize common combinations of options/parameters and avoids longish and confusing command lines (an example is provided in file <i>&lt;datadir&gt;/dumppat.txt</i>).</p> <h2>ENVIRONMENT</h2>
<p>The <b>img2dcm</b> utility will attempt to load DICOM data dictionaries specified in the <i>DCMDICTPATH</i> environment variable. By default, i.e. if the <i>DCMDICTPATH</i> environment variable is not set, the file <i>&lt;datadir&gt;/dicom.dic</i> will be loaded unless the dictionary is built into the application (default for Windows).</p>
<p>The default behavior should be preferred and the <i>DCMDICTPATH</i> environment variable only used when alternative data dictionaries are required. The <i>DCMDICTPATH</i> environment variable has the same format as the Unix shell <i>PATH</i> variable in that a colon (':') separates entries. On Windows systems, a semicolon (';') is used as a separator. The data dictionary code will attempt to load each file specified in the <i>DCMDICTPATH</i> environment variable. It is an error if no data dictionary can be loaded.</p> <h2>FILES</h2>
<p><i>&lt;datadir&gt;/SC.dump</i> - Sample dump file for Secondary Capture images <br/> <i>&lt;datadir&gt;/VLP.dump</i> - Sample dump file for Visible Light Photographic images <br/> <i>&lt;datadir&gt;/OP_template.xml</i> - Sample XML template for Ophthalmic Photography images</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dcm2pnm/">dcm2pnm</a></b>(1), <b><a href="/docs/linux/man/1-dcmj2pnm/">dcmj2pnm</a></b>(1), <b><a href="/docs/linux/man/1-dump2dcm/">dump2dcm</a></b>(1), <b><a href="/docs/linux/man/1-dcmconv/">dcmconv</a></b>(1), <b><a href="/docs/linux/man/1-dcmodify/">dcmodify</a></b>(1), <b><a href="/docs/linux/man/1-dcm2xml/">dcm2xml</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2025 by OFFIS e.V., Escherweg 2, 26121 Oldenburg, Germany.</p>
