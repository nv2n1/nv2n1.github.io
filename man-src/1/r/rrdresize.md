---

title: "rrdresize(1)"
name: "rrdresize"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdresize/"
description: "rrdresize – alters the size of an RRA and creates a new .rrd file"
---

<p>rrdresize – alters the size of an RRA and creates a new .rrd file</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool resize filename rra-num GROW|SHRINK rows</code></pre><h2>DESCRIPTION</h2>
<p>The <b>resize</b> function is used to modify the number of rows in an <b>RRA</b>.</p>
<dl> 
<dt><i>filename</i></dt> 
<dd>the name of the <b>RRD</b> you want to alter.</dd> 
<dt><i>rra-num</i></dt> 
<dd>the <b>RRA</b> you want to alter. You can find the number using <b>rrdtool info</b>.</dd> 
<dt><b>GROW</b></dt> 
<dd>used if you want to add extra rows to an RRA. The extra rows will be inserted as the rows that are oldest.</dd> 
<dt><b>SHRINK</b></dt> 
<dd>used if you want to remove rows from an RRA. The rows that will be removed are the oldest rows.</dd> 
<dt><i>rows</i></dt> 
<dd>the number of rows you want to add or remove.</dd>
</dl> <h2>NOTES</h2>
<p>The new .rrd file, with the modified RRAs, is written to the file <b>resize.rrd</b> in the current directory. <b>The original .rrd file is not</b> <b>modified</b>.</p>
<p>It is possible to abuse this tool and get strange results by first removing some rows and then reinserting the same amount (effectively clearing them to be Unknown). You may thus end up with unknown data in one RRA while at the same timestamp this data is available in another RRA.</p> <h2>AUTHOR</h2>
<p>Alex van den Bogaerdt &lt;alex@vandenbogaerdt.nl&gt;</p>
