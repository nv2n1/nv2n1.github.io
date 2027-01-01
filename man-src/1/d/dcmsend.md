---
title: "dcmsend(1)"
name: "dcmsend"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcmsend/"
description: "dcmsend – Simple DICOM storage SCU (sender)"
---

<p>dcmsend – Simple DICOM storage SCU (sender)</p>
 <h2>SYNOPSIS</h2>
<pre><code>dcmsend [options] peer port dcmfile-in...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dcmsend</b> application implements a Service Class User (SCU) for the Storage Service Class. In contrast to the well-known <b>storescu</b> utility, <b>dcmsend</b> has less options and is, therefore, easier to use - this also explains the term 'simple' in the title. The main purpose of this application is to send a whole bunch of DICOM files to a Storage Service Class Provider (SCP). <b>dcmsend</b> supports both multiple associations (one after the other) and decompression of DICOM SOP instances if needed to transfer them.</p> <h2>PARAMETERS</h2>
<pre>peer        hostname of DICOM peer
port        tcp/ip port number of peer
dcmfile-in  DICOM file or directory to be transmitted</pre> <h2>OPTIONS</h2> <h3>general options</h3>
<pre>  -h    --help
          print this help text and exit
        --version
          print version information and exit
        --list-decoders
          list transfer syntaxes of decoders and exit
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
          use config file f for the logger
  +v    --verbose-pc
          show presentation contexts in verbose mode</pre> <h3>input options</h3>
<pre>input file format:
  +f    --read-file
          read file format or data set
  +fo   --read-file-only
          read file format only (default)
  -f    --read-dataset
          read data set without file meta information
input files:
  +rd   --read-from-dicomdir
          read information on input files from DICOMDIR
  +sd   --scan-directories
          scan directories for input files (dcmfile-in)
  +sp   --scan-pattern  [p]attern: string (only with --scan-directories)
          pattern for filename matching (wildcards)
          # possibly not available on all systems
  -r    --no-recurse
          do not recurse within directories (default)
  +r    --recurse
          recurse within specified directories</pre> <h3>processing options</h3>
<pre>transfer syntax conversion:
  -dn   --decompress-never
          never decompress compressed data sets
  +dls  --decompress-lossless
          only decompress lossless compression (default)
  +dly  --decompress-lossy
          decompress both lossy and lossless compression
deflate compression level:
  +cl   --compression-level  [l]evel: integer (default: 6)
          0=uncompressed, 1=fastest, 9=best compression
other processing options:
  -nh   --no-halt
          do not halt on first invalid input file
          or if unsuccessful store encountered
  -nip  --no-illegal-proposal
          do not propose any presentation context that does
          not contain the default transfer syntax (if needed)
  -nuc  --no-uid-checks
          do not check UID values of input files</pre> <h3>network options</h3>
<pre>IP protocol version:
  -i4   --ipv4
          use IPv4 only (default)
  -i6   --ipv6
          use IPv6 only
  -i0   --ip-auto
          use DNS lookup to determine IP protocol
application entity titles:
  -aet  --aetitle  [a]etitle: string
          set my calling AE title (default: DCMSEND)
  -aec  --call  [a]etitle: string
          set called AE title of peer (default: ANY-SCP)
association handling:
  +ma   --multi-associations
          use multiple associations (one after the other)
          if needed to transfer the instances (default)
  -ma   --single-association
          always use a single association
other network options:
  -to   --timeout  [s]econds: integer (default: unlimited)
          timeout for connection requests
  -ta   --acse-timeout  [s]econds: integer (default: 30)
          timeout for ACSE messages
  -td   --dimse-timeout  [s]econds: integer (default: unlimited)
          timeout for DIMSE messages
  -pdu  --max-pdu  [n]umber of bytes: integer (4096..131072)
          set max receive pdu to n bytes (default: 16384)
        --max-send-pdu  [n]umber of bytes: integer (4096..131072)
          restrict max send pdu to n bytes</pre> <h3>output options</h3>
<pre>general:
  +crf  --create-report-file  [f]ilename: string
          create a detailed report on the transfer
          (if successful) and write it to text file f</pre> <h2>NOTES</h2> <h3>Typical Usage</h3>
<p>A typical use case of <b>dcmsend</b> is to send arbitrary SOP instances that are stored as DICOM files to a storage SCP. The following command does exactly this:</p>

<pre>dcmsend --verbose &lt;peer&gt; &lt;port&gt; *.dcm</pre>
<p>If the DICOM files are stored in a hierarchy of directories below the directory 'IMAGES', the following command can be used:</p>

<pre>dcmsend -v &lt;peer&gt; &lt;port&gt; --scan-directories --recurse IMAGES</pre>
<p>It is also possible to specify multiple directories and to combine the aforementioned approaches (using both file and directory names):</p>

<pre>dcmsend -v +sd +r &lt;peer&gt; &lt;port&gt; IMAGES_1 IMAGES_2 test.img *.dcm</pre>
<p>If the SOP instances are referenced from a DICOMDIR file, option <i>--read-from-dicomdir</i> (or <i>+rd</i>) can be used to send all referenced DICOM files without loading them already for the association negotiation:</p>

<pre>dcmsend -v &lt;peer&gt; &lt;port&gt; --read-from-dicomdir DICOMDIR</pre>
<p>And again, all of the above approaches can be combined like this:</p>

<pre>dcmsend -v +sd +r +rd &lt;peer&gt; &lt;port&gt; IMAGES_1 IMAGES_2 test.img DICOMDIR *.dcm</pre>
<p>The default option <i>--read-file-only</i> makes sure that only DICOM files (i.e. the ones with meta-header and magic word 'DICM' after the preamble) are processed. Usually, if processing a whole bunch of files, it is also a good idea not to halt on the first invalid input file or if an unsuccessful store was encountered. This can be accomplished by using option <i>--no-halt</i>. Please note, however, that 'unsuccessful store' does not mean that the DIMSE status of the C-STORE response indicates an error. It means that the C-STORE request could not be sent to the storage SCP.</p>
<p>If more than 128 Presentation Contexts are needed, which is the maximum number allowed according to the DICOM standard, a new association is started after the previous one has been completed. In cases where this behavior is unwanted, it can be disabled using option <i>--single-association</i>. In addition, whether only lossless compressed data sets are decompressed (if needed), which is the default, or also lossy compressed data sets can be specified using the <i>--decompress-xxx</i> options.</p>
<p>In order to get both an overview and detailed information on the transfer of the DICOM SOP instances, option <i>--create-report-file</i> can be used to create a corresponding text file. However, this file is only created as a final step if the application did not terminate before (with an error).</p> <h3>Scanning Directories</h3>
<p>Adding directories as a parameter to the command line only makes sense if option <i>--scan-directories</i> is also given. If the files in the provided directories should be selected according to a specific name pattern (e.g. using wildcard matching), option <i>--scan-pattern</i> has to be used. Please note that this file pattern only applies to the files within the scanned directories, and, if any other patterns are specified on the command line outside the <i>--scan-pattern</i> option (e.g. in order to select further files), these do not apply to the specified directories.</p>
<p>Thus, the third of the above examples will recurse over directories IMAGES_1 and IMAGES_2 and transmit files that are contained in these two folders and all their subfolders (due to option <i>+r</i>). Additionally, <b>dcmsend</b> will transfer 'test.img' and all files with extension 'dcm' from the current working folder. Note that providing directory names without enabling option <i>+sd</i> does not make sense.</p> <h3>DICOM Conformance</h3>
<p>Basically, the <b>dcmsend</b> application supports all Storage SOP Classes as an SCU, including private ones. By default, the application checks the SOP Class UID of the DICOM file in order to make sure that only valid SOP instances are sent. With option <i>--no-uid-checks</i> this check can be disabled.</p>
<p>The <b>dcmsend</b> application also supports all Transfer Syntaxes that are defined in the DICOM standard. Private Transfer Syntaxes can only be used if the UID check is disabled with option <i>--no-uid-checks</i>. Please note, however, that only a limited number of Transfer Syntaxes are supported for converting them to the DICOM Default Transfer Syntax (Implicit VR Little Endian). With option <i>--list-decoders</i> the Transfer Syntaxes supported natively or by decoders are listed. The output typically looks like the following:</p>

<pre>Transfer Syntaxes supported natively:
- Little Endian Implicit
- Little Endian Explicit
- Big Endian Explicit
Transfer Syntaxes supported by decoders:
- Deflated Explicit VR Little Endian
- JPEG Baseline
- JPEG Extended, Process 2+4
- JPEG Spectral Selection, Non-hierarchical, Process 6+8
- JPEG Full Progression, Non-hierarchical, Process 10+12
- JPEG Lossless, Non-hierarchical, Process 14
- JPEG Lossless, Non-hierarchical, 1st Order Prediction
- JPEG-LS Lossless
- JPEG-LS Lossy (Near-lossless)
- RLE Lossless</pre>
<p>Since <b>dcmsend</b> tries to be as simple as possible for the user, by default Presentation Contexts might be proposed to the SCP that are strictly speaking 'illegal'. This is because, according to the DICOM standard, the SCU always has to propose the DICOM Default Transfer Syntax in at least one Presentation Context associated with each abstract syntax (i.e. SOP class). This requirement is waived if the SCU only has access to the SOP instance in lossy compressed form or if the decompressed pixel data would be too large to be encoded. With option <i>--no-illegal-proposal</i> the strict DICOM-conformant behavior can be enforced, i.e. no possibly illegal Presentation Context will be proposed but the corresponding SOP instance will be rejected (if needed). Please note, however, that the size of the decompressed pixel data is not checked.</p>
<p>The default Transfer Syntax for 'Lossless JPEG Compression', 'Lossy JPEG Compression' and so on are not always proposed as also required by the DICOM standard. The same limitation applies to other compression schemes. See DICOM PS 3.5 section 10 for details.</p> <h2>LOGGING</h2>
<p>The level of logging output of the various command line tools and underlying libraries can be specified by the user. By default, only errors and warnings are written to the standard error stream. Using option <i>--verbose</i> also informational messages like processing details are reported. Option <i>--debug</i> can be used to get more details on the internal activity, e.g. for debugging purposes. Other logging levels can be selected using option <i>--log-level</i>. In <i>--quiet</i> mode only fatal errors are reported. In such very severe error events, the application will usually terminate. For more details on the different logging levels, see documentation of module 'oflog'.</p>
<p>In case the logging output should be written to file (optionally with logfile rotation), to syslog (Unix) or the event log (Windows) option <i>--log-config</i> can be used. This configuration file also allows for directing only certain messages to a particular output stream and for filtering certain messages based on the module or application where they are generated. An example configuration file is provided in <i>&lt;etcdir&gt;/logger.cfg</i>.</p> <h2>COMMAND LINE</h2>
<p>All command line tools use the following notation for parameters: square brackets enclose optional values (0-1), three trailing dots indicate that multiple values are allowed (1-n), a combination of both means 0 to n values.</p>
<p>Command line options are distinguished from parameters by a leading '+' or '-' sign, respectively. Usually, order and position of command line options are arbitrary (i.e. they can appear anywhere). However, if options are mutually exclusive the rightmost appearance is used. This behavior conforms to the standard evaluation rules of common Unix shells.</p>
<p>In addition, one or more command files can be specified using an '@' sign as a prefix to the filename (e.g. <i>@command.txt</i>). Such a command argument is replaced by the content of the corresponding text file (multiple whitespaces are treated as a single separator unless they appear between two quotation marks) prior to any further evaluation. Please note that a command file cannot contain another command file. This simple but effective approach allows one to summarize common combinations of options/parameters and avoids longish and confusing command lines (an example is provided in file <i>&lt;datadir&gt;/dumppat.txt</i>).</p> <h2>EXIT CODES</h2>
<p>The <b>dcmsend</b> utility uses the following exit codes when terminating. This enables the user to check for the reason why the application terminated.</p> <h3>general</h3>
<pre>EXITCODE_NO_ERROR                         0
EXITCODE_COMMANDLINE_SYNTAX_ERROR         1</pre> <h3>input file errors</h3>
<pre>EXITCODE_CANNOT_READ_INPUT_FILE          20 (*)
EXITCODE_NO_INPUT_FILES                  21
EXITCODE_INVALID_INPUT_FILE              22
EXITCODE_NO_VALID_INPUT_FILES            23</pre> <h3>output file errors</h3>
<pre>EXITCODE_CANNOT_WRITE_OUTPUT_FILE        40 (*)
EXITCODE_CANNOT_WRITE_REPORT_FILE        43</pre> <h3>network errors</h3>
<pre>EXITCODE_CANNOT_INITIALIZE_NETWORK       60
EXITCODE_CANNOT_NEGOTIATE_ASSOCIATION    61
EXITCODE_CANNOT_SEND_REQUEST             62
EXITCODE_CANNOT_ADD_PRESENTATION_CONTEXT 65</pre>
<p>(*) Actually, these codes are currently not used by <b>dcmsend</b> but serve as a placeholder for the corresponding group of exit codes.</p> <h2>ENVIRONMENT</h2>
<p>The <b>dcmsend</b> utility will attempt to load DICOM data dictionaries specified in the <i>DCMDICTPATH</i> environment variable. By default, i.e. if the <i>DCMDICTPATH</i> environment variable is not set, the file <i>&lt;datadir&gt;/dicom.dic</i> will be loaded unless the dictionary is built into the application (default for Windows).</p>
<p>The default behavior should be preferred and the <i>DCMDICTPATH</i> environment variable only used when alternative data dictionaries are required. The <i>DCMDICTPATH</i> environment variable has the same format as the Unix shell <i>PATH</i> variable in that a colon (':') separates entries. On Windows systems, a semicolon (';') is used as a separator. The data dictionary code will attempt to load each file specified in the <i>DCMDICTPATH</i> environment variable. It is an error if no data dictionary can be loaded.</p> <h2>SEE ALSO</h2>
<p><b>dcmrecv</b>(1), <b><a href="/docs/linux/man/1-storescu/">storescu</a></b>(1), <b><a href="/docs/linux/man/1-storescp/">storescp</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2025 by OFFIS e.V., Escherweg 2, 26121 Oldenburg, Germany.</p>
