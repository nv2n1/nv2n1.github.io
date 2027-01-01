---
title: "Cz::Cstocs(3)"
name: "cz-cstocs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cz-cstocs/"
description: "Cz::Cstocs – conversions of charset encodings for the Czech language"
---

<p>Cz::Cstocs – conversions of charset encodings for the Czech language</p> <h2>SYNOPSIS</h2>
<pre><code>        use Cz::Cstocs;
        my $il2_to_ascii = new Cz::Cstocs 'il2', 'ascii';
        while (&lt;&gt;) {
                print &amp;$il2_to_ascii($_);
        }
        use Cz::Cstocs 'il2_ascii';
        while (&lt;&gt;) {
                print il2_ascii($_);
        }
        use Cz::Cstocs;
        sub il2toascii;
                # inform the parser that there is a function il2toascii
        *il2toascii = new Cz::Cstocs 'il2', 'ascii';
                # now define the function
        print il2toascii $data;
                # thanks to Jan Krynicky for poining this out</code></pre><h2>DESCRIPTION</h2>
<p>This module helps in converting texts between various charset encodings, used for Czech and Slovak languages. The instance of the object <b>Cz::Cstocs</b> is created using method <b>new</b>. It takes at least two parameters for input and output encoding and can be afterwards used as a function reference to convert strings/lists. Cz::Cstocs supports fairly free form of aliases, so iso8859-2, ISO-8859-2, iso88592 and il2 are all aliases of the same encoding. For backward compatibility, method <i>conv</i> is supported as well, so the example above could also read</p>

<pre>        while (&lt;&gt;) {
                print $il2_to_ascii-&gt;conv($_);
        }
</pre>
<p>You can also use typeglob syntax.</p>
<p>The conversion function takes a list and returns list of converted strings (in the list context) or one string consisting of concatenated results (in the scalar context).</p>
<p>You can modify the behaviour of the conversion function by specifying hash of other options after the encoding names in call to <b>new</b>.</p>
<dl> 
<dt>fillstring</dt> 
<dd>Gives alternate string that will replace characters from input encoding that are not present in the output encoding. Default is space.</dd> 
<dt>use_accent</dt> 
<dd>Defines whether the accent file should be used. Default is 1 (true).</dd> 
<dt>nofillstring</dt> 
<dd>When 1 (true), will keep characters that do not have friends in accent nor output encoding, will no replace them with fillstring. Default is 0 except for tex, because you probably rather want to keep backslashed symbols than loose them.</dd> 
<dt>cstocsdir</dt> 
<dd>Alternate location for encoding and accent files. The default is the <i>Cz/Cstocs/enc</i> directory in Perl library tree. This location can also be changed with the <i>CSTOCSDIR</i> environment variable.</dd>
</dl>
<p>There is an alternate way to define the conversion function: any arguments after use Cz::Cstocs that have form encoding_encoding or encoding_to_encoding are processed and the appropriate functions are imported. So,</p>

<pre>        use Cz::Cstocs qw(pc2_to_il2 il2_ascii);
</pre>
<p>define two functions, that are loaded into caller's namespace and can be used directly. In this case, you cannot specify additional options, you only have default behaviour.</p> <h2>ERROR HANDLING</h2>
<p>If you request an unknown encoding in the call to new Cz::Cstocs, the conversion object is not defined and the variable $Cz::Cstocs::errstr is set to the error message. When you specify unknown encoding in the use call style (like &quot;use Cz::Cstocs 'il2_ascii';&quot;), the die is called.</p> <h2>AUTHOR</h2>
<p>Jan Pazdziora created the module version.</p>
<p>Jan &quot;Yenya&quot; Kasprzak has done the original Un*x implementation.</p> <h2>VERSION</h2>
<p>3.43</p> <h2>SEE ALSO</h2>
<p><b>cstocs</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), or Xcstocs at http://www.lut.fi/~kurz/programs/xcstocs.tar.gz.</p>
