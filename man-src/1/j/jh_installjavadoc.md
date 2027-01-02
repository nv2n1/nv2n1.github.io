---
title: "jh_installjavadoc(1)"
name: "jh_installjavadoc"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_installjavadoc/"
description: "jh_installjavadoc – install javadoc into packages"
---

<p>jh_installjavadoc – install javadoc into packages</p> <h2>SYNOPSIS</h2>
<p>jh_installjavadoc [debhelper options]</p><p>jh_installjavadoc [debhelper options] [-ppackage] [base-directory-of-javadoc] [install-location]</p><h2>DESCRIPTION</h2>
<p><b>jh_installjavadoc</b> is a javahelper program that can install generated javadoc for you.</p>
<p>If you have javadoc which has been built by your build system, then <b>jh_installjavadoc</b> will install it in the correct location and register it with doc-base for you. Either run <b>jh_installjavadoc</b> with the directory containing the javadoc as a parameter, or it will read <i>debian/package.javadoc</i> or <i>debian/javadoc</i>, which should contain a single path to the javadoc for that package.</p>
<p>If you have used <b>jh_build</b>(1) that will automatically have created javadoc. To install that put the string &quot;internal&quot; in the javadoc file and it will be installed.</p>
<p>The second parameter, or the second string on the line in the javadoc file, can be used to override the install location, for example, so that a -doc package can install to <i>/usr/share/doc/library/api</i>.</p> <h2>FILES</h2>
<dl> 
<dt><i>debian/package.javadoc</i>, <i>debian/javadoc</i></dt> 
<dd>Parsed to determine which javadoc directory should be processed for the given package. Note that unlike most other debhelper commands, <b>jh_installjavadoc</b> will use <i>debian/javadoc</i> as a fallback configuration file for <i>all</i> packages that it acts on. Other debhelper commands usually only apply this fallback to the &quot;main package&quot;. <p>The file consists a single line listing the javadoc directory (or the word &quot;internal&quot;). This is optionally followed path the path to the desired install location if the default location is incorrect.</p> <p>Examples:</p>  <pre>     internal
     build/javadoc /usr/share/doc/somewhere/libapi
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b><i>author</i>, <b>--author=</b><i>author</i></dt> 

</dl>
<p>Beyond the above, <b>jh_installjavadoc</b> also accepts the shared debhelper options documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
