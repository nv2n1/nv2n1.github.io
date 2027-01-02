---
title: "floppyd_installtest(1)"
name: "floppyd_installtest"
section: "1"
letter: "f"
url: "/docs/linux/man/1-floppyd_installtest/"
description: "floppyd_installtest – tests whether floppyd is installed and running"
---

<p>floppyd_installtest - tests whether floppyd is installed and running</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>Floppyd_installtest is used to check for the presence of a running floppyd daemon. This is useful, if you have a small front-end script to mtools, which decides whether to use floppyd or not.</p>
<p>floppyd_installtest [-f] Connect-String</p>
<p>If the -f option is specified, floppyd_installtest does a full X-Cookie authentication and complains if this does not work.</p>
<p>The connect-String has the format described in the floppyd-section: <i>hostname</i>:<i>displaynumber</i>[/<i>baseport</i>]</p> <h2>See Also</h2>
<p>Mtools' texinfo doc</p> <h2>Viewing the texi doc</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation. However, this process is only approximative, and some items, such as crossreferences, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, not all information has been translated into the manpage version. Thus I strongly advise you to use the original texinfo doc. See the end of this manpage for instructions how to view the texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips mtools.dvi</pre> </dd>
</dl>

<dl> 
<dt>*   </dt> 
<dd>To generate a html copy, run:  <pre>
    ./configure; make html</pre> </dd>
</dl>
<p>A premade html can be found at `http://www.gnu.org/software/mtools/manual/mtools.html'</p>
<dl> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre> </dd>
</dl>

<p>The texinfo doc looks most pretty when printed or as html. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p>
