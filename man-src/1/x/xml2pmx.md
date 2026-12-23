---

title: "xml2pmx(1)"
name: "xml2pmx"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2pmx/"
description: "xml2pmx – translates MusicXML files to input suitable for PMX processing"
---

<p>xml2pmx – translates MusicXML files to input suitable for PMX processing</p>
 <h2>SYNOPSIS</h2>
<p>xml2pmx [-v | --version | -h | --help]</p><p>xml2pmx input.xml output.pmx [ p | d | v | s | l ] ..</p><h2>DESCRIPTION</h2>
<p>The <b>musixtex.lua</b> script from version 0.23 supports <b>xml2pmx</b> as a pre-preprocessor for MusicXML files.</p>
 <h2>OPTIONS</h2>
<p>The meanings of the letter options are as follows:</p>
<p> <br/> p XML parser output; not recommended unless the terminal window process has enough storage</p>
<p> <br/> d information on &quot;directions&quot; (dynamical marks etc)</p>
<p> <br/> v distribution of voices over instruments and measures</p>
<p> <br/> s statistics of MusicXML tags like &lt;note&gt;, &lt;measure&gt; etc</p>
<p> <br/> l for extracting lyrics in a separate file</p>
 <h2>BUGS</h2>
<p><b>xml2pmx</b> processes input in UTF-8 encoding only. MusicXML files in UTF-16 encoding should be converted using, for example, <b>recode</b> (in Unix-like systems) or by importing into an editor like <b>notepad</b> and saving in UTF-8 encoding.</p>
 <h2>SEE ALSO</h2>
<p><b>pmx</b>(1) <b>obc</b>(1) <b><a href="/docs/linux/man/1-musixtex/">musixtex</a></b>(1) <b><a href="/docs/linux/man/1-recode/">recode</a></b>(1)</p>
 <h2>AUTHORS</h2>
<p>This man page was written by Bob Tennent &lt;rdt@cs.queensu.ca&gt;. <b>xml2pmx</b> was written by Dieter Gloetzel &lt;d.gloetzel@web.de&gt; and adapted for compilation by obc (the Oxford Oberon Compiler) by Mike Spivey &lt;mike@cs.ox.ac.uk&gt;.</p>
