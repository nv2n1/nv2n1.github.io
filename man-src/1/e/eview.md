---

title: "eview(1)"
name: "eview"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eview/"
description: "evim – easy Vim, edit a file with Vim and setup for modeless editing"
---

<p>evim – easy Vim, edit a file with Vim and setup for modeless editing</p> <h2>SYNOPSIS</h2>
<pre><code>evim [options] [file ..]
eview</code></pre><h2>DESCRIPTION</h2>
<p><b>eVim</b> starts <b>Vim</b> and sets options to make it behave like a modeless editor. This is still Vim but used as a point-and-click editor. This feels a lot like using Notepad on MS-Windows. <b>eVim</b> will always run in the GUI, to enable the use of menus and toolbar.</p>
<p>Only to be used for people who really can't work with Vim in the normal way. Editing will be much less efficient.</p>
<p><b>eview</b> is the same, but starts in read-only mode. It works just like evim -R.</p>
<p>See <a href="/docs/linux/man/1-vim/">vim</a>(1) for details about Vim, options, etc.</p>
<p>The 'insertmode' option is set to be able to type text directly. <br/> Mappings are setup to make Copy and Paste work with the MS-Windows keys. CTRL-X cuts text, CTRL-C copies text and CTRL-V pastes text. Use CTRL-Q to obtain the original meaning of CTRL-V.</p> <h2>OPTIONS</h2>
<p>See <a href="/docs/linux/man/1-vim/">vim</a>(1).</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/vim/vim92/evim.vim</dt> 
<dd>The script loaded to initialize eVim. <br/> <i>vim??</i> is short version number, like vim91 for <b>Vim 9.1</b></dd>
</dl> <h2>AKA</h2>
<p>Also Known As &quot;Vim for gumbies&quot;. When using evim you are expected to take a handkerchief, make a knot in each corner and wear it on your head.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-vim/">vim</a>(1)</p> <h2>AUTHOR</h2>
<p>Most of <b>Vim</b> was made by Bram Moolenaar, with a lot of help from others. See the Help/Credits menu.</p>
