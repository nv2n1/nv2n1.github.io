---
title: "cstocs(1)"
name: "cstocs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cstocs/"
description: "cstocs – charset encoding convertor for the Czech and Slovak languages."
---

<p>cstocs -- charset encoding convertor for the Czech and Slovak languages.</p> <h2>FORMAT</h2>
<pre>        cstocs [options] src_encoding dst_encoding [files ...]
</pre> <h2>SYNOPSIS</h2>
<pre><code>        cstocs il2 ascii &lt; file | less
        cstocs -i utf8 il2 file1 file2 file3
        cstocs --help</code></pre><h2>DESCRIPTION</h2>
<p>Cstocs is a simple conversion utility to change charset encoding of a text. It reads either specified files or (if none specified) the standard input, assumes that the input is encoded in &quot;src_encoding&quot; and ties to reencode it into &quot;dst_encoding&quot;. The result is written to the standard output.</p>
<p>Run &quot;cstocs&quot; without parameters to get short help and list of available encodings.</p>
<p>Characters that are not defined in &quot;src_encoding&quot; are passed to the output unchanged.</p>
<p>If source text contains character, that is defined in &quot;src_encoding&quot; but not in &quot;dst_encoding&quot;, it can be handled several ways. For example, character &quot;e with caron&quot; (symbol ecaron), and &quot;d with caron&quot; (symbol dcaron) are included in the iso-8859-2 encoding, but not in the iso-8859-1. If you will do reencoding of 8859-2 text to 8859-1, you may want to do one of the following actions:</p>
<dl> 
<dt>1.</dt> 
<dd>Keep it the same, option &quot;--nofillstring&quot;.</dd> 
<dt>2.</dt> 
<dd>Do not produce any output instead of &quot;ecaron&quot; symbol, option &quot;--null&quot;.</dd> 
<dt>3.</dt> 
<dd>Substitute some string (possibly a space) instead of both ecaron and dcaron, options &quot;--fillstring&quot;.</dd> 
<dt>4.</dt> 
<dd>Substitute a letter &quot;d&quot; instead of dcaron, and &quot;e&quot; instead of ecaron. It is even possible to substitute string instead of symbol, so you can replace the &quot;AE&quot; Latin character with string &quot;AE&quot; (letter &quot;A&quot;, and letter &quot;E&quot;). Or you can replace a &quot;plusminus sign&quot; with a string &quot;+/-&quot;. These substitutions are described in the <i>accent</i> file.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-i, -i.ext, --inplace.ext</dt> 
<dd>Files specified will be converted in-place, using Perl &quot;-i&quot; facility. Optionaly, an extension for backup copies may be specified after dot. This parameter <b>has</b> to be the first one, if specified.</dd> 
<dt>--dir directory</dt> 
<dd>Encoding files are taken from <i>directory</i> instead of the default, which is <i>Cz/Cstocs/enc</i> in the Perl lib tree. The location of encoding files can also be changed using the <i>CSTOCSDIR</i> environment variable, but the --dir option has the highest priority.</dd> 
<dt>--fillstring string</dt> 
<dd>If source text contains character, that is defined in the &quot;src_encoding&quot; but not in the &quot;dst_encoding&quot; nor in the <i>accent</i> file (or <i>accent</i> file is not used), it is replaced by &quot;string&quot;. The default is single space.</dd> 
<dt>--nofillstring</dt> 
<dd>Disable changes of characters that would otherwise have fillstring applied. This is different from &quot;--null&quot; because that cancels that character out.</dd> 
<dt>--null</dt> 
<dd>Completely equivalent to --fillstring &quot;&quot;.</dd> 
<dt>--nochange or --noaccent</dt> 
<dd>Do not use the <i>accent</i> file at all.</dd> 
<dt>--onebyone</dt> 
<dd>Use only those rules from the <i>accent</i> file, which rewrite one character to one character. If this option is specified, character &quot;ecaron&quot; will be rewritten to &quot;e&quot;, but &quot;AE&quot; character will not be rewritten to &quot;AE&quot; string.</dd> 
<dt>--onebymore</dt> 
<dd>Use all rules from accent file. This is the default option.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Cz::Cstocs</b>(3).</p> <h2>AUTHOR</h2>
<p>Jan &quot;Yenya&quot; Kasprzak has done the original Un*x implementation.</p>
<p>Jan Pazdziora created the Perl module version.</p>
