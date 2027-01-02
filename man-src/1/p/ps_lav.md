---
title: "ps_lav(1)"
name: "ps_lav"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps_lav/"
description: "ps_lav [-B] [-Z db_size] – plot an \"lav\" file in postscript."
---

<p>ps_lav [-B] [-Z db_size] – plot an &quot;lav&quot; file in postscript.</p> <h2>DESCRIPTION</h2>
<p>ps_lav is a simple program to take &quot;lav&quot; format output from &quot;lalign35&quot; and produce postscript alignment plots (which look like &quot;dot-plots&quot;). It was designed to work with the output of the lalign35 program, but should work with other lav output as well.</p>
<dl> 
<dt>-B</dt> 
<dd>color alignment lines using the &quot;bit&quot; score.</dd> 
<dt>-Z db_size</dt> 
<dd>set the effective database size for an E()-value calculate to db_size, and color alignment lines using E()-values. Requires bit scores in the lav ouput.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bill Pearson <br/> wrp@virginia.EDU</p>
