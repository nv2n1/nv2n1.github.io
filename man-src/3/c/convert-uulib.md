---
title: "Convert::UUlib(3)"
name: "convert-uulib"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-uulib/"
description: "Convert::UUlib – decode uu/xx/b64/mime/yenc/etc-encoded data from a massive number of files"
---

<p>Convert::UUlib – decode uu/xx/b64/mime/yenc/etc-encoded data from a massive number of files</p> <h2>SYNOPSIS</h2>
<pre><code> use Convert::UUlib ':all';
 
 # read all the files named on the commandline and decode them
 # into the CURRENT directory. See below for a longer example.
 LoadFile $_ for @ARGV;
 for my $uu (GetFileList) {
    if ($uu-&gt;state &amp; FILE_OK) {
      $uu-&gt;decode;
      print $uu-&gt;filename, "\n";
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module started as an interface to the uulib/uudeview library by Frank Pilhofer that can be used to decode all kinds of usenet (and other) binary messages.</p>
<p>After upstream abondoned the project, the library was continuously bugfixed and improved in this module, with major focuses on security fixes, correctness and speed (that does not mean that this library is considered safe with untrusted data, but it surely is safer than the original uudeview).</p>
<p>Read the file doc/library.pdf from the distribution for in-depth information about the C-library used in this interface, and the rest of this document and especially the non-trivial decoder program at the end.</p> <h2>EXPORTED CONSTANTS</h2> <h3>Action code constants</h3>
<pre>  ACT_IDLE      we don't do anything
  ACT_SCANNING  scanning an input file
  ACT_DECODING  decoding into a temp file
  ACT_COPYING   copying temp to target
  ACT_ENCODING  encoding a file
</pre> <h3>Message severity levels</h3>
<pre>  MSG_MESSAGE   just a message, nothing important
  MSG_NOTE      something that should be noticed
  MSG_WARNING   important msg, processing continues
  MSG_ERROR     processing has been terminated
  MSG_FATAL     decoder cannot process further requests
  MSG_PANIC     recovery impossible, app must terminate
</pre> <h3>Options</h3>
<pre>  OPT_VERSION   version number MAJOR.MINORplPATCH (ro)
  OPT_FAST      assumes only one part per file
  OPT_DUMBNESS  switch off the program's intelligence
  OPT_BRACKPOL  give numbers in [] higher precedence
  OPT_VERBOSE   generate informative messages
  OPT_DESPERATE try to decode incomplete files
  OPT_IGNREPLY  ignore RE:plies (off by default)
  OPT_OVERWRITE whether it's OK to overwrite ex. files
  OPT_SAVEPATH  prefix to save-files on disk
  OPT_IGNMODE   ignore the original file mode
  OPT_DEBUG     print messages with FILE/LINE info
  OPT_ERRNO     get last error code for RET_IOERR (ro)
  OPT_PROGRESS  retrieve progress information
  OPT_USETEXT   handle text messages
  OPT_PREAMB    handle Mime preambles/epilogues
  OPT_TINYB64   detect short B64 outside of Mime
  OPT_ENCEXT    extension for single-part encoded files
  OPT_REMOVE    remove input files after decoding (dangerous)
  OPT_MOREMIME  strict MIME adherence
  OPT_DOTDOT    &quot;..&quot;-unescaping has not yet been done on input files
  OPT_RBUF      set default read I/O buffer size in bytes
  OPT_WBUF      set default write I/O buffer size in bytes
  OPT_AUTOCHECK automatically check file list after every loadfile
</pre> <h3>Result/Error codes</h3>
<pre>  RET_OK        everything went fine
  RET_IOERR     I/O Error - examine errno
  RET_NOMEM     not enough memory
  RET_ILLVAL    illegal value for operation
  RET_NODATA    decoder didn't find any data
  RET_NOEND     encoded data wasn't ended properly
  RET_UNSUP     unsupported function (encoding)
  RET_EXISTS    file exists (decoding)
  RET_CONT      continue -- special from ScanPart
  RET_CANCEL    operation canceled
</pre> <h3>File States</h3>
<pre> This code is zero, i.e. &quot;false&quot;:
  UUFILE_READ   Read in, but not further processed
 The following state codes are or'ed together:
  FILE_MISPART  Missing Part(s) detected
  FILE_NOBEGIN  No 'begin' found
  FILE_NOEND    No 'end' found
  FILE_NODATA   File does not contain valid uudata
  FILE_OK       All Parts found, ready to decode
  FILE_ERROR    Error while decoding
  FILE_DECODED  Successfully decoded
  FILE_TMPFILE  Temporary decoded file exists
</pre> <h3>Encoding types</h3>
<pre>  UU_ENCODED    UUencoded data
  B64_ENCODED   Mime-Base64 data
  XX_ENCODED    XXencoded data
  BH_ENCODED    Binhex encoded
  PT_ENCODED    Plain-Text encoded (MIME)
  QP_ENCODED    Quoted-Printable (MIME)
  YENC_ENCODED  yEnc encoded (non-MIME)
</pre> <h2>EXPORTED FUNCTIONS</h2> <h3>Initializing and cleanup</h3>
<p>Initialize is automatically called when the module is loaded and allocates quite a small amount of memory for todays machines ;) CleanUp releases that again.</p>
<p>On my machine, a fairly complete decode with DBI backend needs about 10MB RSS to decode 20000 files.</p>
<dl> 
<dt>CleanUp</dt> 
<dd>Release memory, file items and clean up files. Should be called after a decoidng run, if you want to start a new one.</dd>
</dl> <h3>Setting and querying options</h3>
<dl> 
<dt>$option = GetOption OPT_xxx</dt> 
 
<dt>SetOption OPT_xxx, opt-value</dt> 

</dl>
<p>See the &quot;OPT_xxx&quot; constants above to see which options exist.</p> <h3>Setting various callbacks</h3>
<dl> 
<dt>SetMsgCallback [callback-function]</dt> 
 
<dt>SetBusyCallback [callback-function]</dt> 
 
<dt>SetFileCallback [callback-function]</dt> 
 
<dt>SetFNameFilter [callback-function]</dt> 

</dl> <h3>Call the currently selected FNameFilter</h3>
<dl> 
<dt>$file = FNameFilter $file</dt> 

</dl> <h3>Loading sourcefiles, optionally fuzzy merge and start decoding</h3>
<dl> 
<dt>($retval, $count) = LoadFile $fname, [$id, [$delflag, [$partno]]]</dt> 
<dd>Load the given file and scan it for encoded contents. Optionally tag it with the given id, and if $delflag is true, delete the file after it is no longer necessary. If you are certain of the part number, you can specify it as the last argument. <p>A better (usually faster) way of doing this is using the &quot;SetFNameFilter&quot; functionality.</p> </dd> 
<dt>$retval = Smerge $pass</dt> 
<dd>If you are desperate, try to call &quot;Smerge&quot; with increasing $pass values, beginning at 0, to try to merge parts that usually would not have been merged. <p>Most probably this will result in garbled files, so never do this by default, except:</p> <p>If the &quot;OPT_AUTOCHECK&quot; option has been disabled (by default it is enabled) to speed up file loading, then you <i>have</i> to call &quot;Smerge -1&quot; after loading all files as an additional pre-pass (which is normally done by &quot;LoadFile&quot;).</p> </dd> 
<dt>$item = GetFileListItem $item_number</dt> 
<dd>Return the $item structure for the $item_number'th found file, or &quot;undef&quot; of no file with that number exists. <p>The first file has number 0, and the series has no holes, so you can iterate over all files by starting with zero and incrementing until you hit &quot;undef&quot;.</p> <p>This function has to walk the linear list of fils on each access, so if you want to iterate over all items, it is usually faster to use &quot;GetFileList&quot;.</p> </dd> 
<dt>@items = GetFileList</dt> 
<dd>Similar to &quot;GetFileListItem&quot;, but returns all files in one go, which is very much faster for large number of items, and has no drawbacks when used for a small number of items.</dd>
</dl> <h3>Decoding files</h3>
<dl> 
<dt>$retval = $item-&gt;rename ($newname)</dt> 
<dd>Change the ondisk filename where the decoded file will be saved.</dd> 
<dt>$retval = $item-&gt;decode_temp</dt> 
<dd>Decode the file into a temporary location, use &quot;$item-&gt;infile&quot; to retrieve the temporary filename.</dd> 
<dt>$retval = $item-&gt;remove_temp</dt> 
<dd>Remove the temporarily decoded file again.</dd> 
<dt>$retval = $item-&gt;decode ([$target_path])</dt> 
<dd>Decode the file to its destination, or the given target path.</dd> 
<dt>$retval = $item-&gt;info (callback-function)</dt> 

</dl> <h3>Querying (and setting) item attributes</h3>
<dl> 
<dt>$state = $item-&gt;state</dt> 
 
<dt>$mode = $item-&gt;mode ([newmode])</dt> 
 
<dt>$uudet = $item-&gt;uudet</dt> 
 
<dt>$size = $item-&gt;size</dt> 
 
<dt>$filename = $item-&gt;filename ([newfilename})</dt> 
 
<dt>$subfname = $item-&gt;subfname</dt> 
 
<dt>$mimeid = $item-&gt;mimeid</dt> 
 
<dt>$mimetype = $item-&gt;mimetype</dt> 
 
<dt>$binfile = $item-&gt;binfile</dt> 

</dl> <h3>Information about source parts</h3>
<dl> 
<dt>$parts = $item-&gt;parts</dt> 
<dd>Return information about all parts (source files) used to decode the file as a list of hashrefs with the following structure:  <pre> {
   partno   =&gt; &lt;integer describing the part number, starting with 1&gt;,
   # the following member sonly exist when they contain useful information
   sfname   =&gt; &lt;local pathname of the file where this part is from&gt;,
   filename =&gt; &lt;the ondisk filename of the decoded file&gt;,
   subfname =&gt; &lt;used to cluster postings, possibly the posting filename&gt;,
   subject  =&gt; &lt;the subject of the posting/mail&gt;,
   origin   =&gt; &lt;the possible source (From) address&gt;,
   mimetype =&gt; &lt;the possible mimetype of the decoded file&gt;,
   mimeid   =&gt; &lt;the id part of the Content-Type&gt;,
 }
    </pre> <p>Usually you are interested mostly the &quot;sfname&quot; and possibly the &quot;partno&quot; and &quot;filename&quot; members.</p> </dd>
</dl> <h3>Functions below are not documented and not very well tested - feedback welcome</h3>
<pre>  QuickDecode
  EncodeMulti
  EncodePartial
  EncodeToStream
  EncodeToFile
  E_PrepSingle
  E_PrepPartial
</pre> <h3>EXTENSION FUNCTIONS</h3>
<p>Functions found in this module but not documented in the uulib documentation:</p>
<dl> 
<dt>$msg = straction ACT_xxx</dt> 
<dd>Return a human readable string representing the given action code.</dd> 
<dt>$msg = strerror RET_xxx</dt> 
<dd>Return a human readable string representing the given error code.</dd> 
<dt>$str = strencoding xxx_ENCODED</dt> 
<dd>Return the name of the encoding type as a string.</dd> 
<dt>$str = strmsglevel MSG_xxx</dt> 
<dd>Returns the message level as a string.</dd> 
<dt>SetFileNameCallback $cb</dt> 
<dd>Sets (or queries) the FileNameCallback, which is called whenever the decoding library can't find a filename and wants to extract a filename from the subject line of a posting. The callback will be called with two arguments, the subject line and the current candidate for the filename. The latter argument can be &quot;undef&quot;, which means that no filename could be found (and likely no one exists, so it is safe to also return &quot;undef&quot; in this case). If it doesn't return anything (not even &quot;undef&quot;!), then nothing happens, so this is a no-op callback:  <pre>   sub cb {
      return ();
   }
    </pre> <p>If it returns &quot;undef&quot;, then this indicates that no filename could be found. In all other cases, the return value is taken to be the filename.</p> <p>This is a slightly more useful callback:</p>  <pre>  sub cb {
     return unless $_[1]; # skip &quot;Re:&quot;-plies et al.
     my ($subject, $filename) = @_;
     # if we find some *.rar, take it
     return $1 if $subject =~ /(\w+\.rar)/;
     # otherwise just pass what we have
     return ();
  }
    </pre> </dd>
</dl> <h2>LARGE EXAMPLE DECODER</h2>
<p>The general workflow for decoding is like this:</p>
<dl> 
<dt>1. Configure options with &quot;SetOption&quot; or &quot;SetXXXCallback&quot;.</dt> 
 
<dt>2. Load all source files with &quot;LoadFile&quot;.</dt> 
 
<dt>3. Optionally &quot;Smerge&quot;.</dt> 
 
<dt>4. Iterate over all &quot;GetFileList&quot; items (i.e. result files).</dt> 
 
<dt>5. &quot;CleanUp&quot; to delete files and free items.</dt> 

</dl>
<p>What follows is the file &quot;example-decoder&quot; from the distribution that illustrates the above worklfow in a non-trivial example.</p>

<pre>   #!/usr/bin/perl
   # decode all the files in the directory uusrc/ and copy
   # the resulting files to uudst/
   use Convert::UUlib ':all';
   sub namefilter {
      my ($path) = @_;
      $path=~s/^.*[\/\\]//;
      $path
   }
   sub busycb {
      my ($action, $curfile, $partno, $numparts, $percent, $fsize) = @_;
      $_[0]=straction($action);
      print &quot;busy_callback(&quot;, (join &quot;,&quot;,@_), &quot;)\n&quot;;
      0
   }
   SetOption OPT_RBUF, 128*1024;
   SetOption OPT_WBUF, 1024*1024;
   SetOption OPT_IGNMODE, 1;
   SetOption OPT_IGNMODE, 1;
   SetOption OPT_VERBOSE, 1;
   SetOption OPT_AUTOCHK, 0;
   # show the three ways you can set callback functions. I normally
   # prefer the one with the sub inplace.
   SetFNameFilter \&amp;namefilter;
   SetBusyCallback &quot;busycb&quot;, 333;
   SetMsgCallback sub {
      my ($msg, $level) = @_;
      print uc strmsglevel $_[1], &quot;: $msg\n&quot;;
   };
   # the following non-trivial FileNameCallback takes care
   # of some subject lines not detected properly by uulib:
   SetFileNameCallback sub {
      return unless $_[1]; # skip &quot;Re:&quot;-plies et al.
      local $_ = $_[0];
      # the following rules are rather effective on some newsgroups,
      # like alt.binaries.games.anime, where non-mime, uuencoded data
      # is very common
      # if we find some *.rar, take it as the filename
      return $1 if /(\S{3,}\.(?:[rstuvwxyz]\d\d|rar))\s/i;
      # one common subject format
      return $1 if /- &quot;(.{2,}?\..+?)&quot; (?:yenc )?\(\d+\/\d+\)/i;
      # - filename.par (04/55)
      return $1 if /- &quot;?(\S{3,}\.\S+?)&quot;? (?:yenc )?\(\d+\/\d+\)/i;
      # - (xxx) No. 1 sayuri81.jpg 756565 bytes
      # - (20 files) No.17 Roseanne.jpg [2/2]
      return $1 if /No\.[ 0-9]+ (\S+\....) (?:\d+ bytes )?\[/;
      # try to detect some common forms of filenames
      return $1 if /([a-z0-9_\-+.]{3,}\.[a-z]{3,4}(?:.\d+))/i;
      # otherwise just pass what we have
      ()
   };
   # now read all files in the directory uusrc/*
   for (&lt;uusrc/*&gt;) {
      my ($retval, $count) = LoadFile ($_, $_, 1);
      print &quot;file($_), status(&quot;, strerror $retval, &quot;) parts($count)\n&quot;;
   }
   Smerge -1;
   SetOption OPT_SAVEPATH, &quot;uudst/&quot;;
   # now wade through all files and their source parts
   for my $uu (GetFileList) {
      print &quot;file &quot;, $uu-&gt;filename, &quot;\n&quot;;
      print &quot; state &quot;, $uu-&gt;state, &quot;\n&quot;;
      print &quot; mode &quot;, $uu-&gt;mode, &quot;\n&quot;;
      print &quot; uudet &quot;, strencoding $uu-&gt;uudet, &quot;\n&quot;;
      print &quot; size &quot;, $uu-&gt;size, &quot;\n&quot;;
      print &quot; subfname &quot;, $uu-&gt;subfname, &quot;\n&quot;;
      print &quot; mimeid &quot;, $uu-&gt;mimeid, &quot;\n&quot;;
      print &quot; mimetype &quot;, $uu-&gt;mimetype, &quot;\n&quot;;
      # print additional info about all parts
      print &quot; parts&quot;;
      for ($uu-&gt;parts) {
         for my $k (sort keys %$_) {
            print &quot; $k=$_-&gt;{$k}&quot;;
         }
         print &quot;\n&quot;;
      }
      $uu-&gt;remove_temp;
      if (my $err = $uu-&gt;decode) {
         print &quot; ERROR &quot;, strerror $err, &quot;\n&quot;;
      } else {
         print &quot; successfully saved as uudst/&quot;, $uu-&gt;filename, &quot;\n&quot;;
      }
   }
   print &quot;cleanup...\n&quot;;
   CleanUp;
</pre> <h2>PERLMULTICORE SUPPORT</h2>
<p>This module supports the perlmulticore standard (see &lt;http://perlmulticore.schmorp.de/&gt; for more info) for the following functions - generally these are functions accessing the disk and/or using considerable CPU time:</p>

<pre>   LoadFile
   $item-&gt;decode
   $item-&gt;decode_temp
   $item-&gt;remove_temp
   $item-&gt;info
</pre>
<p>The perl interpreter will be reacquired/released on every callback invocation, so for performance reasons, callbacks should be avoided if that is costly.</p>
<p>Future versions might enable multicore support for more functions.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The original uulib library this module uses was written at a time when main memory was measured in megabytes and buffer overflows as a security thing didn't exist. While a lot of security fixes have been applied over the years (including some defense in depth mechanism that can shield against a lot of as-of-yet undetected bugs), using this library for security purposes requires care.</p>
<p>Likewise, file sizes when the uulib library was written were tiny compared to today, so do not expect this library to handle files larger than 2GB.</p>
<p>Lastly, this module uses a very &quot;C-like&quot; interface, which means it doesn't protect you from invalid points as you might expect from &quot;more perlish&quot; modules - for example, accessing a file item object after callinbg &quot;CleanUp&quot; will likely result in crashes, memory corruption, or worse.</p> <h2>AUTHOR</h2>
<p>Marc Lehmann &lt;schmorp@schmorp.de&gt;, the original uulib library was written by Frank Pilhofer &lt;fp@informatik.uni-frankfurt.de&gt;, and later heavily bugfixed by Marc Lehmann.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), uudeview homepage at &lt;http://www.fpx.de/fp/Software/UUDeview/&gt;.</p>
