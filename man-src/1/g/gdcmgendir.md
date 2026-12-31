---

title: "gdcmgendir(1)"
name: "gdcmgendir"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmgendir/"
description: "gdcmgendir – Tool to generate a DICOMDIR file from a File-Set."
---

<p>gdcmgendir – Tool to generate a DICOMDIR file from a File-Set.</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmgendir [options] file-in file-out</code></pre> <h2>PARAMETERS</h2> <pre>file-in   DICOM input filename
file-out  DICOM output filename</pre> <h2>OPTIONS</h2> <h3>Parameters</h3>  <h3>specific options</h3> <pre>  -i --input              DICOM filename or directory
  -o --output             DICOM filename or directory
  -r --recursive          recursive.
     --descriptor         descriptor.
     --root-uid           Root UID.</pre> <h3>general options</h3> <pre>  -h   --help
         print this help text and exit
  -v   --version
         print version information and exit
  -V   --verbose
         verbose mode (warning+error).
  -W   --warning
         warning mode, print warning information
  -E   --error
         error mode, print error information
  -D   --debug
         debug mode, print debug information</pre> <h3>environment variable</h3> <pre>  GDCM_ROOT_UID Root UID</pre>  <h2>NOTE</h2>
<p>One may have to run some preliminary steps in order to get gdcmgendir to generate the DICOMDIR file. Namely two steps:</p>

<p>•Batch renaming of the DICOM filename into something compatible with ISO 9660 filename convention</p>

<p>•Convert all DICOM file into the Explicit VR Little Endian Uncompressed (1.2.840.10008.1.2.1)</p>
<p>Step 1. can be solved in a numerous way. Eg. on UNIX environment this could either be solved using the mkisofs command line tool. Filenames should not contains any extension since the VR CS does not allow for the '.' character. Only upper case, digit 0-9, the space ' ' and the underscore '_' character are valid in VR CS, with a maximum of 8 bytes. Another simple tool that can be handy is 'rename' in conjunction with 'basename'.</p>
<p>Step 2. can simply be achieved using the gdcmconv command line tool:</p>
 <pre>  $ for i in `ls IMG*`; do gdcmconv --raw --force $i /tmp/out/$i; done</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmconv/">gdcmconv</a></b>(1), <b><a href="/docs/linux/man/1-gdcmanon/">gdcmanon</a></b>(1), <b><a href="/docs/linux/man/1-rename/">rename</a></b>(1), <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>
