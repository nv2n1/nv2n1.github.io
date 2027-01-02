---
title: "FCGI_Finish(3)"
name: "fcgi_finish"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi_finish/"
description: "NAME FCGI_Finish – fcgi_stdio compatibility library"
---

<p>NAME
<br/> FCGI_Finish
<br/> - fcgi_stdio compatibility library</p><p>SYNOPSIS <br/> #include &quot;fcgi_stdio.h&quot;</p>
<p> <br/> void <br/> FCGI_Finish(void);</p>

<p>DESCRIPTION <br/> The FCGI_Finish function finishes the current request from the <br/> HTTP server. The current request was started by the most recent <br/> call to FCGI_Accept(3).</p>
<p> <br/> FCGI_Finish allows an application to interleave other activities <br/> with the processing of requests. In an extreme case, an <br/> application would call FCGI_Finish to complete the current <br/> request before exiting, e.g. to reclaim leaked storage.</p>
<p> <br/> In completing the current request, FCGI_Finish may detect <br/> errors, e.g. a broken pipe to a client who has disconnected <br/> early. FCGI_Finish ignores such errors. An application <br/> that wishes to handle such errors should explicitly call <br/> fclose(stderr), then fclose(stdout); an EOF return from <br/> either one indicates an error.</p>
<p> <br/> FCGI_Finish frees any storage allocated by the most recent call <br/> to FCGI_Accept. See FCGI_Accept(3) for warnings against retaining <br/> pointers to this storage.</p>

<p>SEE ALSO <br/> FCGI_Accept(3)</p>
<p>HISTORY <br/> Copyright (c) 1996 Open Market, Inc. <br/> See the file &quot;LICENSE&quot; for information on usage and redistribution <br/> of this file, and for a DISCLAIMER OF ALL WARRANTIES. <br/> $Id: FCGI_Finish.3,v 1.1.1.1 1997/09/16 15:36:25 stanleyg Exp $</p>
