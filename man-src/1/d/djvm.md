---

title: "djvm(1)"
name: "djvm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvm/"
description: "djvm – Manipulate bundled multi-page DjVu documents."
---

<p>djvm – Manipulate bundled multi-page DjVu documents.</p>
  <h2>   Creating a bundled document:</h2>
<p><b>djvm -c[reate] </b><i>doc.djvu</i><b> </b><i>page1.djvu</i><b> ... </b><i>pageN.djvu</i></p> <h2>   Inserting:</h2>
<p><b>djvm -i[nsert] </b><i>doc.djvu</i><b> </b><i>page.djvu</i><b> [</b><i>pagenum</i><b>]</b></p> <h2>   Removing:</h2>
<p><b>djvm -d[elete] </b><i>doc.djvu</i><b> </b><i>pagenum</i></p> <h2>   Listing:</h2>
<p><b>djvm -l[ist] </b><i>doc.djvu</i></p>
 <h2>DESCRIPTION</h2>
<p>This program creates or modifies a bundled multi-page DjVu document. Multi-page bundled documents can be used directly or converted to indirect document using command <b>djvmcvt</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c[reate]</b></dt> 
<dd>Create a bundled DjVu document named <i>doc.djvu</i> by collecting files <i>page1.djvu</i> to <i>pageN.djvu</i>.</dd> 
<dt><b>-i[nsert]</b></dt> 
<dd>Modify the bundled DjVu document named <i>doc.djvu</i> by inserting file <i>page.djvu</i> as page <i>pagenum</i>. Omitting argument <i>pagenum</i> means that the page should be appended at the end of the document. File <i>page.djvu</i> also can be a multi-page DjVu document. All pages will be inserted at the specified location.</dd> 
<dt><b>-d[elete]</b></dt> 
<dd>Remove page <i>pagenum</i> from the bundled multi-page DjVu document <i>doc.djvu</i>.</dd> 
<dt><b>-l[ist]</b></dt> 
<dd>List all component files in the multi-page DjVu document <i>doc.djvu</i>.  </dd>
</dl> <h2>CREDITS</h2>
<p>This program was initially written by Andrei Erofeev &lt;andrew_erofeev@yahoo.com&gt; and was improved by Bill Riemers &lt;docbill@sourceforge.net&gt; and many others.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvmcvt/">djvmcvt</a></b>(1)</p>
