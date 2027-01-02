---
title: "gbplot(1)"
name: "gbplot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbplot/"
description: "gbplot – gnuplot command line interface"
---

<p>gbplot – gnuplot command line interface</p> <h2>SYNOPSIS</h2>
<pre><code>gbplot [options] [command] [specstring] &lt; datafile</code></pre><h2>DESCRIPTION</h2>
<p>This command produce simple plots from the command line using the 'gnuplot' program. 'comand' is one of the gnuplot commands: 'plot' or 'splot' while 'specstring' is a list of gnuplot specifications. In order to escape shell interpretation place 'specstring' between double quotes. It is possible to specify the type of terminal and output file name as command line options. It is also possible to start an interactive session, useful to adjust plot parameters by hand. The program can be used in a shell pipe, as in</p>
<p>cat datafile | gbplot [options] [command] [specstring]</p> <h2>OPTIONS</h2>
<p><b>-h</b> print this help</p>
<p><b>-i</b> start interactive session after the plot</p>
<p><b>-T</b> set a different terminal</p>
<p><b>-o</b> set an ouptut file</p>
<p><b>-t</b> assign a title to the plot</p>
<p><b>-p</b> prepend expression to plot command</p>
<p><b>-l</b> set log; possible values x,y and xy</p>
<p><b>-C</b> command to be run before the plot</p>
<p><b>-v</b> verbose output: print commands to standard error</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>same as '-h'</dd>
</dl>
<p><b>--version</b> print the program version</p> <h2>EXAMPLES</h2>
<p>Two plots: one using line and one using points.</p>
<dl> 
 
<dd>echo &quot;1\n2\n3&quot; | gbplot plot &quot;u 0:1 w l title 'line', '' u 0:1 w p title 'point'&quot;</dd>
</dl>
<p>Save the plot in PDF format in a file named 'test.pdf'</p>
<dl> 
 
<dd>echo &quot;1\n2\n3&quot; | gbplot -T pdf -o test.pdf plot &quot;u 0:1 w l title 'line'&quot;</dd>
</dl>
<p>Set log on the y axis</p>
<dl> 
 
<dd>echo &quot;1\n2\n3&quot; | gbplot -l y plot &quot;u 0:1 w l title 'line', '' u 0:1 w p title 'point'&quot;</dd>
</dl>
<p>Set log on the x axis and a grid</p>
<dl> 
 
<dd>echo &quot;1\n2\n3&quot; | gbplot -l x -C &quot;set grid&quot; plot &quot;u 0:1 w l title 'line', '' u 0:1 w p title 'point'&quot;</dd>
</dl>
<p>Set a grid and the position of the legend</p>
<dl> 
 
<dd>echo &quot;1\n2\n3&quot; | gbplot -C &quot;set grid&quot; -C &quot;set key bottom right&quot; plot &quot;u 0:1 w l title 'line', '' u 0:1 w p title 'point'&quot;</dd>
</dl>
<p>Compute the value of the gamma function on a set of points; gawk is used to filer the relevant numbers</p>
<dl> 
 
<dd>echo &quot;1\n2\n3&quot; | gbplot -C &quot;set table&quot; plot 'u (gamma($1))' | gawk '/ i/{print $2}'</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt; <br/> Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2014 Giulio Bottazzi</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
