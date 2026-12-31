---

title: "wimlib-imagex-update(1)"
name: "wimlib-imagex-update"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-update/"
description: "wimupdate – Update a WIM image"
---

<p>wimupdate – Update a WIM image</p> <h2>SYNOPSIS</h2>
<pre><code>wimupdate WIMFILE [IMAGE] [OPTION...] [&lt; CMDFILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimupdate</b>, or equivalently <b>wimlib-imagex update</b>, modifies the specified <i>IMAGE</i> in the Windows Imaging (WIM) archive <i>WIMFILE</i> by adding, deleting, or renaming files or directories in it.</p>
<p><i>IMAGE</i> specifies the image in <i>WIMFILE</i> to update. It may be the 1-based index of an image or the name of an image. It may be omitted if <i>WIMFILE</i> contains only one image. You can use <b>wiminfo</b>(1) to list the images contained in <i>WIMFILE</i>.</p>
<p>The modifications to perform on the WIM image are specified as a sequence of commands, one per line, read in a text file (UTF-8 or UTF-16LE encoded; plain ASCII is also fine) from standard input. It is recommended that standard input be redirected from a file (<i>CMDFILE</i>), as shown above, rather than typing in commands interactively. Alternatively, to specify a command directly on the command line, see the <b>--command</b> option.</p> <h2>AVAILABLE COMMANDS</h2>
<p>This section documents the commands that may appear in the <i>CMDFILE</i> described above.</p> <h3><b>add</b> [<i>OPTION</i>...] <i>SOURCE</i> <i>DESTINATION</i></h3>
<p>Add a file or directory tree to the WIM image. <i>SOURCE</i> must specify the path to a file or directory on your filesystem. <i>DESTINATION</i> must specify the path inside the WIM image at which to add the file or directory tree.</p>
<p>If <i>DESTINATION</i> names an existing directory in the WIM image, then <i>SOURCE</i> must also name a directory. This causes the contents of the <i>SOURCE</i> directory to be added to the <i>DESTINATION</i> directory.</p>
<p>If <i>DESTINATION</i> names an existing nondirectory file in the WIM image, then <i>SOURCE</i> must also name a nondirectory file. By default, this causes the <i>DESTINATION</i> file to be replaced with the <i>SOURCE</i> file. Or, with <b>--no-replace</b> specified, this generates an error.</p>
<p>If <i>DESTINATION</i> does not exist in the WIM image, then any prerequisite directories are created as needed to add the <i>SOURCE</i> at that location.</p>
<p>The <b>add</b> command supports a subset of the options accepted by <b>wimcapture</b>; namely, <b>--dereference</b>, <b>--unix-data</b>, <b>--no-acls</b>, and <b>--strict-acls</b>. See <b>wimcapture</b>(1) for explanations of these options.</p>
<p>In addition, the <b>add</b> command supports the <b>--no-replace</b> option, which causes the <b>add</b> command to refuse to overwrite existing nondirectory files in the WIM image.</p> <h3><b>delete</b> [<i>OPTION</i>...] <i>PATH</i></h3>
<p>Delete a file or directory tree from the WIM image. <i>PATH</i> must specify the path inside the WIM image of the file or directory tree to delete.</p>
<p>The available options for the <b>delete</b> command are:</p>
<dl> 
<dt><b>--force</b></dt> 
<dd>Do not issue an error if the path to delete does not exist.</dd> 
<dt><b>--recursive</b></dt> 
<dd>Delete the file or directory tree recursively; if not specified, an error is issued if the path to delete is a directory.</dd>
</dl> <h3><b>rename</b> <i>OLD_PATH</i> <i>NEW_PATH</i></h3>
<p>Rename a file or directory tree inside the WIM image. <i>OLD_PATH</i> must specify the old path of the file or directory tree inside the WIM image, and <i>NEW_PATH</i> must specify the new path for the file or directory tree. This command follows the semantics of the POSIX <b>rename</b> (3) function; in particular, a pre-existing file at <i>NEW_PATH</i> will be deleted if present, except in certain cases such as attempting to rename a directory to a non-directory, which is not allowed.</p>
<p>There are no options available for the <b>rename</b> command.</p> <h2>OPTIONS</h2>
<p>The following options are accepted on the command line by <b>wimupdate</b> itself:</p>
<dl> 
<dt><b>--dereference</b></dt> 
<dd>Use <b>--dereference</b> for all <b>add</b> commands.</dd> 
<dt><b>--unix-data</b></dt> 
<dd>Use <b>--unix-data</b> for all <b>add</b> commands.</dd> 
<dt><b>--no-acls</b></dt> 
<dd>Use <b>--no-acls</b> for all <b>add</b> commands.</dd> 
<dt><b>--strict-acls</b></dt> 
<dd>Use <b>--strict-acls</b> for all <b>add</b> commands.</dd> 
<dt><b>--no-replace</b></dt> 
<dd>Use <b>--no-replace</b> for all <b>add</b> commands.</dd> 
<dt><b>--config</b>=<i>FILE</i></dt> 
<dd>Set the capture configuration file for all <b>add</b> commands. See the description of this option to <b>wimcapture</b>(1).</dd> 
<dt><b>--force</b></dt> 
<dd>Use <b>--force</b> for all <b>delete</b> commands.</dd> 
<dt><b>--recursive</b></dt> 
<dd>Use <b>--recursive</b> for all <b>delete</b> commands.</dd> 
<dt><b>--check</b></dt> 
<dd>Before updating the WIM, verify its integrity if it contains extra integrity information. Also include extra integrity information in the updated WIM even if it was not present before.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>Include extra integrity information in the updated WIM, i.e. like <b>--check</b> but don't also verify the WIM beforehand.</dd> 
<dt><b>--threads</b>=<i>NUM_THREADS</i></dt> 
<dd>Number of threads to use for compressing newly added files. Default: autodetect (number of processors).</dd> 
<dt><b>--rebuild</b></dt> 
<dd>Rebuild the entire WIM rather than appending the updated data to the end of it. Rebuilding the WIM is slower, but will save a little bit of space that would otherwise be left as a hole in the WIM file.</dd>
<dd>See <b>wimoptimize</b>(1) for a more customizable way of rebuilding (and optionally recompressing) a WIM file. If running <b>wimoptimize</b> after <b>wimupdate</b>, there is no need to specify <b>--rebuild</b> to <b>wimupdate</b>.</dd></dl>
<dl> 
<dt><b>--command</b>=<i>STRING</i></dt> 
<dd>Instead of reading update commands from standard input, read a single update command directly from the string <i>STRING</i> specified on the command line. This option cannot be provided more than one time and cannot be used to specify more than one update command. Note that the <i>STRING</i>, as well as any paths containing spaces within the <i>STRING</i> must be appropriately quoted. If running from cmd.exe on Windows, you should use double quotes for the outer quotes and single quotes for the inner quotes. Example:</dd>
</dl> <p>wimupdate boot.wim 1 --command=&quot;add 'C:\My Dir' '\My Dir'&quot;</p> <dl> 
 
<dd>This option is provided for convenience only. Do not execute <b>wimupdate</b> multiple consecutive times, each time passing the <b>--command</b> option! This is inefficient. Instead, generate an update command file and provide it (on standard input) to a single invocation of <b>wimupdate</b>, as explained in this document.</dd>
</dl>
<dl> 
<dt><b>--wimboot-config</b>=<i>FILE</i></dt> 
<dd>If this option is specified, no commands shall be read from standard input, and instead the following command shall be executed:</dd>
</dl> <pre><b>add</b> <i>FILE</i> /Windows/System32/WimBootCompress.ini</pre> 
<dl> 
 
<dd>This sets <i>FILE</i> as the WIMBoot configuration file for the image. The [PrepopulateList] section of this file specifies path globs that shall not be extracted as WIMBoot pointer files (perhaps due to being needed early in the boot process). See the documentation for the <b>--wimboot</b> option of <b>wimapply</b>(1) for more information.</dd>
</dl>
<dl> 
<dt><b>--unsafe-compact</b></dt> 
<dd>Compact the WIM archive in-place and append any new data, eliminating &quot;holes&quot;. This is efficient, but in general this option should <i>not</i> be used because a failed or interrupted compaction will corrupt the WIM archive. For more information, see the documentation for this option in <b>wimoptimize</b>(1).</dd> 
<dt><b>--ref</b>=&quot;<i>GLOB</i>&quot;</dt> 
<dd>File glob of WIM(s) on which the delta WIM is based. Updating split WIMs is not allowed, but updating delta WIMs is allowed. When updating a delta WIM, the WIM(s) on which the delta WIM is based should be specified using this option. (It isn't a hard requirement, but it's needed for data deduplication to work fully and for the TOTALBYTES statistic to be correctly updated.)</dd>
</dl> <h2>NOTES</h2>
<p><b>wimupdate</b> can be viewed as redundant with <b>wimmountrw</b>, since a WIM image can also be updated by mounting it read-write. However, <b>wimupdate</b> works on all platforms including Windows, whereas <b>wimmountrw</b> only works on Linux.</p>
<p>Symbolic links inside a WIM image are not dereferenced when being interpreted. So, for example, if you have a WIM image that contains a symbolic link &quot;/Documents and Settings&quot; -&gt; &quot;/Users&quot; where &quot;/Users&quot; is a directory, then a subdirectory named &quot;Public&quot; in this directory must be specified as &quot;/Users/Public&quot; rather than &quot;/Documents and Settings/Public&quot;.</p>
<p>All paths to files or directories within the WIM image must be specified relative to the root of the image. However, the leading slash is optional, and both forward slashes and backslashes are accepted. In addition, on Windows, the paths are by default treated case-insensitively, while on UNIX-like systems, the paths are by default treated case-sensitively. The default case sensitivity may be changed by setting the <b>WIMLIB_IMAGEX_IGNORE_CASE</b> environmental variable to 0 or 1.</p>
<p>The command file (<i>CMDFILE</i>) is parsed by <b>wimupdate</b> itself and not by the system shell. Therefore, its syntax is limited. However, comment lines beginning with '#' are allowed, and it is also possible to quote arguments with whitespace inside them.</p>
<p>On UNIX-like systems, you cannot use <b>wimupdate</b> to add files to an image directly from an NTFS volume using libntfs-3g, even though <b>wimcapture</b> supports capturing a full image this way.</p>
<p>Except when using <b>--unsafe-compact</b>, it is safe to abort a <b>wimupdate</b> command partway through; however, after doing this, it is recommended to run <b>wimoptimize</b> to remove any data that was appended to the physical WIM file but not yet incorporated into the structure of the WIM, unless <b>--rebuild</b> was specified, in which case you should delete the temporary file left over.</p> <h2>EXAMPLES</h2>
<p>All the examples below show the update command file to be created as well as the <b>wimupdate</b> command to run to perform the updates.</p>
<p>Delete two files from a WIM image:</p>

<p><i>update_commands.txt</i>:</p>

<pre>delete /setup.exe
delete /sources/setup.exe</pre> 
<p>$ wimupdate boot.wim 2 &lt; update_commands.txt</p>
<p>Add some files and directories to a WIM image. Note that the first path of each <b>add</b> command specifies the files to add, while the second path of each <b>add</b> command specify the locations at which to add them inside the WIM image:</p>

<p><i>update_commands.txt</i>:</p>

<pre>add somedir     /dir
add somefile    /dir/file</pre> 
<p>$ wimupdate boot.wim 2 &lt; update_commands.txt</p>
<p>Rename a file inside a WIM image.</p>

<p><i>update_commands.txt</i>:</p>

<pre>rename /dir_in_wim/oldfile.txt /dir_in_wim/newfile.txt</pre> 
<p>$ wimupdate boot.wim 2 &lt; update_commands.txt</p>
<p>Using additional features, such as comments, options, and overlays, and including extra integrity information in the updated WIM:</p>

<p><i>update_commands.txt</i>:</p>

<pre>#
# This file specifies some changes to make to a WIM image.
#
# Add a new directory containing files I want in the image.
# The quotes are necessary because the directory name
# contains a space.
add &quot;My Directory&quot; &quot;/My Directory&quot;
# Add the contents of &quot;Another Directory&quot; to the
# &quot;/My Directory&quot; we just created in the WIM image.  Since
# the destination path already exists, this performs an
# overlay.
add &quot;Another Directory&quot; &quot;/My Directory&quot;
# Rename some file for some reason.
rename /dir_in_wim/oldfile.txt /dir_in_wim/newfile.txt
# Delete an unwanted directory.
delete --recursive /Users/Me/Documents/Junk</pre> 
<p>$ wimupdate boot.wim 2 --check &lt; update_commands.txt</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wimcapture</b>(1) <b>wiminfo</b>(1) <b><a href="/docs/linux/man/1-wimmountrw/">wimmountrw</a></b>(1) <b>wimoptimize</b>(1)</p>
