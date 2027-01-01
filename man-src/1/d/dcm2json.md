---
title: "dcm2json(1)"
name: "dcm2json"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm2json/"
description: "dcm2json – Convert DICOM file and data set to JSON"
---

<p>dcm2json – Convert DICOM file and data set to JSON</p>
 <h2>SYNOPSIS</h2>
<pre><code>dcm2json [options] dcmfile-in [jsonfile-out]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dcm2json</b> utility converts the contents of a DICOM file (file format or raw data set) to JSON (JavaScript Object Notation). The output refers to the 'DICOM JSON Model', which is found in DICOM Part 18 Section F.</p>
<p>If <b>dcm2json</b> reads a raw data set (DICOM data without a file format meta-header), it will attempt to guess the transfer syntax by examining the first few bytes of the file. It is not always possible to correctly guess the transfer syntax and it is better to convert a data set to a file format whenever possible (using the <b>dcmconv</b> utility). It is also possible to use the <i>-f</i> and <i>-t[ieb]</i> options to force <b>dcm2json</b> to read a data set with a particular transfer syntax.</p> <h2>PARAMETERS</h2>
<pre>dcmfile-in   DICOM input filename to be converted (&quot;-&quot; for stdin)
jsonfile-out JSON output filename (default: stdout)</pre> <h2>OPTIONS</h2> <h3>general options</h3>
<pre>  -h   --help
         print this help text and exit
       --version
         print version information and exit
       --arguments
         print expanded command line arguments
  -q   --quiet
         quiet mode, print no warnings and errors
  -v   --verbose
         verbose mode, print processing details
  -d   --debug
         debug mode, print debug information
  -ll  --log-level  [l]evel: string constant
         (fatal, error, warn, info, debug, trace)
         use level l for the logger
  -lc  --log-config  [f]ilename: string
         use config file f for the logger</pre> <h3>input options</h3>
<pre>input file format:
  +f   --read-file
         read file format or data set (default)
  +fo  --read-file-only
         read file format only
  -f   --read-dataset
         read data set without file meta information
input transfer syntax:
  -t=  --read-xfer-auto
         use TS recognition (default)
  -td  --read-xfer-detect
         ignore TS specified in the file meta header
  -te  --read-xfer-little
         read with explicit VR little endian TS
  -tb  --read-xfer-big
         read with explicit VR big endian TS
  -ti  --read-xfer-implicit
         read with implicit VR little endian TS</pre> <h3>processing options</h3>
<pre>encoding of infinity and not-a-number:
  -es  --encode-strict
         report error for 'inf' and 'nan' (default)
  -ee  --encode-extended
         permit 'inf' and 'nan' in JSON numbers
encoding of IS and DS (integer/decimal string) elements:
  -ia  --is-ds-auto
         encode as number if valid, as string otherwise (default)
  -in  --is-ds-num
         always encode as number, fail if invalid
  -is  --is-ds-string
         always encode as string
bulk data URI options:
  -b   --bulk-disabled
         write everything as inline binary (default)
  +b   --bulk-enabled
         write large attributes as bulk data
  +bz  --bulk-size  [s]ize: integer (default: 1)
         use bulk data for attributes &gt;= s kBytes
  +bp  --bulk-uri-prefix  [u]ri prefix: string
         use prefix u when generating bulk data URIs (default: file URI)
  +bd  --bulk-dir  [d]irectory: string
         write bulk data files to d (default: '.')
  +bs  --bulk-subdir
         create subdirectory for each SOP instance
         (default: no subdirectory)</pre> <h3>output options</h3>
<pre>output format:
  +fc  --formatted-code
         enable whitespace formatting (default)
         # prints additional spaces and newlines for increased
         # readability
  -fc  --compact-code
         print only required characters
  +m   --write-meta
         write data set with meta information
         (warning: not conforming to the DICOM standard)</pre> <h2>JSON Format</h2>
<p>The basic structure of the JSON output created from a DICOM file looks like the following (see DICOM Part 18 Section F for details):</p>

<pre>{
    &quot;00080005&quot;: {
        &quot;vr&quot;: &quot;CS&quot;,
        &quot;Value&quot;: [
            &quot;ISO_IR 192&quot;
        ]
    },
    &quot;00080020&quot;: {
        &quot;vr&quot;: &quot;DT&quot;,
        &quot;Value&quot;: [
            &quot;20130409&quot;
        ]
    },
    &quot;00080030&quot;: {
        &quot;vr&quot;: &quot;TM&quot;,
        &quot;Value&quot;: [
            &quot;131600.0000&quot;
        ]
    },
    &quot;00080050&quot;: {
        &quot;vr&quot;: &quot;SH&quot;,
        &quot;Value&quot;: [
            &quot;11235813&quot;
        ]
    },
    &quot;00080056&quot;: {
        &quot;vr&quot;: &quot;CS&quot;,
        &quot;Value&quot;: [
            &quot;ONLINE&quot;
        ]
    },
    &quot;00080061&quot;: {
        &quot;vr&quot;: &quot;CS&quot;,
        &quot;Value&quot;: [
            &quot;CT&quot;,
            &quot;PET&quot;
        ]
    },
    &quot;00080090&quot;: {
        &quot;vr&quot;: &quot;PN&quot;,
        &quot;Value&quot;: [
          {
            &quot;Alphabetic&quot;: &quot;^Bob^^Dr.&quot;
          }
        ]
    },
    &quot;00081190&quot;: {
        &quot;vr&quot;: &quot;UR&quot;,
        &quot;Value&quot;: [
            &quot;http://wado.nema.org/studies/
            1.2.392.200036.9116.2.2.2.1762893313.1029997326.945873&quot;
        ]
    },
    &quot;00090010&quot;: {
        &quot;vr&quot;: &quot;LO&quot;,
        &quot;Value&quot;: [
            &quot;Vendor A&quot;
        ]
    },
    &quot;00091002&quot;: {
        &quot;vr&quot;: &quot;UN&quot;,
        &quot;InlineBinary&quot;: &quot;z0x9c8v7&quot;
    },
    &quot;00100010&quot;: {
        &quot;vr&quot;: &quot;PN&quot;,
        &quot;Value&quot;: [
          {
            &quot;Alphabetic&quot;: &quot;Wang^XiaoDong&quot;
          }
        ]
    },
    &quot;00100020&quot;: {
        &quot;vr&quot;: &quot;LO&quot;,
        &quot;Value&quot;: [
            &quot;12345&quot;
        ]
    },
    &quot;00100021&quot;: {
        &quot;vr&quot;: &quot;LO&quot;,
        &quot;Value&quot;: [
            &quot;Hospital A&quot;
        ]
    },
    &quot;00100030&quot;: {
        &quot;vr&quot;: &quot;DA&quot;,
        &quot;Value&quot;: [
            &quot;19670701&quot;
        ]
    },
    &quot;00100040&quot;: {
        &quot;vr&quot;: &quot;CS&quot;,
        &quot;Value&quot;: [
            &quot;M&quot;
        ]
    },
    &quot;00101002&quot;: {
        &quot;vr&quot;: &quot;SQ&quot;,
        &quot;Value&quot;: [
            {
                &quot;00100020&quot;: {
                    &quot;vr&quot;: &quot;LO&quot;,
                    &quot;Value&quot;: [
                        &quot;54321&quot;
                    ]
                },
                &quot;00100021&quot;: {
                    &quot;vr&quot;: &quot;LO&quot;,
                    &quot;Value&quot;: [
                        &quot;Hospital B&quot;
                    ]
                }
            },
            {
                &quot;00100020&quot;: {
                    &quot;vr&quot;: &quot;LO&quot;,
                    &quot;Value&quot;: [
                        &quot;24680&quot;
                    ]
                },
                &quot;00100021&quot;: {
                    &quot;vr&quot;: &quot;LO&quot;,
                    &quot;Value&quot;: [
                        &quot;Hospital C&quot;
                    ]
                }
            }
        ]
    },
    &quot;0020000D&quot;: {
        &quot;vr&quot;: &quot;UI&quot;,
        &quot;Value&quot;: [
            &quot;1.2.392.200036.9116.2.2.2.1762893313.1029997326.945873&quot;
        ]
    },
    &quot;00200010&quot;: {
        &quot;vr&quot;: &quot;SH&quot;,
        &quot;Value&quot;: [
            &quot;11235813&quot;
        ]
    },
    &quot;00201206&quot;: {
        &quot;vr&quot;: &quot;IS&quot;,
        &quot;Value&quot;: [
            4
        ]
    },
    &quot;00201208&quot;: {
        &quot;vr&quot;: &quot;IS&quot;,
        &quot;Value&quot;: [
            942
        ]
    }
}</pre> <h3>Bulk Data</h3>
<p>By default, binary data, i.e. DICOM element values with Value Representations (VR) of OB, OD, OF, OL, OV, OW, and UN values are written as 'InlineBinary' (base64 encoding) to the JSON output. Option <i>--bulk-enabled</i> causes binary data as well as DS, FD, FL, IS, SV and UV to be replaced by 'BulkDataURI' values if the element value is larger than the cut-off threshold (default: 1 kByte). The cut-off threshold can be specified with the <i>--bulk-size</i> option. The element values themselves are written as files to the directory given by the <i>--bulk-dir</i> option (default: current directory). The filename is based on a SHA-256 checksum of the element value. By default, file URIs are generated that point to the bulk directory. For production use, a URI prefix for a WADO-RS service over which the element values can be retrieved should be specified using the <i>--bulk-uri-prefix</i> option. This can be implemented by configuring a web server that has read access to <b>dcm2json's</b> bulk directory. Finally, the option <i>--bulk-subdir</i> will cause a separate subdirectory to be created (and used in the bulk data URI) for each distinct SOP instance.</p>
<p>Note that the JSON syntax for the representation of encapsulated pixel data in 'InlineBinary' form is unspecified in DICOM, as is the JSON representation of encapsulated multi-frame pixel data. These DICOM files cannot be converted to JSON using <b>dcm2json</b>.</p>
<p>The file name extension for the bulk data files generated can be used to determine the MIME type that should be returned by the WADO-RS server:</p>

<pre>  Extension     MIME Type
  .bin          application/octet-stream
  .jpeg         image/jpeg
  .dicom-rle    image/dicom-rle
  .jls          image/jls
  .jp2          image/jp2
  .jpx          image/jpx
  .jphc         image/jphc
  .jxl          image/jxl
  .mpeg         video/mpeg
  .mp4          video/mp4
  .H265         video/H265</pre>
<p>Finally, it should be noted that bulk data will be written 'as is', i.e. <b>dcm2json</b> will not attempt to validate or modify the element value in any way. For example, <b>dcm2json</b> will not add a JFIF header in the case of JPEG baseline compressed images, which some JPEG viewers may expect.</p> <h2>NOTES</h2> <h3>Numbers as Strings</h3>
<p>The DICOM standard allows certain numeric DICOM value representations, DS, IS, SV and UV, to be converted either to a JSON number or a JSON string. <b>dcm2json</b> converts DS and IS values to JSON numbers if they are valid decimal strings or integer strings, and to strings if they contain any illegal character. <b>dcm2json</b> converts SV and UV values to numbers if they are not larger than 9007199254740991ll or smaller than -9007199254740991ll, and to strings otherwise. While the JSON specification permits larger numbers, these are the largest integers that JavaScript can handle. Therefore, many JSON parsers cannot process larger numbers.</p> <h3>Character Encoding</h3>
<p>As required by the DICOM JSON encoding, <b>dcm2json</b> always creates output in Unicode UTF-8 encoding and converts DICOM data sets accordingly. If this is not possible, for example because DCMTK has been compiled without character set conversion support, an error is returned.</p> <h2>LOGGING</h2>
<p>The level of logging output of the various command line tools and underlying libraries can be specified by the user. By default, only errors and warnings are written to the standard error stream. Using option <i>--verbose</i> also informational messages like processing details are reported. Option <i>--debug</i> can be used to get more details on the internal activity, e.g. for debugging purposes. Other logging levels can be selected using option <i>--log-level</i>. In <i>--quiet</i> mode only fatal errors are reported. In such very severe error events, the application will usually terminate. For more details on the different logging levels, see documentation of module 'oflog'.</p>
<p>In case the logging output should be written to file (optionally with logfile rotation), to syslog (Unix) or the event log (Windows) option <i>--log-config</i> can be used. This configuration file also allows for directing only certain messages to a particular output stream and for filtering certain messages based on the module or application where they are generated. An example configuration file is provided in <i>&lt;etcdir&gt;/logger.cfg</i>.</p> <h2>COMMAND LINE</h2>
<p>All command line tools use the following notation for parameters: square brackets enclose optional values (0-1), three trailing dots indicate that multiple values are allowed (1-n), a combination of both means 0 to n values.</p>
<p>Command line options are distinguished from parameters by a leading '+' or '-' sign, respectively. Usually, order and position of command line options are arbitrary (i.e. they can appear anywhere). However, if options are mutually exclusive the rightmost appearance is used. This behavior conforms to the standard evaluation rules of common Unix shells.</p>
<p>In addition, one or more command files can be specified using an '@' sign as a prefix to the filename (e.g. <i>@command.txt</i>). Such a command argument is replaced by the content of the corresponding text file (multiple whitespaces are treated as a single separator unless they appear between two quotation marks) prior to any further evaluation. Please note that a command file cannot contain another command file. This simple but effective approach allows one to summarize common combinations of options/parameters and avoids longish and confusing command lines (an example is provided in file <i>&lt;datadir&gt;/dumppat.txt</i>).</p> <h2>EXIT CODES</h2>
<p>The <b>dcm2json</b> utility uses the following exit codes when terminating. This enables the user to check for the reason why the application terminated.</p> <h3>general</h3>
<pre>EXITCODE_NO_ERROR                         0
EXITCODE_COMMANDLINE_SYNTAX_ERROR         1</pre> <h3>input file errors</h3>
<pre>EXITCODE_CANNOT_READ_INPUT_FILE          20
EXITCODE_NO_INPUT_FILES                  21</pre> <h3>output file errors</h3>
<pre>EXITCODE_CANNOT_WRITE_OUTPUT_FILE        40</pre> <h3>processing errors</h3>
<pre>EXITCODE_CANNOT_CONVERT_TO_UNICODE       80
EXITCODE_CANNOT_WRITE_VALID_JSON         81</pre> <h2>ENVIRONMENT</h2>
<p>The <b>dcm2json</b> utility will attempt to load DICOM data dictionaries specified in the <i>DCMDICTPATH</i> environment variable. By default, i.e. if the <i>DCMDICTPATH</i> environment variable is not set, the file <i>&lt;datadir&gt;/dicom.dic</i> will be loaded unless the dictionary is built into the application (default for Windows).</p>
<p>The default behavior should be preferred and the <i>DCMDICTPATH</i> environment variable only used when alternative data dictionaries are required. The <i>DCMDICTPATH</i> environment variable has the same format as the Unix shell <i>PATH</i> variable in that a colon (':') separates entries. On Windows systems, a semicolon (';') is used as a separator. The data dictionary code will attempt to load each file specified in the <i>DCMDICTPATH</i> environment variable. It is an error if no data dictionary can be loaded.</p>
<p>The <b>dcm2json</b> utility will attempt to load character set mapping tables. This happens when DCMTK was compiled with the oficonv library (which is the default) and the mapping tables are not built into the library (default when DCMTK uses shared libraries).</p>
<p>The mapping table files are expected in DCMTK's <i>&lt;datadir&gt;</i>. The <i>DCMICONVPATH</i> environment variable can be used to specify a different location. If a different location is specified, those mapping tables also replace any built-in tables.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2025 by OFFIS e.V., Escherweg 2, 26121 Oldenburg, Germany.</p>
