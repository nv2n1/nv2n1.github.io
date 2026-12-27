---
title: "ExtUtils::Manifest(3)"
name: "extutils-manifest"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-manifest/"
description: "ExtUtils::Manifest – Utilities to write and check a MANIFEST file"
---

<p>ExtUtils::Manifest – Utilities to write and check a MANIFEST file</p> <h2>VERSION</h2>
<p>version 1.75</p> <h2>SYNOPSIS</h2>
<pre><code>    use ExtUtils::Manifest qw(...funcs to import...);
    mkmanifest();
    my @missing_files    = manicheck;
    my @skipped          = skipcheck;
    my @extra_files      = filecheck;
    my($missing, $extra) = fullcheck;
    my $found    = manifind();
    my $manifest = maniread();
    manicopy($read,$target);
    maniadd({$file =&gt; $comment, ...});</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>FUNCTIONS</h2>
<p>ExtUtils::Manifest exports no functions by default. The following are exported on request:</p> <h3>mkmanifest</h3>
<pre>    mkmanifest();
</pre>
<p>Writes all files in and below the current directory to your <i>MANIFEST</i>. It works similar to the result of the Unix command</p>

<pre>    find . &gt; MANIFEST
</pre>
<p>All files that match any regular expression in a file <i>MANIFEST.SKIP</i> (if it exists) are ignored.</p>
<p>Any existing <i>MANIFEST</i> file will be saved as <i>MANIFEST.bak</i>.</p> <h3>manifind</h3>
<pre>    my $found = manifind();
</pre>
<p>returns a hash reference. The keys of the hash are the files found below the current directory.</p> <h3>manicheck</h3>
<pre>    my @missing_files = manicheck();
</pre>
<p>checks if all the files within a &quot;MANIFEST&quot; in the current directory really do exist. If &quot;MANIFEST&quot; and the tree below the current directory are in sync it silently returns an empty list. Otherwise it returns a list of files which are listed in the &quot;MANIFEST&quot; but missing from the directory, and by default also outputs these names to STDERR.</p> <h3>filecheck</h3>
<pre>    my @extra_files = filecheck();
</pre>
<p>finds files below the current directory that are not mentioned in the &quot;MANIFEST&quot; file. An optional file &quot;MANIFEST.SKIP&quot; will be consulted. Any file matching a regular expression in such a file will not be reported as missing in the &quot;MANIFEST&quot; file. The list of any extraneous files found is returned, and by default also reported to STDERR.</p> <h3>fullcheck</h3>
<pre>    my($missing, $extra) = fullcheck();
</pre>
<p>does both a <b>manicheck()</b> and a <b>filecheck()</b>, returning then as two array refs.</p> <h3>skipcheck</h3>
<pre>    my @skipped = skipcheck();
</pre>
<p>lists all the files that are skipped due to your &quot;MANIFEST.SKIP&quot; file.</p> <h3>maniread</h3>
<pre>    my $manifest = maniread();
    my $manifest = maniread($manifest_file);
</pre>
<p>reads a named &quot;MANIFEST&quot; file (defaults to &quot;MANIFEST&quot; in the current directory) and returns a HASH reference with files being the keys and comments being the values of the HASH. Blank lines and lines which start with &quot;#&quot; in the &quot;MANIFEST&quot; file are discarded.</p> <h3>maniskip</h3>
<pre>    my $skipchk = maniskip();
    my $skipchk = maniskip($manifest_skip_file);
    if ($skipchk-&gt;($file)) { .. }
</pre>
<p>reads a named &quot;MANIFEST.SKIP&quot; file (defaults to &quot;MANIFEST.SKIP&quot; in the current directory) and returns a CODE reference that tests whether a given filename should be skipped.</p> <h3>manicopy</h3>
<pre>    manicopy(\%src, $dest_dir);
    manicopy(\%src, $dest_dir, $how);
</pre>
<p>Copies the files that are the keys in %src to the $dest_dir. %src is typically returned by the <b>maniread()</b> function.</p>

<pre>    manicopy( maniread(), $dest_dir );
</pre>
<p>This function is useful for producing a directory tree identical to the intended distribution tree.</p>
<p>$how can be used to specify a different methods of &quot;copying&quot;. Valid values are &quot;cp&quot;, which actually copies the files, &quot;ln&quot; which creates hard links, and &quot;best&quot; which mostly links the files but copies any symbolic link to make a tree without any symbolic link. &quot;cp&quot; is the default.</p> <h3>maniadd</h3>
<pre>  maniadd({ $file =&gt; $comment, ...});
</pre>
<p>Adds an entry to an existing <i>MANIFEST</i> unless its already there.</p>
<p>$file will be normalized (ie. Unixified). <b>UNIMPLEMENTED</b></p> <h3>MANIFEST</h3>
<p>A list of files in the distribution, one file per line. The MANIFEST always uses Unix filepath conventions even if you're not on Unix. This means <i>foo/bar</i> style not <i>foo\bar</i>.</p>
<p>Anything between white space and an end of line within a &quot;MANIFEST&quot; file is considered to be a comment. Any line beginning with # is also a comment. Beginning with ExtUtils::Manifest 1.52, a filename may contain whitespace characters if it is enclosed in single quotes; single quotes or backslashes in that filename must be backslash-escaped.</p>

<pre>    # this a comment
    some/file
    some/other/file            comment about some/file
    'some/third file'          comment
</pre> <h3>MANIFEST.SKIP</h3>
<p>The file MANIFEST.SKIP may contain regular expressions of files that should be ignored by <b>mkmanifest()</b> and <b>filecheck()</b>. The regular expressions should appear one on each line. Blank lines and lines which start with &quot;#&quot; are skipped. Use &quot;\#&quot; if you need a regular expression to start with a &quot;#&quot;.</p>
<p>For example:</p>

<pre>    # Version control files and dirs.
    \bRCS\b
    \bCVS\b
    ,v$
    \B\.svn\b
    # Makemaker generated files and dirs.
    ^MANIFEST\.
    ^Makefile$
    ^blib/
    ^MakeMaker-\d
    # Temp, old and emacs backup files.
    ~$
    \.old$
    ^#.*#$
    ^\.#
</pre>
<p>If no MANIFEST.SKIP file is found, a default set of skips will be used, similar to the example above. If you want nothing skipped, simply make an empty MANIFEST.SKIP file.</p>
<p>In one's own MANIFEST.SKIP file, certain directives can be used to include the contents of other MANIFEST.SKIP files. At present two such directives are recognized.</p>
<dl> 
<dt>#!include_default</dt> 
<dd>This tells ExtUtils::Manifest to read the default <i>MANIFEST.SKIP</i> file and skip files accordingly, but <i>not</i> to include it in the local <i>MANIFEST.SKIP</i>. This is intended to skip files according to a system default, which can change over time without requiring further changes to the distribution's <i>MANIFEST.SKIP</i>.</dd> 
<dt>#!include /Path/to/another/manifest.skip</dt> 
<dd>This inserts the contents of the specified external file in the local <i>MANIFEST.SKIP</i>. This is intended for authors to have a central <i>MANIFEST.SKIP</i> file, and to include it with their various distributions.</dd>
</dl>
<p>The included contents will be inserted into the MANIFEST.SKIP file in between <i>#!start included /path/to/manifest.skip</i> and <i>#!end included /path/to/manifest.skip</i> markers. The original MANIFEST.SKIP is saved as MANIFEST.SKIP.bak.</p> <h3>EXPORT_OK</h3>
<p>&amp;mkmanifest, &amp;manicheck, &amp;filecheck, &amp;fullcheck, &amp;maniread, and &amp;manicopy are exportable.</p> <h3>GLOBAL VARIABLES</h3>
<p>$ExtUtils::Manifest::MANIFEST defaults to &quot;MANIFEST&quot;. Changing it results in both a different &quot;MANIFEST&quot; and a different &quot;MANIFEST.SKIP&quot; file. This is useful if you want to maintain different distributions for different audiences (say a user version and a developer version including RCS).</p>
<p>$ExtUtils::Manifest::Quiet defaults to 0. If set to a true value, all functions act silently.</p>
<p>$ExtUtils::Manifest::Debug defaults to 0. If set to a true value, or if PERL_MM_MANIFEST_DEBUG is true, debugging output will be produced.</p> <h2>DIAGNOSTICS</h2>
<p>All diagnostic output is sent to &quot;STDERR&quot;.</p>
<dl> 
<dt>&quot;Not in MANIFEST:&quot; <i>file</i></dt> 
<dd>is reported if a file is found which is not in &quot;MANIFEST&quot;.</dd> 
<dt>&quot;Skipping&quot; <i>file</i></dt> 
<dd>is reported if a file is skipped due to an entry in &quot;MANIFEST.SKIP&quot;.</dd> 
<dt>&quot;No such file:&quot; <i>file</i></dt> 
<dd>is reported if a file mentioned in a &quot;MANIFEST&quot; file does not exist.</dd> 
<dt>&quot;MANIFEST:&quot; <i>$!</i></dt> 
<dd>is reported if &quot;MANIFEST&quot; could not be opened.</dd> 
<dt>&quot;Added to MANIFEST:&quot; <i>file</i></dt> 
<dd>is reported by <b>mkmanifest()</b> if $Verbose is set and a file is added to MANIFEST. $Verbose is set to 1 by default.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PERL_MM_MANIFEST_DEBUG</b></dt> 
<dd>Turns on debugging</dd>
</dl> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker which has handy targets for most of the functionality.</p> <h2>AUTHOR</h2>
<p>Andreas Koenig &quot;andreas.koenig@anima.de&quot;</p>
<p>Currently maintained by the Perl Toolchain Gang.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1996- by Andreas Koenig.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
