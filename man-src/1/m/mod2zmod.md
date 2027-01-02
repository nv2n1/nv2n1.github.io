---
title: "mod2zmod(1)"
name: "mod2zmod"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mod2zmod/"
description: "mod2imp, mod2osis, mod2vpl, mod2zmod – export SWORD modules"
---

<p>mod2imp, mod2osis, mod2vpl, mod2zmod – export SWORD modules</p> <h2>SYNOPSIS</h2>
<p>mod2imp [modulename]</p><p>mod2osis [modulename]</p><p>mod2vpl [modulename] [0 |1]</p><p>mod2zmod [modulename] [PATH] [blocktype [compressiontype [cipherkey]]]</p><h2>DESCRIPTION</h2>
<p>These utilities export SWORD modules into various formats. <b>mod2imp</b> exports a module into SWORD imp (import) format. <b>mod2osis</b> exports a module into OSIS format. <b>mod2vpl</b> exports into verse per line format. <b>mod2zmod</b> produces compressed SWORD modules.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[modulename]</b></dt> 
<dd>Specify the modulename to export.</dd> 
<dt><b>[0 | 1]</b></dt> 
<dd>Only applies to <b>mod2vpl</b>. 1 - prepends verse reference to each line, 0 - doesn't.</dd> 
<dt><b>[PATH]</b></dt> 
<dd>Only applies to <b>mod2zmod</b>. Path where to create compressed module.</dd> 
<dt><b>[blocktype [compressiontype [cipherkey]]]</b></dt> 
<dd>Only applies to <b>mod2zmod</b>. Valid blocktypes are (default 4):</dd>
</dl> <dl> 
<dt>2 - verses</dt> 
 
<dt>3 - chapters</dt> 
 
<dt>4 -books</dt> 

</dl> <p>Compression types are (default 1):</p><dl> 
<dt>1 - LZSS</dt> 
 
<dt>2 - Zip</dt> 

</dl>  <h2>Authors</h2>
<p>This manual page was written by Dmitrijs Ledkovs &lt;dmitrij.ledkov@gmail.com&gt; for Debian project but may be used by others.</p>
