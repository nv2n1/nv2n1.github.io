---

title: "srcredact(1)"
name: "srcredact"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srcredact/"
description: "srcredact – a program for redaction of text files"
---

<p>srcredact – a program for redaction of text files</p> <h2>SYNOPSIS</h2>
<p>srcredact [OPTIONS] -e audience [full_file]</p><p>srcredact [OPTIONS] -u audience full_file [redacted_file]</p><p>srcredact -l [full_file]</p><p>srcredact -h|-v</p><h2>DESCRIPTION</h2>
<p><b>srcredact</b> is the program to extract ``redacted versions'' of the master file (option <b>-e</b>) or to incorporate the changes in the redacted versions into the master file (``unredact'', option <b>-u</b>).</p>
<p>The master file consists of <i>chunks</i> intended for different audiences. Each audience has a <i>name</i>, e.g. &quot;classified&quot;, &quot;unclssified&quot;, &quot;expert&quot; etc. Chunks are started and stopped by <i>guard lines</i>. Each guard line has the format (for the default TeX syntax)</p>

<pre>  %&lt;*name1|name2|...&gt;
</pre>
<p>or</p>

<pre>  %&lt;/name1|name2|...&gt;
</pre>
<p>In the first cases the text following the guard is <i>included</i> for the audiences &quot;name1&quot;, &quot;name2&quot;, .... In the second case it is <i>excluded</i> for these audiences.</p>
<p>THere is a special audience &quot;ALL&quot;: a wild card for all audiences. Thus the idiom</p>

<pre>  %&lt;/ALL&gt;
  %&lt;*classified&gt;
</pre>
<p>means that the chunk is excluded for all audiences but &quot;classified&quot;</p>
<p>Exactly one of the options <b>-e</b> (extract) or <b>-u</b> (unextract) must be present. In the extract mode the non-option argument is the name of the full file. If it is absent, or is &quot;-&quot;, standard input is used. In the unextract mode the first non-option argument</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>list of comment patterns</i></dt> 
<dd>Use the given pattern for comment lines to search for guards instead of the default &quot;TeX&quot; pattern. The recognized patterns are:</dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd> <pre>  /*&lt;guard&gt;*/
    </pre> </dd> 
<dt><b>cpp</b></dt> 
<dd> <pre>  //&lt;guard&gt;
    </pre> </dd> 
<dt><b>fortran</b></dt> 
<dd> <pre>  C&lt;guard&gt;
    </pre> </dd> 
<dt><b>shell</b></dt> 
<dd> <pre>  #&lt;guard&gt;
    </pre> </dd> 
<dt><b>TeX</b></dt> 
<dd> <pre>  %&lt;guard&gt;
    </pre> </dd>
</dl> <p>The pattern names should be separated by commas, and the list may be enclosed in quotes to prevent shell expansion, e.g</p>

<pre>  -c &quot;TeX, c, shell&quot;
</pre> <dl> 
<dt><b>-d</b></dt> 
<dd>Debug mode on.</dd> 
<dt><b>-e</b> <i>audience</i></dt> 
<dd>Extract the contents for the current audience into the file <i>file</i>. The cuurent audience is guessed from the <i>file</i> name, if the latter has the structure <i>base</i>-<i>audience</i>.<i>extension</i>, e.g. &quot;report-unclassified.tex&quot;. The key <b>-a</b> overrides this guess and should be used if the file name does not follow this pattern. The file name &quot;-&quot; means the standard output.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help information and exit.</dd> 
<dt><b>-l</b></dt> 
<dd>List all audiences set in the file (one per line) and exit.</dd> 
<dt><b>-u</b> <i>audience</i></dt> 
<dd>Take a edited file intended for the <i>audience</i> (the second non-option argument) and incorporate the changes in it into the full file (the first non-option argument). If the second argument is missing, standard input is used instead. As usual, &quot;-&quot; also means standard input. Note that only one of the two file arguments in this case can be standard input.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-w</b> <i>on|off|1|0|true|false</i></dt> 
<dd>If &quot;on&quot;, 1 or &quot;true&quot; (the deafult), implicitly wrap the full document into the guards  <pre> %&lt;*ALL&gt;
 ...
 %&lt;/ALL&gt;
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The program returns 0 if successful, 1 if conflicts were found in the &quot;unextract&quot; mode and 2 in case of problems.</p> <h2>CONFLICTS IN UNEXTRACT MODE</h2>
<p>Like the standard <i><a href="/docs/linux/man/1-diff3/">diff3</a></i>(1) tool, the program may find conflicts between the full version and the edited one in the <b>-u</b> mode. Then the resulting file brackets the conflicts in the usual manner, e.g.</p>

<pre>  &lt;&lt;&lt;&lt;&lt;&lt;&lt; /tmp/BrjXo0hMOB/full
  %&lt;/nobonds&gt;
  Forty-five tons best old dry government bonds, suitable for furnace, gold
  7 per cents., 1864, preferred.
  %&lt;*nobonds&gt;
  ||||||| /tmp/BrjXo0hMOB/extracted
  Forty-five tons best old dry government bonds, suitable for furnace, gold
  7 per cents., 1864, preferred.
  =======
  &gt;&gt;&gt;&gt;&gt;&gt;&gt; /tmp/BrjXo0hMOB/new
</pre>
<p>Here &quot;full&quot; is the full document, &quot;extracted&quot; is the extracted file for the given audience, &quot;new&quot; is the edited file.</p> <h2>AUTHOR</h2>
<p>Boris Veytsman, borisv@lk.net</p>
<p>This work was commissioned by Consumer Financial Protection Bureau, United States Treasury.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2015 Boris Veytsman. Version 1.0</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA</p>
