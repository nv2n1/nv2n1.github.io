---
title: "typeset_audio_dir(1)"
name: "typeset_audio_dir"
section: "1"
letter: "t"
url: "/docs/linux/man/1-typeset_audio_dir/"
description: "typeset_audio_dir – produce TeX listing of directories with audio files."
---

<p>typeset_audio_dir – produce TeX listing of directories with audio files.</p> <h2>SYNOPSIS</h2>
<pre><code>  # E.g.: current directory contains 1 subdirectory-per-performer.
  # Inside each directory the structure is
  #   Composer/single*.mp3         (fine-grain output: &lt;title&gt; field)
  # and
  #   Composer/MultiPart/part*.mp3 (fine-grain output: &lt;album&gt; field)
  # Emit year and duration info; use "Quartets" as basename
  typeset_audio_dir -y -T -B Quartets *
  # Likewise, but this directory structure is w.r.t. current directory;
  # Do not emit year and duration, output to STDOUT
  typeset_audio_dir .
  typeset_audio_dir
  # Use artist as toplevel heading, album as the 2nd level; use track numbers;
  # name is based on title for any depth in directory hierarchy;
  # likewise for generation of 2nd level heading.  Mark audios with lyrics
  typeset_audio_dir -ynTL -P long -B All
  # Likewise, but the name is based on the album; ignore comments
  typeset_audio_dir -yTn -P short -B All_short
  # Likewise, but produce both long and short listings.  The short one serves
  # as a table-of-contents for the long one
  typeset_audio_dir -ynTL -P short,long -B All</code></pre><h2>DESCRIPTION</h2>
<p>Scans directory (or directories) given on the command line, using MP3::Tag to obtain information about audio files (to process non-MP3 files, extra modules may be needed, see MP3::Tag, and <b>-r</b> <b>FILENAME_FILTER</b> option must be given). Produces (one or more, depending on <b>-B</b> option) <b>TeX</b> files with commands to typeset human-readable listings. Non-directories on the command line are ignored. (May also be used to process non-audio files, if MP3::Tag may extract the title/etc info from them.)</p>
<p>With <b>-B</b>, the file <i>*_list.tex</i> contains all the data about audio files (when <b>-P</b> with both &quot;short,long&quot; is given, another similar file <i>*_list_long.tex</i> is also written); the file <i>*_titles.tex</i> contains a 0th approximation to the possible &quot;title&quot; of the collection (one based on <b>-N</b> option and a short summary of toplevel directories). The file <i>*_common.tex</i> contains macros common for the following files. The remaining files define different environments to typeset the listing (including two TeX files with &quot;content&quot; as needed): a &quot;normal&quot; listing (for A4/Letter, <i>*_text.tex</i>), two flavors of a &quot;compressed&quot; listing (for jewel case insert, <i>*_cdbooklet.tex</i> and <i>*_cdcover.tex</i>), and a back insert for the jewel case (<i>*_backcover.tex</i>).</p>
<p>The intent is to support many different layouts of directories with audio files with as little tinkering with command-line options as possible; thus &quot;type_audio_dir&quot; tries to do as much as possible by guestimates. Similtaneously, one should be able to tune the script to handle the layout they have.</p>
<p>The script emits headers for several levels of &quot;grouping&quot;. The &quot;toplevel&quot; group header is emited once for every &quot;toplevel&quot; directory (with audio files), further headers are emited based on changes in descriptors of the audio files during scan.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-B</b></dt> 
<dd>gives basename of the output file. Without this option the script will output to STDOUT. With this option, script separates the layout from content, and produces 6 <b>TeX</b> files:  <pre>  basename_text.tex
  basename_cdcover.tex
  basename_cdbooklet.tex
  basename_backcover.tex
  basename_list.tex
  basename_titles.tex
  basename_common.tex
    </pre> <p>The last file contains the common macros needed for typesetting. The previous two files contain the information about audio files encountered. The others files contain frameworks to typeset this information.</p> <p>The first four files are supposed to be human-editable; they will not be overwritten by a following rerun with the same basename given to the script. By editing these files, one can choose between several encodings, languages, multicolumn output, font size, interline spacing, margins, page size etc.</p> <p>The &quot;*_titles.tex&quot; file is of mixed nature: it reflects the content of audio files, <i>and</i> is supposed to be human-editable. It will be overwritten unless it is Read-Only; so if you hand-edit it, make it Read-Only. Similar overwrite logic is applied to &quot;*_common.tex&quot; file too.</p> </dd> 
<dt><b>-P</b> &quot;plan&quot;</dt> 
<dd>a shortcut to setting hairy options; currently, two values of &quot;plan&quot; are supported:  <pre>  short   =&gt;    -1 &quot;&quot;  -2 &quot;&quot;   -t -1e100 -a -1e100 -c
  long    =&gt;    -1 &quot;&quot;  -2 &quot;@l&quot; -t  1e100 -a  1e100
    </pre> <p>for generation of short/long listings. In the short listing, records correspond to the album names. In the long listing, records correspond to individual files, and album names serve as second-level headings.</p> </dd> 
<dt><b>-y</b></dt> 
<dd>Emit year (or date) information if present. Very long date descriptors (e.g., when multiple ranges of dates are present) are compressed as much as possible.</dd> 
<dt><b>-Y</b></dt> 
<dd>Emit the whole date information if present.</dd> 
<dt><b>-T</b></dt> 
<dd>Emit duration information.</dd> 
<dt><b>-n</b></dt> 
<dd>Enable emit track number. Environment variable TYPESET_AUDIO_TRACK may contain the format to interpolate for typesetting (defaults to &quot;%{mA}%{n1}&quot;). For example, set TYPESET_AUDIO_TRACK to &quot;%{n1}&quot; to use &quot;pure&quot; track number instead of combination of media/disk number and track number.</dd> 
<dt><b>-1</b></dt> 
<dd>Toplevel header format; is <b>interpolate()</b>d by MP3::Tag based on the content of the first audio file encountered during scan of this toplevel directory. The empty value is the default; in this case the header is based on the name of the directory (with some normalization: underscore is converted to space).</dd> 
<dt><b>-2</b></dt> 
<dd>Second-level heading format; is <b>interpolate()</b>d by MP3::Tag. Calculated based on the content of each audio file. The heading is emited when the interpolated value changes (subject to option <b>-a</b>). <p>Empty string disables generation.</p> </dd> 
<dt><b>-a</b></dt> 
<dd>Ignore changes to the second-level heading for directories deeper than this inside top-level directory. Defaults to 2. For example, in  <pre>  Performer/Composer/Collection/part1.mp3
  Performer/Composer/Collection/part2.mp3
  Performer/Composer/single1.mp3
  Performer/Composer/single2.mp3
    </pre> <p>if the toplevel directory is <i>Performer</i>, then changes of the second-level header in <i>single*.mp3</i> would create a new second-level heading. However, similar changes in <i>part*.mp3</i> will not create a new heading.</p> <p><b>NOTE:</b> maybe this default of 2 is not very intuitive. It is recommended to explicitly set this option to the value you feel appropriate (1e100 would play role of infinity - so any change will generate a new second-level heading).</p> </dd> 
<dt><b>-t</b></dt> 
<dd>The title-cutoff depth (w.r.t. toplevel directory). Defaults to 2. In audio files deeper than this the album %l is used as the name; otherwise the title %t of the audio file is used. <p>Set to &quot;-1e100&quot; to always use %l, and to 1e100 to always use %a.</p> </dd> 
<dt><b>-@</b></dt> 
<dd>Replace all &quot;@&quot; by &quot;%&quot; in options. Very useful with DOSISH shells to include &quot;%&quot;-escapes necessary for MP3::Tag's <b>interpolate()</b>.</dd> 
<dt><b>-e ENCODINGS</b></dt> 
<dd>Sets encodings for output files, directory names (when uses to generate headings), and hint files. <b>ENCODINGS</b> is a comma-separated list of directives; each directive is either an encoding name (to use for all targets), or &quot;TARGET_LETTERS:encoding&quot;. Target letters are &quot;o&quot;, &quot;d&quot;, and &quot;h&quot; for output, names of directories, and files <i>.top_heading</i> correspondingly. Use 0 instead of an encoding to do byte-oriented read/write.</dd> 
<dt><b>-c</b></dt> 
<dd>What to use as &quot;comment&quot; for a record (a part which is typeset differently). If not given, the ID3v2 frame &quot;TXXX[add-to:file-by-person,l,t,n]&quot; is used. <p>If the content of this field is contained at end of the title, nothing is added, just this part is typeset differently.</p> </dd> 
<dt><b>-L</b></dt> 
<dd>Mark files with embedded (un)syncronized lyrics and pictures. Put the explanation of used symbols at the end of the listing.</dd> 
<dt><b>-N COLLECTION_NAME</b></dt> 
<dd>(defaults to &quot;COLLECTION&quot;) the name of the collection to insert into the file <i>*_title.tex</i>. The interaction with encoding may be less than intuitive; you may want to check/edit this file for corrections.</dd> 
<dt><b>-F FONT_ENCODING_SYMBOL</b></dt> 
<dd>(defaults to &quot;T2A&quot;): the name of &quot;LaTeX&quot; font encoding. If your installation is broken and &quot;T2A&quot; is not available, you may try &quot;T1&quot; or &quot;OT1&quot;. See &quot;PROBLEMS when TYPESETTING&quot;.</dd> 
<dt><b>-r FILENAME_FILTER</b></dt> 
<dd>sets the regular expression for filenames to look for (the default is &quot;(?i:\.mp3$)&quot;.</dd>
</dl> <h2>Info read from file system</h2>
<p>The following files are used to give hints to <i>typeset_audio_dir</i>:</p>
<dl> 
<dt><i>.content_comment</i></dt> 
<dd>Content of this file is used as a comment field in the output for all files in this directory.</dd> 
<dt><i>.top_heading</i></dt> 
<dd>If empty, indicates that when the depth of files modifies the output, it is calculated w.r.t. the subdirectories of the directory of this file (ouph!). If contains a number, it is added to this depth. <p><b>Example</b>: suppose your section heading is based on directory names. Suppose the directory tree to process contains a directory <i>Mixed/2009</i>. If you want names of subdirectories of this directory to become section headings, make file <i>Mixed/2009/.top_heading</i> which contains 0. If the same holds for other subdirectories of <i>Mixed</i>, instead of creation of such file in all year-subdirectories, one can make file <i>Mixed/.top_heading</i> which contains &quot;-1&quot;.</p> <p>Otherwise the content of this file is used as a toplevel heading for this directory.</p> </dd>
</dl> <h2>TYPESETTING</h2>
<p>Running this script will only generate necessary TeX files, but will not typeset them (they will look much better if you first edit the files to suit your needs). Recall how to typeset TeX documents (here we assume PDF target):</p>

<pre>  latex document.tex &amp;&amp; dvips document.dvi &amp;&amp; ps2pdf document
</pre>
<p>(a lot of temporary files are going to be generated too; you can break this into multiple commands on &quot;&amp;&amp;&quot;). Some of the files (e.g., <i>..._cdcover.tex</i>) fit better with landscape orientation; one needs</p>

<pre>  latex document.tex &amp;&amp; dvips -t landscape document.dvi &amp;&amp; ps2pdf document
</pre>
<p>With <i>..._cdbooklet.tex</i>, for best result, one better should rearrange pages for booklet 2up 2-pages-per-side printing:</p>

<pre>  latex document.tex
    &amp;&amp; dvips -t landscape -f &lt; document.dvi | psbook | pstops &quot;2:0(0,-6cm)+1(0,6cm)&quot; &gt; document.ps
    &amp;&amp; ps2pdf -dAutoRotatePages=/None document
</pre>
<p>(all on one line, or give 3 separate commands, breaking on &quot;&amp;&amp;&quot;; more details on running dvips is put in the beginning of the TeX file). If you can easily print a <i>.ps</i> file, you can omit the last step. (The option &quot;-dAutoRotatePages=/None&quot; interferes with viewing; one may omit it <i>unless</i> one does &quot;extra flipping of even pages&quot;, as below.)</p>
<p>Note that this assumes that when you send files to printer you request duplexing with &quot;binding on the short side of paper&quot;. If you printer can survive manual duplexing, do as usual: print first the even pages in opposite order, reload paper, then print odd pages (you need to understand in which orientation you must put paper back when reloading; there are 4 variants, and only one is correct ;-). For &quot;real&quot; duplex printers, see below.</p> <h2>PROBLEMS when TYPESETTING</h2>
<dl> 
<dt>incomplete installations</dt> 
<dd> <pre>  ! Font T2A/cmr/m/n/10.95=larm1095 at 10.95pt not loadable:
    Metric (TFM) file not found.
    </pre> <p>For best multilanguage coverage I could find, by default the generated LaTeX files use &quot;T2A&quot;-encoded-fonts with extra Latin characters provided by &quot;textcomp&quot;. Apparently, some &quot;TeX&quot; installations omit &quot;T2A&quot; encoding tables. You may want to change &quot;T2A&quot; to, e.g., &quot;T1&quot; by using option &quot;-F T1&quot;.</p> </dd> 
<dt>In a booklet, page 1 is at end, the rest is a mess</dt> 
<dd>The &quot;landscape&quot; option of &quot;geometry&quot; package should rotate the page 90 degrees. Depending on the way it is configured, the direction of rotation varies. If <i>.pdf</i> file obtained with &quot;-dAutoRotatePages=/None&quot; option has top of page on the left, you may need to invert the direction of shifting: instead of &quot;2:0(0,-6cm)+1(0,6cm)&quot; one should use &quot;2:0(0,6cm)+1(0,-6cm)&quot;.</dd> 
<dt>Duplexing with &quot;bind on the long side of paper&quot;</dt> 
<dd>By default, most duplex printers are configured to &quot;bind on the long side of paper&quot;; so to avoid manual setup of binding options, you may want to flip even pages in the generated file. To do this, add an extra <i>ps2ps</i> step at the end of pipeline, e.g.:  <pre>  ... psbook | pstops &quot;2:0(0,-6cm)+1(0,6cm)&quot; | pstops &quot;2:0,1U(1w,1h)&quot; &gt; document.ps
    </pre> </dd> 
<dt>A4-sized paper vs. Letter-sized paper</dt> 
<dd>Some TeX/PS installations do not have correctly set-up site configuration files, so do not know what is the usual paper size on your printer. Fortunately, all steps of the typesetting pipeline allow a manual reconfiguration. Unfortunately, command options for the required reconfigurations are subtly different for different steps. <p>For example, if your TeX/PS-utils think that your paper size is &quot;letter&quot;, while what you actually print to is &quot;a4&quot;, you need to do the following (depending on which configuration files are broken, you might be able to omit some modifications):</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Add &quot;a4paper&quot; to the &quot;\usepackage[...,...]{geometry}&quot; options (the comma-separated list in brackets) in TeX files which use &quot;geometry&quot;.</dd> 
<dt>2.</dt> 
<dd>Add &quot;-t a4&quot; as a &quot;dvips&quot; options.</dd> 
<dt>3.</dt> 
<dd>Add &quot;-pa4&quot; as a &quot;pstops&quot; option. (If it breaks rotation, omit it, sigh!)</dd> 
<dt>4.</dt> 
<dd>Add &quot;-sPAPERSIZE=a4&quot; as a &quot;ps2pdf&quot; option.</dd>
</dl> <p>Example commandline working with some of complications</p>

<pre>  dvips -t landscape -f &lt; All_cdbooklet-a4.dvi | psbook | pstops -pa4 &quot;2:0(0,-6cm)+1(0,6cm)&quot; | pstops -pa4 &quot;2:0,1U(1w,1h)&quot; &gt; Output-even_flipped-a4.ps
    &amp;&amp; ps2pdf -sPAPERSIZE=a4 -dAutoRotatePages=/None Output-even_flipped-a4
</pre>
<p>Likewise, quite often one needs to add &quot;-pletter&quot; to &quot;ps2ps&quot; commandlines for correct printing to letter-size paper. You can check the resulting PDF file in a viewer: the status line should show the correct paper size (e.g., 8.5in x 11in is &quot;Letter&quot;), even pages should be flipped (for binding &quot;on the long side&quot;), and the wireframes on different pages should be positioned exactly at same positions (for visual verification, choose &quot;fit-to-page&quot; scaling, and quickly switch pages back-and-forth by keyboard or by &quot;Next page&quot; button).</p> <dl> 
<dt>Warnings from dvips</dt> 
<dd>Note also that if your &quot;TeX/dvips&quot; installation is <i>completely correct</i>, you can remove &quot;-t landscape&quot; from your &quot;dvips&quot; command line; not removing it would produce a warning &quot;both both landscape and papersize specified: ignoring landscape&quot;.</dd> 
<dt>Systematic duplexing offset</dt> 
<dd>Some printers can't reliably match positions on the front and back side when printing; there is little one can do with it. However, if your printer adds some <i>consistent</i> misplacement of front and back sides, one can put workarounds for it. <p>For example, when &quot;binding on the short side&quot;, the common error is that (in landscape orientation) backside is offset horizontally w.r.t. frontside. For example, if offset is 3.4mm to the left, one can shift the image on the page by half of this, 0.17cm to the left: replace &quot;2:0(0,-6cm)+1(0,6cm)&quot; by &quot;2:0(0,-6.17cm)+1(0,5.83cm)&quot;.</p> <p>With &quot;binding on the long side&quot;, the typical error is vertical offset. To work around, one needs to shift vertically (again, by half the amount) <i>after</i> flipping even pages. To shift 0.17cm up, add an extra step &quot;pstops &quot;(0.17cm,0)&quot;&quot; to the pipeline after the &quot;2:0,1U(1w,1h)&quot; step (untested).</p> </dd>
</dl> <h2>HINTS</h2>
<p>The default font sizes and density of type is chosen to optimize printing of a DL-DVD collection of short high quality audio (of song-like duration: about 100 subheadings, and 2000 audio files). You may improve the visual quality if you tune the typesetting to your particular needs.</p>
<p>The most commonly changed settings are on top of the generated files. These are fonts and degrees of vertical squeeze of paragraphs for the principal title, titles of sections (1st level) and subsections (2nd level), and of actual records emited for each audio file, as well as the number of columns. Slightly further in the file are settings for gaps to left around section headings, and for fine-tuning of squeezing.</p>
<p>Do not forget that if you can't describe a complicated layout by command-line options, you still have a possibility to run this script many times (once per directory with &quot;handable layout&quot;, using <b>-B</b> and other options suitable for this subdirectory). Then you can use <b>LaTeX</b> &quot;\input&quot; directives to include the generated <i>basename_list.tex</i> files into the toplevel &quot;LaTeX&quot; file.</p>
<p>You can also redefine &quot;\preSection * \postSection&quot; to do nothing, and put the necessary code to generate the headers into the top-level file.</p>
<p>Modify the formatting macros to suit your needs. (Of more tricky stuff, mention &quot;\squeezeContunuationLines&quot; and &quot;\parskip&quot;, which regulate the density of lines - without changing the line font; note that setting &quot;\parskip&quot; is a part of the action of &quot;\squeezeContunuationLines&quot;. &quot;\columnsep&quot; regulates the horizontal separation of columns. One can also fine-tune the vertical position of the start of the first page; for backcover, also tune up &quot;\CDbackMargin&quot; and &quot;\CDbackTopMargin&quot;. The definition(s) of &quot;\squeezeContunuationLines&quot; are commented out (by &quot;%&quot;) in non-<i>*_common.tex</i> files; you may uncomment it, and tune it up separately for each TeX file.)</p>
<p>One can combine two (or more) lists (e.g., one with the short style, and one with the long style) into one output file; the generated files <i>..._cdbooklet.tex</i> and <i>..._text.tex</i> already have a necessary template (disabled) at the end. (Moreover, with <b>-P</b> &quot;short,long&quot;, this is done automatically.</p>
<p>For example, with two lists created in &quot;SYNOPSIS&quot;, <i>All_list.tex</i>, and <i>All_short_list.tex</i>, find &quot;\iffalse&quot; near the end of <i>All_short_cdbooklet.tex</i> and change it to &quot;\iftrue&quot;; then change the name in the directive</p>

<pre>    \input{another_list}
</pre>
<p>to <i>All_list</i></p>
<p>This will make the &quot;short&quot; cdbooklet become a kind of &quot;table of contents&quot; for the combined &quot;short+long&quot; cdbooklet. (Of course, one can change the values of macros &quot;\SectionFont&quot; etc, &quot;\COLUMNS&quot;, type of squeeze to suit your needs - the point is that they should not be necessarily the same for the second list.)</p> <h2>WORKFLOW</h2>
<p>The module is quite flexible; here is one of the possible workflows (suitable if all you need is <b>-P</b> &lt;short&gt; and <b>-P</b> &lt;long&gt;:</p>
<p>Put all the &quot;toplevel&quot; directories as subdirectories of the current directory (well, this is not really necessary!), and put the heading to use for each directory into a file <i>.top_heading</i>. You may need to specify the encoding used in this file into the options (do similar to &quot;-e h:cp1252&quot;).</p>
