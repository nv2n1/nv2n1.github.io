---

title: "djvmcvt(1)"
name: "djvmcvt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvmcvt/"
description: "djvmcvt – Convert multi-page DjVu documents."
---

<p>djvmcvt – Convert multi-page DjVu documents.</p>
  <h2>   Creating a bundled document:</h2>
<p><b>djvmcvt -b[undled] </b><i>docin.djvu</i><b> </b><i>docout.djvu</i></p> <h2>   Creating an indirect document:</h2>
<p><b>djvmcvt -i[ndirect] </b><i>docin.djvu</i><b> </b><i>dir</i><b> </b><i>index.djvu</i></p>
 <h2>DESCRIPTION</h2>
<p>This program converts any multi-page DjVu document to either the bundled or indirect multi-page format. The input file <i>docin.djvu</i> must be either the file name of a bundled document or the index file of an indirect document.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b[undled]</b></dt> 
<dd>Create a bundled multi-page DjVu document named <i>docout.djvu</i>.</dd> 
<dt><b>-i[ndirect]</b></dt> 
<dd>Create an indirect multi-page DjVu document. All the files composing the indirect document will be stored into directory <i>dir</i>. The index file will be named <i>index.djvu</i>.  </dd>
</dl> <h2>CREDITS</h2>
<p>This program was initially written by Andrei Erofeev &lt;andrew_erofeev@yahoo.com&gt; and was improved by Bill Riemers &lt;docbill@sourceforge.net&gt; and many others.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvmcvt/">djvmcvt</a></b>(1)</p>
