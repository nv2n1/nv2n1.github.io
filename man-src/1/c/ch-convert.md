---
title: "ch-convert(1)"
name: "ch-convert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch-convert/"
description: "ch-convert – Convert an image from one format to another"
---

<p>ch-convert – Convert an image from one format to another</p> <h2>SYNOPSIS</h2>
<pre><code>$ ch-convert [-i FMT] [-o FMT] [OPTION ...] IN OUT</code></pre><h2>DESCRIPTION</h2>
<p>Copy image <b>IN</b> to <b>OUT</b> and convert its format. Replace <b>OUT</b> if it already exists, unless <b>--no-clobber</b> is specified. It is an error if <b>IN</b> and <b>OUT</b> have the same format; use the format’s own tools for that case.</p>
<p><b>ch-run</b> can run container images that are plain directories or (optionally) SquashFS archives. However, images can take on a variety of other formats as well. The main purpose of this tool is to make images in those other formats available to <b>ch-run</b>.</p>
<p>For best performance, <b>ch-convert</b> should be invoked only once, producing the final format actually needed.</p> <dl> 
<dt><b><b>IN</b></b></dt> 
<dd>Descriptor for the input image. For image builders, this is an image reference; otherwise, it’s a filesystem path.</dd> 
<dt><b><b>OUT</b></b></dt> 
<dd>Descriptor for the output image.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-i</b>, <b>--in-fmt FMT</b></b></dt> 
<dd>Input image format is <b>FMT</b>. If omitted, inferred as described below.</dd> 
<dt><b><b>-n</b>, <b>--dry-run</b></b></dt> 
<dd>Don’t read the input or write the output. Useful for testing format inference.</dd> 
<dt><b><b>--no-clobber</b></b></dt> 
<dd>Error if <b>OUT</b> already exists, rather than replacing it.</dd> 
<dt><b><b>--no-xattrs</b></b></dt> 
<dd>Ignore xattrs and ACLs when converting. Overrides <b>$CH_XATTRS</b>.</dd> 
<dt><b><b>-o</b>, <b>--out-fmt FMT</b></b></dt> 
<dd>Output image format is <b>FMT</b>; inferred if omitted.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Be quieter; can be repeated. Incompatible with <b>-v</b>. See the FAQ entry on verbosity for details.</dd> 
<dt><b><b>-s</b>, <b>--storage DIR</b></b></dt> 
<dd>Set the storage directory. Equivalent to the same option for <b>ch-image(1)</b> and <b>ch-run(1)</b>.</dd> 
<dt><b><b>--tmp DIR</b></b></dt> 
<dd>A sub-directory for temporary storage is created in <b>DIR</b> and removed at the end of a successful conversion. <b>If this script crashes or</b> <b>errors out, the temporary directory is left behind to assist in</b> <b>debugging.</b> Storage may be needed up to twice the uncompressed size of the image, depending on the input and output formats. Default: <b>$TMPDIR</b> if specified; otherwise <b>/var/tmp</b>.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Print extra chatter. Can be repeated.</dd> 
<dt><b><b>--xattrs</b></b></dt> 
<dd>Preserve xattrs and ACLs when converting.</dd>
</dl>
<h2>IMAGE FORMATS</h2>
<p><b>ch-convert</b> knows about these values of <b>FMT</b>:</p> <dl> 
<dt><b><b>ch-image</b></b></dt> 
<dd>Internal storage for Charliecloud’s unprivileged image builder (Dockerfile interpreter) <b>ch-image</b>.</dd> 
<dt><b><b>dir</b></b></dt> 
<dd>Ordinary filesystem directory (i.e., not a mount point) containing an unpacked image. Output directories that already exist are replaced if they look like an image. If the output directory is empty, the conversion should use the directory without overwriting it. If the directory doesn’t look like an image and isn’t empty, exit with an error.</dd> 
<dt><b><b>docker</b></b></dt> 
<dd>Internal storage for Docker.</dd> 
<dt><b><b>podman</b></b></dt> 
<dd>Internal storage for Podman.</dd> 
<dt><b><b>squash</b></b></dt> 
<dd>SquashFS filesystem archive containing the flattened image. SquashFS archives are much like tar archives but are mountable, including by <b>ch-run</b>’s internal SquashFUSE mounting. Most systems have at least the SquashFS-Tools installed which allows unpacking into a directory, just like tar. Due to this greater flexibility, SquashFS is preferred to tar. <p><b>Note:</b> Conversions to and from SquashFS are quite noisy due to the verbosity of the underlying <b><a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a>(1)</b> and <b><a href="/docs/linux/man/1-unsquashfs/">unsquashfs</a>(1)</b> tools.</p> </dd> 
<dt><b><b>tar</b></b></dt> 
<dd>Tar archive containing the flattened image with no layer sub-archives; i.e., the output of <b>docker export</b> works but the output of <b>docker save</b> does not. Output tarballs are always gzipped and must end in <b>.tar.gz</b>; input tarballs can be any compression acceptable to <b><a href="/docs/linux/man/1-tar/">tar</a>(1)</b>.</dd>
</dl>
<p>All of these are local formats; <b>ch-convert</b> does not know how to push or pull images.</p> <h2>FORMAT INFERENCE</h2>
<p><b>ch-convert</b> tries to save typing by guessing formats when they are reasonably clear. This is done against filenames, rather than file contents, so the rules are the same for output descriptors that do not yet exist.</p>
<p>Format inference is done for both <b>IN</b> and <b>OUT</b>. The first matching glob below yields the inferred format. Paths need not exist in the filesystem.</p> <dl> 
<dt>1.</dt> 
<dd><b>*.sqfs</b>, <b>*.squash</b>, <b>*.squashfs</b>: SquashFS.</dd> 
<dt>2.</dt> 
<dd><b>*.tar</b>, <b>*.t?z</b>, <b>*.tar.?</b>, <b>*.tar.??</b>: Tarball.</dd> 
<dt>3.</dt> 
<dd><b>/*</b>, <b>./*</b>, i.e. absolute path or relative path with explicit dot: Directory.</dd> 
<dt>4.</dt> 
<dd>If <i>ch-image</i> is installed: <b>ch-image</b> internal storage.</dd> 
<dt>5.</dt> 
<dd>If Podman is installed: Podman internal storage.</dd> 
<dt>6.</dt> 
<dd>If Docker is installed: Docker internal storage.</dd> 
<dt>7.</dt> 
<dd>Otherwise: No format inference.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Typical build-to-run sequence for image <b>foo/bar</b> using <b>ch-run</b>’s internal SquashFUSE code, inferring the output format:</p> 
<pre>$ sudo docker build -t foo/bar -f Dockerfile .
[...]
$ ch-convert foo/bar:latest /var/tmp/foobar.sqfs
input:   docker    foo/bar:latest
output:  squashfs  /var/tmp/foobar.sqfs
copying ...
done
$ ch-run /var/tmp/foobar.sqfs -- echo hello
hello
</pre>
<p>Same conversion, but no format inference:</p> 
<pre>$ ch-convert -i ch-image -o squash foo/bar:latest /var/tmp/foobar.sqfs
input:   docker    foo/bar:latest
output:  squashfs  /var/tmp/foobar.sqfs
copying ...
done
</pre>
<h2>REPORTING BUGS</h2>
<p>If Charliecloud was obtained from your Linux distribution, use your distribution’s bug reporting procedures.</p>
<p>Otherwise, report bugs to: &lt;https://github.com/hpc/charliecloud/issues&gt;</p> <h2>SEE ALSO</h2>
<p>charliecloud(7)</p>
<p>Full documentation at: &lt;&lt;https://hpc.github.io/charliecloud&gt;&gt;</p> <h2>Copyright</h2>
<p>contributors to the Charliecloud project, which has been established as “Charliecloud a Series of LF Projects, LLC”. For web site terms of use, trademark policy, and related information, please see: https://lfprojects.org.</p>
