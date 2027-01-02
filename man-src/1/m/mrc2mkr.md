---
title: "mrc2mkr(1)"
name: "mrc2mkr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrc2mkr/"
description: "mrc2mkr"
---

<h3></h3>
<p>Converts raw MARC (ISO 2709) format files into MARCMaker format.</p> <h2>SYNOPSIS</h2>
<pre><code>mrc2mkr [options] file(s)</code></pre><dl> 
<dt>options</dt> 

</dl><dl> 
<dt>--help</dt> 
<dd>Print a summary of commands</dd> 
<dt>--[no]stats</dt> 
<dd>Print a record count by file at the end. (Default: on)</dd>
</dl><h3>TODO</h3><p>Separate warnings printing from record printing.</p><p>Print records to file rather than screen?</p><p>Update once as_marcmaker() method is available for full record encoding.</p><h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that this code is not a product of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Bryan Baldus eija [at] inwave [dot] com</p>
<p>Based on marclint.</p>
<p>Copyright (c) 2005</p>
