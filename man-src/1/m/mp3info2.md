---
title: "mp3info2(1)"
name: "mp3info2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp3info2/"
description: "mp3info2 – get/set MP3 tags; uses MP3::Tag to get default values."
---

<p>mp3info2 – get/set MP3 tags; uses MP3::Tag to get default values.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Print the information in tags and autodeduced info
  mp3info2 *.mp3
  # In addition, set the year field to 1981
  mp3info2 -y 1981 *.mp3
  # Same without printout of info, recursively in the current directory
  mp3info2 -R -p "" -y 1981 .
  # Do not deduce any field, print (normalized) info from the tags only
  mp3info2 -C autoinfo=ID3v2,ID3v1 *.mp3
  # As above, but without normalization/autofill, the raw information in tags
  mp3info2 -N *.mp3
  # As above, but only with ID2v1 tag read
  mp3info2 -NC autoinfo=ID3v1 *.mp3
  # Get artist from CDDB_File, autodeduce other info, write it to tags
  mp3info2 -C artist=CDDB_File -u *.mp3
  # For title, prefer information from .inf file; autodeduce rest, update
  mp3info2 -C title=Inf,ID3v2,ID3v1,filename -u *.mp3
  # Same, and get the artist from CDDB file
  mp3info2 -C title=Inf,ID3v2,ID3v1,filename -C artist=CDDB_File -u *.mp3
  # Write a script for conversion of .wav to .mp3, autodeducing tags
  mp3info2 -p "lame -h --vbr-new --tt '%t' --tn %n --ta '%a' --tc '%c' --tl '%l' --ty '%y' '%f'\n" *.wav &gt;xxx.sh</code></pre><h2>DESCRIPTION</h2>
<p>The program prints a message summarizing tag info (obtained via MP3::Tag module) for specified files.</p>
<p>It may also update the information in ID3 tags. This happens in three different cases.</p>
<ul> <li>If the information supplied in command-line options &quot;t a l y g c n&quot; differs from the content of the corresponding ID3 tags (or there is no corresponding ID3 tags).</li> <li>If options &quot;-d&quot; or &quot;-F&quot; were given.</li> <li>if &quot;MP3::Tag&quot; obtains the info from other means than MP3 tags, and &quot;-u&quot; forces the update of the ID3 tags.</li>
</ul>
<p>(All these ways are disabled by &quot;-D&quot; option.) ID3v2 tag is written if needed, or if &quot;-2&quot; option is given. (Automatic fill-in of deduceable fields (via the method <b>id3v2_frames_autofill()</b>) is performed unless &quot;-d&quot; or &quot;-N&quot; options are given.)</p>
<p>The option &quot;-u&quot; writes (&quot;u&quot;pdates) the fetched information to the MP3 ID3 tags. This option is assumed if there are command-line options which explicitly set tag elements (&quot;-a&quot;, &quot;-t&quot; etc., and &quot;-F&quot;, &quot;-d&quot;). (Effects of this option may be overridden by giving &quot;-D&quot; option.) If &quot;-2&quot; option is also given, forces write of ID3v2 tag even if the info fits the ID3v1 tag (in addition, this option enables auto-update of &quot;personal name&quot; fields, and corresponding titles according to values of &quot;translate_person&quot;, &quot;person_frames&quot; etc. configuration settings; see &quot;Normalization of fields&quot;). This option is ignored if no change to tags is detected; however, one can force an update by repeating this option (useful if you expect the change the &quot;format&quot; of the tag, as opposed to its &quot;content&quot;).</p>
<p>The option &quot;-p&quot; prints a message using the next argument as format (by default &quot;\\&quot;, &quot;\t&quot;, &quot;\n&quot; are replaced by backslash, tab and newline; governed by the value of &quot;-E&quot; option); see &quot;interpolate&quot; in MP3::Tag for details of the format of <b>sprintf()</b>-like escapes. If no option &quot;-p&quot; is given, message in default format will be emitted. The value of option &quot;-e&quot; is the encoding used for the output; if the value is a number, system-specific encoding is guessed (and used for the output if the bit 0x1 is set); if the bit 0x2 is set, then command line options are assumed to be in the guessed encoding; if the bit 0x4 is set, then command line arguments are assumed to be in the guessed encoding. If the bit 0x8 is set, the encoding/decoding configuration of file input/output of &quot;MP3::Tag&quot; is redone with the the detected encoding. Use the value &quot;binary&quot; to do binary output.</p>
<p>In presence of &quot;-U&quot; option the default for &quot;-e&quot; is 15, and the decoding/encoding processing happens as if LANG is set for &quot;UTF-8&quot; encoding. (For example, for &quot;-Ue 1&quot; the &quot;STDOUT&quot; the output message of this script happens in UTF-8 mode, which makes it easier to detect decoding/encoding errors in tags.)</p>
<p>With option &quot;-D&quot; (dry run) no update is performed, no matter what the other options are. With this option, no parsing of tags is performed unless needed.</p>
<p>Use options</p>

<pre>  t a l y g c n
</pre>
<p>to overwrite the information (title artist album year genre comment track-number) obtained via &quot;MP3::Tag&quot; heuristics (&quot;-u&quot; switch is implied if any one of these arguments differs from what would be found otherwise; use &quot;-D&quot; switch to disable auto-update). By default, the values of these options are not &quot;%&quot;-interpolated; this may be changed by &quot;-E&quot; option.</p>
<p>The option &quot;-d&quot; should contain the comma-separated list of ID3v2 frames to delete. A frame specification is the same as what might be given to &quot;%{...}&quot; frame interpolation command, e.g., &quot;TIT3&quot;, &quot;COMM03&quot;, &quot;COMM(fra)[short title]&quot;; the difference with modify-access is that <b>ALL</b> (and not the <b>first</b> of) matching frames are deleted. (Option -d may be repeated.)</p>
<p>For example, &quot;-d APIC&quot; would remove all picture frames. In addition, if the list contains &quot;ID3v1&quot; or &quot;ID3v2&quot;, whole tags will be deleted.</p>
<p>Likewise, the option &quot;-F&quot; allows setting of arbitrary &quot;ID3v2&quot; frames: if one needs to set one frame, use the directive &quot;FRAME_spec=VALUE&quot;:</p>

<pre>  -F TIT2=The_new_Title
</pre>
<p>Again, on modify, <b>ALL</b> matching frames are deleted first, so be carefull with</p>

<pre>  -F COMM=MyComment
</pre>
<p>Option &quot;-F&quot; may be repeated to set more than one frame. If configuration variable &quot;empty-F-deletes&quot; is TRUE (default), empty arguments will delete the frame.</p>
<p>One can replace &quot;FRAME_spec=VALUE&quot; by &quot;FRAME_spec &lt; FILE&quot;; in this case the value to set is read from the file named <i>FILE</i>; if the frame is text-only (meaning: at most &quot;[encoded]Text URL Language Description&quot; fields are present), the file is read in text mode (and with starting/trailing whitespace stripped), otherwise it is read in binary mode. (Whitespace is required about the &quot;&lt;&quot; signs.) If &quot;&lt;&quot; is replaced by &quot;?&lt;&quot;, the value is set only if frame is not yet present, and if the file exists; if replaced by &quot;&gt;&quot;, the value (if present) is written to <i>FILE</i> (creation of intermediate directories is controlled by configuration option &quot;frames_write_creates_dirs&quot;, the default is FALSE).</p>
<p>Additionally, &quot;FRAME_spec&quot; may be one of &quot;ID3v1&quot; or &quot;ID3v2&quot; or &quot;TAGS&quot;; in this case, whole tags are written or read. For example, for &quot;TAGS &lt; FILE&quot;, &quot;title artist album year genre comment track&quot; info is calculated from <i>FILE</i>, which may be raw tags, as produced with &quot;&gt;&quot;, or a valid MP3 file; if Image::ExifTool is present, the data may be read from arbitrary multimedia file. (Likewise, for &quot;ID3v1 &lt; FILE&quot;, the same info is extracted from &quot;ID3v1&quot; tag only.) After this, in case of &quot;ID3v2&quot; or &quot;TAGS&quot;, &quot;ID3v2&quot; frames are copied from the &quot;ID3v2&quot; tag one-by-one. (With suitable modifications for &quot;?&lt;&quot;.)</p>
<p>By default, the &quot;VALUE&quot; for &quot;-F&quot; is &quot;%&quot;-interpolated; this can be changed by option &quot;-E&quot;. For user convenience, human-friendlier forms &quot;composer, text_by, orchestra, conductor, track, disk_n&quot; can be used instead of &quot;TCOM, TEXT, TPE2, TPE3, TRCK, TPOS&quot;.</p>
<p>The option &quot;-P RECIPE&quot; is a very powerful generalization of what can be done by options &quot;-F&quot;, &quot;-d&quot;, and &quot;-t -a -l -y -g -c -n&quot;. It may be repeated; the values should contain the parse recipes. They become the configuration item &quot;parse_data&quot; of &quot;MP3::Tag&quot;; eventually this information is processed by MP3::Tag::ParseData module (if the latter is present in the chain of heuristics; see option &quot;-C&quot;). The &quot;RECIPE&quot; is split into &quot;$flags, $string, @patterns&quot; on its first non-alphanumeric character; the first of @patterns which matches $string is going to be executed (for side effects). (See examples: &quot;EXAMPLES: parse rules&quot;.)</p>
<p>If option &quot;-G&quot; is specified, the file names on the command line are considered as glob patterns. This may be useful if the maximal command-line length is too low. With the option &quot;-R&quot; arguments can be directories, which are searched recursively for audio (default <i>*.mp3</i>) files to process; use option &quot;-r&quot; to reset the regular expression to look for (the default is &quot;(?i:\.mp3$)&quot;).</p>
<p>The option &quot;-E&quot; controls expansion of escape characters. It should contain the letters of the command-line options where &quot;\\, \n, \t&quot; are interpolated; one can append the letters of &quot;t a l y g c n F&quot; options requiring &quot;%&quot;-interpolation after the separator &quot;/i:&quot; (for &quot;-F&quot;, only the values are interpolated). The default value is &quot;p/i:Fp&quot;: only &quot;-p&quot; is &quot;\&quot;-interpolated, and only &quot;-F&quot; and &quot;-p&quot; are subject to &quot;%&quot;-interpolation. If all one wants is to <i>add</i> to the defaults, preceed the value of &quot;-E&quot; (containing added options) by &quot;+&quot;. (Some parts of the value of option &quot;-P&quot; are interpolated, but this should be governed by flags, not &quot;-E&quot;; do <i>NOT</i> put &quot;P&quot; into the &quot;%&quot;-interpolated part of &quot;-E&quot;.)</p>
<p>If the option &quot;-@&quot; is given, all characters &quot;@&quot; in the options are replaced by &quot;%&quot;. This may be convenient if the shell treats &quot;%&quot; specially (e.g., DOSISH shells).</p>
<p>If option &quot;-I&quot; is given, no guessworking for <i>artist</i> field is performed on typeout.</p>
<p>The option &quot;-C CONFIG_OPT=VALUE1,VALUE2...&quot; sets &quot;MP3::Tag&quot; configuration data the same way as &quot;MP3::Tag-&quot;<b>config()</b>&gt; would do (recall that the value is an array; separate elements by commas if more than one). The option may be repeated to set more than one value. Note that since &quot;ParseData&quot; is used to process &quot;-P&quot; parse recipes, it should be better be kept in the &quot;autoinfo&quot; configuration (and related fields &quot;author&quot; etc) in presence of &quot;-P&quot;.</p>
<p>If the option &quot;-x&quot; is given, the technical information about the audio file is printed (MP3 level, duration, number of frames, padding, copyright, and the list of ID3v2 frame names in format suitable to &quot;%{...}&quot; escapes). If &quot;-x&quot; is repeated, content of frames is also printed out (may output non-printable chars, if it is repeated more than twice).</p>
<p>If option &quot;-N&quot; is given, all the &quot;smarts&quot; are disabled - no normalization of fields happens, and (by default) no attempt to deduce the values of fields from non-ID3 information is done. This option is (currently) equivalent to having &quot;-C autoinfo=ParseData,ID3v2,ID3v1&quot; as the first directive, to having no <i>Normalize::Text::Music_Fields.pm</i> present on @INC path, and not calling <b>autofill()</b> method.</p> <h2>Normalization of fields</h2>
<p>(The loading of normalization module and all subsequent operations may be disabled by the option &quot;-N&quot;, or by setting the environment variable &quot;MP3TAG_NORMALIZE_FIELDS&quot; to be FALSE. If not prohibited, the module is attempted to be loaded if directory <i>~/.music_fields</i> is present, or &quot;MP3TAG_NORMALIZE_FIELDS&quot; is set and TRUE.)</p>
<p>If loading of the module &quot;Normalize::Text::Music_Fields&quot; is successful, the following is applicable:</p>
<p>If the value of &quot;MP3TAG_NORMALIZE_FIELDS&quot; is defined and not 1, this value is broken into directories as a PATH, and load path of &quot;Normalize::Text::Music_Fields&quot; is set to be this list of directories. Then MP3::Tag is instructed (via corresponding configuration settings) to use &quot;normalize_artist&quot; (etc.) methods defined by this module. These methods may normalize certain tag data. The current version defines methods for &quot;normalization&quot; of personal names, and titles (based on the composer). This normalization is driven through user-editable configuration tables.</p>
<p>In addition to automatical normalization of MP3 tag data, one can use &quot;fake MP3 files&quot; to manually access some features of this module. For this, use an empty file name, and &quot;-D&quot; option. E.g,</p>

<pre>  mp3info2 -D -a beethoven                       -p &quot;%a\n&quot;         &quot;&quot;
  mp3info2 -D -a beethoven                       -p &quot;%{shP[%a]}\n&quot; &quot;&quot;
  mp3info2 -D -a beethoven -t &quot;sonata #28&quot;       -p &quot;%t\n&quot;         &quot;&quot;
  mp3info2 -D -a beethoven -t &quot;allegretto, Bes&quot; -@p &quot;@t\n&quot;         &quot;&quot;
  mp3info2 -D -a beethoven -t &quot;op93&quot;            -@p &quot;@t\n&quot;         &quot;&quot;
</pre>
<p>will print the normalized person-name for &quot;beethoven&quot;, the corresponding normalized short person-name, and the normalized title for &quot;sonata #28&quot; of composer &quot;beethoven&quot;. E.g., with the shipped normalization tables, it will print</p>

<pre>  Ludwig van Beethoven (1770-1827)
  L. van Beethoven
  Piano Sonata No. 28 in A major; Op. 101 (1816)
  Allegretto for Piano Trio in B flat major; WoO 39 (1812)
  Symphony No. 8 in F major; Op. 93 (comp. 1812, f.p. Vienna, 1814-02-27, cond. Beethoven; pubd. 1816)
</pre> <h2>The order of operation</h2>
<p>Currently, the operations are done in the following order</p>
<ul> <li>Deletion of ID3v1 or ID3v2 as a whole via &quot;-d&quot; option;</li> <li>Recipies of &quot;-P&quot; option are set up (to be triggered by interpolation);</li> <li>The setting done via &quot;-a/-t/-l/-y/-g/-c/-n&quot; options;</li> <li>The settings done via &quot;-F&quot; option;</li> <li>Deletion of individual frames via &quot;-d&quot; option;</li> <li>autofill of ID3v2 (id) frames;</li> <li>Emit info based on &quot;-p&quot; and &quot;-x&quot; options;</li> <li>Trigger recipies of &quot;-P&quot; (if not triggered by interpolation);</li> <li>Update tags if needed.</li>
</ul> <h2>Usage strategy: escalation of complexity</h2>
<p>The purpose of this script is to to make handling of ID3 tags as simple <i>as possible</i>.</p>
<p>On one end of the scale, one can perform arbitrarily complex manipulations with tags using &quot;MP3::Tag&quot; Perl module.</p>
<p>On the other end, it is much more convenient to handle simplest manipulations with tags using this script's options &quot;-t -a -l -y -g -c -n&quot; and &quot;-p -F -d&quot;. For slightly more complicated tasks, one may need to use the more elaborate method of <i>parse rules</i>, provided to this script by the option &quot;-P&quot;; the rules depend heavily on <i>interpolation</i>, see &quot;interpolate&quot; in MP3::Tag, &quot;interpolate_with_flags&quot; in MP3::Tag.</p>
<p>To simplify upgrade from &quot;simplest manipulations&quot; to &quot;more elaborate ones&quot;, here we provide &quot;parse rule&quot; <i>synonyms</i> to the simplest options. So if you start with &quot;-t -a -l -y -g -c -n&quot; and &quot;-p -F -d&quot; options which &quot;almost work&quot; for you, you have a good chance to be able to fully achieve your aim by modifying the synonyms described below.</p>
<p>(Below we assume that &quot;-E&quot; option is set to its default value, so &quot;-F -p&quot; are &quot;%&quot;-interpolated, other options are not. Note also that if your TTY's encoding is recognized by Perl, it is highly recommended to set &quot;-e 3&quot; option; on DOSISH shells, better use &quot;-@&quot;, and replace &quot;%&quot;'s by &quot;@&quot;'s below.)</p>
<dl> 
<dt>&quot;-t VALUE&quot;</dt> 
<dd> <pre>  -P &quot;mz/VALUE/%t&quot;
    </pre> </dd> 
<dt>&quot;-a -l -y -g -c -n&quot;</dt> 
<dd>Likewise.</dd> 
<dt>&quot;-F&quot; &quot;TIT2=VALUE&quot;</dt> 
<dd> <pre>  -P &quot;mzi/VALUE/%{TIT2}&quot;
    </pre> </dd> 
<dt>&quot;-F&quot; &quot;APIC[myDescr] &lt; FILE&quot;</dt> 
<dd> <pre>  -F &quot;APIC[myDescr]=%{I(fimbB)FILE}&quot;
    </pre> <p>or</p>  <pre>  -P &quot;mzi/%{I(fimbB)FILE}/%{APIC[myDescr]}&quot;
    </pre> <p>(remove &quot;bB&quot; for text-only frames).</p> </dd> 
<dt>&quot;-F&quot; &quot;APIC[myDescr] &gt; FILE&quot;</dt> 
<dd> <pre>  -P &quot;bOi,%{APIC[myDescr]},FILE&quot;
    </pre> <p>(remove &quot;b&quot; for text-only frames); or use &quot;-e binary -p &quot;%{APIC[myDescr]}&quot;&quot; with redirection, see &quot;EXAMPLES: parse rules&quot;.</p> </dd> 
<dt>&quot;-d&quot; TIT2</dt> 
<dd> <pre>  -P &quot;m//%{TIT2}&quot;
    </pre> </dd> 
<dt>&quot;-F&quot; &quot;TIT2 ?&lt; FILE&quot;</dt> 
<dd>Very tricky. This won't set distinguish empty file and non-existing one:  <pre>  -P &quot;mzi/%{TIT2:1}0%{I(fFim)FILE}/10/10%{TIT2}/0%{U1}&quot;
    </pre> <p>(add &quot;bB&quot; to &quot;fFim&quot; for non-text-only frames); the last part may be omitted if one omits the flag &quot;m&quot; - it is present to catch misprints only.</p> </dd>
</dl>
<p>For details on &quot;parse rules&quot;, see &quot;EXAMPLES: parse rules&quot; and &quot;DESCRIPTION&quot; in MP3::Tag::ParseData.</p> <h2>EXAMPLES: parse rules</h2>
<p>Only the &quot;-P&quot; option is complicated enough to deserve comments... For full details on <i>parse rules</i>, see &quot;DESCRIPTION&quot; in MP3::Tag::ParseData; for full details on interpolation, see &quot;interpolate&quot; in MP3::Tag, &quot;interpolate_with_flags&quot; in MP3::Tag.</p>
<p>For a (silly) example, one can replace &quot;-a Homer -t Iliad&quot; by</p>

<pre>  -P mz=Homer=%a -P mz=Iliad=%t
</pre>
<p>A less silly example is forcing a particular way of parsing a file name via</p>

<pre>  -P &quot;im=%{d0}/%f=%a/%n %t.%e&quot;
</pre>
<p>It is broken into</p>

<pre> flags          string          pattern1
 &quot;im&quot;           &quot;%{d0}/%f&quot;      &quot;%a/%n %t.%e&quot;
</pre>
<p>The flag letters stand for <i>interpolate</i>, <i>must_match</i>. This interpolates the string &quot;%{d0}/%f&quot; and parses the result (which is the file name with one level of the directory part preserved) using the given pattern; thus the directory name becomes the artist, the leading numeric part - the track number, and the rest of the file name (without extension) - the title. Note that since multiple patterns are allowed, one can similarly allow for multiple formats of the names, e.g.</p>

<pre>  -P &quot;im=%{d0}/%f=%a/%n %t.%e=%a/%t (%y).%e&quot;
</pre>
<p>allows for the file basename to be also of the form &quot;TITLE (YEAR)&quot;. An alternative way to obtain the same results is</p>

<pre>  -P &quot;im=%{d0}=%a&quot; -P &quot;im=%f=%n %t.%e=%t (%y).%e&quot;
</pre>
<p>which corresponds to two recipies:</p>

<pre> flags          string          pattern1        pattern2
 &quot;im&quot;           &quot;%{d0}&quot;         &quot;%a&quot;
 &quot;im&quot;           &quot;%f&quot;            &quot;%n %t.%e&quot;      &quot;%t (%y).%e&quot;
</pre>
<p>Of course, one could use</p>

<pre> &quot;im&quot;           &quot;%B&quot;            &quot;%n %t&quot;         &quot;%t (%y)&quot;
</pre>
<p>as a replacement for the second one.</p>
<p>Note that it may be more readable to set <i>artist</i> to &quot;%{d0}&quot; by an explicit asignment, with arguments similar to</p>

<pre>  -E &quot;p/i:Fpa&quot; -a &quot;%{d0}&quot;
</pre>
<p>(this value of &quot;-E&quot; requests &quot;%&quot;-interpolation of the option &quot;-a&quot; in addition to the default &quot;\&quot;-interpolation of &quot;-p&quot;, and &quot;%&quot;-interpolation of &quot;-F&quot; and &quot;-p&quot;; one can shortcut it with &quot;-E +/i:a&quot;).</p>
<p>To give more examples,</p>

<pre>  -P &quot;if=%D/.comment=%c&quot;
</pre>
<p>will read comment from the file <i>.comment</i> in the directory of the audio file;</p>

<pre>  -P &quot;ifn=%D/.comment=%c&quot;
</pre>
<p>has similar effect if the file <i>.comment</i> has one-line comments, one per track (this assumes the the track number can be found by other means).</p>
<p>Suppose that a file <i>Parts</i> in a directory of MP3 files has the following format: it has a preamble, then has a short paragraph of information per audio file, preceded by the track number and dot:</p>

<pre>   ...
   12. Rezitativ.
   (Pizarro, Rocco)
   13. Duett: jetzt, Alter, jetzt hat es Eile, (Pizarro, Rocco)
   ...
</pre>
<p>The following command puts this info into the title of the ID3 tag (provided the audio file names are informative enough so that MP3::Tag can deduce the track number):</p>

<pre> mp3info2 -u -C parse_split='\n(?=\d+\.)' -P 'fl;Parts;%=n. %t'
</pre>
<p>If this paragraph of information has the form &quot;TITLE (COMMENT)&quot; with the &quot;COMMENT&quot; part being optional, then use</p>

<pre> mp3info2 -u -C parse_split='\n(?=\d+\.)' -P 'fl;Parts;%=n. %t (%c);%=n. %t'
</pre>
<p>If you want to remove a dot or a comma got into the end of the title, use</p>

<pre> mp3info2 -u -C parse_split='\n(?=\d+\.)' \
   -P 'fl;Parts;%=n. %t (%c);%=n. %t' -P 'iR;%t;%t[.,]$'
</pre>
<p>The second pattern of this invocation is converted to</p>

<pre>  ['iR', '%t' =&gt; '%t[.,]$']
</pre>
<p>which essentially applies the substitution &quot;s/(.*)[.,]$/$1/s&quot; to the title.</p>
<p>Now suppose that in addition to <i>Parts</i>, we have a text file <i>Comment</i> with additional info; we want to put this info into the comment field <i>after</i> what is extracted from &quot;TITLE (COMMENT)&quot;; separate these two parts of the comment by an empty line:</p>

<pre> mp3info2 -E C -C 'parse_split=\n(?=\d+\.)' -C 'parse_join=\n\n' \
  -P 'f;Comment;%c'           -P 'fl;Parts;%=n. %t'              \
  -P 'i;%t///%c;%t (%c)///%c' -P 'iR;%t;%t[.,]$'
</pre>
<p>This assumes that the title and the comment do not contain '///' as a substring. Explanation: the first pattern of &quot;-P&quot;,</p>

<pre>  ['f', 'Comment' =&gt; '%c'],
</pre>
<p>reads comment from the file &quot;Comment&quot; into the comment field; the second,</p>

<pre>  ['fl', 'Parts'  =&gt; '%=n. %t'],
</pre>
<p>reads a chunk of &quot;Parts&quot; into the title field. The third one</p>

<pre>  ['i', '%t///%c' =&gt; '%t (%c)///%c']
</pre>
<p>rearranges the title and comment <i>provided</i> the title is of the form &quot;TITLE (COMMENT)&quot;. (The configuration option &quot;parse_join&quot; takes care of separating two chunks of comment corresponding to two occurences of %c on the right hand side.)</p>
<p>Finally, the fourth pattern is the same as in the preceding example; it removes spurious punctuation at the end of the title.</p>
<p>More examples: removing string &quot;with violin&quot; from the start of the comment field (removing comment altogether if nothing remains):</p>

<pre>  mp3info2 -u -P 'iz;%c;with violin%c' *.mp3
</pre>
<p>setting the artist field without letting auto-update feature deduce other fields from other sources;</p>

<pre>  mp3info2 -C autoinfo=ParseData -a &quot;A. U. Thor&quot; *.mp3
</pre>
<p>setting a comment field unless it it already present:</p>

<pre>  mp3info2 -u -P 'i;%c///with piano;///%c' *.mp3
</pre>
<p>The last example shows how to actually write &quot;programs&quot; in the language of the &quot;-P&quot; option: the example gives a conditional assignment. With user variables (as in &quot;%{U8}&quot;) for temporaries, and a possibility to use regular expressions, one could provide arbitrary programmatic logic. Of course, at some level of complexity one should better switch to direct interfacing with &quot;MP3::Tag&quot; Perl module (use the code of this Perl script as an example!).</p>
<p>Here is a typical task setting &quot;advanced&quot; id3v2 frames: composer (&quot;TCOM&quot;), orchestra (&quot;TPE2&quot;), conductor (&quot;TPE3&quot;). We assume a directory tree which contains MP3 files tagged with the following conventions: &quot;artist&quot; is actually a composer; &quot;comment&quot; is of one of two forms:</p>

<pre>  Performers; Orchestra; Conductor
  Orchestra; Conductor
</pre>
<p>To set the specific MP3 frames via &quot;-P&quot; rules, use</p>

<pre>  mp3info2 -@P &quot;mi/@a/@{TCOM}&quot; \
    -P &quot;mi/@c/@{U1}; @{TPE2}; @{TPE3}/@{TPE2}; @{TPE3}&quot; -R .
</pre>
<p>With &quot;-F&quot; options, this can be simplified as</p>

<pre>  mp3info2 -@F &quot;TCOM=@a&quot; -P &quot;mi/@c/@{U1}; @{TPE2}; @{TPE3}/@{TPE2}; @{TPE3}&quot; -R .
</pre>
<p>or</p>

<pre>  mp3info2 -@F &quot;composer=@a&quot; -P &quot;mi/@c/@{U1}; @{TPE2}; @{TPE3}/@{TPE2}; @{TPE3}&quot; -R .
</pre>
<p>To copy ID3 tags of MP3 files in the current directory to files in directory <i>/tmp/mp3</i> with the extension <i>.tag</i> (and print &quot;progress report&quot;), use</p>

<pre>  mp3info2 -p &quot;@N@E\n&quot; -@P &quot;bODi,@{ID3v2}@{ID3v1},/tmp/mp3/@N.tag&quot; -DNR .
</pre>
<p>Since we did not use &quot;z&quot; flag, MP3 files without tags are skipped.</p>
<p>Now suppose that there are two parallel file hierarchies of audio files, and of lyrics: audio files are in <i>audio/dir_name/audio_name.mp3</i> with corresponding lyrics file in <i>text/dir_name/audio_name.mp3</i>. To attach lyrics to MP3 files (in &quot;COMM&quot; frame with description &quot;lyrics&quot; in language &quot;eng&quot; - <i>this is a non-standard location, see below!</i>), call</p>

<pre>  mp3info2 -@P &quot;fim;../text/@{d0}/@B.txt;@{COMM(eng)[lyrics]}&quot; -Ru .
</pre>
<p>inside the directory <i>audio</i>. (Change &quot;fim&quot; to &quot;Ffim&quot; to ignore the audio files for which the corresponding text file does not exist.) (Of course, to follow the specifications, one should have used the field &quot;%{USLT(eng)[]}&quot; instead of &quot;%{COMM(eng)[lyrics]}&quot;; see below for variations).</p>
<p>Finish by a very simple example: all what the pattern</p>

<pre>  -P 'i;%t;%t'
</pre>
<p>does is removal of trailing and leading blanks from the title (which is deduced by other means).</p> <h2>More examples</h2>
<p>With &quot;-F&quot; option, one could set the &quot;USLT&quot; frame as</p>

<pre>  mp3info2 -@F &quot;USLT(eng)[] &lt; ../text/@{d0}/@B.txt&quot; -Ru .
</pre>
<p>Print out such a frame (in any language) with</p>

<pre>  mp3info2 -@p &quot;@{USLT[]}\n&quot; file.mp3
</pre>
<p>Similarly, to print out the APIC frame with empty description, use</p>

<pre>  mp3info2 -e binary -@p &quot;@{APIC[]}&quot; file.mp3 &gt; output_picture_file
</pre>
<p>or (with description &quot;cover&quot;)</p>

<pre>  mp3info2 -@P &quot;bOi,@{APIC[cover]},output_picture_file.jpg&quot; audio_07.mp3
</pre>
<p>To set such a frame from file <i>xxx.gif</i> (with the default &quot;Picture Type&quot;, &quot;Cover (front)&quot;, and empty description), do one of</p>

<pre>  mp3info2 -F  &quot;APIC  &lt;          xxx.gif&quot;  file.mp3
  mp3info2 -@F &quot;APIC[]=@{I(fimbB)xxx.gif}&quot; file.mp3
</pre>
<p>The difference of &quot;APIC&quot; and &quot;APIC[]&quot; is that the first removes all &quot;APIC&quot; frames first, and the second removes only all &quot;APIC&quot; frames with empty description - but arbitrary image type. So it may be more suitable to use the full specification, as in &quot;APIC(Cover (front))[]&quot;.</p>
<p>To remove &quot;APIC&quot; frames with empty descriptions, arbitrary &quot;Picture Type&quot;s (and &quot;MIME type&quot;s which may be correctly calculated by <i>mp3info2</i>, e.g., &quot;TIFF/JPEG/GIF/PNG&quot;), use</p>

<pre>  mp3info2 -d &quot;APIC[]&quot; file.mp3
</pre>
<p>(note that this wouldn't free disk space, unless &quot;shrink&quot; is forced by configuration variables). To do the same with the &quot;Conductor&quot; picture type only, do</p>

<pre>  mp3info2 -d &quot;APIC(Conductor)[]&quot; file.mp3
</pre>
<p>To scan through subdirectories, and add file <i>cover.jpg</i> from the directory of the file as a &quot;default&quot; &quot;APIC&quot; frame, but only if there is no &quot;APIC&quot; frame, and a file exists, do</p>

<pre>  mp3info2 -@F &quot;APIC ?&lt; @D/cover.jpg&quot; -R .
</pre>
<p>This deletes empty frames for date, &quot;TCOP, TENC, WXXX[], COMM(eng)[]&quot;, and removes the leading 0 from track number from MP3 file in current directory:</p>

<pre>  mp3info2 -@ -E +/i:y -F &quot;TCOP=@{TCOP}&quot; -F &quot;TENC=@{TENC}&quot;
    -F &quot;WXXX[]=@{WXXX[]}&quot; -F &quot;COMM(eng)[]=@{COMM(eng)[]}&quot;
    -y &quot;@y&quot; -P &quot;mi/@n/0@n/@n&quot; *.mp3
</pre> <h2>Examples on dealing with broken encodings</h2>
<p>One of principal weaknesses of ID3 specification was that it required that data is provided in &quot;latin-1&quot; encoding. Since most languages in the world are not expressible in &quot;latin-1&quot;, this lead to (majority?) of ID3 tags being not standard-conforming. Newer versions of the specs fixed this shortcoming, but the damage was already done. Fortunately, this script can use abilities of &quot;MP3::Tag&quot; to convert from non-conforming content to a conforming one.</p>
<p>The following example converts ID3v2 tags which were written in (non-standard-conforming) encoding &quot;cp1251&quot; to be in standard-conforming encoding. For the purpose of this example, assume that ID3v1 tags are in the same encoding (and that one wants to leave them in the encoding &quot;cp1251&quot;); the files to process are found in the current directory and (recursively) in its subdirectories (&quot;set&quot; syntax for DOSISH shells):</p>

<pre>  set MP3TAG_DECODE_V1_DEFAULT=cp1251
  set MP3TAG_DECODE_V2_DEFAULT=cp1251
  mp3info2 -C id3v2_fix_encoding_on_write=1 -u2R .
</pre>
<p>For more information, see &quot;ENVIRONMENT&quot; in MP3::Tag, &quot;config&quot; in MP3::Tag, and &quot;CUSTOMIZATION&quot; in MP3::Tag.</p> <h2>INCOMPATIBILITIES with <i>mp3info</i></h2>
<p>This tool is loosely modeled on the program <i>mp3info</i>; it is &quot;mostly&quot; backward compatible (especially when in &quot;naive&quot; mode via &quot;-N&quot;), and allows a very significant superset of functionality. Known backward incompatibilities are:</p>

<pre>  -G -h -r -d -x
</pre>
<p>Missing functionality:</p>

<pre>  -f -F -i
</pre>
<p>Incompatible &quot;%&quot;-<i>escapes</i>:</p>

<pre>  %e %E         - absolutely different semantic
  %v            - has no trailing 0s
  %q            - has fractional part
  %r            - is a number, not a word &quot;Variable&quot; for VBR
  %u            - is one less (in presence of descriptor frame only?)
</pre>
<p>Missing &quot;%&quot;-<i>escapes</i>:</p>

<pre>  %b %G
</pre>
<p>Backslash escapes: only &quot;\\&quot;, &quot;\n&quot;, &quot;\t&quot; supported.</p>
<p>&quot;-x&quot; prints data in a different format, not all fields are present, and ID3v2 tag names are output.</p> <h2>ENVIRONMENT</h2>
<p>With &quot;-e&quot; above 0, this script may consult environment variables &quot;LC_CTYPE, LC_ALL, LANG&quot; to deduce the current encoding. Moreover, we try to auto-detect the &quot;UTF-8&quot; encoding via &quot;LANG&quot; environment variable (disabled if &quot;${^UNICODE}&quot; sets translation of the command-line arguments). (This auto-detection may be switched off by the variable &quot;MP3INFO_DECODE_ARGV_DEFAULT_RESET&quot;.) The effects of the variable &quot;MP3TAG_NORMALIZE_FIELDS&quot; is described in the section &quot;Normalization of fields&quot;. No other environment variables are directly read by this script.</p>
<p>Note however, that MP3::Tag module has a rich set of defaults for encoding settings settable by environment variables; see &quot;ENVIRONMENT&quot; in MP3::Tag. So these variables affect (indirectly) how this script works. In particular, starting with v1.14, there is an autodetection of encoding of setup files (which this script uses for the &quot;-P&quot; option). (However, this autodetection may be switched off.)</p> <h2>OBSOLETE INTERFACE</h2>
<p>If you do not understand what it is about, it is safe to ignore this announcement:</p>
<p>The old, pre-version=1.05 way (by triplication of a separator, without repetition of options) to provide multiple commands to &quot;-F&quot; and &lt;-P&gt; options is still supported, but is strongly discouraged. (It does not conflict with the current interface.)</p> <h2>AUTHOR</h2>
<p>Ilya Zakharevich &lt;cpan@ilyaz.org&gt;.</p> <h2>Utilities to create CDDB file</h2>
<p>Good CD reapers (e.g., <i>cdda2wav</i> with option &quot;cddb=0&quot;) create a CDDB file with fetched information - as far as an Internet connection is present. However, if not available, other options exist.</p>
<p>The scripts (supplied with the distribution in <i>./examples</i>) can create a &quot;stub&quot; CDDB file basing on:</p>
<dl> 
<dt><i>fulltoc2fake_cddb.pl</i></dt> 
<dd>a dump of a full TOC of a CD; create one, e.g., by  <pre>  readcd -fulltoc dev=0,1,0 -f=audiocd
    </pre> </dd> 
<dt><i>inf2fake_cddb.pl</i></dt> 
<dd>directory of <i>*.inf</i> files (e.g., created by <i>cdda2wav</i> without Internet connection);</dd> 
<dt><i>dir_mp3_2fake_cddb.pl</i></dt> 
<dd>a directory of MP3 files ripped from a CD (via some guesswork).</dd>
</dl>
<p>Passing this stub to the script <i>cddb2cddb.pl</i>, it can be transformed to a &quot;filled&quot; CDDB file via a connection to some online database. Use &quot;-r&quot; option if multiple records in the database match the CD signature.</p>

<pre>  fulltoc2fake_cddb audiocd.toc | cddb2cddb     &gt; audio.cddb
  inf_2fake_cddb                | cddb2cddb     &gt; audio.cddb
  dir_mp3_2fake_cddb            | cddb2cddb -r3 &gt; audio.cddb # 3rd record
</pre>
<p>When such a CDDB file is present, it will be used by MP3::Tag module to deduce the information about an audio file. This information is (by default, transparently) used by this script.</p> <h2>SEE ALSO</h2>
<p>MP3::Tag, MP3::Tag::ParseData, audio_rename, typeset_audio_dir</p>
