---

title: "cue2toc(1)"
name: "cue2toc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cue2toc/"
description: "cue2toc – convert CUE to TOC format"
---

<p>cue2toc – convert CUE to TOC format</p>
 <h2>SYNOPSIS</h2>
<pre><code>cue2toc [-dhqv] [-o tocfile] [cuefile]</code></pre><h2>DESCRIPTION</h2>
<p><b>Cue2toc</b> converts <i>cuefile</i> from CUE to TOC format and writes the result to <i>tocfile</i>. If either <i>cuefile</i> or <i>tocfile</i> is omitted or a single dash &quot;-&quot; <b>cue2toc</b> reads from standard input and writes to standard ouput respectively.</p>
<p>CUE files are text files describing the layout of a CD-Rom and typically carry the extension &quot;.cue&quot;.</p>
<p>Cdrdao is a CD-burning application which has its own native TOC format to describe the disc layout. Although cdrdao has direct support for reading CUE files, it is currently limited to data tracks only. So <b>cue2toc</b>'s main usefulness lies in converting CUE files containing audio tracks.</p>
<p>CUE files for audio discs often come with data files in compressed audio formats like MP3 or Ogg Vorbis. To burn such a disc with cdrdao these files must be converted to WAVE or raw format. <b>Cue2toc</b> can do this automatically if configured properly (see section <b>CONFIGURATION</b> below for more information).</p>
<p><b>Cue2toc</b> normally displays warning messages for unsupported commands and constructs as well as for each data file converted. The <b>-q</b> option disables these messages.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>print debugging information  </dd> 
<dt><b>-h</b></dt> 
<dd>print a short help message  </dd> 
<dt><b>-o </b><i>tocfile</i></dt> 
<dd>write result to <i>tocfile</i> instead of standard ouput  </dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode; do not print warnings  </dd> 
<dt><b>-v</b></dt> 
<dd>display version information   </dd>
</dl> <h2>CUE FORMAT</h2>
<p>What follows is a description of the CUE format expected by <b>cue2toc</b>. For information about the TOC format please consult the <b><a href="/docs/linux/man/1-cdrdao/">cdrdao</a></b>(1) manual page.</p>
<p>CUE files consist of commands and their arguments which must be separated from each other by any number of whitespace characters. Space, horizontal tabulator, newline and carriage return are recognized as whitespace characters except inside strings surrounded by double quotes, where they are part of the string. Commands are not case sensitive. CD-Text data can be at most 80 characters per item.</p>
<p>Timecode values are accepted in the forms &quot;X:X:X&quot;, &quot;X:X&quot; and &quot;X&quot; where each &quot;X&quot; must consist of at most two digits and may be zero padded to the left. They are interpreted as &quot;M:S:F&quot;, &quot;S:F&quot; and &quot;F&quot; respectively where &quot;M&quot; means &quot;minutes&quot; and must be in the range 0 &lt;= M &lt;= 99, &quot;S&quot; means &quot;seconds&quot; and must be in the range 0 &lt;= S &lt;= 59, and &quot;F&quot; means &quot;frames&quot; and must be in the range 0 &lt;= F &lt;= 74.</p>
<p>CUE files are logically divided into a global section and one to 99 track sections. Inside these sections the following commands are allowed:</p>
 <h3>Global Section</h3>
<p><b>REM</b> <i>anything_to_newline</i> <br/> <b>CATALOG</b> <i>string</i> <br/> <b>CDTEXTFILE</b> <i>string</i> <br/> <b>TITLE</b> <i>string</i> <br/> <b>PERFORMER</b> <i>string</i> <br/> <b>SONGWRITER</b> <i>string</i> <br/> <b>FILE</b> <i>string</i> <b>BINARY</b>|<b>MOTOROLA</b>|<b>AIFF</b>|<b>WAVE</b>|<b>MP3</b></p>

<dl> 
<dt><b>REM</b></dt> 
<dd>Optional. Introduces a comment. Anything from there on up to and including the next newline character is ignored. Comments can appear anywhere in the file but not between a command and its arguments.  </dd> 
<dt><b>CATALOG</b></dt> 
<dd>Optional. The Media Catalog Number of the disc. Must be exactly 13 characters.  </dd> 
<dt><b>CDTEXTFILE</b></dt> 
<dd>Optional. Specifies an external file containing CD-Text data. Ignored.  </dd> 
<dt><b>TITLE</b></dt> 
<dd>Optional. The CD-Text title of the disc.  </dd> 
<dt><b>PERFORMER</b></dt> 
<dd>Optional. The CD-Text performer of the disc.  </dd> 
<dt><b>SONGWRITER</b></dt> 
<dd>Optional. The CD-Text songwriter of the disc.  </dd> 
<dt><b>FILE</b></dt> 
<dd>Required. The name and type of the file to be used for all following tracks. The <i>string</i> contains the name of the file followed by one of <b>BINARY</b>, <b>MOTOROLA</b>, <b>AIFF</b>, <b>WAVE</b> or <b>MP3</b>. As far as <b>cue2toc</b> is concerned the type of the file is effectively ignored. Nonetheless <b>MOTOROLA</b>, <b>AIFF</b> and <b>MP3</b> cause printing of a warning message since these file types can not be used directly with cdrdao.  </dd>
</dl>
<p>The first appearance of a <b>TRACK</b> command causes leaving of the global section and entering the track section.</p>
 <h3>Track Section</h3>
<p><b>TRACK</b> <i>number</i> <i>mode</i> <br/> <b>REM</b> <i>anything_to_newline</i> <br/> <b>FLAGS</b> [<b>DCP</b>] [<b>4CH</b>] [<b>PRE</b>] [<b>SCMS</b>] <br/> <b>ISRC</b> <i>string</i> <br/> <b>TITLE</b> <i>string</i> <br/> <b>PERFORMER</b> <i>string</i> <br/> <b>SONGWRITER</b> <i>string</i> <br/> <b>PREGAP</b> <i>timecode</i> <br/> <b>INDEX</b> <i>number</i> <i>timecode</i> <br/> <b>POSTGAP</b> <i>timecode</i> <br/> <b>FILE</b> <i>string</i> <b>BINARY</b>|<b>MOTOROLA</b>|<b>AIFF</b>|<b>WAVE</b>|<b>MP3</b></p>

<dl> 
<dt><b>TRACK</b></dt> 
<dd>Required. Starts a new track definition. The <i>number</i> is ignored. The <i>mode</i> must be one of <b>AUDIO</b>, <b>MODE1/2048</b>, <b>MODE1/2352</b>, <b>MODE2/2336</b> or <b>MODE2/2352</b>.  </dd> 
<dt><b>FLAGS</b></dt> 
<dd>Optional. Defines the flags for this track. Must be followed by one or more of the following commands: <b>DCP</b> (digital copy permitted), <b>4CH</b> (four channel audio), <b>PRE</b> (pre-emphasis enabled) and <b>SCMS</b> (serial copy management system). <b>SCMS</b> is ignored because there is no corresponding option in the TOC format.  </dd> 
<dt><b>ISRC</b></dt> 
<dd>Optional. The International Standard Recording Code for this track. Must be exactly 12 characters long.  </dd> 
<dt><b>TITLE</b></dt> 
<dd>Optional. The CD-Text title of this track.  </dd> 
<dt><b>PERFORMER</b></dt> 
<dd>Optional. The CD-Text performer of this track.  </dd> 
<dt><b>SONWRITER</b></dt> 
<dd>Optional. The CD-Text songwriter of this track.  </dd> 
<dt><b>PREGAP</b></dt> 
<dd>Optional. The length of the track pregap to be filled with zero data. Mutually exclusive with <b>INDEX 0</b>.  </dd> 
<dt><b>POSTGAP</b></dt> 
<dd>Optional. The length of the track postgap to be filled with zero data.  </dd> 
<dt><b>INDEX</b></dt> 
<dd>Optional. The <i>number</i> must be in the range 0 &lt;= <i>number</i> &lt;= 99. Index number 1 specifies the start of the track. Index number 0 is the start of the track pregap filled with data from the file, i.e. the difference between index 0 and index 1 is the length of the pregap. Index 0 is mutually exclusive with <b>PREGAP</b>. Index numbers greater than 1 specify subindexes for this track and must be sequential.  </dd> 
<dt><b>FILE</b></dt> 
<dd>Optional in track section. The syntax is the same as described above and if it appears inside a track specification it takes effect on the next <b>TRACK</b> command.   </dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>Cue2toc</b> can be configured by specifying options in the file ~/.cue2tocrc. The syntax of this file and allowed configuration options follow.</p>
<p>Comments are introduced by the hash character '#' and extend to the end of the line. Configuration options take the form</p>

<pre>OPTION = value</pre>
<p>The value must be quoted if it contains whitespace characters. To include a double quote character in a quoted string, precede it with a backslash. Option values can either be of boolean type or string type. For boolean types any one of &quot;yes&quot;, &quot;y&quot;, &quot;true&quot; or &quot;1&quot; means true and anything else means false. The &quot;default value&quot; in the descriptions of the individual options below is the value assumed by <b>cue2toc</b> in the absence of the option from the configuration file.</p>

<dl> 
<dt><b>CONVERTER = </b><i>ext_from ext_to command</i></dt> 
<dd>This option takes three string arguments and specifies a converter for files with the extension ext_from. They are converted by the given command and the extension is replaced with ext_to in the TOC file. When the command is run the environment will contain the two variables C2T_FROM and C2T_TO which contain the original and new file name respectively. For example  <pre>CONVERTER = .mp3 .wav
	&quot;lame --decode \&quot;$C2T_FROM\&quot; \&quot;$C2T_TO\&quot;&quot;</pre> <p>will convert all MP3 files to WAVE format using lame. It is a good idea to quote the varibles $C2T_FROM and $C2T_TO because they could contain whitespace or other funny characters with a special meaning to the shell.</p> <p>This option can be specified multiple times and each file is checked against the list of converters to see if it matches any of them. If multiple converters match a given file only the first match is used.</p> <p>If a file with the name that results from replacing ext_from with ext_to already exists, the conversion command will not be executed.</p> <p>This option has no default value.</p>  </dd> 
<dt><b>CONVERT = </b><i>boolean</i></dt> 
<dd>This option enables or disables the conversion of data files as described above for the CONVERTER option. If this option is false, no conversion will take place. The default value is &quot;yes&quot;.  </dd> 
<dt><b>QUIET = </b><i>boolean</i></dt> 
<dd>If this option is true it has the same effect as if <b>cue2toc</b> was invoked with the <b>-q</b> command line option. The default value is &quot;no&quot;.  </dd> 
<dt><b>CDTEXT = </b><i>boolean</i></dt> 
<dd>This option enables or disables the writing of CD-Text data to the TOC file if it is present in the CUE file. The default value is &quot;yes&quot;.   </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The command <b>CDTEXTFILE</b> and the flag <b>SCMS</b> have no equivalent in the TOC format and are ignored.</p>
<p>CUE files containing data tracks which specify a starting time greater than zero cannot be converted by <b>cue2toc</b> because the TOC format does not provide a way to specify a starting time at all for data tracks. However if the CUE file does not contain any audio tracks you can try to use the CUE file directly with cdrdao.</p>

 <h2>FILES</h2>
<dl> 
<dt>~/.cue2tocrc</dt> 
<dd>The configuration file. The format of this file is described in the section <b>CONFIGURATION</b> above.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cdrdao/">cdrdao</a></b>(1), <b><a href="/docs/linux/man/1-lame/">lame</a></b>(1)</p>
 <h2>BUGS</h2>
<p>Since <b>cue2toc</b>'s definition of the CUE format is entirely based on a number of different CUE files the author came across there is a very high probability that it will not work correctly with all the other CUE files you might encounter. If this is the case for you please send the problematic CUE file along with the version number of <b>cue2toc</b> to &lt;dermatsch@gmx.de&gt;.</p>

 <h2>AUTHOR</h2>
<p>Matthias Czapla &lt;dermatsch@gmx.de&gt;</p>
