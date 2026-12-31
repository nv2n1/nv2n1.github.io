---

title: "lbunzip2(1)"
name: "lbunzip2"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lbunzip2/"
description: "lbzip2 – parallel bzip2 utility"
---

<p>lbzip2 – parallel bzip2 utility</p>
 <h2>SYNOPSIS</h2>
<p>lbzip2|bzip2 [-n WTHRS] [-k|-c|-t] [-d] [-1 .. -9] [-f] [-s] [-u] [-v] [-S] [ FILE ... ]</p><p>lbunzip2|bunzip2 [-n WTHRS] [-k|-c|-t] [-z] [-f] [-s] [-u] [-v] [-S] [ FILE ... ]</p><p>lbzcat|bzcat [-n WTHRS] [-z] [-f] [-s] [-u] [-v] [-S] [ FILE ... ]</p><p>lbzip2|bzip2|lbunzip2|bunzip2|lbzcat|bzcat -h</p><h2>DESCRIPTION</h2>
<p>Compress or decompress <i>FILE</i> operands or standard input to regular files or standard output using the Burrows-Wheeler block-sorting text compression algorithm. The <b>lbzip2</b> utility employs multiple threads and an input-bound splitter even when decompressing <b>.bz2</b> files created by standard bzip2.</p>
<p>Compression is generally considerably better than that achieved by more conventional LZ77/LZ78-based compressors, and competitive with all but the best of the PPM family of statistical compressors.</p>
<p>Compression is always performed, even if the compressed file is slightly larger than the original. The worst case expansion is for files of zero length, which expand to fourteen bytes. Random data (including the output of most file compressors) is coded with asymptotic expansion of around 0.5%.</p>
<p>The command-line options are deliberately very similar to those of <b>bzip2</b> and <b>gzip</b>, but they are not identical.</p>

 <h2>INVOCATION</h2>
<p>The default mode of operation is compression. If the utility is invoked as <b>lbunzip2</b> or <b>bunzip2</b>, the mode is switched to decompression. Calling the utility as <b>lbzcat</b> or <b>bzcat</b> selects decompression, with the decompressed byte-stream written to standard output.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n </b><i>WTHRS</i></dt> 
<dd>Set the number of (de)compressor threads to <i>WTHRS</i>. If this option is not specified, <b>lbzip2</b> tries to query the system for the number of online processors (if both the compilation environment and the execution environment support that), or exits with an error (if it's unable to determine the number of processors online).  </dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Don't remove <i>FILE</i> operands after successful (de)compression. Open regular input files with more than one link.  </dd> 
<dt><b>-c</b>, <b>--stdout</b></dt> 
<dd>Write output to standard output, even when <i>FILE</i> operands are present. Implies <b>-k</b> and excludes <b>-t</b>.  </dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>Test decompression; discard output instead of writing it to files or standard output. Implies <b>-k</b> and excludes <b>-c</b>. Roughly equivalent to passing <b>-c</b> and redirecting standard output to the bit bucket.  </dd> 
<dt><b>-d</b>, <b>--decompress</b></dt> 
<dd>Force decompression over the mode of operation selected by the invocation name.  </dd> 
<dt><b>-z</b>, <b>--compress</b></dt> 
<dd>Force compression over the mode of operation selected by the invocation name.  </dd> 
<dt><b>-1</b> .. <b>-9</b></dt> 
<dd>Set the compression block size to 100K .. 900K, in 100K increments. Ignored during decompression. See also the BLOCK SIZE section below.  </dd> 
<dt><b>--fast</b></dt> 
<dd>Alias for <b>-1</b>.  </dd> 
<dt><b>--best</b></dt> 
<dd>Alias for <b>-9</b>. This is the default.  </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Open non-regular input files. Open input files with more than one link, breaking links when <b>-k</b> isn't specified in addition. Try to remove each output file before opening it. By default <b>lbzip2</b> will not overwrite existing files; if you want this to happen, you should specify <b>-f</b>. If <b>-c</b> and <b>-d</b> are also given don't reject files not in bzip2 format, just copy them without change; without <b>-f lbzip2</b> would stop after reaching a file that is not in bzip2 format.  </dd> 
<dt><b>-s</b>, <b>--small</b></dt> 
<dd>Reduce memory usage at cost of performance.  </dd> 
<dt><b>-u</b>, <b>--sequential</b></dt> 
<dd>Perform splitting input blocks sequentially. This may improve compression ratio and decrease CPU usage, but will degrade scalability.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be more verbose. Print more detailed information about (de)compression progress to standard error: before processing each file, print a message stating the names of input and output files; during (de)compression, print a rough percentage of completeness and estimated time of arrival (only if standard error is connected to a terminal); after processing each file print a message showing compression ratio, space savings, total compression time (wall time) and average (de)compression speed (bytes of plain data processed per second).  </dd> 
<dt><b>-S</b></dt> 
<dd>Print condition variable statistics to standard error for each completed (de)compression operation. Useful in profiling.  </dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--repetitive-fast</b>, <b>--repetitive-best</b>, <b>--exponential</b></dt> 
<dd>Accepted for compatibility with <b>bzip2</b>, otherwise ignored.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help on command-line usage on standard output and exit successfully.  </dd> 
<dt><b>-L</b>, <b>--license</b>, <b>-V</b>, <b>--version</b></dt> 
<dd>Print license and version information on standard output and exit successfully.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>LBZIP2</i>, <i>BZIP2</i>, <i>BZIP</i></dt> 
<dd>Before parsing the command line, lbzip2 inserts the contents of these variables, in the order specified, between the invocation name and the rest of the command line. Tokens are separated by spaces and tabs, which cannot be escaped.   </dd>
</dl> <h2>OPERANDS</h2>
<dl> 
<dt><i>FILE</i></dt> 
<dd>Specify files to compress or decompress. <p><i>FILE</i>s with <b>.bz2</b>, <b>.tbz</b>, <b>.tbz2</b> and <b>.tz2</b> name suffixes will be skipped when compressing. When decompressing, <b>.bz2</b> suffixes will be removed in output filenames; <b>.tbz</b>, <b>.tbz2</b> and <b>.tz2</b> suffixes will be replaced by <b>.tar</b>; other filenames will be suffixed with <b>.out</b>. If an <b>INT</b> or <b>TERM</b> signal is delivered to <b>lbzip2</b>, then it removes the regular output file currently open before exiting.</p> <p>If no FILE is given, lbzip2 works as a filter, processing standard input to standard output. In this case, <b>lbzip2</b> will decline to write compressed output to a terminal (or read compressed input from a terminal), as this would be entirely incomprehensible and therefore pointless.</p>   </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>if <b>lbzip2</b> finishes successfully. This presumes that whenever it tries, <b>lbzip2</b> never fails to write to standard error.  </dd> 
<dt><b>1</b></dt> 
<dd>if <b>lbzip2</b> encounters a fatal error.  </dd> 
<dt><b>4</b></dt> 
<dd>if <b>lbzip2</b> issues warnings without encountering a fatal error. This presumes that whenever it tries, <b>lbzip2</b> never fails to write to standard error.  </dd> 
<dt><b>SIGPIPE</b>, <b>SIGXFSZ</b></dt> 
<dd>if <b>lbzip2</b> intends to exit with status <b>1</b> due to any fatal error, but any such signal with inherited <b>SIG_DFL</b> action was generated for <b>lbzip2</b> previously, then <b>lbzip2</b> terminates by way of one of said signals, after cleaning up any interrupted output file.  </dd> 
<dt><b>SIGABRT</b></dt> 
<dd>if a runtime assertion fails (i.e. <b>lbzip2</b> detects a bug in itself). Hopefully whoever compiled your binary wasn't bold enough to <b>#define NDEBUG</b>.  </dd> 
<dt><b>SIGINT</b>, <b>SIGTERM</b></dt> 
<dd><b>lbzip2</b> catches these signals so that it can remove an interrupted output file. In such cases, <b>lbzip2</b> exits by re-raising (one of) the received signal(s).   </dd>
</dl> <h2>BLOCK SIZE</h2>
<p><b>lbzip2</b> compresses large files in blocks. It can operate at various block sizes, ranging from 100k to 900k in 100k steps, and it allocates only as much memory as it needs to. The block size affects both the compression ratio achieved, and the amount of memory needed both for compression and decompression. Compression and decompression speed is virtually unaffected by block size, provided that the file being processed is large enough to be split among all worker threads.</p>
<p>The flags <b>-1</b> through <b>-9</b> specify the block size to be 100,000 bytes through 900,000 bytes (the default) respectively. At decompression-time, the block size used for compression is read from the compressed file -- the flags <b>-1</b> to <b>-9</b> are irrelevant to and so ignored during decompression.</p>
<p>Larger block sizes give rapidly diminishing marginal returns; most of the compression comes from the first two or three hundred k of block size, a fact worth bearing in mind when using <b>lbzip2</b> on small machines. It is also important to appreciate that the decompression memory requirement is set at compression-time by the choice of block size. In general you should try and use the largest block size memory constraints allow.</p>
<p>Another significant point applies to small files. By design, only one of <b>lbzip2</b>'s worker threads can work on a single block. This means that if the number of blocks in the compressed file is less than the number of processors online, then some of worker threads will remain idle for the entire time. Compressing small files with smaller block sizes can therefore significantly increase both compression and decompression speed. The speed difference is more noticeable as the number of CPU cores grows.</p>

 <h2>ERROR HANDLING</h2>
<p>Dealing with error conditions is the least satisfactory aspect of <b>lbzip2</b>. The policy is to try and leave the filesystem in a consistent state, then quit, even if it means not processing some of the files mentioned in the command line.</p>
<p>`A consistent state' means that a file exists either in its compressed or uncompressed form, but not both. This boils down to the rule `delete the output file if an error condition occurs, leaving the input intact'. Input files are only deleted when we can be pretty sure the output file has been written and closed successfully.</p>

 <h2>RESOURCE ALLOCATION</h2>
<p><b>lbzip2</b> needs various kinds of system resources to operate. Those include memory, threads, mutexes and condition variables. The policy is to simply give up if a resource allocation failure occurs.</p>
<p>Resource consumption grows linearly with number of worker threads. If <b>lbzip2</b> fails because of lack of some resources, decreasing number of worker threads may help. It would be possible for <b>lbzip2</b> to try to reduce number of worker threads (and hence the resource consumption), or to move on to subsequent files in the hope that some might need less resources, but the complications for doing this seem more trouble than they are worth.</p>

 <h2>DAMAGED FILES</h2>
<p><b>lbzip2</b> attempts to compress data by performing several non-trivial transformations on it. Every compression of a file implies an assumption that the compressed file can be decompressed to reproduce the original. Great efforts in design, coding and testing have been made to ensure that this program works correctly. However, the complexity of the algorithms, and, in particular, the presence of various special cases in the code which occur with very low but non-zero probability make it very difficult to rule out the possibility of bugs remaining in the program. That is not to say this program is inherently unreliable. Indeed, I very much hope the opposite is true -- <b>lbzip2</b> has been carefully constructed and extensively tested.</p>
<p>As a self-check for your protection, <b>lbzip2</b> uses 32-bit CRCs to make sure that the decompressed version of a file is identical to the original. This guards against corruption of the compressed data, and against undiscovered bugs in <b>lbzip2</b> (hopefully unlikely). The chances of data corruption going undetected is microscopic, about one chance in four billion for each file processed. Be aware, though, that the check occurs upon decompression, so it can only tell you that that something is wrong.</p>
<p>CRCs can only detect corrupted files, they can't help you recover the original, uncompressed data. However, because of the block nature of the compression algorithm, it may be possible to recover some parts of the damaged file, even if some blocks are destroyed.</p>

 <h2>BUGS</h2>
<p>Separate input files don't share worker threads; at most one input file is worked on at any moment.</p>

 <h2>AUTHORS</h2>
<p><b>lbzip2</b> was originally written by Laszlo Ersek &lt;lacos@caesar.elte.hu&gt;, http://lacos.hu/. Versions 2.0 and later were written by Mikolaj Izdebski.</p>

 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011, 2012, 2013 Mikolaj Izdebski <br/> Copyright (C) 2008, 2009, 2010 Laszlo Ersek <br/> Copyright (C) 1996 Julian Seward</p>
<p>This manual page is part of lbzip2, version 2.5. lbzip2 is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>lbzip2 is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with lbzip2. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

 <h2>THANKS</h2>
<p>Adam Maulis at ELTE IIG; Julian Seward; Paul Sladen; Michael Thomas from Caltech HEP; Bryan Stillwell; Zsolt Bartos-Elekes; Imre Csatlos; Gabor Kovesdan; Paul Wise; Paolo Bonzini; Department of Electrical and Information Engineering at the University of Oulu; Yuta Mori.</p>

 <h2>SEE ALSO</h2>
<dl> 
<dt><b>lbzip2</b> home page</dt> 
<dd>http://lbzip2.org/  </dd> 
<dt><b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1)</dt> 
<dd>http://www.bzip.org/  </dd> 
<dt><b><a href="/docs/linux/man/1-pbzip2/">pbzip2</a></b>(1)</dt> 
<dd>http://compression.ca/pbzip2/  </dd> 
<dt><b>bzip2smp</b>(1)</dt> 
<dd>http://bzip2smp.sourceforge.net/  </dd> 
<dt><b>smpbzip2</b>(1)</dt> 
<dd>http://home.student.utwente.nl/n.werensteijn/smpbzip2/  </dd> 
<dt><b>dbzip2</b>(1)</dt> 
<dd>http://www.mediawiki.org/wiki/Dbzip2  </dd> 
<dt><b><a href="/docs/linux/man/1-p7zip/">p7zip</a></b>(1)</dt> 
<dd>http://p7zip.sourceforge.net/</dd>
</dl>
