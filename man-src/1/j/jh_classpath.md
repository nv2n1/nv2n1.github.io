---
title: "jh_classpath(1)"
name: "jh_classpath"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_classpath/"
description: "jh_classpath – sets classpaths in jar files"
---

<p>jh_classpath – sets classpaths in jar files</p> <h2>SYNOPSIS</h2>
<p>jh_classpath [debhelper options]</p><p>jh_classpath [debhelper options] [-ppackage] [--classpath=cp] [jar [...]]</p><h2>DESCRIPTION</h2>
<p><b>jh_classpath</b> is a javahelper program that can set the classpath on jar files for you.</p>
<p>It has two modes of operations. By default, it will read <i>debian/package.classpath</i> or <i>debian/classpath</i> and set the classpath of all jar files listed in that file. In this mode, <b>jh_classpath</b> does not accept any non-option arguments.</p>
<p>Alternatively, you can pass <b>jh_classpath</b> a list of jar files to update. It will process each of those and set the classpath of them to that value set by <b>--classpath</b> if passed. If <b>--classpath</b> is omitted the environment variable CLASSPATH will be used instead (rewriting its contents as necessary). In this mode, <b>jh_classpath</b> will not read <i>debian/package.classpath</i> nor <i>debian/classpath</i>.</p> <h2>FILES</h2>
<dl> 
<dt><i>debian/package.classpath</i>, <i>debian/classpath</i></dt> 
<dd>Parsed to determine which jar files should be processed for the given package. Note that unlike most other debhelper commands, <b>jh_classpath</b> will use <i>debian/classpath</i> as a fallback configuration file for <i>all</i> packages that it acts on. Other debhelper commands usually only apply this fallback to the &quot;main package&quot;. <p>The file consists of 0 or more lines with the following:</p>  <pre>     jarfile classpath-file1 [... classpath-file2]
    </pre> <p>Note that each file in the classpath is space-separated in this configuration file.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i>cp</i>, <b>--classpath=</b><i>cp</i></dt> 

</dl>
<p>Beyond the above, <b>jh_classpath</b> also accepts the shared debhelper options documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
