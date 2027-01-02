---
title: "ircp(1)"
name: "ircp"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ircp/"
description: "ircp – send or receive files via infrared connection"
---

<p>ircp – send or receive files via infrared connection</p> <h2>SYNOPSIS</h2>
<p>ircp [-r [destination]]</p><p>ircp [file...]</p><h2>DESCRIPTION</h2>
<p>ircp is a small utility to transfer files from or to a remote Linux machine, Windows computer, or various PDAs by using an infrared (IrDA) port. It is designed for working e.g. with Quickbeam.</p>
<p>This program is designed to be an example application for the openobex library.</p> <h2>OPTIONS</h2>
<p><b>-r</b></p>
<p>Use ircp to receive files. If destination is given, the received files are stored in that directory; if not, the files are copied to your current directory. If this options is not given, the specified files are sent</p> <h2>SEE ALSO</h2>
<p>irobex_palm3(1), irxfer(1)</p> <h2>AUTHOR</h2>
<p><b>Hendrik Sattler</b> &lt;post@hendrik-sattler.de&gt;</p>
<p>initial version of manpage</p>
