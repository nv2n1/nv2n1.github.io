---

title: "latex-git-log(1)"
name: "latex-git-log"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latex-git-log/"
description: "latex-git-log – Generates the version history of a git project as LaTeX source code."
---

<p><br/>
latex-git-log - Generates the version history of a git project as LaTeX source code.</p><h2>Synopsis</h2>
<p>latex-git-log [options] [file] ...</p><p>Options:</p><pre><code>  --author          set this if you want the author included
  --width           set the width in cm of the commit message field in the LaTeX table
  --git-c-add       set an base URL to link to a commit
  --user            set a github user to derive the base URL
  --repo            set a github repository to derive the base URL
  --lang            language of the legend and all strings in the output
  --version, -v     print version of this script
  --help            brief help message
  --man             full documentation
  --range           specify a git revision range</code></pre><h2>Options</h2>
<dl> 
<dt><b>--width</b></dt> 
<dd>Set the width in cm of the commit message field in the LaTeX table. If this parameter is not set then the table is not vertically limited. That means that if you have a very long commit message then the table will probably not fit on the page and you will get a &quot;Overfull&quot; error message from TeX. <p>In this case you should specify the width of the column containing the commit messages. I normally use something like --width=14 for DIN A4 in landscape.</p> </dd> 
<dt><b>--git-c-add</b></dt> 
<dd>Set an base URL to link to a commit. This script will automatically try to use the base URL for github.</dd> 
<dt><b>--lang</b></dt> 
<dd>Set the language of the legend and all strings in the output. By default the language of your system is used but you can overwrite this with this parameter. <p>Currently this script only supports English and German. If you need a translation to another language then you can either create a .po file or I can register this project on one of those websites for online translation.</p> </dd>
</dl> <h2>Example</h2>
<p>You can use it like this:</p>

<pre>    latex-git-log --width=6 --lang=en &gt; example-output.tex
</pre> <h2>Dependencies</h2> <h3>Of this script</h3>
<p>This script requires the following Perl modules:</p>

<pre>    IPC::System::Simple
    Locale::Maketext::Simple
</pre>
<p>Everything else should already be installed.</p> <h3>To compile the output</h3>
<p>The table is using the <b>longtable</b> package and the links to a web resource for each commit use the \href macro from <b>hyperref</b>. So these two packages have to be loaded.</p>
<p>Furthermore you need to defined the macro <b>\longtableendfoot</b> which will be expanded on the bottom of every page if the table will be continued on the next page. You can define it to a localized message to inform the reader that this table is not complete and will be continued.</p> <h2>Description</h2>
<p><b>This program</b> will output the entire version history as table written in LaTeX if it is executed within a git repository. When <i>file</i> argument(s) are given, only the history that changed these file(s) will be output.</p>
<p>It is intended that you redirect the standard output of this script to a file which can then be included from your main LaTeX document.</p>
<p>Because the table can be very large you might want to put the thing on a landscape page.</p> <h2>Version</h2>
<p>1.1.0</p> <h2>Author</h2>
<p>Robin Schneider &lt;ypid@riseup.net&gt;</p> <h2>Development</h2>
<p>CTAN: https://ctan.org/pkg/latex-git-log</p>
<p>Source code repository: https://github.com/ypid/typesetting/tree/master/scripts/latex-git-log</p>
<p>Please report bugs and feature requests at https://github.com/ypid/typesetting/issues</p> <h2>Bugs and limitations</h2>
<dl> 
<dt>•</dt> 
<dd>The translation features does not seem to work. So this script is unable to output German. English works.</dd>
</dl> <h2>License and Copyright</h2>
<p>Copyright (C) 2012-2013,2017,2019-2020,2024 Robin Schneider &lt;ypid@riseup.net&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
