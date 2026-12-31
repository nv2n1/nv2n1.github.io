---

title: "gsf(1)"
name: "gsf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsf/"
description: "gsf – archiving utility using the G Structured File library"
---

<p>gsf – archiving utility using the G Structured File library</p>
 <h2>SYNOPSIS</h2>
<pre><code>gsf [OPTION...] SUBCOMMAND ARCHIVE...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>gsf</b> command.</p>
<p><b>gsf</b> is a simple archive utility, somewhat similar to <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1). It operates on files following one of the structured file formats understood by the G Structured File library, for example, Microsoft Excel(TM) files.</p>
 <h2>OPTIONS</h2> <h3>Options</h3>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display gsf's version  </dd>
</dl> <h3>Subcommands</h3>
<dl> 
<dt><b>cat</b></dt> 
<dd>Output one or more files in archive</dd> 
<dt><b>dump</b></dt> 
<dd>Dump one or more files in archive as formatted hexadecimal</dd> 
<dt><b>help</b></dt> 
<dd>List subcommands</dd> 
<dt><b>list</b></dt> 
<dd>List files in archive</dd> 
<dt><b>props</b></dt> 
<dd>Archive list of property names  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To list the content structure of a Microsoft Excel(TM) file <i>arrays.xls</i>:</p>
<p>gsf list arrays.xls</p>
<p>To dump Workbook, an individual data stream in arrays.xls:</p>
<p>gsf dump arrays.xls Workbook</p>

 <h2>AUTHORS</h2>
<p><b>gsf</b>'s primary authors are Morten Welinder &lt;terra@gnome.org&gt; and Jody Goldberg &lt;jody@gnome.org&gt;.</p>
<p>The initial version of this manpage was written by J.H.M. Dassen (Ray) &lt;jdassen@debian.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnumeric/">gnumeric</a></b>(1)</p>
<p>The Gnumeric homepage ⟨URL: http://www.gnome.org/projects/gnumeric/ ⟩</p>
<p>The GNOME project page ⟨URL: http://www.gnome.org/ ⟩</p>
