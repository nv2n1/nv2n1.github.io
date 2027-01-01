---
title: "plbop(3)"
name: "plbop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plbop/"
description: "plbop – Begin a new page"
---

<p><b>plbop</b> - Begin a new page</p> <h2>SYNOPSIS</h2>
<pre><code>plbop()</code></pre><h2>DESCRIPTION</h2>
<p>Begins a new page. For a file driver, the output file is opened if necessary. Advancing the page via <b>pleop</b>(3plplot) and <b>plbop</b>(3plplot) is useful when a page break is desired at a particular point when plotting to subpages. Another use for <b>pleop</b>(3plplot) and <b>plbop</b>(3plplot) is when plotting pages to different files, since you can manually set the file name by calling <b>plsfnam</b>(3plplot) after the call to <b>pleop</b>(3plplot). (In fact some drivers may only support a single page per file, making this a necessity.) One way to handle this case automatically is to page advance via <b>pladv</b>(3plplot), but enable familying (see <b>plsfam</b>(3plplot)) with a small limit on the file size so that a new family member file will be created on each page break.</p>
<p>Redacted form: <b>plbop()</b></p>
<p>This function is used in examples 2 and 20.</p> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
