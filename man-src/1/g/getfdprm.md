---
title: "getfdprm(1)"
name: "getfdprm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getfdprm/"
description: "getfdprm – print the current format information"
---

<p>getfdprm - print the current format information</p>

 <h2>Note</h2>
<p>This manpage has been automatically generated from fdutils's texinfo documentation. However, this process is only approximative, and some items, such as cross-references, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, only the items specific to each command have been translated, and the general information about fdutils has been dropped in the manpage version. Thus I strongly advise you to use the original texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips fdutils.dvi</pre>  </dd> 
<dt>*   </dt> 
<dd>To generate a HTML copy, run:  <pre>
    ./configure; make html</pre> <p>A pre-made HTML can be found at: `http://www.tux.org/pub/knaff/fdutils'</p> </dd> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre>  </dd>
</dl>
<p>The texinfo doc looks most pretty when printed or as HTML. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p> <h2>Description</h2>
<pre>getfdprm [<i>drive</i>]</pre>
<p>getfdprm prints the current geometry information for <i>drive</i> . This information can be set using setfdprm</p> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
