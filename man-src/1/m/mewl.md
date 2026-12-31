---

title: "mewl(1)"
name: "mewl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mewl/"
description: "mewl – Message scanner for Mew 4 or later"
---

<p>mewl – Message scanner for Mew 4 or later</p> <h2>SYNOPSIS</h2>
<pre><code>mewl [options] [folder [range]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mewl</b> utility extracts necessary fields from messages stored in folders. This command is necessary for Mew to implement the asynchronous feature.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Print all necessary fields when picking.</dd> 
<dt><b>-b</b><i> dir</i></dt> 
<dd>Set the Mail home to <i>dir</i>.</dd> 
<dt><b>-c</b><i> bodylen</i></dt> 
<dd>Set the max body length to be extracted to <i>bodylen</i>.</dd> 
<dt><b>-d</b><i> field</i></dt> 
<dd>Set the field to be extracted to <i>field</i>.</dd> 
<dt><b>-e</b><i> command</i></dt> 
<dd>Specify an external <i>command</i> to fetch mailbox.</dd> 
<dt><b>-m</b><i> options</i></dt> 
<dd>Specify <i>options</i> for <i>command</i>.</dd> 
<dt><b>-f</b><i> fields</i></dt> 
<dd>Specify <i>fields</i> to display.</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help message.</dd> 
<dt><b>-i</b><i> file</i></dt> 
<dd>Set the input stream to <i>file</i>.</dd> 
<dt><b>-l</b><i> length</i></dt> 
<dd>Set the max field length to be extracted to <i>length</i>. The default value is 3. 0 means no limit.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't use fstat().</dd> 
<dt><b>-p</b><i> pattern</i></dt> 
<dd>Specify the pick <i>pattern</i>.</dd> 
<dt><b>-s</b><i> src</i></dt> 
<dd>Set message source to <i>src</i> : '+folder range'.</dd> 
<dt><b>-w</b></dt> 
<dd>Wait for stdio input to synchronize.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-x</b><i> suffix</i></dt> 
<dd>Use this <i>suffix</i>. <p>Definitions of the symbols above are as follows:</p> </dd> 
<dt><i>range</i></dt> 
<dd>N | [start]-[end] | last:N</dd> 
<dt><i>pattern</i></dt> 
<dd>´key=val' | 'key!=val' | '!&lt;pattern&gt;' | '(&lt;pattern&gt;)' | '&lt;pattern&gt;&amp;&lt;pattern&gt;' | '&lt;pattern&gt;|&lt;pattern&gt;'  </dd>
</dl> <h2>BUGS</h2>
<p>If a field is long, only the beginning three lines are extracted by default.</p>
