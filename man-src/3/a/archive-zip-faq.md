---
title: "Archive::Zip::FAQ(3)"
name: "archive-zip-faq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-zip-faq/"
description: "Archive::Zip::FAQ – Answers to a few frequently asked questions about Archive::Zip"
---

<p>Archive::Zip::FAQ – Answers to a few frequently asked questions about Archive::Zip</p> <h2>DESCRIPTION</h2>
<p>It seems that I keep answering the same questions over and over again. I assume that this is because my documentation is deficient, rather than that people don't read the documentation.</p>
<p>So this FAQ is an attempt to cut down on the number of personal answers I have to give. At least I can now say &quot;You <i>did</i> read the FAQ, right?&quot;.</p>
<p>The questions are not in any particular order. The answers assume the current version of Archive::Zip; some of the answers depend on newly added/fixed functionality.</p> <h2>Install problems on RedHat 8 or 9 with Perl 5.8.0</h2>
<p><b>Q:</b> Archive::Zip won't install on my RedHat 9 system! It's broke!</p>
<p><b>A:</b> This has become something of a FAQ. Basically, RedHat broke some versions of Perl by setting LANG to UTF8. They apparently have a fixed version out as an update.</p>
<p>You might try running CPAN or creating your Makefile after exporting the LANG environment variable as</p>
<p>&quot;LANG=C&quot;</p>
<p>&lt;https://bugzilla.redhat.com/bugzilla/show_bug.cgi?id=87682&gt;</p> <h2>Why is my zip file so big?</h2>
<p><b>Q:</b> My zip file is actually bigger than what I stored in it! Why?</p>
<p><b>A:</b> Some things to make sure of:</p>
<dl> 
<dt>Make sure that you are requesting COMPRESSION_DEFLATED if you are storing strings.</dt> 
<dd>$member-&gt;desiredCompressionMethod( COMPRESSION_DEFLATED );</dd> 
<dt>Don't make lots of little files if you can help it.</dt> 
<dd>Since zip computes the compression tables for each member, small members without much entropy won't compress well. Instead, if you've got lots of repeated strings in your data, try to combine them into one big member.</dd> 
<dt>Make sure that you are requesting COMPRESSION_STORED if you are storing things that are already compressed.</dt> 
<dd>If you're storing a .zip, .jpg, .mp3, or other compressed file in a zip, then don't compress them again. They'll get bigger.</dd>
</dl> <h2>Sample code?</h2>
<p><b>Q:</b> Can you send me code to do (whatever)?</p>
<p><b>A:</b> Have you looked in the &quot;examples/&quot; directory yet? It contains:</p>
<dl> 
<dt>examples/calcSizes.pl -- How to find out how big a Zip file will be before writing it</dt> 
 
<dt>examples/copy.pl -- Copies one Zip file to another</dt> 
 
<dt>examples/extract.pl -- extract file(s) from a Zip</dt> 
 
<dt>examples/mailZip.pl -- make and mail a zip file</dt> 
 
<dt>examples/mfh.pl -- demo for use of MockFileHandle</dt> 
 
<dt>examples/readScalar.pl -- shows how to use IO::Scalar as the source of a Zip read</dt> 
 
<dt>examples/selfex.pl -- a brief example of a self-extracting Zip</dt> 
 
<dt>examples/unzipAll.pl -- uses Archive::Zip::Tree to unzip an entire Zip</dt> 
 
<dt>examples/updateZip.pl -- shows how to read/modify/write a Zip</dt> 
 
<dt>examples/updateTree.pl -- shows how to update a Zip in place</dt> 
 
<dt>examples/writeScalar.pl -- shows how to use IO::Scalar as the destination of a Zip write</dt> 
 
<dt>examples/writeScalar2.pl -- shows how to use IO::String as the destination of a Zip write</dt> 
 
<dt>examples/zip.pl -- Constructs a Zip file</dt> 
 
<dt>examples/zipcheck.pl -- One way to check a Zip file for validity</dt> 
 
<dt>examples/zipinfo.pl -- Prints out information about a Zip archive file</dt> 
 
<dt>examples/zipGrep.pl -- Searches for text in Zip files</dt> 
 
<dt>examples/ziptest.pl -- Lists a Zip file and checks member CRCs</dt> 
 
<dt>examples/ziprecent.pl -- Puts recent files into a zipfile</dt> 
 
<dt>examples/ziptest.pl -- Another way to check a Zip file for validity</dt> 

</dl> <h2>Can't Read/modify/write same Zip file</h2>
<p><b>Q:</b> Why can't I open a Zip file, add a member, and write it back? I get an error message when I try.</p>
<p><b>A:</b> Because Archive::Zip doesn't (and can't, generally) read file contents into memory, the original Zip file is required to stay around until the writing of the new file is completed.</p>
<p>The best way to do this is to write the Zip to a temporary file and then rename the temporary file to have the old name (possibly after deleting the old one).</p>
<p>Archive::Zip v1.02 added the archive methods &quot;overwrite()&quot; and &quot;overwriteAs()&quot; to do this simply and carefully.</p>
<p>See &quot;examples/updateZip.pl&quot; for an example of this technique.</p> <h2>File creation time not set</h2>
<p><b>Q:</b> Upon extracting files, I see that their modification (and access) times are set to the time in the Zip archive. However, their creation time is not set to the same time. Why?</p>
<p><b>A:</b> Mostly because Perl doesn't give cross-platform access to <i>creation time</i>. Indeed, many systems (like Unix) don't support such a concept. However, if yours does, you can easily set it. Get the modification time from the member using &quot;lastModTime()&quot;.</p> <h2>Can't use Archive::Zip on gzip files</h2>
<p><b>Q:</b> Can I use Archive::Zip to extract Unix gzip files?</p>
<p><b>A:</b> No.</p>
<p>There is a distinction between Unix gzip files, and Zip archives that also can use the gzip compression.</p>
<p>Depending on the format of the gzip file, you can use Compress::Raw::Zlib, or Archive::Tar to decompress it (and de-archive it in the case of Tar files).</p>
<p>You can unzip PKZIP/WinZip/etc/ archives using Archive::Zip (that's what it's for) as long as any compressed members are compressed using Deflate compression.</p> <h2>Add a directory/tree to a Zip</h2>
<p><b>Q:</b> How can I add a directory (or tree) full of files to a Zip?</p>
<p><b>A:</b> You can use the Archive::Zip::addTree*() methods:</p>

<pre>   use Archive::Zip;
   my $zip = Archive::Zip-&gt;new();
   # add all readable files and directories below . as xyz/*
   $zip-&gt;addTree( '.', 'xyz' );
   # add all readable plain files below /abc as def/*
   $zip-&gt;addTree( '/abc', 'def', sub { -f &amp;&amp; -r } );
   # add all .c files below /tmp as stuff/*
   $zip-&gt;addTreeMatching( '/tmp', 'stuff', '\.c$' );
   # add all .o files below /tmp as stuff/* if they aren't writable
   $zip-&gt;addTreeMatching( '/tmp', 'stuff', '\.o$', sub { ! -w } );
   # add all .so files below /tmp that are smaller than 200 bytes as stuff/*
   $zip-&gt;addTreeMatching( '/tmp', 'stuff', '\.o$', sub { -s &lt; 200 } );
   # and write them into a file
   $zip-&gt;writeToFileNamed('xxx.zip');
</pre> <h2>Extract a directory/tree</h2>
<p><b>Q:</b> How can I extract some (or all) files from a Zip into a different directory?</p>
<p><b>A:</b> You can use the <b>Archive::Zip::extractTree()</b> method: ??? ||</p>

<pre>   # now extract the same files into /tmpx
   $zip-&gt;extractTree( 'stuff', '/tmpx' );
</pre> <h2>Update a directory/tree</h2>
<p><b>Q:</b> How can I update a Zip from a directory tree, adding or replacing only the newer files?</p>
<p><b>A:</b> You can use the <b>Archive::Zip::updateTree()</b> method that was added in version 1.09.</p> <h2>Zip times might be off by 1 second</h2>
<p><b>Q:</b> It bothers me greatly that my file times are wrong by one second about half the time. Why don't you do something about it?</p>
<p><b>A:</b> Get over it. This is a result of the Zip format storing times in DOS format, which has a resolution of only two seconds.</p> <h2>Zip times don't include time zone information</h2>
<p><b>Q:</b> My file times don't respect time zones. What gives?</p>
<p><b>A:</b> If this is important to you, please submit patches to read the various Extra Fields that encode times with time zones. I'm just using the DOS Date/Time, which doesn't have a time zone.</p> <h2>How do I make a self-extracting Zip</h2>
<p><b>Q:</b> I want to make a self-extracting Zip file. Can I do this?</p>
<p><b>A:</b> Yes. You can write a self-extracting archive stub (that is, a version of unzip) to the output filehandle that you pass to <b>writeToFileHandle()</b>. See examples/selfex.pl for how to write a self-extracting archive.</p>
<p>However, you should understand that this will only work on one kind of platform (the one for which the stub was compiled).</p> <h2>How can I deal with Zips with prepended garbage (i.e. from Sircam)</h2>
<p><b>Q:</b> How can I tell if a Zip has been damaged by adding garbage to the beginning or inside the file?</p>
<p><b>A:</b> I added code for this for the Amavis virus scanner. You can query archives for their 'eocdOffset' property, which should be 0:</p>

<pre>  if ($zip-&gt;eocdOffset &gt; 0)
    { warn($zip-&gt;eocdOffset . &quot; bytes of garbage at beginning or within Zip&quot;) }
</pre>
<p>When members are extracted, this offset will be used to adjust the start of the member if necessary.</p> <h2>Can't extract Shrunk files</h2>
<p><b>Q:</b> I'm trying to extract a file out of a Zip produced by PKZIP, and keep getting this error message:</p>

<pre>  error: Unsupported compression combination: read 6, write 0
</pre>
<p><b>A:</b> You can't uncompress this archive member. Archive::Zip only supports uncompressed members, and compressed members that are compressed using the compression supported by Compress::Raw::Zlib. That means only Deflated and Stored members.</p>
<p>Your file is compressed using the Shrink format, which is not supported by Compress::Raw::Zlib.</p>
<p>You could, perhaps, use a command-line UnZip program (like the Info-Zip one) to extract this.</p> <h2>Can't do decryption</h2>
<p><b>Q:</b> How do I decrypt encrypted Zip members?</p>
<p><b>A:</b> With some other program or library. Archive::Zip doesn't support decryption, and probably never will (unless <i>you</i> write it).</p> <h2>How to test file integrity?</h2>
<p><b>Q:</b> How can Archive::Zip can test the validity of a Zip file?</p>
<p><b>A:</b> If you try to decompress the file, the gzip streams will report errors if you have garbage. Most of the time.</p>
<p>If you try to open the file and a central directory structure can't be found, an error will be reported.</p>
<p>When a file is being read, if we can't find a proper PK.. signature in the right places we report a format error.</p>
<p>If there is added garbage at the beginning of a Zip file (as inserted by some viruses), you can find out about it, but Archive::Zip will ignore it, and you can still use the archive. When it gets written back out the added stuff will be gone.</p>
<p>There are two ready-to-use utilities in the examples directory that can be used to test file integrity, or that you can use as examples for your own code:</p>
<dl> 
<dt>examples/zipcheck.pl shows how to use an attempted extraction to test a file.</dt> 
 
<dt>examples/ziptest.pl shows how to test CRCs in a file.</dt> 

</dl> <h2>Duplicate files in Zip?</h2>
<p><b>Q:</b> Archive::Zip let me put the same file in my Zip twice! Why don't you prevent this?</p>
<p><b>A:</b> As far as I can tell, this is not disallowed by the Zip spec. If you think it's a bad idea, check for it yourself:</p>

<pre>  $zip-&gt;addFile($someFile, $someName) unless $zip-&gt;memberNamed($someName);
</pre>
<p>I can even imagine cases where this might be useful (for instance, multiple versions of files).</p> <h2>File ownership/permissions/ACLS/etc</h2>
<p><b>Q:</b> Why doesn't Archive::Zip deal with file ownership, ACLs, etc.?</p>
<p><b>A:</b> There is no standard way to represent these in the Zip file format. If you want to send me code to properly handle the various extra fields that have been used to represent these through the years, I'll look at it.</p> <h2>I can't compile but ActiveState only has an old version of Archive::Zip</h2>
<p><b>Q:</b> I've only installed modules using ActiveState's PPM program and repository. But they have a much older version of Archive::Zip than is in CPAN. Will you send me a newer PPM?</p>
<p><b>A:</b> Probably not, unless I get lots of extra time. But there's no reason you can't install the version from CPAN. Archive::Zip is pure Perl, so all you need is NMAKE, which you can get for free from Microsoft (see the FAQ in the ActiveState documentation for details on how to install CPAN modules).</p> <h2>My JPEGs (or MP3's) don't compress when I put them into Zips!</h2>
<p><b>Q:</b> How come my JPEGs and MP3's don't compress much when I put them into Zips?</p>
<p><b>A:</b> Because they're already compressed.</p> <h2>Under Windows, things lock up/get damaged</h2>
<p><b>Q:</b> I'm using Windows. When I try to use Archive::Zip, my machine locks up/makes funny sounds/displays a BSOD/corrupts data. How can I fix this?</p>
<p><b>A:</b> First, try the newest version of Compress::Raw::Zlib. I know of Windows-related problems prior to v1.14 of that library.</p> <h2>Zip contents in a scalar</h2>
<p><b>Q:</b> I want to read a Zip file from (or write one to) a scalar variable instead of a file. How can I do this?</p>
<p><b>A:</b> Use &quot;IO::String&quot; and the &quot;readFromFileHandle()&quot; and &quot;writeToFileHandle()&quot; methods. See &quot;examples/readScalar.pl&quot; and &quot;examples/writeScalar.pl&quot;.</p> <h2>Reading from streams</h2>
<p><b>Q:</b> How do I read from a stream (like for the Info-Zip &quot;funzip&quot; program)?</p>
<p><b>A:</b> This is not currently supported, though writing to a stream is.</p>
