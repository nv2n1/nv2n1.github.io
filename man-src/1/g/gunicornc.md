---
title: "gunicornc(1)"
name: "gunicornc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gunicornc/"
description: "gunicornc – gunicorn control client"
---

<p>gunicornc – gunicorn control client</p> <h2>DESCRIPTION</h2>
<p>usage: gunicornc [-h] [-s SOCKET] [-c COMMAND] [-j] [-v]</p>
<p>Gunicorn control interface</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b>, <b>--socket</b> SOCKET</dt> 
<dd>Control socket path (default: auto-detected based on XDG_RUNTIME_DIR or ~/.gunicorn/)</dd> 
<dt><b>-c</b>, <b>--command</b> COMMAND</dt> 
<dd>Execute single command and exit</dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Output raw JSON (for scripting)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gunicornc</dt> 
<dd># Interactive mode (default socket)</dd> 
<dt>gunicornc -s /tmp/myapp.ctl</dt> 
<dd># Interactive mode with custom socket</dd> 
<dt>gunicornc -c &quot;show workers&quot;</dt> 
<dd># Single command mode</dd> 
<dt>gunicornc -c &quot;worker add 2&quot;</dt> 
<dd># Add 2 workers</dd> 
<dt>gunicornc -c &quot;show stats&quot; -j</dt> 
<dd># Output stats as JSON</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gunicornc</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gunicornc</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gunicornc</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
