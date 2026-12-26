---

title: "lrzip(1)"
name: "lrzip"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lrzip/"
description: "lrzip – a large-file compression program"
---

<p>lrzip – a large-file compression program</p> <h2>SYNOPSIS</h2>
<pre><code>lrzip [OPTIONS] &lt;file&gt;
  
  lrzip -d [OPTIONS] &lt;file&gt;
  
  lrunzip [OPTIONS] &lt;file&gt;
  
  lrzcat [OPTIONS] &lt;file&gt;
  
  lrztar [lrzip options] &lt;directory&gt;
  
  lrztar -d [lrzip options] &lt;directory&gt;
  
  lrzuntar [lrzip options] &lt;directory&gt;
  
  lrz [lrz options] &lt;directory&gt;
  
  LRZIP=NOCONFIG [lrzip|lrunzip] [OPTIONS] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>LRZIP is a file compression program designed to do particularly well on very large files containing long distance redundancy. lrztar is a wrapper for LRZIP to simplify compression and decompression of directories.</p> <h2>OPTIONS SUMMARY</h2>
<p>Here is a summary of the options to lrzip.</p>

<pre>General options:
 -c, --check             check integrity of file written on decompression
 -d, --decompress        decompress
 -e, --encrypt[=password] password protected sha512/aes128 encryption on compression
 -h, -?, --help          show help
 -H, --hash              display md5 hash integrity information
 -i, --info              show compressed file information
 -q, --quiet             don't show compression progress
 -Q, --very-quiet        don't show any output
 -r, --recursive         operate recursively on directories
 -t, --test              test compressed file integrity
 -v[v], --verbose        Increase verbosity
 -V, --version           show version
Options affecting output:
 -D, --delete            delete existing files
 -f, --force             force overwrite of any existing files
 -k, --keep-broken       keep broken or damaged output files
 -o, --outfile filename  specify the output file name and/or path
 -O, --outdir directory  specify the output directory when -o is not used
 -S, --suffix suffix     specify compressed suffix (default '.lrz')
Options affecting compression:
 -b, --bzip2             bzip2 compression
 -g, --gzip              gzip compression using zlib
 -l, --lzo               lzo compression (ultra fast)
 -n, --no-compress       no backend compression - prepare for other compressor
 -z, --zpaq              zpaq compression (best, extreme compression, extremely slow)
Low level options:
 -L, --level level       set lzma/bzip2/gzip compression level (1-9, default 7)
 -N, --nice-level value  Set nice value to value (default 19)
 -p, --threads value     Set processor count to override number of threads
 -m, --maxram size       Set maximum available ram in hundreds of MB
                         overrides detected amount of available ram
 -T, --threshold         Disable LZ4 compressibility testing
 -U, --unlimited         Use unlimited window size beyond ramsize (potentially much slower)
 -w, --window size       maximum compression window in hundreds of MB
                         default chosen by heuristic dependent on ram and chosen compression
LRZIP=NOCONFIG environment variable setting can be used to bypass lrzip.conf.
TMP environment variable will be used for storage of temporary files when needed.
TMPDIR may also be stored in lrzip.conf file.
If no filenames or &quot;-&quot; is specified, stdin/out will be used.
</pre>  <h2>General options</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>This option enables integrity checking of the file written to disk on decompression. All decompression is tested internally in lrzip with either crc32 or md5 hash checking depending on the version of the archive already. However the file written to disk may be corrupted for other reasons to do with other userspace problems such as faulty library versions, drivers, hardware failure and so on. Enabling this option will make lrzip perform an md5 hash check on the file that's written to disk. When the archive has the md5 value stored in it, it is compared to this. Otherwise it is compared to the value calculated during decompression. This offers an extra guarantee that the file written is the same as the original archived.</dd> 
<dt><b>-d</b></dt> 
<dd>Decompress. If this option is not used then lrzip looks at the name used to launch the program. If it contains the string &quot;lrunzip&quot; then the -d option is automatically set. If it contains the string &quot;lrzcat&quot; then the -d -o - options are automatically set.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--encrypt</b>[=<i>password</i>]</dt> 
<dd>Encrypt. This option enables high grade password encryption using a combination of multiply sha512 hashed password, random salt and aes128 CBC encryption. Passwords up to 500 characters long are supported, and the encryption mechanism used virtually guarantees that the same file created with the same password will never be the same. Furthermore, the password hashing is increased according to the date the file is encrypted, increasing the number of CPU cycles required for each password attempt in accordance with Moore's law, thus making the difficulty of attempting brute force attacks proportional to the power of modern computers.</dd> 
<dt><b>-h|-?</b></dt> 
<dd>Print an options summary page</dd> 
<dt><b>-H</b></dt> 
<dd>This shows the md5 hash value calculated on compressing or decompressing an lrzip archive. By default all compression has the md5 value calculated and stored in all archives since version 0.560. On decompression, when an md5 value has been found, it will be calculated and used for integrity checking. If the md5 value is not stored in the archive, it will not be calculated unless explicitly specified with this option, or check integrity (see below) has been requested.</dd> 
<dt><b>-i</b></dt> 
<dd>This shows information about a compressed file. It shows the compressed size, the decompressed size, the compression ratio, what compression was used and what hash checking will be used for internal integrity checking. Note that the compression mode is detected from the first block only and it will show no compression used if the first block was incompressible, even if later blocks were compressible. If verbose options -v or -vv are added, a breakdown of all the internal blocks and progressively more information pertaining to them will also be shown.</dd> 
<dt><b>-q</b></dt> 
<dd>If this option is specified then lrzip will not show the percentage progress while compressing. Note that compression happens in bursts with lzma compression which is the default compression. This means that it will progress very rapidly for short periods and then stop for long periods.</dd> 
<dt><b>-Q</b></dt> 
<dd>If this option is specified then lrzip will not show any output to the console except for error messages.</dd> 
<dt><b>-r</b></dt> 
<dd>If this option is specified, lrzip will recursively enter the directories specified, compressing or decompressing every file individually in the same directory. Note for better compression it is recommended to instead combine files in a tar file rather than compress them separately, either manually or with the lrztar helper.</dd> 
<dt><b>-t</b></dt> 
<dd>This tests the compressed file integrity. It does this by decompressing it to a temporary file and then deleting it.</dd> 
<dt><b>-v[v]</b></dt> 
<dd>Increases verbosity. -vv will print more messages than -v.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the lrzip version number</dd>
</dl> <h2>Options affecting output</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>If this option is specified then lrzip will delete the source file after successful compression or decompression. When this option is not specified then the source files are not deleted.</dd> 
<dt><b>-f</b></dt> 
<dd>If this option is not specified (Default) then lrzip will not overwrite any existing files. If you set this option then rzip will silently overwrite any files as needed.</dd> 
<dt><b>-k</b></dt> 
<dd>This option will keep broken or damaged files instead of deleting them. When compression or decompression is interrupted either by user or error, or a file decompressed fails an integrity check, it is normally deleted by LRZIP.</dd> 
<dt><b>-o</b></dt> 
<dd>Set the output file name. If this option is not set then the output file name is chosen based on the input name and the suffix. The -o option cannot be used if more than one file name is specified on the command line.</dd> 
<dt><b>-O</b></dt> 
<dd>Set the output directory for the default filename. This option cannot be combined with -o.</dd> 
<dt><b>-S</b></dt> 
<dd>Set the compression suffix. The default is '.lrz'.</dd>
</dl> <h2>Options affecting compression</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Bzip2 compression. Uses bzip2 compression for the 2nd stage, much like the original rzip does.</dd> 
<dt><b>-g</b></dt> 
<dd>Gzip compression. Uses gzip compression for the 2nd stage. Uses libz compress and uncompress functions.</dd> 
<dt><b>-l</b></dt> 
<dd>LZO Compression. If this option is set then lrzip will use the ultra fast lzo compression algorithm for the 2nd stage. This mode of compression gives bzip2 like compression at the speed it would normally take to simply copy the file, giving excellent compression/time value.</dd> 
<dt><b>-n</b></dt> 
<dd>No 2nd stage compression. If this option is set then lrzip will only perform the long distance redundancy 1st stage compression. While this does not compress any faster than LZO compression, it produces a smaller file that then responds better to further compression (by eg another application), also reducing the compression time substantially.</dd> 
<dt><b>-z</b></dt> 
<dd>ZPAQ compression. Uses ZPAQ compression which is from the PAQ family of compressors known for having some of the highest compression ratios possible but at the cost of being extremely slow on both compress and decompress (4x slower than lzma which is the default).</dd>
</dl> <h2>Low level options</h2>
<dl> 
<dt><b>-L 1..9</b></dt> 
<dd>Set the compression level from 1 to 9. The default is to use level 7, which gives good all round compression. The compression level is also strongly related to how much memory lrzip uses. See the -w option for details.</dd> 
<dt><b>-N value</b></dt> 
<dd>The default nice value is 19. This option can be used to set the priority scheduling for the lrzip backup or decompression. Valid nice values are from -20 to 19. Note this does NOT speed up or slow down compression.</dd> 
<dt><b>-p value</b></dt> 
<dd>Set the number of processor count to determine the number of threads to run. Normally lrzip will scale according to the number of CPUs it detects. Using this will override the value in case you wish to use less CPUs to either decrease the load on your machine, or to improve compression. Setting it to 1 will maximise compression but will not attempt to use more than one CPU.</dd> 
<dt><b>-T</b></dt> 
<dd>Disables the LZ4 compressibility threshold testing when a slower compression back-end is used. LZ4 testing is normally performed for the slower back-end compression of LZMA and ZPAQ. The reasoning is that if it is completely incompressible by LZ4 then it will also be incompressible by them. Thus if a block fails to be compressed by the very fast LZ4, lrzip will not attempt to compress that block with the slower compressor, thereby saving time. If this option is enabled, it will bypass the LZ4 testing and attempt to compress each block regardless.</dd> 
<dt><b>-U </b></dt> 
<dd>Unlimited window size. If this option is set, and the file being compressed does not fit into the available ram, lrzip will use a moving second buffer as a &quot;sliding mmap&quot; which emulates having infinite ram. This will provide the most possible compression in the first rzip stage which can improve the compression of ultra large files when they're bigger than the available ram. However it runs progressively slower the larger the difference between ram and the file size, so is best reserved for when the smallest possible size is desired on a very large file, and the time taken is not important.</dd> 
<dt><b>-w n</b></dt> 
<dd>Set the maximum allowable compression window size to n in hundreds of megabytes. This is the amount of memory lrzip will search during its first stage of pre-compression and is the main thing that will determine how much benefit lrzip will provide over ordinary compression with the 2nd stage algorithm. If not set (recommended), the value chosen will be determined by an internal heuristic in lrzip which uses the most memory that is reasonable, without any hard upper limit. It is limited to 2GB on 32bit machines. lrzip will always reduce the window size to the biggest it can be without running out of memory.</dd>
</dl> <h2>INSTALLATION</h2>
<p>&quot;make install&quot; or just install lrzip somewhere in your search path.</p> <h2>COMPRESSION ALGORITHM</h2>
<p>LRZIP operates in two stages. The first stage finds and encodes large chunks of duplicated data over potentially very long distances in the input file. The second stage is to use a compression algorithm to compress the output of the first stage. The compression algorithm can be chosen to be optimised for extreme size (zpaq), size (lzma - default), speed (lzo), legacy (bzip2 or gzip) or can be omitted entirely doing only the first stage. A one stage only compressed file can almost always improve both the compression size and speed done by a subsequent compression program.</p>

<p>The key difference between lrzip and other well known compression algorithms is its ability to take advantage of very long distance redundancy. The well known deflate algorithm used in gzip uses a maximum history buffer of 32k. The block sorting algorithm used in bzip2 is limited to 900k of history. The history buffer in lrzip can be any size long, not even limited by available ram.</p>
<p>It is quite common these days to need to compress files that contain long distance redundancies. For example, when compressing a set of home directories several users might have copies of the same file, or of quite similar files. It is also common to have a single file that contains large duplicated chunks over long distances, such as pdf files containing repeated copies of the same image. Most compression programs won't be able to take advantage of this redundancy, and thus might achieve a much lower compression ratio than lrzip can achieve.</p> <h2>FILES</h2>
<p>LRZIP recognises a configuration file that contains default settings. This configuration is searched for in the current directory, /etc/lrzip, and $HOME/.lrzip. The configuration filename must be <b>lrzip.conf</b>.</p> <h2>ENVIRONMENT</h2>
<p>By default, lrzip will search for and use a configuration file, lrzip.conf. If the user wishes to bypass the file, a startup ENV variable may be set. <br/> <b>LRZIP =</b> <i>NOCONFIG </i> <b>[lrzip|lrunzip]</b> [OPTIONS] &lt;file&gt; <br/> which will force lrzip to ignore the configuration file.</p> <h2>HISTORY - Notes on rzip by Andrew Tridgell</h2>
<p>The ideas behind rzip were first implemented in 1998 while I was working on rsync. That version was too slow to be practical, and was replaced by this version in 2003. LRZIP was created by the desire to have better compression and/or speed by Con Kolivas on blending the lzma and lzo compression algorithms with the rzip first stage, and extending the compression windows to scale with increasing ram sizes.</p> <h2>BUGS</h2>
<p>Nil known.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-lrzip-conf/">lrzip.conf</a>(5), <a href="/docs/linux/man/1-lrunzip/">lrunzip</a>(1), <a href="/docs/linux/man/1-lrzcat/">lrzcat</a>(1), <a href="/docs/linux/man/1-lrztar/">lrztar</a>(1), <a href="/docs/linux/man/1-lrzuntar/">lrzuntar</a>(1), lrz(1), <a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), <a href="/docs/linux/man/1-gzip/">gzip</a>(1), <a href="/docs/linux/man/1-lzop/">lzop</a>(1), rzip(1), <a href="/docs/linux/man/1-zip/">zip</a>(1)</p>
 <h2>DIAGNOSTICS</h2>
<p>Exit status is normally 0; if an error occurs, exit status is 1, usage errors is 2.</p>
 <h2>AUTHOR and CREDITS</h2>
<p>lrzip is being extensively bastardised from rzip by Con Kolivas. <br/> rzip was written by Andrew Tridgell. <br/> lzma was written by Igor Pavlov. <br/> lzo was written by Markus Oberhumer. <br/> zpaq was written by Matt Mahoney. <br/> Peter Hyman added informational output, updated LZMA SDK, and added lzma multi-threading capabilities.</p>
<p>If you wish to report a problem, or make a suggestion, then please consult the git repository at: https://github.com/ckolivas/lrzip</p>
<p>lrzip is released under the GNU General Public License version 2. Please see the file COPYING for license details.</p>
