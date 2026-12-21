---

title: "vimtutor(1)"
name: "vimtutor"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vimtutor/"
description: "vimtutor – the Vim tutor"
---

<p>vimtutor – the Vim tutor</p> <h2>SYNOPSIS</h2>
<pre><code>vimtutor [-l | --language ISO639] [-c | --chapter NUMBER] [-g |
    --gui] [ISO639]
  
  vimtutor [-h | --help]
  
  vimtutor [--list]</code></pre><h2>DESCRIPTION</h2>
<p><b>Vimtutor</b> starts the <b>Vim</b> tutor.</p>
<p>The <b>Vimtutor</b> is useful for people that want to learn their first <b>Vim</b> commands. The optional [ISO639] argument is the two or three letter name of a language, like &quot;it&quot; or &quot;es&quot;.</p>
<p><b>Vimtutor</b> only opens temporary copies of the original tutor files, there is no danger of overwriting the lessons.</p>
<p><b>Vim</b> is always started in <b>Vi</b> nocompatible mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--language <i>ISO639</i></b></dt> 
<dd>Set the two or three letter language code. E.g. 'it', 'es', 'bar'. Defaults to language of locale if available, else to English.</dd> 
<dt><b>-c</b>, <b>--chapter <i>NUMBER</i></b></dt> 
<dd>Set the chapter number. Defaults to chapter one.</dd> 
<dt><b>-g</b>, <b>--gui</b></dt> 
<dd>Start <b>vimtutor</b> in the GUI version of vim if available, otherwise fallback to console vim.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>--list</b></dt> 
<dd>Display chapters and languages.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To start <b>vimtutor</b> in German on chapter one:</p>
 <pre>vimtutor de</pre> <pre></pre>
<p>In English on chapter two:</p>
 <pre>vimtutor -c2</pre> <pre></pre>
<p>Longform command for Bavarian in the GUI on chapter one:</p>
 <pre>vimtutor --language bar --chapter 1 --gui</pre> <pre></pre> <h2>FILES</h2>
<dl> 
<dt>/usr/share/vim/vim92/tutor/tutor1[.language]</dt> 
<dd>The <b>Vimtutor</b> chapter one text file(s).</dd> 
<dt>/usr/share/vim/vim92/tutor/tutor2[.language]</dt> 
<dd>The <b>Vimtutor</b> chapter two text file(s).</dd> 
<dt>/usr/share/vim/vim92/tutor/tutor.vim</dt> 
<dd>The <b>Vim</b> script used to copy the <b>Vimtutor</b> text file.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>The Vi Tutorial</b> was originally written for Vi by Michael C. Pierce and Robert K. Ware, Colorado School of Mines using ideas supplied by Charles Smith, Colorado State University. <b>E-mail: bware@mines.colorado.edu (now invalid).</b></p>
<p>Modified for <b>Vim</b> by Bram Moolenaar.</p>
<p>Translation contributors are listed in the tutor files.</p> <h2>SEE ALSO</h2>
<p>vim(1)</p>
