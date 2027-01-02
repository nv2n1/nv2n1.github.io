---
title: "MP3::Tag::ParseData(3)"
name: "mp3-tag-parsedata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-parsedata/"
description: "MP3::Tag::ParseData – Module for parsing arbitrary data associated with music files."
---

<p>MP3::Tag::ParseData – Module for parsing arbitrary data associated with music files.</p> <h2>SYNOPSIS</h2>
<pre><code>   # parses the file name according to one of the patterns:
   $mp3-&gt;config('parse_data', ['i', '%f', '%t - %n - %a.%e', '%t - %y.%e']);
   $title = $mp3-&gt;title;</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::ParseData is designed to be called from the MP3::Tag module.</p>
<p>Each option of configuration item &quot;parse_data&quot; should be of the form &quot;[$flag, $string, $pattern1, ...]&quot;. For each of the option, patterns of the option are matched agains the $string of the option, until one of them succeeds. The information obtained from later options takes precedence over the information obtained from earlier ones.</p>
<p>The meaning of the patterns is the same as for <b>parse()</b> or <b>parse_rex()</b> methods of &quot;MP3::Tag&quot;. Since the default for &quot;parse_data&quot; is empty, by default this handler has no effect.</p>
<p>$flag is split into 1-character-long flags (unknown flags are ignored):</p>
<dl> 
<dt>&quot;i&quot;</dt> 
<dd>the string-to-parse is interpolated first;</dd> 
<dt>&quot;f&quot;</dt> 
<dd>the string-to-parse is interpreted as the name of the file to read;</dd> 
<dt>&quot;F&quot;</dt> 
<dd>added to &quot;f&quot;, makes it non-fatal if the file does not exist;</dd> 
<dt>&quot;B&quot;</dt> 
<dd>the file should be read in &quot;binary&quot; mode;</dd> 
<dt>&quot;n&quot;</dt> 
<dd>the string-to-parse is interpreted as collection of lines, one per track;</dd> 
<dt>&quot;l&quot;</dt> 
<dd>the string-to-parse is interpreted as collection of lines, and the first matched is chosen;</dd> 
<dt>&quot;I&quot;</dt> 
<dd>the resulting string is interpolated before parsing.</dd> 
<dt>&quot;b&quot;</dt> 
<dd>Do not strip the leading and trailing blanks. (With output to file, the output is performed in binary mode too.)</dd> 
<dt>&quot;R&quot;</dt> 
<dd>the patterns are considered as regular expressions.</dd> 
<dt>&quot;m&quot;</dt> 
<dd>one of the patterns must match.</dd> 
<dt>&quot;o&quot;, &quot;O&quot;, &quot;D&quot;</dt> 
<dd>With &quot;o&quot; or &quot;O&quot; interpret the pattern as a name of file to output parse-data to. With &quot;O&quot; the name of output file is interpolated. When &quot;D&quot; is present, intermediate directories are created.</dd> 
<dt>&quot;z&quot;</dt> 
<dd>Do not ignore a field even if the result is a 0-length string.</dd>
</dl>
<p>Unless &quot;b&quot; option is given, the resulting values have starting and trailing whitespace trimmed. (Actually, <b>split()</b>ing into lines is done using the configuration item &quot;parse_split&quot;; it defaults to &quot;\n&quot;.)</p>
<p>If the configuration item &quot;parse_data&quot; has multiple options, the $strings which are interpolated will use information set by preceding options; similarly, any interolated option may use information obtained by other handlers - even if these handers are later in the pecking order than &quot;MP3::Tag::ParseData&quot; (which by default is the first handler). For example, with</p>

<pre>  ['i', '%t' =&gt; '%t (%y)'], ['i', '%t' =&gt; '%t - %c']
</pre>
<p>and a local CDDB file which identifies title to 'Merry old - another interpretation (1905)', the first field will interpolate '%t' into this title, then will split it into the year and the rest. The second field will split the rest into a title-proper and comment.</p>
<p>Note that one can use fields of the form</p>

<pre>  ['mz', 'This is a forced title' =&gt; '%t']
</pre>
<p>to force particular values for parts of the MP3 tag.</p>
<p>The usual methods &quot;artist&quot;, &quot;title&quot;, &quot;album&quot;, &quot;comment&quot;, &quot;year&quot;, &quot;track&quot;, &quot;year&quot; can be used to access the results of the parse.</p>
<p>It is possible to set individual id3v2 frames; use %{TIT1} or some such. Setting to an empty string deletes the frame if config parameter &quot;id3v2_frame_empty_ok&quot; is false (the default value). Setting ID3v2 frames uses the same translation rules as <b>select_id3v2_frame_by_descr()</b>.</p> <h3>SEE ALSO</h3>
<p>The flags &quot;i f F B l m I b&quot; are identical to flags of the method <b>interpolate_with_flags()</b> of MP3::Tag (see &quot;interpolate_with_flags&quot; in MP3::Tag). Essentially, the other flags (&quot;R m o O D z&quot;) are applied to the result of calling the latter method.</p>
