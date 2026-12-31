---

title: "itstool(1)"
name: "itstool"
section: "1"
letter: "i"
url: "/docs/linux/man/1-itstool/"
description: "itstool – convert between XML and PO using ITS"
---

<p>itstool – convert between XML and PO using ITS</p>

 <h2>SYNOPSIS</h2>
<pre><code>itstool [OPTIONS] XMLFILES...
itstool -m &lt;MOFILE&gt; [OPTIONS] XMLFILES...
itstool -j &lt;XMLFILE&gt; [OPTIONS] MOFILES...</code></pre><h2>DESCRIPTION</h2>
<p><b>itstool </b> extracts messages from XML files and outputs PO template files, then merges translations from MO files to create translated XML files. It determines what to translate and how to chunk it into messages using the W3C Internationalization Tag Set (ITS).</p>
<p>To extract messages from XML files <b>XMLFILES</b> and output them to <b>OUT.pot</b>:</p>
<p><b>itstool -o OUT.pot XMLFILES</b></p>
<p>After merging with existing translations or translating strings, generate an MO file with <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a>(1)</b>, then output translated files to the directory <b>DIR</b>:</p>
<p><b>itstool -m OUT.mo -o DIR XMLFILES</b></p>
<p>You can also create a single multilingual XML output file using an input XML file and a set of MO files:</p>
<p><b>itstool -j FILE.xml -o OUT.xml MOFILES</b></p>
<p>ITS definitions are loaded from the built-in rules, rules embedded in the source XML files, files passed with the <b>-i</b> option, and ITS attributes in the source XML files. Later definitions take precedence. You can disable built-in rules by passing the <b>-n</b> option.</p>

 <h2>OPTIONS</h2> <h3>Extracting</h3>
<dl> 
<dt><b>-o </b><i>OUT.pot</i></dt> 
 
<dt><b>--out </b><i>OUT.pot</i></dt> 
<dd>output PO template to the file <b>OUT.pot</b>  </dd>
</dl> <h3>Merging</h3>
<dl> 
<dt><b>-m </b><i>MOFILE</i> <i>XMLFILES</i></dt> 
 
<dt><b>--merge </b><i>MOFILE</i> <i>XMLFILES</i></dt> 
<dd>merge from an MO file <b>MOFILE</b> and output translated XML files for source <b>XMLFILES</b>  </dd> 
<dt><b>-l </b><i>LANG</i></dt> 
 
<dt><b>--lang </b><i>LANG </i></dt> 
<dd>explicitly set the language code output to XML  </dd> 
<dt><b>-o </b><i>OUT</i></dt> 
 
<dt><b>--out </b><i>OUT </i></dt> 
<dd>output XML files in the directory <b>OUT</b>  </dd>
</dl> <h3>Joining</h3>
<dl> 
<dt><b>-j MLIFILE</b> <i>MOFILES</i></dt> 
 
<dt><b>--join </b><i>XMLFILE</i> <i>MOFILES</i></dt> 
<dd>join translations from <b>MOFILES</b> into a multilingual file based on source <b>XMLFILE</b>  </dd> 
<dt><b>-o </b><i>OUT.xml</i></dt> 
 
<dt><b>--out </b><i>OUT.xml</i></dt> 
<dd>output to the XML file <b>OUT.xml</b>  </dd>
</dl> <h3>Common</h3>
<dl> 
<dt><b>-i </b><i>ITS</i></dt> 
 
<dt><b>--its </b><i>ITS</i></dt> 
<dd>load the ITS rules in the file <b>ITS</b> (can specify multiple times)  </dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--no-builtins</b></dt> 
<dd>do not apply the built-in ITS rules that ship with itstool  </dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--strict</b></dt> 
<dd>exit with error when PO files contain broken XML  </dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--load-dtd</b></dt> 
<dd>load external DTDs used by input XML files  </dd> 
<dt><b>-k</b></dt> 
 
<dt><b>--keep-entities</b></dt> 
<dd>keep entity references unexpanded in PO files  </dd> 
<dt><b>-p </b><i>NAME VALUE</i></dt> 
 
<dt><b>--param </b><i>NAME VALUE</i></dt> 
<dd>define ITS parameter <b>NAME</b> to the value <b>VALUE</b> (can specify multiple times)   </dd>
</dl> <h2>AUTHOR</h2>
<p>Shaun McCance &lt;shaunm@gnome.org&gt;</p>

 <h2>SEE ALSO</h2>
<p>More documentation for <b>itstool</b> is maintained online. For more information, see:</p>
<p><b>http://itstool.org/documentation/</b></p>
