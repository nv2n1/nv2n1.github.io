---

title: "dicar(1)"
name: "dicar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dicar/"
description: "dicar – Archive Binary Dictionary"
---

<p>dicar – Archive Binary Dictionary</p> <h2>SYNOPSYS</h2>
<p><b>dicar</b> <b>-t</b> <i>bindic1</i> <br/> <b>dicar</b> <b>-x</b> <i>bindic1</i> [ <b>bindic2</b> ] <br/> <b>dicar</b> <b>-r</b> <i>bindic1</i> <i>bindic2</i> <br/> <b>dicar</b> <b>-d</b> <i>bindic1</i> <i>bindic2</i></p> <h2>DESCRIPTION</h2>
<p><i>dicar</i> archives binary dictionary <i>bindic1.</i> The hyphen of each option may be omitted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Displays the dictionaries contained in binary dictionary file <i>bindic1.</i> Each displayed name of the dictionaries consists of the text file name followed by extension '.d'. This text file name is that before the dictionary file is converted into the binary file.</dd> 
<dt><b>-x</b></dt> 
<dd>Fetches dictionary <i>bindic2</i> from <i>bindic1.</i> <i>Bindic2</i> consists of the text file name followed by extension '.d'. This text file name is that before the dictionary file is converted into the binary file. The fetched file <i>bindic2</i> becomes a dictionary file in binary format. If <i>bindic2</i> is omitted, all dictionaries within <i>bindic1</i> will be fetched.</dd> 
<dt><b>-r</b></dt> 
<dd>Adds to <i>bindic1,</i> all dictionaries that are contained in the dictionary file specified in <i>bindic2.</i> Any dictionary in <i>bindic1</i> that is contained in <i>bindic1 is overwritten.</i></dd> 
<dt><b>-d</b></dt> 
<dd>Deletes <i>bindic2</i> from <i>bindic1.</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>
% ls</b>
<b>
chimei.d shima.d</b>
<b>
% dicar -t shima.d</b>
<b>
(Text dictionary file name = Directory size + Word size, packed)</b>
<b>
% dicar r shima.d shima.mwd.d (Replaces shima.mwd.d.)</b>
<b>
% dicar r shima.d chimedi.d (Adds chimedi.d to shima.d.)</b>
<b>
% dicar -t shma.d</b>
<b>
(Text dictionary file name = Directory size + Word size, packed)</b>
</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dpbindic/">dpbindic</a>(1), <a href="/docs/linux/man/1-mkbindic/">mkbindic</a>(1)</p>
