---
title: "Archive::Extract(3)"
name: "archive-extract"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-extract/"
description: "Archive::Extract – A generic archive extracting mechanism"
---

<p>Archive::Extract – A generic archive extracting mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>    use Archive::Extract;
    ### build an Archive::Extract object ###
    my $ae = Archive::Extract-&gt;new( archive =&gt; 'foo.tgz' );
    ### extract to cwd() ###
    my $ok = $ae-&gt;extract;
    ### extract to /tmp ###
    my $ok = $ae-&gt;extract( to =&gt; '/tmp' );
    ### what if something went wrong?
    my $ok = $ae-&gt;extract or die $ae-&gt;error;
    ### files from the archive ###
    my $files   = $ae-&gt;files;
    ### dir that was extracted to ###
    my $outdir  = $ae-&gt;extract_path;
    ### quick check methods ###
    $ae-&gt;is_tar     # is it a .tar file?
    $ae-&gt;is_tgz     # is it a .tar.gz or .tgz file?
    $ae-&gt;is_gz;     # is it a .gz file?
    $ae-&gt;is_zip;    # is it a .zip file?
    $ae-&gt;is_bz2;    # is it a .bz2 file?
    $ae-&gt;is_tbz;    # is it a .tar.bz2 or .tbz file?
    $ae-&gt;is_lzma;   # is it a .lzma file?
    $ae-&gt;is_xz;     # is it a .xz file?
    $ae-&gt;is_txz;    # is it a .tar.xz or .txz file?
    ### absolute path to the archive you provided ###
    $ae-&gt;archive;
    ### commandline tools, if found ###
    $ae-&gt;bin_tar     # path to /bin/tar, if found
    $ae-&gt;bin_gzip    # path to /bin/gzip, if found
    $ae-&gt;bin_unzip   # path to /bin/unzip, if found
    $ae-&gt;bin_bunzip2 # path to /bin/bunzip2 if found
    $ae-&gt;bin_unlzma  # path to /bin/unlzma if found
    $ae-&gt;bin_unxz    # path to /bin/unxz if found</code></pre><h2>DESCRIPTION</h2>
<p>Archive::Extract is a generic archive extraction mechanism.</p>
<p>It allows you to extract any archive file of the type .tar, .tar.gz, .gz, .Z, tar.bz2, .tbz, .bz2, .zip, .xz,, .txz, .tar.xz or .lzma without having to worry how it does so, or use different interfaces for each type by using either perl modules, or commandline tools on your system.</p>
<p>See the &quot;HOW IT WORKS&quot; section further down for details.</p> <h2>METHODS</h2> <h3>$ae = Archive::Extract-&gt;new(archive =&gt; '/path/to/archive',[type =&gt; TYPE])</h3>
<p>Creates a new &quot;Archive::Extract&quot; object based on the archive file you passed it. Automatically determines the type of archive based on the extension, but you can override that by explicitly providing the &quot;type&quot; argument, potentially by calling &quot;type_for()&quot;.</p>
<p>Valid values for &quot;type&quot; are:</p>
<dl> 
<dt>tar</dt> 
<dd>Standard tar files, as produced by, for example, &quot;/bin/tar&quot;. Corresponds to a &quot;.tar&quot; suffix.</dd> 
<dt>tgz</dt> 
<dd>Gzip compressed tar files, as produced by, for example &quot;/bin/tar -z&quot;. Corresponds to a &quot;.tgz&quot; or &quot;.tar.gz&quot; suffix.</dd> 
<dt>gz</dt> 
<dd>Gzip compressed file, as produced by, for example &quot;/bin/gzip&quot;. Corresponds to a &quot;.gz&quot; suffix.</dd> 
<dt>Z</dt> 
<dd>Lempel-Ziv compressed file, as produced by, for example &quot;/bin/compress&quot;. Corresponds to a &quot;.Z&quot; suffix.</dd> 
<dt>zip</dt> 
<dd>Zip compressed file, as produced by, for example &quot;/bin/zip&quot;. Corresponds to a &quot;.zip&quot;, &quot;.jar&quot; or &quot;.par&quot; suffix.</dd> 
<dt>bz2</dt> 
<dd>Bzip2 compressed file, as produced by, for example, &quot;/bin/bzip2&quot;. Corresponds to a &quot;.bz2&quot; suffix.</dd> 
<dt>tbz</dt> 
<dd>Bzip2 compressed tar file, as produced by, for example &quot;/bin/tar -j&quot;. Corresponds to a &quot;.tbz&quot; or &quot;.tar.bz2&quot; suffix.</dd> 
<dt>lzma</dt> 
<dd>Lzma compressed file, as produced by &quot;/bin/lzma&quot;. Corresponds to a &quot;.lzma&quot; suffix.</dd> 
<dt>xz</dt> 
<dd>Xz compressed file, as produced by &quot;/bin/xz&quot;. Corresponds to a &quot;.xz&quot; suffix.</dd> 
<dt>txz</dt> 
<dd>Xz compressed tar file, as produced by, for example &quot;/bin/tar -J&quot;. Corresponds to a &quot;.txz&quot; or &quot;.tar.xz&quot; suffix.</dd>
</dl>
<p>Returns a &quot;Archive::Extract&quot; object on success, or false on failure.</p> <h3>$ae-&gt;extract( [to =&gt; '/output/path'] )</h3>
<p>Extracts the archive represented by the &quot;Archive::Extract&quot; object to the path of your choice as specified by the &quot;to&quot; argument. Defaults to &quot;cwd()&quot;.</p>
<p>Since &quot;.gz&quot; files never hold a directory, but only a single file; if the &quot;to&quot; argument is an existing directory, the file is extracted there, with its &quot;.gz&quot; suffix stripped. If the &quot;to&quot; argument is not an existing directory, the &quot;to&quot; argument is understood to be a filename, if the archive type is &quot;gz&quot;. In the case that you did not specify a &quot;to&quot; argument, the output file will be the name of the archive file, stripped from its &quot;.gz&quot; suffix, in the current working directory.</p>
<p>&quot;extract&quot; will try a pure perl solution first, and then fall back to commandline tools if they are available. See the &quot;GLOBAL VARIABLES&quot; section below on how to alter this behaviour.</p>
<p>It will return true on success, and false on failure.</p>
<p>On success, it will also set the follow attributes in the object:</p>
<dl> 
<dt>$ae-&gt;extract_path</dt> 
<dd>This is the directory that the files where extracted to.</dd> 
<dt>$ae-&gt;files</dt> 
<dd>This is an array ref with the paths of all the files in the archive, relative to the &quot;to&quot; argument you specified. To get the full path to an extracted file, you would use:  <pre>    File::Spec-&gt;catfile( $to, $ae-&gt;files-&gt;[0] );
    </pre> <p>Note that all files from a tar archive will be in unix format, as per the tar specification.</p> </dd>
</dl> <h2>ACCESSORS</h2> <h3>$ae-&gt;error([BOOL])</h3>
<p>Returns the last encountered error as string. Pass it a true value to get the &quot;Carp::longmess()&quot; output instead.</p> <h3>$ae-&gt;extract_path</h3>
<p>This is the directory the archive got extracted to. See &quot;extract()&quot; for details.</p> <h3>$ae-&gt;files</h3>
<p>This is an array ref holding all the paths from the archive. See &quot;extract()&quot; for details.</p> <h3>$ae-&gt;archive</h3>
<p>This is the full path to the archive file represented by this &quot;Archive::Extract&quot; object.</p> <h3>$ae-&gt;type</h3>
<p>This is the type of archive represented by this &quot;Archive::Extract&quot; object. See accessors below for an easier way to use this. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;types</h3>
<p>Returns a list of all known &quot;types&quot; for &quot;Archive::Extract&quot;'s &quot;new&quot; method.</p> <h3>$ae-&gt;is_tgz</h3>
<p>Returns true if the file is of type &quot;.tar.gz&quot;. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;is_tar</h3>
<p>Returns true if the file is of type &quot;.tar&quot;. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;is_gz</h3>
<p>Returns true if the file is of type &quot;.gz&quot;. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;is_Z</h3>
<p>Returns true if the file is of type &quot;.Z&quot;. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;is_zip</h3>
<p>Returns true if the file is of type &quot;.zip&quot;. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;is_lzma</h3>
<p>Returns true if the file is of type &quot;.lzma&quot;. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;is_xz</h3>
<p>Returns true if the file is of type &quot;.xz&quot;. See the &quot;new()&quot; method for details.</p> <h3>$ae-&gt;bin_tar</h3>
<p>Returns the full path to your tar binary, if found.</p> <h3>$ae-&gt;bin_gzip</h3>
<p>Returns the full path to your gzip binary, if found</p> <h3>$ae-&gt;bin_unzip</h3>
<p>Returns the full path to your unzip binary, if found</p> <h3>$ae-&gt;bin_unlzma</h3>
<p>Returns the full path to your unlzma binary, if found</p> <h3>$ae-&gt;bin_unxz</h3>
<p>Returns the full path to your unxz binary, if found</p> <h3>$bool = $ae-&gt;have_old_bunzip2</h3>
<p>Older versions of &quot;/bin/bunzip2&quot;, from before the &quot;bunzip2 1.0&quot; release, require all archive names to end in &quot;.bz2&quot; or it will not extract them. This method checks if you have a recent version of &quot;bunzip2&quot; that allows any extension, or an older one that doesn't.</p> <h3>debug( MESSAGE )</h3>
<p>This method outputs MESSAGE to the default filehandle if $DEBUG is true. It's a small method, but it's here if you'd like to subclass it so you can so something else with any debugging output.</p> <h2>UTILITY FUNCTION</h2> <h3>type_for($archive)</h3>
<p>Given an archive file name, it determins the type by parsing the file name extension. Used by &quot;new()&quot; when the &quot;type&quot; parameter is not passed. Also useful when the archive file does not include a suffix but the file name is otherwise known, such as when a file is uploaded to a web server and stored with a temporary name that differs from the original name, and you want to use the same detection pattern as Archive::Extract. Example:</p>

<pre>  my $ae = Archive::Extract-&gt;new(
      archive =&gt; '/tmp/02af6s',
      type    =&gt; Archive::Extract::type_for('archive.zip'),
  );
</pre> <h2>HOW IT WORKS</h2>
<p>&quot;Archive::Extract&quot; tries first to determine what type of archive you are passing it, by inspecting its suffix. It does not do this by using Mime magic, or something related. See &quot;CAVEATS&quot; below.</p>
<p>Once it has determined the file type, it knows which extraction methods it can use on the archive. It will try a perl solution first, then fall back to a commandline tool if that fails. If that also fails, it will return false, indicating it was unable to extract the archive. See the section on &quot;GLOBAL VARIABLES&quot; to see how to alter this order.</p> <h2>CAVEATS</h2> <h3>File Extensions</h3>
<p>&quot;Archive::Extract&quot; trusts on the extension of the archive to determine what type it is, and what extractor methods therefore can be used. If your archives do not have any of the extensions as described in the &quot;new()&quot; method, you will have to specify the type explicitly, or &quot;Archive::Extract&quot; will not be able to extract the archive for you.</p> <h3>Supporting Very Large Files</h3>
<p>&quot;Archive::Extract&quot; can use either pure perl modules or command line programs under the hood. Some of the pure perl modules (like &quot;Archive::Tar&quot; and Compress::unLZMA) take the entire contents of the archive into memory, which may not be feasible on your system. Consider setting the global variable $Archive::Extract::PREFER_BIN to 1, which will prefer the use of command line programs and won't consume so much memory.</p>
<p>See the &quot;GLOBAL VARIABLES&quot; section below for details.</p> <h3>Bunzip2 support of arbitrary extensions.</h3>
<p>Older versions of &quot;/bin/bunzip2&quot; do not support arbitrary file extensions and insist on a &quot;.bz2&quot; suffix. Although we do our best to guard against this, if you experience a bunzip2 error, it may be related to this. For details, please see the &quot;have_old_bunzip2&quot; method.</p> <h2>GLOBAL VARIABLES</h2> <h3>$Archive::Extract::DEBUG</h3>
<p>Set this variable to &quot;true&quot; to have all calls to command line tools be printed out, including all their output. This also enables &quot;Carp::longmess&quot; errors, instead of the regular &quot;carp&quot; errors.</p>
<p>Good for tracking down why things don't work with your particular setup.</p>
<p>Defaults to &quot;false&quot;.</p> <h3>$Archive::Extract::WARN</h3>
<p>This variable controls whether errors encountered internally by &quot;Archive::Extract&quot; should be &quot;carp&quot;'d or not.</p>
<p>Set to false to silence warnings. Inspect the output of the &quot;error()&quot; method manually to see what went wrong.</p>
<p>Defaults to &quot;true&quot;.</p> <h3>$Archive::Extract::PREFER_BIN</h3>
<p>This variables controls whether &quot;Archive::Extract&quot; should prefer the use of perl modules, or commandline tools to extract archives.</p>
<p>Set to &quot;true&quot; to have &quot;Archive::Extract&quot; prefer commandline tools.</p>
<p>Defaults to &quot;false&quot;.</p> <h2>TODO / CAVEATS</h2>
<dl> 
<dt>Mime magic support</dt> 
<dd>Maybe this module should use something like &quot;File::Type&quot; to determine the type, rather than blindly trust the suffix.</dd> 
<dt>Thread safety</dt> 
<dd>Currently, &quot;Archive::Extract&quot; does a &quot;chdir&quot; to the extraction dir before extraction, and a &quot;chdir&quot; back again after. This is not necessarily thread safe. See &quot;rt.cpan.org&quot; bug &quot;#45671&quot; for details.</dd>
</dl> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-archive-extract@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
