---

title: "po2debconf(1)"
name: "po2debconf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2debconf/"
description: "po2debconf – merge master templates file and PO files"
---

<p>po2debconf – merge master templates file and PO files</p> <h2>SYNOPSIS</h2>
<pre><code>po2debconf [-v] [-h] [--podir=DIR] [-o FILE] [-e STRING] master</code></pre><h2>DESCRIPTION</h2>
<p>This program reads all PO files and a single <i>templates</i> file, and produces a Debconf templates file containing all translations, similar to the one produced by <b><a href="/docs/linux/man/1-debconf-mergetemplate/">debconf-mergetemplate</a></b>(1) (from the &quot;debconf-utils&quot; package). PO files are by default searched in the <i>po</i> subdirectory below the location of the master file.</p>
<p>To help the language code transition for Norwegian Bokmål, the <b>no</b> and <b>nb</b> language codes are handled specially. If <i>no.po</i> exists, it should be renamed to <i>nb.po</i>. Using <i>nb.po</i> will make both &quot;-no&quot; and &quot;-nb&quot; translations available in the templates file.</p>
<p>Lines beginning with a number sign (&quot;#&quot;) are comments in templates files. They are useful to give hints to translators, and are discarded by <b>po2debconf</b>. Special comments have been introduced in &quot;po-debconf&quot; 1.0. They are in the form &quot;#flag:<i>directive</i>&quot;. The &quot;#flag:partial&quot; is the only directive interpreted by <b>po2debconf</b>. Normally when a field is composed of several paragraphs (like &quot;__Choices&quot; and &quot;_Description&quot;), it is translated if all paragraphs are translated. When a field contains &quot;#flag:partial&quot;, translated strings may be mixed with untranslated strings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a usage summary and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Process in verbose mode.</dd> 
<dt><b>--podir=</b><b><i>DIR</i></b></dt> 
<dd>Set directory for PO files. Default is to search PO files in the <i>po</i> subdirectory below the location of the master file.</dd> 
<dt><b>-o</b>, <b>--output=</b><b><i>FILE</i></b></dt> 
<dd>Set output filename (default is standard output).</dd> 
<dt><b>-e</b>, <b>--encoding=</b><b><i>STRING</i></b></dt> 
<dd>Convert encoding. Argument can take 3 values: &quot;utf8&quot; (convert to UTF-8), &quot;po&quot; (do not change encoding) and &quot;popular&quot; (convert encoding of input files depending on their language; the &quot;PODEBCONF_ENCODINGS&quot; environment variable must point to a name of a file containing the encoding map). <p>Such a filename looks like:</p>  <pre>  #
  #   Number is comment sign
  #
  cs       ISO-8859-2
  da       ISO-8859-1
  de       ISO-8859-1
  el       ISO-8859-7
    </pre> <p>etc.</p> <p>Default encoding used to be &quot;popular&quot;, and has been switched to &quot;utf8&quot; since po-debconf 0.9.0.</p> </dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>Since debconf 1.2.0, templates format has changed, encoding is part of field names, i.e. they are &quot;foo-<i>lang</i>.<i>encoding</i>&quot;. When older debconf encounter such fields, they are silently ignored, which means that original text is displayed.</p>
<p>If present, a <i>po/output</i> file can override defaults for encoding and output format. It contains a single line with two fields. The first field is the output format (currently valid values are 1 for fields in the form &quot;foo-<i>lang</i>&quot;, and 2 for &quot;foo-<i>lang</i>.<i>encoding</i>&quot;) and the second field is the encoding, e.g.</p>

<pre>   echo '2 utf8' &gt; po/output
</pre>
<p>let <b>po2debconf</b> convert text to UTF-8.</p>
<p>When encoding is set to &quot;po&quot; or &quot;utf8&quot;, output format is always set to 2, so that older debconf do not try to display text with wrong encodings.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debconf-gettextize/">debconf-gettextize</a></b>(1), <b><a href="/docs/linux/man/1-debconf-updatepo/">debconf-updatepo</a></b>(1), <b><a href="/docs/linux/man/7-po-debconf/">po-debconf</a></b>(7).</p> <h2>AUTHOR</h2>
<pre>  Denis Barbier &lt;barbier@linuxfr.org&gt;
</pre>
