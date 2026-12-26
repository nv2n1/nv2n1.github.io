---

title: "ddrescuelog(1)"
name: "ddrescuelog"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddrescuelog/"
description: "ddrescuelog – tool for ddrescue mapfiles"
---

<p>ddrescuelog – tool for ddrescue mapfiles</p> <h2>SYNOPSIS</h2>
<pre><code>ddrescuelog [options] mapfile</code></pre><h2>DESCRIPTION</h2>
<p>GNU ddrescuelog is a tool that manipulates ddrescue mapfiles, shows mapfile contents, converts mapfiles to/from other formats, compares mapfiles, tests rescue status, and can delete a mapfile if the rescue is done. Ddrescuelog operations can be restricted to one or several parts of the mapfile if the domain setting options are used.</p>
<p>Use a hyphen '-' as mapfile to read the mapfile from standard input (also in the options taking a mapfile argument) or to write the mapfile created by '--create-mapfile' to standard output.</p>
<p>NOTE: In versions of ddrescue prior to 1.20 the mapfile was called 'logfile'. The format is the same; only the name has changed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-a</b>, <b>--change-types=</b>&lt;ot&gt;,&lt;nt&gt;</dt> 
<dd>change the block types of mapfile</dd> 
<dt><b>-A</b>, <b>--annotate-mapfile</b></dt> 
<dd>add comments with human-readable pos/sizes</dd> 
<dt><b>-b</b>, <b>--block-size=</b>&lt;bytes&gt;</dt> 
<dd>block (sector) size in bytes [default 512]</dd> 
<dt><b>-B</b>, <b>--binary-prefixes</b></dt> 
<dd>show binary multipliers in numbers [SI]</dd> 
<dt><b>-c</b>, <b>--create-mapfile[=</b>&lt;tt&gt;]</dt> 
<dd>create mapfile from list of blocks [+-]</dd> 
<dt><b>-C</b>, <b>--complete-mapfile[=</b>&lt;t&gt;]</dt> 
<dd>complete mapfile adding blocks of type t [?]</dd> 
<dt><b>-d</b>, <b>--delete-if-done</b></dt> 
<dd>delete the mapfile if rescue is finished</dd> 
<dt><b>-D</b>, <b>--done-status</b></dt> 
<dd>return 0 if rescue is finished</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>overwrite existing output files</dd> 
<dt><b>-F</b>, <b>--format=</b>&lt;name&gt;</dt> 
<dd>format for <b>-c</b> and <b>-l</b> (list, bitmap-[bl]e)</dd> 
<dt><b>-H</b>, <b>--make-test=</b>&lt;C:H:S:to:bh&gt;</dt> 
<dd>create mapfile for test mode of ddrescue</dd> 
<dt><b>-i</b>, <b>--input-position=</b>&lt;bytes&gt;</dt> 
<dd>starting position of rescue domain [0]</dd> 
<dt><b>-l</b>, <b>--list-blocks=</b>&lt;types&gt;</dt> 
<dd>print block numbers of given types (?*/-+)</dd> 
<dt><b>-L</b>, <b>--loose-domain</b></dt> 
<dd>accept unordered domain mapfile with gaps</dd> 
<dt><b>-m</b>, <b>--domain-mapfile=</b>&lt;file&gt;</dt> 
<dd>restrict domain to finished blocks in &lt;file&gt;</dd> 
<dt><b>-n</b>, <b>--invert-mapfile</b></dt> 
<dd>invert block types (finished &lt;--&gt; others)</dd> 
<dt><b>-o</b>, <b>--output-position=</b>&lt;bytes&gt;</dt> 
<dd>starting position in output file [ipos]</dd> 
<dt><b>-p</b>, <b>--compare-mapfile=</b>&lt;file&gt;</dt> 
<dd>compare block types in domain of both files</dd> 
<dt><b>-P</b>, <b>--compare-as-domain=</b>&lt;file&gt;</dt> 
<dd>like <b>-p</b> but compare finished blocks only</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all messages</dd> 
<dt><b>-s</b>, <b>--size=</b>&lt;bytes&gt;</dt> 
<dd>maximum size of rescue domain to be processed</dd> 
<dt><b>-t</b>, <b>--show-status</b></dt> 
<dd>show a summary of mapfile contents</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (a 2nd <b>-v</b> gives more)</dd> 
<dt><b>-x</b>, <b>--xor-mapfile=</b>&lt;file&gt;</dt> 
<dd>XOR the finished blocks in file with mapfile</dd> 
<dt><b>-y</b>, <b>--and-mapfile=</b>&lt;file&gt;</dt> 
<dd>AND the finished blocks in file with mapfile</dd> 
<dt><b>-z</b>, <b>--or-mapfile=</b>&lt;file&gt;</dt> 
<dd>OR the finished blocks in file with mapfile</dd> 
<dt><b>--shift</b></dt> 
<dd>shift all block positions by (opos - ipos)</dd>
</dl>
<p>Numbers may be in decimal, hexadecimal, or octal, may contain underscore separators between groups of digits, and may be followed by a SI or binary multiplier and 's' for 'sectors': 1_234_567kB, 4Kis, 0x1234_5678, 07_777. The syntax of the argument of option '-H' is &lt;cylinders:heads:sectors1[-sectors2[,tracks_per_zone]]:track_order:bad_head&gt;</p> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems (file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused ddrescuelog to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-ddrescue@gnu.org <br/> Ddrescue home page: http://www.gnu.org/software/ddrescue/ddrescue.html <br/> General help using GNU software: http://www.gnu.org/gethelp</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ddrescuelog</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ddrescuelog</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ddrescue</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
