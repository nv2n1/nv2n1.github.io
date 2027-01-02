---
title: "pristine-tar(1)"
name: "pristine-tar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pristine-tar/"
description: "pristine-tar – regenerate pristine tarballs"
---

<p>pristine-tar – regenerate pristine tarballs</p> <h2>SYNOPSIS</h2>
<p>pristine-tar [OPTIONS] gendelta tarball delta</p><p>pristine-tar [OPTIONS] gentar delta tarball</p><p>pristine-tar [OPTIONS] commit tarball [upstream]</p><p>pristine-tar [OPTIONS] checkout tarball</p><p>pristine-tar [OPTIONS] list</p><p>pristine-tar [OPTIONS] verify tarball</p><h2>DESCRIPTION</h2>
<p>pristine-tar can regenerate an exact copy of a pristine upstream tarball using only a small binary <i>delta</i> file and the contents of the tarball, which are typically kept in an <i>upstream</i> branch in version control.</p>
<p>The <i>delta</i> file is designed to be checked into version control along-side the <i>upstream</i> branch, thus allowing Debian packages to be built entirely using sources in version control, without the need to keep copies of upstream tarballs.</p>
<p>pristine-tar supports compressed tarballs, calling out to <b>pristine-gz</b>(1), <b>pristine-bz2</b>(1), and <b>pristine-xz</b>(1) to produce the pristine gzip, bzip2, and xz files.</p> <h2>COMMANDS</h2> <h3>pristine-tar gendelta <i>tarball</i> <i>delta</i></h3>
<p>This takes the specified upstream <i>tarball</i>, and generates a small binary delta file that can later be used by pristine-tar gentar to recreate the tarball.</p>
<p>If the delta filename is &quot;-&quot;, it is written to standard output.</p> <h3>pristine-tar gentar <i>delta</i> <i>tarball</i></h3>
<p>This takes the specified <i>delta</i> file, and the files in the current directory, which must have identical content to those in the upstream tarball, and uses these to regenerate the pristine upstream <i>tarball</i>.</p>
<p>If the delta filename is &quot;-&quot;, it is read from standard input.</p> <h3>pristine-tar commit <i>tarball</i> [<i>upstream</i>]</h3>
<p><b>pristine-tar commit</b> generates a pristine-tar delta file for the specified <i>tarball</i>, and commits it to version control. The <b>pristine-tar checkout</b> command can later be used to recreate the original tarball based only on the information stored in version control.</p>
<p>The <i>upstream</i> parameter specifies the tag or branch that contains the same content that is present in the tarball. This defaults to &quot;refs/heads/upstream&quot;, or if there's no such branch, any branch matching &quot;upstream&quot;. The name of the tree it points to will be recorded for later use by <b>pristine-tar checkout</b>. Note that the content does not need to be 100% identical to the content of the tarball, but if it is not, additional space will be used in the delta file.</p>
<p>The delta files are stored in a branch named &quot;pristine-tar&quot;, with filenames corresponding to the input tarball, with &quot;.delta&quot; appended. This branch is created or updated as needed to add each new delta.</p>
<p>If <i>tarball</i> already exists previously, it will only be overwritten if it does not match a hash of the tarball that has been committed to version control.</p> <h3>pristine-tar checkout <i>tarball</i></h3>
<p>This regenerates a copy of the specified <i>tarball</i> using information previously saved in version control by <b>pristine-tar commit</b>.</p> <h3>pristine-tar list</h3>
<p>This lists tarballs that pristine-tar is able to checkout from version control.</p> <h3>pristine-tar verify <i>tarball</i></h3>
<p>Verifies whether an existing <i>tarball</i> matches the one that has been committed to version control.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Verbose mode, show each command that is run.</dd> 
<dt>-d</dt> 
 
<dt>--debug</dt> 
<dd>Debug mode.</dd> 
<dt>-k</dt> 
 
<dt>--keep</dt> 
<dd>Don't clean up the temporary directory on exit.</dd> 
<dt>-m message</dt> 
 
<dt>--message=message</dt> 
<dd>Use this option to specify a custom commit message to pristine-tar commit. <p>Applies to the <b>commit</b> command.</p> </dd> 
<dt>-s signaturefile</dt> 
 
<dt>--signature-file=signaturefile</dt> 
<dd>Use this option to optionally commit or checkout an upstream signature file for the tarball. Note that extraction of signatures is not performed by default. <p>Applies to the <b>commit</b> and <b>checkout</b> commands.</p> </dd> 
<dt>-r</dt> 
 
<dt>--recompress</dt> 
<dd>Use this option to tell pristine-tar that it is OK to recompress the tarball if 1) the tarball can't be regenerated or 2) the delta file produced from the original tarball is larger than a given threshold (see also <i>-B</i>/<i>--recompress-threshold-bytes</i> and <i>-T</i>/<i>--recompress-threshold-percent</i>). <p><b>Note that this modifies the original tarball on disk</b>, and you probably shouldn't use it if you are also storing a upstream GPG signature of the original tarball (see <i>--signature-file</i>).</p> <p>On the other hand, the actual contents of the tarball stored by pristine-tar <b>will</b> be identical to the content of the upstream original tarbal even if the compressed tarball itself won't be bit-by-bit identical to the one released by upstream.</p> <p>A copy of the original tarball will be saved with &quot;.backup&quot; added to its filename.</p> <p>Applies to the <b>commit</b> and <b>gendelta</b> commands.</p> </dd> 
<dt>-B N</dt> 
 
<dt>--recompress-threshold-bytes=N</dt> 
<dd>Recompress original tarball if the generated delta is larger then <i>N</i> bytes. Default: 524288000 (500 kB). <p>If this option is passed explicitly in the command line, it implies <i>--recompress</i>.</p> <p>Applies to the <b>commit</b> and <b>gendelta</b> commands.</p> </dd> 
<dt>-P N</dt> 
 
<dt>--recompress-threshold-percent=N</dt> 
<dd>Recompress original tarball if the generated delta is larger than <i>N</i>% of the size of the original tarball. Default: 30. <p>If this option is passed explicitly in the command line, it implies <i>--recompress</i>.</p> <p>Applies to the <b>commit</b> and <b>gendelta</b> commands.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose you maintain the hello package, in a git repository. You have just created a tarball of the release, <i>hello-1.0.tar.gz</i>, which you will upload to a &quot;forge&quot; site.</p>
<p>You want to ensure that, if the &quot;forge&quot; loses the tarball, you can always recreate exactly that same tarball. And you'd prefer not to keep copies of tarballs for every release, as that could use a lot of disk space when hello gets the background mp3s and user-contributed levels you are planning for version 2.0.</p>
<p>The solution is to use pristine-tar to commit a delta file that efficiently stores enough information to reproduce the tarball later.</p>

<pre>    cd hello
    git tag -s 1.0
    pristine-tar commit ../hello-1.0.tar.gz 1.0
</pre>
<p>Remember to tell git to push both the pristine-tar branch, and your tag:</p>

<pre>    git push --all --tags
</pre>
<p>Now it is a year later. The worst has come to pass; the &quot;forge&quot; lost all its data, you deleted the tarballs to make room for bug report emails, and you want to regenerate them. Happily, the git repository is still available.</p>

<pre>    git clone git://github.com/joeyh/hello.git
    cd hello
    pristine-tar checkout ../hello-1.0.tar.gz
</pre> <h2>LIMITATIONS</h2>
<p>Only tarballs, gzipped tarballs, bzip2ed tarballs, and xzed tarballs are currently supported.</p>
<p>Currently only the git revision control system is supported by the &quot;checkout&quot; and &quot;commit&quot; commands. It's ok if the working copy is not clean or has uncommitted changes, or has changes staged in the index; none of that will be touched by &quot;checkout&quot; or &quot;commit&quot;.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Specifies a location to place temporary files, other than the default.</dd> 
<dt><b>PRISTINE_TAR</b></dt> 
<dd>Defines command line options to be assumed by pristine-tar. Any options passed explicitly on the command line will override those. <p>Options will be split on whitespaces, so if you want to pass an option that needs an argument, use the <i>--opt=arg</i> syntax instead of <i>--opt arg</i>.</p> </dd> 
<dt><b>PRISTINE_ALL_XDELTA</b></dt> 
<dd>Defines the underlying binary delta tool to be used for new deltas. Supported values are &quot;xdelta3&quot; (default) and &quot;xdelta&quot;. <p>Existing deltas will be handled with the original tool that was used to create them, regardless of the value of <b>$PRISTINE_ALL_XDELTA</b><b></b>.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
<p>Licensed under the GPL, version 2 or above.</p>
