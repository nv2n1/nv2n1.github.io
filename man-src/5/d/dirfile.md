---
title: "dirfile(5)"
name: "dirfile"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dirfile/"
description: "dirfile – a filesystem-based database format for time-ordered binary data"
---

<p>dirfile – a filesystem-based database format for time-ordered binary data</p> <h2>DESCRIPTION</h2>
<p>The <i>dirfile</i> database format is designed to provide a fast, simple format for storing and reading binary time-ordered data. Dirfiles can be read using the GetData Library, which provides a reference implementaiton of these Standards.</p>
<p>The dirfile database is centred around one or more time-ordered data streams (a <i>time stream</i>). Each time stream is written to the filesystem in a separate file, as binary data. The name of these binary files correspond to the time stream's <i>field name</i>. Dirfiles support binary data fields for signed and unsigned integer types of 8 to 64 bits, as well as single and double precision floating-point real or complex data types.</p>
<p>Two time streams may have different constant sampling frequencies and mechanisms exist within the dirfile format to ensure these time streams remain properly sequenced in time.</p>
<p>To do this, the time streams in the dirfile are subdivided into <i>frames</i>. Each frame contains a fixed integer number of samples of each time stream. Two time streams in the same dirfile may have different numbers of samples per frame, but the number of samples per frame of any given time stream is fixed.</p>
<p>When synchronous retrieval of data from more than one time stream is required, position in the dirfile can be specified in frames, which will ensure synchronicity.</p>
<p>The binary files are all located in one ore more filesystem directories, rooted around a central directory, known as the <i>dirfile directory</i>. The dirfile as a whole may be referred to by its dirfile directory path.</p>
<p>Included in the dirfile along with the time streams is the <i>dirfile format specification</i>, which is one or more ASCII text files containing the dirfile database metadata. The primary file is the file called <b>format</b> located in the dirfile directory. This file and any additional files that it names, fully specify the dirfile's metadata. For the syntax of these files, see <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5).</p>
<p>Version 3 of the Dirfile Standards introduced the <i>large dirfile</i> extension. This extension added the ability to distribute the dirfile metadata among multiple files (called <i>fragments</i>) in addition to the <b>format</b> file, as well as the ability to house portions of the database in <i>subdirfiles</i>. These subdirfiles may be fully fledged dirfiles in their own right, but may also be contained within a larger, parent dirfile. See <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5) for information on specifying these subdirfiles.</p>
<p>In addition to the raw fields on disk, the dirfile format specification may also specify <i>derived fields</i> which are calculated by performing simple element-wise operations on one or more input fields. Derived fields behave identically to raw fields when read via GetData. See <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5) for a complete list of derived field types. Dirfiles may also contain both numerical and character string constant <i>scalar fields</i>, also further outlined in <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5).</p>
<p>Dirfiles are designed to be written to and read simultaneously. The dirfile specification dictates that one particular raw field (specified either explicitly or implicitly by the dirfile metadata) is to be used as the <i>reference field</i>: all other vector fields are assumed to have at least as many frames as the reference field has, and the size (in frames) of the reference field is used as the size of the dirfile as a whole.</p>
<p>Version 6 of the Dirfile Standards added the ability to encode the binary files on disk. Each <i>fragment</i> may have its own encoding scheme. Most commonly, encodings are used to compress the data files to same space. See <b><a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a></b>(5) for information on encoding schemes.</p>
 <h3>Complex Number Storage Format</h3>
<p>Version 7 of the Dirfile Standards added support for complex valued data. Two types of complex valued data are supported by the Dirfile Standards:</p>
<ul> <li>A 64-bit complex number consisting of a IEEE-754 standard 32-bit single precision floating point real part and a IEEE-754 standard 32-bit single precision floating point imaginary part, and</li> <li>A 128-bit complex number consisting of a IEEE-754 standard 64-bit double precision floating point real part and a IEEE-754 standard 64-bit double precision floating point imaginary part.</li>
</ul>
<p>No integer-type complex numbers are supported.</p>
<p>Unencoded complex numbers are stored on disk in &quot;Fortran order&quot;, that is with the IEEE-754 real part followed by the IEEE-754 imaginary part. The specified endianness of the two components follows that of purely real floating point numbers. Endianness does not affect the ordering of the real and imaginary parts. This format also conforms to the C99 and C++11 standards.</p>
<p>To aid in using complex valued data, dirfile field codes may contain a <i>representation suffix</i> which specifies a function to apply to the complex valued data to map it into purely real data. See <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5).</p>
 <h2>AUTHORS</h2>
<p>The Dirfile format was created by C. B. Netterfield &lt;netterfield@astro.utoronto.ca&gt;. It is now maintained by D. V. Wiebe &lt;getdata@ketiltrout.net&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a></b>(5), <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5)</p>
<p>For an introduction to the GetData Library reference implementation, see <b>gd_open</b>(3),<b>or</b> <b>gd_getdata</b>(3), or visit the GetData Project website: &lt;http://getdata.sourceforge.net/&gt;.</p>
