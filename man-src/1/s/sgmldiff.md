---

title: "sgmldiff(1)"
name: "sgmldiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgmldiff/"
description: "sgmldiff – Find differences in the markup of two SGML files"
---

<p>sgmldiff – Find differences in the markup of two SGML files</p> <h2>SYNOPSIS</h2>
<pre><code>sgmldiff [ options ... ] file1 file2 [ -a | --attributes
| -c [ attributes | nesting | textpos ] | --context [ attributes | nesting | textpos ]
| -s | --statistics
| -h | --help
| -v | --version ]</code></pre><h2>DESCRIPTION</h2>
<p>This perl script allows to determine the structural differences between two SGML files. It compares the files, regardless of what is in between the tags, to only focus on the markup. Its output is similar to <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1).</p>
<p>The typical use of <b>sgmldiff</b> is to compare an SGML file with its translation into another language. If the translation was done cleanly, <b>sgmldiff</b> returns without finding any difference in the markup.</p>
<p>An example of a typical call to sgmldiff is:</p>

<pre>      sgmldiff english.sgml italiano.sgml
    </pre>
<p>If there are differences in markup between both files, <b>sgmldiff</b> will output a series of differences reports summarized with lines of the form:</p>
<dl> 
<dt><b>169a164</b></dt> 
<dd>At line 169 of the first file, line 164 of the second file has been added.</dd> 
<dt><b>8a12,15</b></dt> 
<dd>At line 8 of the first file, lines 12 to 15 of the second file have been added.</dd> 
<dt><b>41d28</b></dt> 
<dd>Line 41 of the first file has been destroyed, to obtain line 28 of the second file.</dd> 
<dt><b>63,66d61</b></dt> 
<dd>Lines 63 to 66 of the first file have been destroyed. to obtain line 61 of the second file.</dd> 
<dt><b>52c51</b></dt> 
<dd>Line 52 of the first file has been changed into line 51 of the second file.</dd> 
<dt><b>5,7c8,10</b></dt> 
<dd>Lines 5 to 7 of the first file have been changed into lines 8 to 10 of the second line. In addition to those summaries, the lines of the first file are shown preceeded by '&lt;' and the lines of the second file are shown preceeded by '&gt;&quot;.</dd>
</dl> <h2>OPTIONS</h2>
<p>Here is the list of actions that can be requested to sgmldiff:</p>
<dl> 
<dt><b> [ -a | --attributes ] </b></dt> 
<dd>Include the attribute values in the difference tests. Don't set this value if the attributes are likely to be translated. Set this value if the attributes value shouldn't change between both files. Default is to don't include the attributes in the difference tests.</dd> 
<dt><b> [ -c [ attributes | nesting | textpos ] | --context [ attributes | nesting | textpos ] ] </b></dt> 
<dd>Add more context to the difference. Since every test between the tags is removed before testing the differences, <b>sgmldiff</b> is likely to resynchronize itself at the wrong place, by thinking the location in both files correspond, while it's not true. By adding more context to the compared area, such risk is disminished. <p>The allowed values for the <b>--context</b> option are:</p> </dd>
</dl> <dl> 
<dt><b>attributes</b></dt> 
<dd>Take into account the attribute <b>names</b>. The attribute <b>values</b> are controlled by the <b>attributes</b> option.</dd> 
<dt><b>nesting</b></dt> 
<dd>Take into account the nesting level of all the compared tags.</dd> 
<dt><b>textpos</b></dt> 
<dd>Take into account the position in the text.</dd>
</dl> <dl> 
<dt><b> [ -s | --statistics ] </b></dt> 
<dd>Print some SGML information at the end.</dd> 
<dt><b> [ -h | --help ] </b></dt> 
<dd>Print a short help message and exit</dd> 
<dt><b> [ -v | --version ] </b></dt> 
<dd>Print the version identifier and exit</dd>
</dl>  <h2>AUTHORS</h2>
<dl> 
<dt><b> Frederik Fouvry </b></dt> 
<dd>Developer of <b>sgmldiff</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b> <a href="/docs/linux/man/1-jw/">jw</a>(1) </b></dt> 
<dd>conversion from a SGML file to other file formats</dd> 
<dt><b> <a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1) </b></dt> 
<dd>a base component of <b>OpenJade</b> DSSSL engine</dd> 
<dt><b> http://sources.redhat.com/docbook-tools/ &lt;URL:http://sources.redhat.com/docbook-tools/&gt; </b></dt> 
<dd>the home page of the DocBook tools, a compendium of all tools necessary to process DocBook files, including the DocBook-utils</dd>
</dl>
