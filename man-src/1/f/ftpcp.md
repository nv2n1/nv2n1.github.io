---
title: "ftpcp(1)"
name: "ftpcp"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftpcp/"
description: "ftpcp – copy files from a FTP server to the local machine"
---

<p>ftpcp – copy files from a FTP server to the local machine</p> <h2>SYNOPSIS</h2>
<p>ftpcp ftp://host[:port]/directory local-dir</p><p>or</p><p>ftpcp host[:post] /directory local-dir</p><h2>DESCRIPTION</h2>
<p><b>ftpcp</b> is a frontend to the <b>ftpcopy</b> program. Calling</p>
<p> <br/> ftpcp arguments ...</p>
<p>has exactly the same results as calling</p>
<p> <br/> ftpcopy -n arguments ...</p>
<p>or, in other words: <b>ftpcp</b> calls <b>ftpcopy</b> <i>-n</i>, so that files already in the local directory are not deleted.</p> <h2>AUTHOR</h2>
<p>Uwe Ohse, uwe@ohse.de</p> <h2>SEE ALSO</h2>
<p><b>ftpls(1)</b>, <b>ftpcopy(1)</b>. </p>
<p>The homepage may be more up-to-date, see <br/> http://www.ohse.de/uwe/ftpcopy.html.</p>
