---

title: "abiword(1)"
name: "abiword"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abiword/"
description: "abiword – flexible cross-platform word processor"
---

<p>abiword – flexible cross-platform word processor</p> <h2>SYNOPSIS</h2>
<pre><code>abiword [OPTIONS] [FILENAME...]</code></pre><h2>DESCRIPTION</h2>
<p>AbiWord is a full-featured, efficient word processing application suitable for a wide range of word processing tasks, and extensible with a variety of plugins. It integrates with <b><a href="/docs/linux/man/1-enchant/">enchant</a></b>(1) to provide spell-checking.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g </b><i>Wx<i>H</i>[+<i>X</i>+<i>Y</i>]</i><b>,<b> --geometry=</b></b><i><b>W</b>x<i>H</i>[+<i>X</i>+<i>Y</i>]</i></dt> 
<dd>Specifies window geometry at startup.</dd> 
<dt><b>-E </b><i>PLUGIN</i><b>,<b> --plugin=</b></b><i><b>PLUGIN</b></i></dt> 
<dd>Execute the specified plugin instead of the main application.</dd> 
<dt><b>--import-extension=</b><i>EXT</i></dt> 
<dd>Import the given file as if it had extension <i>EXT</i>, overriding automatic file type detection.</dd> 
<dt><b>-u </b><i>PROFILE</i><b>,<b> --userprofile=</b></b><i><b>PROFILE</b></i></dt> 
<dd>Use <i>PROFILE</i> to read and store settings instead of the default <b>XDG_CONFIG_HOME</b>/abiword/profile.</dd> 
<dt><b>-t </b><i>DEST</i><b>,<b> --to=</b></b><i><b>DEST</b></i></dt> 
<dd>Convert the given file to another format, writing the result to <i>DEST</i>. The format of <i>DEST</i> is determined by its extension. <br/> See also <b>--to=</b><i>FORMAT</i> and <b>--to-name</b>.</dd> 
<dt><b>-t </b><i>FORMAT</i><b>,<b> --to=</b></b><i><b>FORMAT</b></i></dt> 
<dd>Convert the given files(s) to the given format. Unless explicitly specified with <b>--to-name</b>, the original filename will be used (with a different extension, if necessary). See also <b>EXAMPLES</b>.</dd>
</dl> <dl> 
<dt>The more popular values for <i>FORMAT</i> include:</dt> 
<dd> <table> <tr> <td><b>abw</b></td> <td>Abiword XML format (<b>zabw</b> for gzip, <b>bzabw</b> for bzip2 compression)</td> </tr> <tr> <td><b>dbk</b></td> <td>DocBook XML</td> </tr> <tr> <td><b>doc</b></td> <td>Microsoft Word binary format</td> </tr> <tr> <td><b>docx</b></td> <td>Office Open XML (newer Microsoft Word versions)</td> </tr> <tr> <td><b>html</b></td> <td>Hypertext Markup Language</td> </tr> <tr> <td><b>kwd</b></td> <td>KWord</td> </tr> <tr> <td><b>odt</b></td> <td>OpenDocument Text</td> </tr> <tr> <td><b>pdf</b></td> <td>Portable Document Format</td> </tr> <tr> <td><b>rtf</b></td> <td>Rich Text Format</td> </tr> <tr> <td><b>sxw</b></td> <td>OpenOffice.org Writer 1.0</td> </tr> <tr> <td><b>txt</b></td> <td>Plain text</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>--to-name=</b><i>DEST</i></dt> 
<dd>Only useful in conjunction with <b>--to=</b><i>FORMAT</i><b>.</b> Specifies where the converted document shall be written to.</dd> 
<dt><b>--verbose=</b><i>LEVEL</i></dt> 
<dd>Set level of verbosity [0-2], 2 giving the most detailed output.</dd> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Report the version of AbiWord.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Defines the user's home directory.</dd> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>Defines the base directory relative to which user specific configuration files should be stored. (See the <i>XDG Base Directory Specification</i> for details.)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>XDG_CONFIG_HOME/abiword/profile</b></dt> 
<dd>The default user profile file. (If <b>XDG_CONFIG_HOME</b> is either not set or empty, a default equal to <b>HOME</b>/.config will be used.)</dd>
</dl> <h2>EXAMPLES</h2>
<p>To convert the document <i>example.abw</i> to RTF: <br/> abiword --to=rtf example.abw <br/> The resulting file will be named <i>example.rtf</i>.</p>
<p>To print a document: <br/> abiword --to=ps --to-name=fd://1 <i>FILENAME</i> | lp <br/>
</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the Bugzilla bug tracking system at &lt;<i>http://bugzilla.abisource.com</i>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-enchant/">enchant</a></b>(1)</p> <h2>HISTORY</h2>
<p>AbiWord was started in 1998 by AbiSource Inc., a company founded by SourceGear corporation. The initial plan was to build a free office suite named AbiSuite, encompassing word processing, spreadsheet and presentation applications. As they didn't have a usable product when their venture capital was up, the code already developed (namely AbiWord) was made open source. AbiWord development was subsequently taken over by volunteers and is driven by the community to date.</p>
