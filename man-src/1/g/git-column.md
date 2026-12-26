---

title: "git-column(1)"
name: "git-column"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-column/"
description: "git-column – Display data in columns"
---

<p>git-column – Display data in columns</p> <h2>SYNOPSIS</h2>
<pre><code>git column [--command=&lt;name&gt;] [--[raw-]mode=&lt;mode&gt;] [--width=&lt;width&gt;]
             [--indent=&lt;string&gt;] [--nl=&lt;string&gt;] [--padding=&lt;n&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command formats the lines of its standard input into a table with multiple columns. Each input line occupies one cell of the table. It is used internally by other git commands to format output into columns.</p> <h2>OPTIONS</h2>
<p>--command=&lt;name&gt;</p>
<p>Look up layout mode using configuration variable column.&lt;name&gt; and column.ui.</p>
<p>--mode=&lt;mode&gt;</p>
<p>Specify layout mode. See configuration variable column.ui for option syntax in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>--raw-mode=&lt;n&gt;</p>
<p>Same as --mode but take mode encoded as a number. This is mainly used by other commands that have already parsed layout mode.</p>
<p>--width=&lt;width&gt;</p>
<p>Specify the terminal width. By default <i>git column</i> will detect the terminal width, or fall back to 80 if it is unable to do so.</p>
<p>--indent=&lt;string&gt;</p>
<p>String to be printed at the beginning of each line.</p>
<p>--nl=&lt;string&gt;</p>
<p>String to be printed at the end of each line, including newline character.</p>
<p>--padding=&lt;N&gt;</p>
<p>The number of spaces between columns. One space by default.</p> <h2>EXAMPLES</h2>
<p>Format data by columns:</p>
 <pre>$ seq 1 24 | git column --mode=column --padding=5
1      4      7      10     13     16     19     22
2      5      8      11     14     17     20     23
3      6      9      12     15     18     21     24</pre> 
<p>Format data by rows:</p>
 <pre>$ seq 1 21 | git column --mode=row --padding=5
1      2      3      4      5      6      7
8      9      10     11     12     13     14
15     16     17     18     19     20     21</pre> 
<p>List some tags in a table with unequal column widths:</p>
 <pre>$ git tag --list 'v2.4.*' --column=row,dense
v2.4.0  v2.4.0-rc0  v2.4.0-rc1  v2.4.0-rc2  v2.4.0-rc3
v2.4.1  v2.4.10     v2.4.11     v2.4.12     v2.4.2
v2.4.3  v2.4.4      v2.4.5      v2.4.6      v2.4.7
v2.4.8  v2.4.9</pre>  <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>column.ui</p>
<p>Specify whether supported commands should output in columns. This variable consists of a list of tokens separated by spaces or commas:</p><p>These options control when the feature should be enabled (defaults to <i>never</i>):</p>
<p><b>always</b></p>
<p>always show in columns</p>
<p><b>never</b></p>
<p>never show in columns</p>
<p><b>auto</b></p>
<p>show in columns if the output is to the terminal</p>
<p>These options control layout (defaults to <i>column</i>). Setting any of these implies <i>always</i> if none of <i>always</i>, <i>never</i>, or <i>auto</i> are specified.</p>
<p><b>column</b></p>
<p>fill columns before rows</p>
<p><b>row</b></p>
<p>fill rows before columns</p>
<p><b>plain</b></p>
<p>show in one column</p>
<p>Finally, these options can be combined with a layout option (defaults to <i>nodense</i>):</p>
<p><b>dense</b></p>
<p>make unequal size columns to utilize more space</p>
<p><b>nodense</b></p>
<p>make equal size columns</p> <p>column.branch</p>
<p>Specify whether to output branch listing in <b>git</b> <b>branch</b> in columns. See <b>column.ui</b> for details.</p>
<p>column.clean</p>
<p>Specify the layout when listing items in <b>git</b> <b>clean</b> <b>-i</b>, which always shows files and directories in columns. See <b>column.ui</b> for details.</p>
<p>column.status</p>
<p>Specify whether to output untracked files in <b>git</b> <b>status</b> in columns. See <b>column.ui</b> for details.</p>
<p>column.tag</p>
<p>Specify whether to output tag listings in <b>git</b> <b>tag</b> in columns. See <b>column.ui</b> for details.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
