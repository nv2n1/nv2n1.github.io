---
title: "audio_rename(1)"
name: "audio_rename"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audio_rename/"
description: "audio_rename – rename an audio file via information got via MP3::Tag."
---

<p>audio_rename – rename an audio file via information got via MP3::Tag.</p> <h2>SYNOPSIS</h2>
<pre><code>  audio_rename -csR -@p "@a/@l/@02n_@t" .</code></pre><p>renames all the audio files in this directory and its subdirectories into a 3-level directory structure given by Artist_Name/Album/Filename, with the basename of Filename being the 2-digit track number separated from the title by underscore; it also transliterates cyrillic, and shortens long names.</p><pre><code>(Due to use of "-@" and double quotes, this command line should work both with UNIXish and DOSish shells; the other examples can be massaged likewise.)</code></pre><p>(Replacing @02n by "@{mA}@{n0}" (as in the default value of "-p") may provide more intelligent semantic. See the description of "-p".</p><pre><code>  audio_rename -KD *.wav</code></pre><p>Reports how it would rename the *.wav files in this directory according to the default -p rule, but without protectiing "funny" characters. Will not do actual renaming.</p><pre><code>  audio_rename -sc *.mp3</code></pre><p>Rename the *.mp3 files in this directory according to the default -p rule, translating cyrillic characters into Latin "equivalents", shortening the names of long components, and protecting "funny" characters.</p><pre><code>  audio_rename -p '%a/%{d0}/%B' -G '*/*.mp3'</code></pre><p>Assuming one-level subdirectory structure dir/filename.ext, finds files with extension .mp3, and "sorts" them into a two-level subdirectory structure; toplevel directory is based on the "artist" field, the remaing level is preserved.</p><pre><code>  audio_rename -p '%a/%{d0}/%B' -R .</code></pre><p>Likewise, but does not suppose any particular depth of the current directory structure; only the filename and the most internal directory name are preserved.</p><pre><code>  audio_rename -p '%a/%N' -R .</code></pre><p>Likewise, but all directory names (inside the current directory) are preserved.</p><h2>DESCRIPTION</h2>
<p>The script takes a list of files (or, with <b>-R</b> option, directories) and renames the given files (or audio files in the directories) according to the rules specified through the command line options. File extensions are preserved (by default).</p>
<p>Some &quot;companion&quot; files (i.e., files with the same basename, and with an extension from a certain list) may be renamed together with audio files. A lot of care is taken to make the resulting file names as portable as possible: e.g., &quot;funny&quot; characters in file names are dumbed down (unless requested otherwise), long filename components may be shortened to certain limits.</p>
<p>A care is taken so that renaming will not overwrite existing files; however, on OSes which allow <b>rename()</b> to overwrite files, race conditions can ruin the best intentions. E.g., do not run several &quot;overlapping&quot; rename procedures simultaneously!</p> <h2>Recognized options</h2>
<p>General use options:</p>
<dl> 
<dt><b>-p</b> &quot;TARGET_FILENAME_PATTERN&quot;</dt> 
<dd>Target file name/basename pattern; is subject to interpolation via &quot;MP3::Tag&quot; method &quot;interpolate()&quot;. Default is &quot;%{mA}%{n0}_%t&quot;; in simplest cases this uses 2-digit track number separated from the title by underscore. See &quot;interpolate&quot; in MP3::Tag for more details. <p>Here is the explanation of the default value: due to semantic of escapes &quot;%{mA}&quot; and &quot;%{n0}&quot;, if &quot;TPOS&quot; frame (disk number) is present, it is encoded as a letter, and put before the track number. If the track number has a form &quot;N1/N2&quot; (meaning track N1 of N2), then N1 is used, and padded by 0s to the width of N2. If &quot;N2&quot; is not present, padding to width=2 is used.</p> <p>For example, if &quot;TPOS&quot; is 3/12, and track is &quot;14/173&quot;, then what is prepended to the title is &quot;c014_&quot;; if there is no &quot;TPOS&quot; frame, and track is &quot;4/8&quot;, &quot;4_&quot; is prepended without any leading 0.</p> <p>(If you want to modify the semantic of &quot;%{n0}&quot;, note that it is equivalent to &quot;%{n2:%{n0}}%{!n2:%02n}&quot;. So while %02{n0} will ALWAYS 0-pad to at least width=2, the pattern &quot;%{n2:%{n0}}%{!n2:%03n}&quot; will 0-pad to width=3 in the case N2 is absent.</p> </dd> 
<dt><b>-e</b> &quot;.ext1|.ext2|...&quot;</dt> 
<dd>&quot;|&quot;-separated list of associated extensions; when renaming <i>source.mp3</i> to <i>target.mp3</i>, the similar rename will be done to files with the same basename, and extensions <i>.ext1</i>, <i>.ext2</i>, etc. Defaults to &quot;.inf|.tag|.id3&quot;.</dd> 
<dt><b>-x</b></dt> 
<dd>If not present, the pattern of <b>-p</b> is the basename; the extension of the initial file is appended (as interpolated by %E). If present, the pattern of <b>-p</b> is the complete file name. Behaviour with non-empty list of associated extensions is not defined.</dd>
</dl>
<p>The following options have the same meaning as for script &quot;mp3info2&quot;</p>
<dl> 
<dt><b>-D</b></dt> 
<dd>&quot;Dry run&quot;: do not rename, just report the calculated renames.</dd> 
<dt><b>-G</b></dt> 
<dd>Arguments are glob patterns; expand them.</dd> 
<dt><b>-R</b></dt> 
<dd>Arguments are directory names, recurse inside using option <b>-E</b> for choosing audio files via their extension.</dd> 
<dt><b>-r</b></dt> 
<dd>Regular expression to use when looking for audio files per option <b>-R</b>. Defaults to &quot;(?i:\.mp3$)&quot;: will find files ending in <i>.mp3</i> (ignoring the case). Note that this expression is put into a case-ignoring regular expression, so if you want it to be case-sensitive, protect it as in &quot;(?-i:REGEXPR)&quot;.</dd> 
<dt><b>-E</b> &quot;option_letters&quot;</dt> 
<dd>Controls expansion of escape characters. It should contain the letters of the command-line options where &quot;\\, \n, \t&quot; are interpolated. Default is none.</dd> 
<dt><b>-@</b></dt> 
<dd>Replace &quot;@&quot; by &quot;%&quot; in option values. (May be useful since <b>-p</b> and <b>-P</b> may have a lot of embedded characters &quot;%&quot;, which may be hard to deal with on some shells, e.g., DOSISH shells. DOSish shells recognize double quotes, so if one wants shell-transparent examples of command lines, use -@ and double quotes.)</dd> 
<dt><b>-P</b> &quot;patterns&quot;</dt> 
<dd>Patterns to parse before application of the rule <b>-p</b>. See mp3info2 for details.</dd> 
<dt><b>-C</b> &quot;config_options&quot;</dt> 
<dd>Configuration options for MP3::Tag. See mp3info2 for details.</dd>
</dl>
<p>File name portability options:</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Make the components of file names short enough to fit on a CD file system. Currently this means the restriction to 110 chars (as with &quot;mkisofs -J --joliet-long&quot;, at least of version 2.01a32). The limit may be modified per &quot;AUDIO_MAX_FILENAME_LEN&quot; environment variable. <p>Note that &quot;components&quot; are parts separated by a literal character &quot;/&quot; in the given pattern (not slashes coming from interpolated strings).</p> </dd> 
<dt><b>-c</b></dt> 
<dd>Latinize file names (for portability) assuming they are in Unicode (or WinCyrillic) encoding. Needs <i>transliterate_win1251.pm</i> (in <i>examples/mod/Encode</i> directory of the distribution; put it in the subdirectory <i>Encode</i> of the script directory).</dd> 
<dt><b>-K</b></dt> 
<dd>Do not convert &quot;exotic&quot; characters to underscores (those characters which have a low portability score, so the files will have problem being moved between systems).</dd> 
<dt><b>-L</b></dt> 
<dd>The value of option &quot;-L&quot; is the encoding used for the output; if the value is a number, system-specific encoding is guessed (and used for the output if the bit 0x1 is set); if the bit 0x2 is set, then command line options are assumed to be in the guessed encoding; if the bit 0x4 is set, then command line arguments are assumed to be in the guessed encoding. If the bit 0x8 is set, the encoding/decoding configuration of file input/output of &quot;MP3::Tag&quot; is redone with the the detected encoding.</dd> 
<dt><b>-U</b></dt> 
<dd>In presence of &quot;-U&quot; option the default for &quot;-L&quot; is 15, and the decoding/encoding processing happens as if LANG is set for &quot;UTF-8&quot; encoding. (For example, for &quot;-Uee 1&quot; the &quot;STDOUT&quot; the output message of this script happens in UTF-8 mode, which makes it easier to detect decoding/encoding errors in tags.)</dd>
</dl>
<p>Note that this utility performes very similarly to mp3info2 utility when the latter one is used with <b>-p</b> option; only instead of printing the result of interpolation of <b>-p</b>, it uses the result as the target file name for renaming (after some &quot;sanitizing&quot; of the result). (However, the defaults for &quot;-E&quot; options differ!)</p>
<p>Please take into account that the option <b>-P</b> is provided for completeness only. If one needs really complicated parsing rules to deduce the resulting file name, it is much safer to use mp3info2 utility to set the wanted file name into some ID3v2 frame (such as &quot;TXXX[wanted-target-name]&quot;), and then, after checking for errors, use this result similarly to</p>

<pre>  audio_rename -p &quot;%{TXXX[wanted-target-name]}&quot; -R .
</pre>
<p>After rename, one can delete this frame from the resulting files.</p>
<p>If you want to be absolutely error-prone, preserve the initial file name inside the files by doing something similar to</p>

<pre>  mp3info2 -@F &quot;TXXX[orig-fname]=@A&quot; -R .
</pre>
<p>before the rename. If worst comes to worst (but no race conditions happend, so files are not overwritten), one should be able to restore the status quo by running</p>

<pre>  audio_rename -@p &quot;@A&quot; files_or_directories_list
</pre>
<p>(giving <b>-R</b> option if needed).</p> <h2>POSSIBLE PROBLEMS</h2>
<p>With <b>-R</b> option, there might be situations when the scan of subdirectories first finds a source file in some directory, renames it, then continues the scan of other subdirectories, and will find the target file, so will try to rename it again.</p>
<p>In practice, I do not recall ever encountering this situation; if the target file name depends only on the contents of the file, and not its name, then the second rename will be tautological, so not visible.</p> <h2>AUTHOR</h2>
<p>Ilya Zakharevich &lt;cpan@ilyaz.org&gt;.</p> <h2>SEE ALSO</h2>
<p>MP3::Tag, MP3::Tag::ParseData, mp3info2</p>
