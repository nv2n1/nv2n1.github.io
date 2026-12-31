---

title: "texfind(1)"
name: "texfind"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texfind/"
description: "texfind – graphical tool to search for text in TeX input files"
---

<p>texfind – graphical tool to search for text in TeX input files</p>
 <h2>SYNOPSIS</h2>
<pre><code>texfind [ OPTION ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>texfind</b> is a graphical, interactive tool that helps you searching through TeX input files, including subdirectories, and allows you to do search/replace tasks using <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) regular expressions. It opens two windows: One displays the directory hierarchy and allows you to select different search directories. The second window is used to enter the query and display the results.</p>
 <h2>SEARCHING</h2>
<p>Enter a search string in the input box at the top, choose the file extension (<i>tex</i> by default) and hit ENTER to start the search. The results will be displayed in the rest of the window.</p>
<p>The search string is a perl regular expression (see <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1)), which gives you lots of flexibility. The search-and-replace function also uses perl regex syntax, but you can also just use simple strings. Currently there is no way to save changed files.</p>
 <h2>MENU</h2>
<p>Use the right mouse button to open a menu.</p>
<p><b>File</b> : Currently only used to exit the program</p>
<p><b>Edit</b> : Copy selections, select or unselect all</p>
<p><b>Search</b> : Open a <b>Find</b> dialog that allows further searching through the displayed results. The <b>Replace</b> option can be used to replace single or all occurrences of a string, but currently it is not possible to change the file.</p>
<p><b>View</b> : Select specific lines, and adjust word or character wrapping.</p>
 <h2>OPTIONS</h2>
<p><b>--font</b> : specify the font used for the menu. Default is courier.</p>
<p>Other options probably exist. I appreciate input by the program authors, experienced users, or Perl geeks.</p> <h2>SEE ALSO</h2>
<ul> <li><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1).</li> <li>ConTeXt wiki ⟨URL: http://www.contextgarden.net ⟩.  </li>
</ul> <h2>BUGS</h2>
<p>None known. However, the replace function isn't the most useful one.</p>
 <h2>AUTHOR</h2>
<p><b>texfind</b> was written for the ConTeXt package by Hans Hagen and Ton Otten, PRAGMA.</p>
<p>This manual page was written by Frank Küster &lt;frank@kuesterei.ch&gt; for the Debian GNU/Linux system, and modified by Sanjoy Mahajan &lt;sanjoy@mit.edu&gt;. It may be used and modified by others without contacting the authors.</p>
