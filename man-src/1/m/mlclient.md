---
title: "mlclient(1)"
name: "mlclient"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlclient/"
description: "mlclient – client for mlterm"
---

<p>mlclient – client for mlterm</p> <h2>SYNOPSIS</h2>
<pre><code>mlclient [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mlclient(x)</b> is a client for the <b>mlterm</b>(1) server (daemon). <b>mlterm</b>(1), an X terminal emulator, can be invoked as a daemon process which holds multiple sessions (shell process and other information like backlog). <b>mlclient(x)</b> can creat a new session or recall an existing session which had been disconnected from a window.</p> <h2>OPTIONS</h2>
<p><b>mlclient(x)</b> accepts most options of mlterm. Please read <b>mlterm</b>(1) for detail.</p>
<p>Following options do <b>not</b> work for <b>mlclient(x)</b>:</p>
<dl> 
<dt><b>-@</b>/<b>--screens</b>,</dt> 
 
<dt><b>-R</b>/<b>--fsrange</b>,</dt> 
 
<dt><b>-Y</b>/<b>--decsp</b>,</dt> 
 
<dt><b>-c</b>/<b>--cp932</b>,</dt> 
 
<dt><b>-i</b>/<b>--xim</b>,</dt> 
 
<dt><b>-j</b>/<b>--daemon</b>,</dt> 
 
<dt> <br/> <b>--depth</b>,</dt> 
 
<dt> <br/> <b>--maxptys</b>,</dt> 
 
<dt> <br/> <b>--keepalive</b>,</dt> 
 
<dt> <br/> <b>--metaprefix</b> and</dt> 
 
<dt> <br/> <b>--deffont</b></dt> 
 
<dt>Following option is mlclient(x) specific:</dt> 
 
<dt><b>-P</b>/<b>--ptylist</b> print pty list.</dt> 
 
<dt><b>--kill</b> kill a mlterm daemon.</dt> 
 
<dt>Following option is mlclientx specific:</dt> 
 
<dt><b>--hsep</b>=<i>value</i> open new pty in horizontally split screen.</dt> 
 
<dt><b>--vsep</b>=<i>value</i> open new pty in vertically split screen.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>mlterm</b>(1), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), <b><a href="/docs/linux/man/7-utf-8/">UTF-8</a></b>(7), and <b><a href="/docs/linux/man/7-x/">X</a></b>(7).</p> <h2>CONTACT</h2>
<p>Subscribe mlterm-dev-en ML (https://lists.sourceforge.net/lists/listinfo/mlterm-dev-en).</p>
