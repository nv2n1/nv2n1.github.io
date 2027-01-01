---

title: "operon(1)"
name: "operon"
section: "1"
letter: "o"
url: "/docs/linux/man/1-operon/"
description: "operon – command line music tagger"
---

<p>operon – command line music tagger</p> <h2>SYNOPSIS</h2>
<pre><code>operon [--version] [--help] [-v | --verbose] &lt;command&gt; [&lt;argument&gt;...]
operon help &lt;command&gt;</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print the program version</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Verbose mode</dd>
</dl><h2>COMMAND-OVERVIEW</h2> <h3>Edit Tags</h3>
<pre><i>add</i>         Add a tag value
<i>remove</i>      Remove a tag value
<i>set</i>         Set a tag and remove existing values
<i>clear</i>       Remove tags
<i>copy</i>        Copy tags from one file to another
<i>edit</i>        Edit tags in a text editor
<i>fill</i>        Fill tags based on the file path</pre>
 <h3>Show file metadata</h3>
<pre><i>list</i>        List tags
<i>info</i>        List file information
<i>print</i>       Print tags based on the given pattern</pre>
 <h3>Edit Embedded Images</h3>
<pre><i>image-extract</i>    Extract embedded images
<i>image-set</i>        Set embedded image
<i>image-clear</i>      Remove embedded images</pre>
 <h3>Miscellaneous</h3>
<pre><i>tags</i>        List all common tags
<i>help</i>        Display help information</pre>
 <h2>EDIT TAGS</h2> <h3>add</h3>
<p>Add a new tag <b>&lt;tag&gt;</b> with the value <b>&lt;value&gt;</b> to all files.</p>
<p>operon add [-h] &lt;tag&gt; &lt;value&gt; &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon add artist 'The Beatles' song1.ogg song2.ogg</dd>
</dl><h3>remove</h3>
<p>Remove all values from the tag <b>&lt;tag&gt;</b> that match either <b>&lt;value&gt;</b> or the regular expression <b>&lt;pattern&gt;</b> from all files.</p>
<p>operon remove [-h] [--dry-run] &lt;tag&gt; (-e &lt;pattern&gt; | &lt;value&gt;) &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print the results without changing any files</dd> 
<dt><b>-e<b>,</b><b></b></b><i><b>--regexp</b></i><b><b> &lt;regexp&gt;</b></b></dt> 
<dd>Remove all tag values that match the given regular expression</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon remove artist 'The Beatles' song.ogg</dd>
</dl><h3>set</h3>
<p>Replace all values of the tag <b>&lt;tag&gt;</b> by <b>&lt;value&gt;</b> in all files.</p>
<p>operon set [-h] [--dry-run] &lt;tag&gt; &lt;value&gt; &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print the results without changing any files</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon set artist 'The Beatles' song.ogg</dd>
</dl><h3>clear</h3>
<p>Remove all tags that match <b>&lt;tag&gt;</b> or the regular expression <b>&lt;pattern&gt;</b> from all files. If <i>--all</i> is specified, all known tags will be removed.</p>
<p>operon clear [-h] [--dry-run] (-a | -e &lt;pattern&gt; | &lt;tag&gt;) &lt;file&gt;...</p> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print the results without changing any files</dd> 
<dt><b>-a<b>,</b><b> --all</b></b></dt> 
<dd>Remove all tags</dd> 
<dt><b>-e<b>,</b><b></b></b><i><b>--regexp</b></i><b><b> &lt;regexp&gt;</b></b></dt> 
<dd>Remove all tags that match the given regular expression</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon clear -a song.ogg <p>operon clear -e 'musicbrainz_.*' song.ogg</p> <p>operon clear date song.ogg</p> </dd>
</dl><h3>copy</h3>
<p>Copy all tags from the file <i>&lt;source&gt;</i> to <i>&lt;dest&gt;</i>. All tags in <b>&lt;dest&gt;</b> will be preserved. In case the destination format doesn't support setting a tag from source, no tags will be copied. To ignore tags that aren't supported by the destination format pass <i>--ignore-errors</i>.</p>
<p>operon copy [-h] [--dry-run] [--ignore-errors] &lt;source&gt; &lt;dest&gt;</p> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print the results without changing any files</dd> 
<dt><b>--ignore-errors</b></dt> 
<dd>Skip tags which the target file does not support</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon copy song.flac song.ogg</dd>
</dl><h3>edit</h3>
<p>Shows all tags in a text editor and will apply any changes made to the text to the tags. <i>operon</i> will use the editor specified in the VISUAL or EDITOR environment variables and if those are not set fall back to 'nano'.</p>
<p>operon edit [-h] [--dry-run] &lt;file&gt;...</p> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print the results without changing any files</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>VISUAL=vi operon edit song.flac</dd>
</dl><h3>fill</h3>
<p>Fill tags based one file paths and a given pattern.</p>
<p>operon fill [-h] [--dry-run] &lt;pattern&gt; &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>show changes, don't apply them</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon fill --dry-run &quot;&lt;tracknumber&gt;. &lt;title&gt;&quot; &quot;01. Was Ist Ist.flac&quot;</dd>
</dl><h2>SHOW FILE METADATA</h2> <h3>list</h3>
<p>Lists all tags, values and a description of each tag in a table.</p>
<p>operon list [-h] [-a] [-t] [-c &lt;c1&gt;,&lt;c2&gt;...] &lt;file&gt;</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-a<b>,</b><b> --all</b></b></dt> 
<dd>Also list programmatic tags</dd> 
<dt><b>-t<b>,</b><b> --terse</b></b></dt> 
<dd>Output is terse and suitable for script processing</dd>
</dl><dl> 
<dt><b>-c, --columns &lt;name&gt;,...</b></dt> 
<dd>Defines which columns should be printed and in which order</dd> 
<dt><b>Example:</b></dt> 
<dd>operon list -a song.flac <p>operon list -t -c tag,value song.ogg</p> </dd>
</dl><h3>info</h3>
<p>Lists non-tag metadata like length, size and format.</p>
<p>operon info [-h] [-t] [-c &lt;c1&gt;,&lt;c2&gt;...] &lt;file&gt;</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-t<b>,</b><b> --terse</b></b></dt> 
<dd>Output is terse and suitable for script processing</dd>
</dl><dl> 
<dt><b>-c, --columns &lt;name&gt;,...</b></dt> 
<dd>Defines which columns should be printed and in which order</dd> 
<dt><b>Example:</b></dt> 
<dd>operon info a.ogg</dd>
</dl><h3>print</h3>
<p>Prints information per file built from tag values. The pattern can be customized by passing a pattern string (See <b><a href="/docs/linux/man/1-quodlibet/">quodlibet</a></b>(1) for the pattern format)</p>
<p>operon print [-h] [-p &lt;pattern&gt;] &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-p<b>,</b><b></b></b><i><b>--pattern</b></i><b><b> &lt;pattern&gt;</b></b></dt> 
<dd>Use a custom pattern</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon print -p &quot;&lt;album&gt; - &lt;artist&gt;&quot; a.ogg</dd>
</dl><h2>EDIT EMBEDDED IMAGES</h2> <h3>image-extract</h3>
<p>Extract all embedded images to the current working directory or the specified destination directory.</p>
<p>operon image-extract [-h] [--dry-run] [--primary] [-d &lt;destination&gt;] &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print the found images and resulting file paths but don't save them</dd> 
<dt><b>--primary</b></dt> 
<dd>Only extract the primary images for each file</dd> 
<dt><b>-d<b>,</b><b></b></b><i><b>--destination</b></i><b><b> &lt;destination&gt;</b></b></dt> 
<dd>Save all images to the specified destination</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon image-extract asong.mp3 anotherone.ogg</dd>
</dl><h3>image-set</h3>
<p>Set the provided image as primary embedded image and remove all other embedded images.</p>
<p>operon image-set &lt;image-file&gt; &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon image-set cover.jpg song.mp3</dd>
</dl><h3>image-clear</h3>
<p>Remove all embedded images from all specified files.</p>
<p>operon image-clear &lt;file&gt;...</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>operon image-clear song.mp3</dd>
</dl><h2>MISCELLANEOUS</h2> <h3>tags</h3>
<p>List all common tags</p>
<p>operon tags [-h] [-a] [-t] [-c &lt;c1&gt;,&lt;c2&gt;...]</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-a<b>,</b><b> --all</b></b></dt> 
<dd>Also list programmatic tags</dd> 
<dt><b>-t<b>,</b><b> --terse</b></b></dt> 
<dd>Output is terse and suitable for script processing</dd>
</dl><dl> 
<dt><b>-c, --columns &lt;name&gt;,...</b></dt> 
<dd>Defines which columns should be printed and in which order</dd> 
<dt><b>Example:</b></dt> 
<dd>operon tags -a <p>operon tags -t -c tag</p> </dd>
</dl><h3>help</h3>
<p>operon help [&lt;command&gt;]</p> <dl> 
<dt><b>Example:</b></dt> 
<dd>operon help list</dd>
</dl><h2>SEE ALSO</h2>
<pre><b>regex</b>(7)
<b>exfalso</b>(1)
<b>quodlibet</b>(1)</pre>
