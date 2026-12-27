---
title: "Locale::RecodeData(3)"
name: "locale-recodedata"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-recodedata/"
description: "Locale::RecodeData – Abstract Base Class for Charset Converters"
---

<p>Locale::RecodeData – Abstract Base Class for Charset Converters</p> <h2>SYNOPSIS</h2>
<pre><code>    # For compatibility with Perl 5.005 and earlier, you must
    # *use* the module before inheriting from it!
    use qw (Locale::RecodeData);
    use base qw (Locale::RecodeData);</code></pre><h2>DESCRIPTION</h2>
<p>The module <b>Locale::RecodeData</b> serves as an abstract base class to all converters used by <b>Locale::Recode</b>(3).</p>
<p>Adding new conversion modules is currently not straightforward, and you will have to edit the sources of some modules for that purpose.</p>
<p>First, you have to add your new converter class to the list found in <b>Locale::_Conversions</b>(3), so that <b>Locale::Recode</b>(3) knows about its presence. If there are valid aliases for the codeset of your converter, you will also have to edit <b>Locale::_Aliases</b>(3).</p>
<p>Finally, you have to implement the (protected) conversion routine <b>_recode()</b>. See below (&quot;INTERFACE&quot;) for details.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new (from =&gt; FROM_CODESET, to =&gt; TO_CODESET)</b></dt> 
<dd>The constructor takes two (named) arguments:</dd>
</dl> <dl> 
<dt><b>from</b></dt> 
<dd>The canonical name of the source codeset. Aliases have already been resolved and the name is converted to uppercase.</dd> 
<dt><b>to</b></dt> 
<dd>The canonical name of the destination codeset. Aliases have already been resolved and the name is converted to uppercase.</dd>
</dl> <p>You normally don't have to implement the constructor. The default constructor implemented here will store the source and destination codesets in the protected members &quot;_from&quot; and &quot;_to&quot;.</p> <h2>METHODS</h2>
<p>The class implements one method:</p>
<dl> 
<dt><b>_getError</b></dt> 
<dd>Returns the (protected) member &quot;_error&quot;.</dd>
</dl> <h2>INTERFACE</h2>
<p>New conversion classes must provide the following interface:</p>
<dl> 
<dt><b>new (from =&gt; FROM_CODESET, to =&gt; TO_CODESET)</b></dt> 
<dd>The constructor takes two (named) arguments:</dd>
</dl> <dl> 
<dt><b>from</b></dt> 
<dd>The canonical name of the source codeset. Aliases have already been resolved and the name is converted to uppercase.</dd> 
<dt><b>to</b></dt> 
<dd>The canonical name of the destination codeset. Aliases have already been resolved and the name is converted to uppercase.</dd>
</dl> 
<dl> 
<dt><b>_getError</b></dt> 
<dd>Should return the last error (as a string) or false if there was no error. <p>This method is implemented in the base class already.</p> </dd> 
<dt><b>_recode STRINGREF</b></dt> 
<dd>Should convert the argument &quot;STRINGREF&quot; in-place. In case of failure, return false, and make provisions that the method _getError() returns an informative error message.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Locale::Recode::_Aliases</b>(3pm), <b>Locale::Recode::_Conversions</b>(3pm), <b>Locale::Recode</b>(3pm), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
