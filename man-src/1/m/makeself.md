---

title: "makeself(1)"
name: "makeself"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeself/"
description: "makeself – An utility to generate self-extractable archives."
---

<p>makeself – An utility to generate self-extractable archives.</p> <h2>SYNTAX</h2>
<p><b>makeself [<i>options</i>] archive_dir file_name label</b> <b>[<i>startup_script</i>] [<i>args</i>]</b></p> <h2>DESCRIPTION</h2>
<p>This program is a free (GPL) shell utility designed to create self-extractable compressed archives from a directory. The resulting file appears as a shell script, and can be launched as is. The archive will then uncompress itself to a temporary directory and an optional arbitrary command will be executed (for example an installation script).</p>
<dl> 
<dt>Makeself archives also include checksums for integrity self-validation (CRC and/or MD5/SHA256 checksums).</dt> 

</dl> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Prints out the makeself version number and exits.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print out help information.</dd> 
<dt><b>--tar-quietly</b></dt> 
<dd>Suppress verbose output from the tar command</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print any messages other than errors</dd> 
<dt><b>--gzip</b></dt> 
<dd>Compress using gzip (default if detected).</dd> 
<dt><b>--bzip2</b></dt> 
<dd>Compress using bzip2.</dd> 
<dt><b>--bzip3</b></dt> 
<dd>Compress using bzip3.</dd> 
<dt><b>--pbzip2</b></dt> 
<dd>Compress using pbzip2.</dd> 
<dt><b>--xz</b></dt> 
<dd>Compress using xz.</dd> 
<dt><b>--lzo</b></dt> 
<dd>Compress using lzop.</dd> 
<dt><b>--lz4</b></dt> 
<dd>Compress using lz4.</dd> 
<dt><b>--pigz</b></dt> 
<dd>Compress using pigz.</dd> 
<dt><b>--zstd</b></dt> 
<dd>Compress using zstd.</dd> 
<dt><b>--base64</b></dt> 
<dd>Encode the archive to ASCII in Base64 format instead of compressing (base64 command required).</dd> 
<dt><b>--gpg-encrypt</b></dt> 
<dd>Encrypt the archive using GPG. This will prompt for a password to encrypt with.</dd> 
<dt><b>--ssl-encrypt</b></dt> 
<dd>Encrypt the archive using OpenSSL. This will prompt for a password to encrypt with.</dd> 
<dt><b>--keep-umask</b></dt> 
<dd>Keep the umask set to shell default, rather than overriding when executing the self-extracting archive.</dd> 
<dt><b>--compress</b></dt> 
<dd>Compress using the UNIX 'compress' command.</dd> 
<dt><b>--nocomp</b></dt> 
<dd>Do not compress the data.</dd> 
<dt><b>--complevel lvl</b></dt> 
<dd>Specify the compression level for gzip, bzip2, pbzip2, xz, zstd, lzo or lz4. Defaults to 9.</dd> 
<dt><b>--threads num</b></dt> 
<dd>Specify the number of threads to be used by compressors that support parallelization.</dd> 
<dt><b>--tar-format opt</b></dt> 
<dd>Specify the tar archive format (default is ustar); you may use any value accepted by your tar command (such as posix, v7, etc).</dd> 
<dt><b>--tar-extra opt</b></dt> 
<dd>Append more options to the tar command line.</dd> 
<dt><b>--notemp</b></dt> 
<dd>The archive will create archive_dir in the current directory and uncompress in ./archive_dir.</dd> 
<dt><b>--copy</b></dt> 
<dd>Upon extraction, the archive will first copy itself to a temporary directory.</dd> 
<dt><b>--append</b></dt> 
<dd>Append more files to an existing makeself archive. The label and startup scripts will then be ignored.</dd> 
<dt><b>--current</b></dt> 
<dd>Files will be extracted to the current directory. Both --current and --target dir imply --notemp.</dd> 
<dt><b>--target dir</b></dt> 
<dd>Extract directly to a target directory. Directory path can be either absolute or relative.</dd> 
<dt><b>--header file</b></dt> 
<dd>Specify location of the header script.</dd> 
<dt><b>--help-header file</b></dt> 
<dd>Add a header to the archive's help output.</dd> 
<dt><b>--cleanup file</b></dt> 
<dd>Specify a cleanup script that executes on interrupt and when finished successfully.</dd> 
<dt><b>--follow</b></dt> 
<dd>Follow the symlinks in the archive.</dd> 
<dt><b>--noprogress</b></dt> 
<dd>Do not show the progress during the decompression.</dd> 
<dt><b>--nooverwrite</b></dt> 
<dd>Do not extract the archive if the target directory already exists.</dd> 
<dt><b>--nox11</b></dt> 
<dd>Disable automatic spawn of an xterm if running in X11.</dd> 
<dt><b>--nowait</b></dt> 
<dd>Do not wait for user input after executing embedded program from an xterm.</dd> 
<dt><b>--nomd5</b></dt> 
<dd>Do not create a MD5 checksum for the archive.</dd> 
<dt><b>--sha256</b></dt> 
<dd>Adds a SHA256 checksum for the archive.</dd> 
<dt><b>--nocrc</b></dt> 
<dd>Do not create a CRC32 checksum for the archive.</dd> 
<dt><b>--lsm file</b></dt> 
<dd>LSM file describing the package.</dd> 
<dt><b>--license file</b></dt> 
<dd>Append a license file.</dd> 
<dt><b>--packaging-date date</b></dt> 
<dd>Use provided string as the packaging date instead of the current date.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is an example, assuming the user has a package image stored in a /home/joe/mysoft, and he wants to generate a self-extracting package named mysoft.sh, which will launch the &quot;setup&quot; script initially stored in /home/joe/mysoft:</p>
<dl> 
<dt>makeself.sh /home/joe/mysoft mysoft.sh &quot;Joe's Nice Software Package&quot; ./setup</dt> 
 
<dt>Here is also how I created the makeself.run archive which contains the Makeself distribution:</dt> 
 
<dt>makeself.sh --notemp makeself makeself.run &quot;Makeself by Stephane Peter&quot; echo &quot;Makeself has extracted itself&quot;</dt> 

</dl> <h2>AUTHORS</h2>
<p>Makeself has been written by Stephane Peter &lt;megastep@megastep.org&gt;. This man page was originally written by Bartosz Fenski &lt;fenio@o2.pl&gt; for the Debian GNU/Linux distribution (but it may be used by others).</p>
