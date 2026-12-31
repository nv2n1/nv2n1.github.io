---

title: "hbf2gf(1)"
name: "hbf2gf"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hbf2gf/"
description: "hbf2gf – convert a CJK bitmap font into subfonts usable by TeX and Omega."
---

<p>hbf2gf – convert a CJK bitmap font into subfonts usable by TeX and Omega.</p> <h2>SYNOPSIS</h2>
<pre><code>hbf2gf [-q] configuration-file[.cfg]
hbf2gf
[-q] [-p] [-g] [-n] subfont-name x-resolution [y-scale | y-resolution]
hbf2gf -t [-q] subfont-name
hbf2gf --version | --help</code></pre><h2>DESCRIPTION</h2>
<p>CJK bitmap fonts can't be directly used with TeX because the number of characters in such fonts exceeds 256, the limit of a TeX font. Thus it is necessary to split these fonts into subfonts, and this is exactly what <b>hbf2gf</b> does.</p>
<p>As the name says, <b>hbf2gf</b> uses CJK fonts in a certain format which is called <b>Hanzi Bitmap Font</b> (<b>HBF</b>) format. It simply consists of the CJK bitmap file(s) and a text file in a format very similar to the BDF format of the X Window System which describes the bitmap font files: the encoding, the size, etc. The produced GF files can then be converted with <b>gftopk</b> into standard PK files.</p>
<p><b>hbf2gf</b> can be called in three modes:</p>
<p> <br/> <b>hbf2gf</b> [<b>-q</b>] <i>configuration-file</i>[<i>.cfg</i>]</p>
<p> <br/> This call normally creates a set of GF files, one PL file, and a batch file which must be executed after <b>hbf2gf</b> has finished. This script will then call <b>gftopk</b> to convert all GF files into PK files, and it will call <b>pltotf</b> to convert the PL file into a TFM file. Finally it will copy the TFM file so that each PK file has its TFM file (which are all identical).</p>
<p> <br/> If <b>ofm_file</b> is set to ‘yes’ in the configuration file, OFM and OVF files will be created too.</p>
<p> <br/> <b>-q</b> makes <b>hbf2gf</b> quiet.</p>
<p> <br/> <b>hbf2gf</b> <br/> [<b>-q</b>] [<b>-p</b>] [<b>-g</b>] [<b>-n</b>] <i>subfont-name x-resolution</i> [<i>y-scale</i> |<i> y-resolution</i>]</p>
<p> <br/> This mode is intended for use with <b>mktexpk</b> and its derivates. Only one GF file together with a PL file for the given subfont will be computed, taking the horizontal resolution and a vertical scaling factor (if the value is smaller than 10) resp. the vertical resolution (otherwise) from the command line, ignoring the <b>nmb_fonts</b> parameter of the configuration file. The last two characters (which are interpreted as the subfont number) are stripped to get the name for the configuration file (which must end with ‘.cfg’). No job file will be created. If option <b>-p</b> is set, no PL file is created. If <b>-g</b> is set, no GF file is created. The extension can be controlled with <b>-n</b>; if set, the extension is ‘.gf’, otherwise ‘.&lt;<i>resolution</i>&gt;gf’. <b>-q</b> makes <b>hbf2gf</b> quiet.</p>
<p> <br/> <b>hbf2gf</b> <br/> <b>-t</b> [<b>-q</b>] <i>subfont-name</i></p>
<p> <br/> This mode is intended for use with scripts like <b>mktexpk</b>; it tests whether the specified subfont name leads to an <b>hbf2gf</b> configuration file. It returns 0 on success and prints out the name of that configuration file (provided the <b>-q</b> switch isn't set). This test isn't a thorough one; it only removes the last two characters and checks whether a configuration file with that name exists.</p>
<p>See the next section for more details about configuration files.</p>
<p>Specifying the option <b>--version</b> returns the current version of <b>hbf2gf</b> and the used file search library (e.g. <b>kpathsea</b>). Usage information is shown with the <b>--help</b> parameter.</p> <h2>CONFIGURATION FILE</h2>
<p>Here a sample configuration file (gsfs14.cfg) for a 56×56 Chinese font in GB encoding; note that all information about the font is in the jfs56.hbf file. See the <b>FILE SEARCHING</b> section how HBF fonts and <b>hbf2gf</b> configuration files are found. See the <b>AVAILABILITY</b> section where to get CJK fonts together with its HBF files:</p>

<pre>  hbf_header     jfs56.hbf
  mag_x          1
  threshold      128
  comment        jianti fansongti 56x56 pixel font
  design_size    14.4
  y_offset       -13
  nmb_files      -1
  output_name    gsfs14
  checksum       123456789
  dpi_x          300
  pk_files       no
  tfm_files      yes
  coding         codingscheme GuoBiao encoded TeX text
  pk_directory   $HBF_TARGET/pk/modeless/gb2312/gsfs14/
  tfm_directory  $HBF_TARGET/tfm/gb2312/gsfs14/</pre>
<p>A configuration file is a plain text file consisting of keywords and its arguments. A keyword must start a line, otherwise the whole line will be ignored. If the word starting a line is not a keyword, the line will be ignored too. Empty lines will also be skipped. The search for keywords is case insensitive; in contrast, the arguments will be taken exactly as given (except ‘yes’ and ‘no’ which can be written with uppercase or lowercase letters). Each keyword has one argument which must be separated by whitespace (blanks or tabs) from the keyword and must be on the same line. Each line must not be longer than 256 characters.</p>
<p>You can use environment variables in the configuration file. The escape character starting an environment variable in the configuration file is always ‘$’, even for operating systems like DOS which has other conventions. <b>hbf2gf</b> recognizes only environment variable names which start with a letter or an underscore, followed by alphanumeric characters or underscores. You can surround the variable with braces to indicate where the variable name ends, for example ${FOO}. To get a dollar sign you must write ‘$$’. The expansion of environment variables in hbf2gf itself (without the help of either kpathsea, emtexdir, or MiKTeX searching routines) is very limited; this feature has been carried over from previous versions. It can't expand variables set in texmf.cnf; it also can't handle more than one directory as the variable's value. <b>Don't use it except for the ‘pk_directory’ and ‘tfm_directory’</b> <b>parameters!</b></p>
<p>This is the list of all necessary keywords:</p>
<dl> 
<dt><b>hbf_header</b></dt> 
<dd>The HBF header file name of the input font(s). <b>hbf2gf</b> uses the given searching mechanism (kpathsea, emtexdir, or MiKTeX) to locate this file.</dd> 
<dt><b>output_name</b></dt> 
<dd>The name stem of the output files. A running two digit decimal number starting with ‘01’ will be appended. For Unicode fonts see the keyword <b>unicode</b> below. This value is in almost all cases identical to the name of the configuration file.</dd>
</dl>
<p>And now all optional keywords:</p>
<dl> 
<dt><b>x_offset</b></dt> 
<dd>Increases the character width. Will be applied on both sides; default for non-rotated glyphs is the value given in the HBF header (<b>HBF_BITMAP_BOUNDING_BOX</b>) scaled to <b>design_size</b> (in pixels).</dd> 
<dt><b>y_offset</b></dt> 
<dd>Shifts all characters up or down; default for non-rotated glyphs is the value given in the HBF header (<b>HBF_BITMAP_BOUNDING_BOX</b>) scaled to <b>design_size</b> (in pixels).</dd> 
<dt><b>design_size</b></dt> 
<dd>The design size (in points) of the font. <b>x_offset</b> and <b>y_offset</b> refer to this size. Default is 10.0.</dd> 
<dt><b>slant</b></dt> 
<dd>The slant of the font (given as Delta_x / Delta_y). Only values in the range 0 ≤ <b>slant</b> ≤ 1 are allowed. Default is 0.0.</dd> 
<dt><b>rotation</b></dt> 
<dd>If set to ‘yes’, all glyphs will be rotated 90 degrees counter-clockwise. The default offsets as given in the HBF header will be ignored (and set to 0). Default is ‘no’.</dd> 
<dt><b>mag_x</b></dt> 
<dd></dd> 
<dt><b>mag_y</b></dt> 
<dd>Scaling values of the characters to reach design size. If only one magnification is given, x and y values are assumed to be equal. Default is <b>mag_x</b> = <b>mag_y</b> = 1.0.</dd> 
<dt><b>threshold</b></dt> 
<dd>A value between 1 and 254 defining a threshold for converting the internal graymap into the output bitmap; lower values cut more pixels. Default value is 128.</dd> 
<dt><b>comment</b></dt> 
<dd>A comment describing the font; default is none.</dd> 
<dt><b>nmb_fonts</b></dt> 
<dd>The number of subfonts to create. Default value is -1 for creating all fonts.</dd> 
<dt><b>unicode</b></dt> 
<dd>If ‘yes’, a two digit hexadecimal number will be used as a running number, starting with the value of the first byte of the first code range. Default is ‘no’.</dd> 
<dt><b>min_char</b></dt> 
<dd>The minimum value of the encoding. You should set this value to get correct subfile offsets if it is not identical to the lowest character code in the HBF file.</dd> 
<dt><b>dpi_x</b></dt> 
<dd></dd> 
<dt><b>dpi_y</b></dt> 
<dd>The horizontal and vertical resolution (in dpi) of the printer. If only one resolution is given, x and y values are assumed to be equal. Default is 300.</dd> 
<dt><b>checksum</b></dt> 
<dd>A checksum to identify the GF files with the appropriate TFM files. The default value of this unsigned 32bit integer is 0.</dd> 
<dt><b>coding</b></dt> 
<dd>A comment describing the coding scheme; default is none.</dd> 
<dt><b>pk_directory</b></dt> 
<dd>The destination directory of the PK files; default: none. Attention! The batch file will not check whether this directory exists.</dd> 
<dt><b>tfm_directory</b></dt> 
<dd>The destination directory of the TFM files; default: none. Attention! The batch file will not check whether this directory exists.</dd> 
<dt><b>pk_files</b></dt> 
<dd>Whether to create PK files or not; default is ‘yes’.</dd> 
<dt><b>tfm_files</b></dt> 
<dd>Whether to create TFM files or not; default is ‘yes’.</dd> 
<dt><b>ofm_file</b></dt> 
<dd>Whether to create an OPL file or not; default is ‘no’. The batch file will then use <b>ovp2ovf</b> of the Omega distribution to convert it into an OFM and an OVF file. The OPL file simply maps all subfonts back to a single Omega font.</dd> 
<dt><b>long_extension</b></dt> 
<dd>If ‘yes’, PK files will include the resolution in the extension (e.g. gsso1201.300pk). This affects the batch file only (default is ‘yes’).</dd> 
<dt><b>rm_command</b></dt> 
<dd>The shell command to remove files; default: ‘rm’.</dd> 
<dt><b>cp_command</b></dt> 
<dd>The shell command to copy files; default: ‘cp’.</dd> 
<dt><b>job_extension</b></dt> 
<dd>The extension of the batch file which calls <b>gftopk</b> and <b>pltotf</b> to convert the GF and the PL files into PK and TFM files respectively; default is none.</dd>
</dl> <h2>FILE SEARCHING</h2>
<p><b>hbf2gf</b> uses either the <b>kpathsea</b>, <b>emtexdir</b>, or <b>MiKTeX</b> library for searching files (<b>emtexdir</b> will work only on operating systems which have an MS-DOSish background, i.e., MS-DOS, OS/2, Windows; <b>MiKTeX</b> is for Win32 systems).</p> <h3>kpathsea</h3>
<p>The actual version of kpathsea is displayed on screen if you call <b>hbf2gf</b> <b>--version</b>.</p>
<p>Here is a table of the file type and the corresponding <b>kpathsea</b> variables.</p>
<p> <br/> <br/> .hbf	MISCFONTS <br/> .cfg	HBF2GFINPUTS</p>
<p>Please consult the info files of <b>kpathsea</b> for details on these variables. The decision which naming scheme to use for variables will be done during compilation.</p>
<p>You should set the TEXMFCNF variable to the directory where your texmf.cnf configuration file resides.</p>
<p>Here is the proper command to find out to which value a <b>kpathsea</b> variable is set (we use MISCFONTS as an example). This is especially useful if a variable isn't set in texmf.cnf or in the environment, thus pointing to the default value which is hard-coded into the <b>kpathsea</b> library.</p>
<p> <br/> kpsewhich -progname=hbf2gf -expand-var='$MISCFONTS'</p>
<p>We select the program name also since it is possible to specify variables which are searched only for a certain program – in our example it would be MISCFONTS.hbf2gf.</p>
<p>A similar but not identical method is to say</p>
<p> <br/> kpsewhich -progname=hbf2gf -show-path='misc fonts'</p>
<p>[A full list of format types can be obtained by saying ‘kpsewhich --help’ on the command line prompt.] This is exactly how <b>hbf2gf</b> searches for files; the disadvantage is that all variables are expanded which can cause very long strings.</p> <h3>emtexdir</h3>
<p>Here the list of suffixes and its related environment variables to be set in autoexec.bat (resp. in config.sys for OS/2):</p>
<p> <br/> <br/> .hbf	HBFONTS <br/> .cfg	HBFCFG</p>
<p>If one of the variables isn't set, a warning message is emitted. The current directory will always be searched. As usual, one exclamation mark appended to a directory path causes subdirectories one level deep to be searched, two exclamation marks causes all subdirectories to be searched. Example:</p>
<p> <br/> HBFONTS=c:\fonts\hbf!!;d:\myfonts\hbf!</p>
<p>Constructions like ‘c:\fonts!!\hbf’ aren't possible.</p> <h3>MikTeX</h3>
<p>Please consult the documentation files of <b>MiKTeX</b> for more details.</p> <h2>LIMITATIONS</h2>
<p>The x and y output size must not exceed <b>MAX_CHAR_SIZE</b>, which is defined at compile time; its default value is 1023 (pixel).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ttf2pk/">ttf2pk</a></b>(1)</p>
<p>hbf2gf.w: <br/> this is the source code written in <b>CWEB</b> which can be converted into a pretty-printed TeX document using <b>cweave</b>. The CJK package also contains a preformatted hbf2gf.pdf file.</p>
<p>the <b>CJK</b> documentation files (hbf2gf.txt).</p>
<p>the <b>Hanzi Bitmap File</b> (<b>HBF</b>) standard version 1.3; available at ftp.ifcss.org.</p>
<p>the Omega documentation available at ftp.ens.fr and the CTAN hosts and mirrors.</p> <h2>FILES</h2>
<dl> 
<dt>*.cfg</dt> 
<dd>The <b>hbf2gf</b> configuration scripts.</dd> 
<dt>*.hbf</dt> 
<dd>HBF header files which describe fixed-width bitmap fonts. Note that the bitmap font name(s) themselves as specified in the header files are irrelevant for <b>hbf2gf</b>.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>hbf2gf</b> is part of the CJK macro package for LaTeX 2e available at the CTAN hosts and its mirrors.</p>
<p>CJK fonts together with HBF header files can be found at ftp.ifcss.org and its mirrors.</p> <h2>AUTHORS</h2>
<p>Werner Lemberg &lt;wl@gnu.org&gt; <br/> Ross Paterson (the HBF API) &lt;ross@soi.city.ac.uk&gt;</p>
