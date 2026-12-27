---
title: "dh_installalternatives(1)"
name: "dh_installalternatives"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installalternatives/"
description: "dh_installalternatives – install declarative alternative rules"
---

<p>dh_installalternatives – install declarative alternative rules</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installalternatives [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installalternatives</b> is a debhelper program that is responsible for parsing the declarative alternatives format and insert the relevant maintscripts snippets to interface with <b><a href="/docs/linux/man/1-update-alternatives/">update-alternatives</a></b>(1)</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.alternatives</dt> 
<dd>An example of the format:  <pre>    Name: editor
    Link: /usr/bin/editor
    Alternative: /usr/bin/vim.basic
    Dependents:
      /usr/share/man/man1/editor.1.gz editor.1.gz /usr/share/man/man1/vim.1.gz
      /usr/share/man/fr/man1/editor.1.gz editor.fr.1.gz /usr/share/man/fr/man1/vim.1.gz
      /usr/share/man/it/man1/editor.1.gz editor.it.1.gz /usr/share/man/it/man1/vim.1.gz
      /usr/share/man/pl/man1/editor.1.gz editor.pl.1.gz /usr/share/man/pl/man1/vim.1.gz
      /usr/share/man/ru/man1/editor.1.gz editor.ru.1.gz /usr/share/man/ru/man1/vim.1.gz
    Priority: 50
    </pre> <p>The fields <b>Link</b>, <b>Name</b>, <b>Alternative</b>, and <b>Priority</b> are mandatory and correspond to the <b><a href="/docs/linux/man/1-update-alternatives/">update-alternatives</a></b>(1) <b>--install</b> parameters <b>link</b>, <b>name</b>, <b>path</b>, and <b>priority</b> respectively.</p> <p>The <b>Dependents</b> field is optional and consists of one or more lines. Each non-empty line must contain exactly 3 space separated values that match (in order) the values passed to the <b>--slave</b> parameter for <b><a href="/docs/linux/man/1-update-alternatives/">update-alternatives</a></b>(1).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>postrm</i>/<i>prerm</i> scripts.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p>
