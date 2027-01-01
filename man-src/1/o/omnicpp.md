---

title: "omnicpp(1)"
name: "omnicpp"
section: "1"
letter: "o"
url: "/docs/linux/man/1-omnicpp/"
description: "omnicpp – OmniORB cpp preprocessor for IDL compiler"
---

<p>omnicpp – OmniORB cpp preprocessor for IDL compiler</p> <h2>SYNOPSIS</h2>
<pre><code>omnicpp [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>omnicpp</b> command.</p>
<p><b>omniidl</b> is omniORBs IDL compiler and uses <b>omnicpp</b> as it's C preprocessor. <b>omnicpp</b> is really just the GNU C preprocessor under a different name. Normally you should not need to invoke this directly but should use <b>omniidl</b> instead.</p> <h2>OPTIONS</h2>
<p>As this is just the GNU C preprocessor <b>cpp</b> you can see that program for the full options. Normally you should not be invoking this directly but should use <b>omniidl</b> instead. The options listed here should really be given to <b>omniidl</b>, but they are passed straight to <b>omnicpp</b>.</p>
<dl> 
<dt><b>-D</b><i> name</i></dt> 
<dd>Define <i>name</i> for the preprocessor.</dd> 
<dt><b>-U</b><i> name</i></dt> 
<dd>Undefine <i>name</i> for the preprocessor.</dd> 
<dt><b>-I</b><i> dir</i></dt> 
<dd>Include <i>dir</i> in the preprocessor search path. Note that the current directory is not on the include search path by default. Use <i>-I.</i> for that.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-omniidl/">omniidl</a></b>(1). <br/> The programs are documented fully by the HTML documentation in the omniorb4-doc package.</p> <h2>AUTHOR</h2>
<p>omnicpp was written by Duncan Grisby &lt;duncan@grisby.org&gt;</p>
<p>This manual page was written by Floris Bruynooghe &lt;floris.bruynooghe@gmail.com&gt;, for the Debian project (but may be used by others).</p>
